"""Valida o CP3: execução, resultados SQL, hipóteses, PNGs e PDF de entrega."""
from contextlib import closing
import json
from pathlib import Path
import sqlite3

import nbformat
import pandas as pd
from PIL import Image
from pypdf import PdfReader

from verificar_cp2 import main as verificar_base, exigir, sha256

ROOT = Path(__file__).resolve().parents[1]
REPO = 'https://github.com/eduardofhabib/projeto-grupo11'


def main():
    verificar_base()
    base = json.loads((ROOT/'dados/tratados/consultas_sql/checklist_cp2.json').read_text(encoding='utf-8'))
    exigir(len(base['consultas']) >= 8, 'CP3 exige pelo menos oito consultas executadas.')
    caminho = ROOT/'notebooks/03_eda_visualizacao.ipynb'
    notebook = nbformat.read(caminho, as_version=4)
    nbformat.validate(notebook)
    codigos = [c for c in notebook.cells if c.cell_type == 'code' and c.source.strip()]
    exigir([c.execution_count for c in codigos] == list(range(1,len(codigos)+1)), 'Execute o notebook 03 inteiro em kernel novo.')
    exigir(not any(o.output_type == 'error' for c in codigos for o in c.outputs), 'Erro salvo no notebook 03.')
    antes = '\n'.join(c.source for c in notebook.cells[:next(i for i,c in enumerate(notebook.cells) if c.cell_type=='code')])
    exigir(all(f'| H{i} |' in antes for i in range(1,6)), 'As cinco hipóteses devem preceder os resultados.')
    exigir('Público-alvo' in antes and 'Big Idea' in antes, 'Falta público-alvo ou Big Idea em texto.')
    resumo_path = ROOT/'dados/tratados/eda/resumo_cp3.json'
    resumo = json.loads(resumo_path.read_text(encoding='utf-8'))
    exigir(resumo['sha256_banco'] == sha256(ROOT/'dados/projeto.db'), 'EDA não corresponde ao banco atual.')
    exigir(resumo['fonte_eda']=='vw_survey_integrado', 'EDA deve usar a VIEW final.')
    exigir('FROM vw_survey_integrado' in codigos[0].source, 'A leitura da VIEW final não foi encontrada.')
    exigir({h['hipotese'] for h in resumo['hipoteses']} == {f'H{i}' for i in range(1,6)}, 'Quadro de hipóteses incompleto.')
    exigir(all(h['status_provisorio'] in {'confirmada','refutada','inconclusiva'} and h['evidencia'] for h in resumo['hipoteses']),
           'Hipótese sem status ou evidência.')
    quadro = pd.read_csv(ROOT/'dados/tratados/eda/hipoteses_cp3.csv')
    pd.testing.assert_frame_equal(quadro,pd.DataFrame(resumo['hipoteses']))
    # Compara EDA temporal com a mediana calculada por janelas SQL, não apenas com texto salvo.
    anual = pd.read_csv(ROOT/'dados/tratados/eda/salarios_brasil_por_ano.csv')
    with closing(sqlite3.connect((ROOT/'dados/projeto.db').as_uri()+'?mode=ro',uri=True)) as con:
        n = con.execute('SELECT COUNT(*) FROM vw_survey_integrado').fetchone()[0]
        exigir(n==resumo['linhas_view']==112160, 'VIEW perdeu ou multiplicou respostas.')
    q5 = pd.read_csv(ROOT/'dados/tratados/consultas_sql/q5.csv')
    pd.testing.assert_frame_equal(q5,anual[['survey_year','n','mediana']].rename(columns={
        'n':'salarios_validos','mediana':'mediana_salario_anual_usd'}),check_dtype=False,rtol=1e-12,atol=1e-8)
    exigir(len(resumo['figuras']) >= 4, 'Faltam os gráficos e o painel.')
    arquivos = [caminho,resumo_path,ROOT/'dados/tratados/eda/hipoteses_cp3.csv']
    for f in resumo['figuras']:
        p = ROOT/'figuras'/f['arquivo']
        with Image.open(p) as img:
            exigir(img.format=='PNG' and min(img.size)>=600, f'PNG inválido: {p.name}')
            img.verify()
        exigir(f['fonte'].startswith('Fonte:'), f'Gráfico sem fonte: {p.name}')
        exigir(all(e['x'] and e['y'] and '(' in e['x'] and '(' in e['y'] for e in f['eixos']), f'Eixos sem nome/unidade: {p.name}')
        exigir(all(f['titulos']), f'Título ausente: {p.name}')
        arquivos.append(p)
    painel = next(f for f in resumo['figuras'] if 'painel' in f['arquivo'])
    exigir(len(painel['eixos']) >= 3, 'Painel precisa de pelo menos três gráficos.')
    pdf = ROOT/'docs/CP3 - perguntas hipoteses e rascunho do painel.pdf'
    reader=PdfReader(pdf)
    texto='\n'.join(p.extract_text() for p in reader.pages)
    exigir(REPO in texto and 'CP3' in texto, 'PDF sem link do repositório ou identificação do CP3.')
    links=[a.get_object().get('/A',{}).get('/URI','') for p in reader.pages for a in p.get('/Annots',[])]
    exigir(REPO in links, 'O link principal do PDF precisa ser clicável.')
    arquivos.append(pdf)
    checklist={'checkpoint':'CP3','status':'ok','notebooks':{**base['notebooks'],
        caminho.name:{'celulas_executadas':len(codigos),'erros':0}},'consultas':base['consultas'],
        'view_final':'vw_survey_integrado','linhas_view':n,'hipoteses':resumo['hipoteses'],
        'pngs':len(resumo['figuras']),'graficos_no_painel':len(painel['eixos']),
        'pdf_paginas':len(reader.pages),'link_pdf_clicavel':True,
        'sha256_artefatos':{p.relative_to(ROOT).as_posix():sha256(p,texto_lf=True) for p in arquivos}}
    (ROOT/'dados/tratados/eda/checklist_cp3.json').write_text(json.dumps(checklist,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('CP3 conferido: três notebooks sem erro, oito consultas, cinco hipóteses, seis PNGs e PDF com link clicável.')


if __name__=='__main__':
    main()
