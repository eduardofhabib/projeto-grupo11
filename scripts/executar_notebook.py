"""Executa o notebook inteiro num kernel novo, usando o Python deste ambiente."""
import os
import sys
from pathlib import Path

import nbformat
from nbclient import NotebookClient
from jupyter_client import KernelManager

ROOT = Path(__file__).resolve().parents[1]
PATH = ROOT / "notebooks" / "01_extracao_integracao.ipynb"
os.environ.setdefault("JUPYTER_PLATFORM_DIRS", "1")
nb = nbformat.read(PATH, as_version=4)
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
nbformat.write(nb, PATH)
print(f"Execução integral concluída: {sum(c.cell_type == 'code' for c in nb.cells)} células de código sem erro.")
