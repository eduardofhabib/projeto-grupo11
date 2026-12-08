"""Executa os notebooks 01, 02 e 03, cada um em kernel novo, usando o Python atual."""
import argparse
import os
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("JUPYTER_PLATFORM_DIRS", "1")


def executar(path: Path) -> None:
    nb = nbformat.read(path, as_version=4)
    nbformat.validate(nb)
    for cell in nb.cells:
        if cell.cell_type == "code":
            cell.outputs = []
            cell.execution_count = None
    km = KernelManager(kernel_name="python3")
    km.kernel_spec.argv = [sys.executable, "-m", "ipykernel_launcher", "-f", "{connection_file}"]
    client = NotebookClient(nb, km=km, timeout=300, allow_errors=False,
                            resources={"metadata": {"path": str(ROOT / "notebooks")}})
    with client.setup_kernel(cleanup_kc=True):
        client.execute()
    nbformat.validate(nb)
    nbformat.write(nb, path)
    print(f"{path.name}: {sum(c.cell_type == 'code' for c in nb.cells)} células de código sem erro.", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("notebooks", nargs="*", help="Nomes dentro de notebooks/; o padrão executa 01, 02 e 03.")
    args = parser.parse_args()
    nomes = args.notebooks or ["01_extracao_integracao.ipynb", "02_etl_sql.ipynb", "03_eda_visualizacao.ipynb"]
    for nome in nomes:
        caminho = (ROOT / "notebooks" / nome).resolve()
        if not caminho.is_relative_to(ROOT / "notebooks") or caminho.suffix != ".ipynb":
            parser.error(f"Notebook fora da pasta notebooks/: {nome}")
        executar(caminho)
