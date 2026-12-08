"""Confere os arquivos finais do CP2 sem alterar o banco SQLite entregue."""
from contextlib import closing
import hashlib
import json
from pathlib import Path
import platform
import re
import sqlite3

import nbformat
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
RESULTADOS = ROOT / "dados/tratados/consultas_sql"


def exigir(condicao, mensagem):
    if not condicao:
        raise ValueError(mensagem)


def sha256(path, texto_lf=False):
    if texto_lf and path.suffix in {".sql", ".ipynb", ".csv", ".json"}:
        # O Git armazena estes textos com LF, conforme .gitattributes.
        return hashlib.sha256(path.read_text(encoding="utf-8").encode("utf-8")).hexdigest()
    with path.open("rb") as arquivo:
        digest = hashlib.sha256()
        for bloco in iter(lambda: arquivo.read(1024 * 1024), b""):
            digest.update(bloco)
    return digest.hexdigest()


def main():
    notebooks = {}
    arquivos = [ROOT / "sql/consultas.sql", ROOT / "sql/schema.sql"]
    for nome in ("01_extracao_integracao.ipynb", "02_etl_sql.ipynb"):
        path = ROOT / "notebooks" / nome
        nb = nbformat.read(path, as_version=4)
        nbformat.validate(nb)
        celulas = [c for c in nb.cells if c.cell_type == "code" and c.source.strip()]
        exigir(bool(celulas), f"Notebook sem codigo: {nome}")
        exigir([c.execution_count for c in celulas] == list(range(1, len(celulas) + 1)),
               f"Execute {nome} do inicio ao fim em um kernel novo.")
        exigir(not any(o.output_type == "error" for c in celulas for o in c.outputs),
               f"Notebook com erro salvo: {nome}")
        notebooks[nome] = {"celulas_executadas": len(celulas), "erros": 0}
        arquivos.append(path)

    resumo = json.loads((RESULTADOS / "resumo_cp2.json").read_text(encoding="utf-8"))
    for nome, esperado in resumo["hash_entradas"].items():
        path = ROOT / "dados/tratados" / nome
        exigir(sha256(path) == esperado, f"Entrada alterada depois da carga: {nome}")
        arquivos.append(path)

    auditoria = pd.read_csv(ROOT / "dados/tratados/auditoria_juncoes.csv")
    exigir(len(auditoria) == 9, "Auditoria de integracao incompleta.")
    exigir({"concat", "join left por índice", "merge left", "merge inner", "merge outer"}
           <= set(auditoria.operacao), "Falta uma operacao de integracao na auditoria.")
    arquivos.append(ROOT / "dados/tratados/auditoria_juncoes.csv")

    texto = (ROOT / "sql/consultas.sql").read_text(encoding="utf-8")
    blocos = re.split(r"(?m)^-- consulta: (Q\d+)\s*$", texto)
    consultas = dict(zip(blocos[1::2], blocos[2::2]))
    exigir(list(consultas) == [f"Q{i}" for i in range(1, len(consultas) + 1)] and len(consultas) >= 4,
           "Esperadas pelo menos as consultas Q1 a Q4, em sequência.")
    banco = ROOT / "dados/projeto.db"
    exigir(0 < banco.stat().st_size < 100_000_000, "Banco deve ter menos de 100 MB.")
    exigir(banco.stat().st_size == resumo["tamanho_bytes"], "Tamanho do banco difere do resumo.")
    arquivos.append(banco)
    resultados = {}
    with closing(sqlite3.connect(banco.as_uri() + "?mode=ro", uri=True)) as con:
        exigir(con.execute("PRAGMA integrity_check").fetchall() == [("ok",)],
               "Banco SQLite com falha de integridade.")
        exigir(con.execute("PRAGMA foreign_key_check").fetchall() == [],
               "Banco SQLite com chaves estrangeiras invalidas.")
        for nome, quantidade in resumo["tabelas"].items():
            exigir(nome in {"dim_edicao", "dim_pais", "pib_pais_ano", "fato_resposta", "dicionario_campos"},
                   f"Tabela inesperada no resumo: {nome}")
            exigir(con.execute(f'SELECT COUNT(*) FROM "{nome}"').fetchone()[0] == quantidade,
                   f"Contagem divergente: {nome}")
            path = ROOT / "dados/tratados/modelo_sql" / (nome + (".csv.gz" if nome == "fato_resposta" else ".csv"))
            exigir(path.is_file(), f"Tabela tratada ausente: {path.name}")
            arquivos.append(path)
        for codigo, sql in consultas.items():
            exigir("-- Pergunta:" in sql, f"Consulta sem explicacao: {codigo}")
            exigir(sqlite3.complete_statement(sql.strip()), f"SQL incompleto: {codigo}")
            atual = pd.read_sql_query(sql, con)
            path = RESULTADOS / f"{codigo.lower()}.csv"
            salvo = pd.read_csv(path)
            pd.testing.assert_frame_equal(atual, salvo, check_dtype=False,
                                          check_exact=False, rtol=1e-12, atol=1e-8)
            resultados[codigo] = {"linhas_resultado": len(atual), "confere_com_csv": True}
            arquivos.append(path)
            if codigo == "Q3":
                erros = ["respostas_duplicadas", "pais_orfao", "edicao_orfa", "divergencias_merge_cp1_sql"]
                exigir(atual[erros].eq(0).all().all(), "Q3 encontrou erros de qualidade.")

    arquivos.append(RESULTADOS / "resumo_cp2.json")
    checklist = {
        "status": "ok",
        "ambiente": {
            "python": platform.python_version(), "sistema": platform.system(),
            "sqlite": sqlite3.sqlite_version, "pandas": pd.__version__,
            "nbformat": nbformat.__version__,
        },
        "notebooks": notebooks,
        "operacoes_integracao_auditadas": len(auditoria),
        "tabelas": resumo["tabelas"],
        "consultas": resultados,
        "integrity_check": "ok",
        "foreign_key_check": "ok",
        "tamanho_banco_bytes": banco.stat().st_size,
        "normalizacao_sha256": "Textos em UTF-8 com quebras LF; arquivos .db e .gz em bytes originais.",
        "sha256_arquivos_verificados": {
            p.relative_to(ROOT).as_posix(): sha256(p, texto_lf=True) for p in arquivos
        },
    }
    # Este registro confere as saidas salvas; a execucao em kernels novos e feita
    # antes, por executar_notebook.py. Nao substitui essa execucao integral.
    destino = RESULTADOS / "checklist_cp2.json"
    destino.write_text(json.dumps(checklist, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Base do CP2 conferida: dois notebooks executados, {len(consultas)} consultas e banco integro.")
    print(f"Registro: {destino.relative_to(ROOT).as_posix()}")


if __name__ == "__main__":
    main()
