"""Coleta as fontes oficiais sem alterar os CSVs; comprime-os sem perda."""
from __future__ import annotations

import csv
import gzip
import hashlib
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "dados" / "brutos"
COMMIT = "9dd5c163b7ec09ce5503f711c37a99dbd80ff3c7"
BASE = f"https://media.githubusercontent.com/media/StackExchange/Survey/{COMMIT}/packages/archive"
SOURCES = [
    ("stackoverflow_2025.csv.gz", f"{BASE}/2025/results.csv", "CSV", "principal", "Stack Overflow"),
    ("stackoverflow_2024.csv.gz", f"{BASE}/2024/results.csv", "CSV", "nova", "Stack Overflow"),
    ("schema_2025.csv", f"{BASE}/2025/schema.csv", "CSV", "nova: dicionário", "Stack Overflow"),
    ("schema_2024.csv", f"{BASE}/2024/schema.csv", "CSV", "apoio: dicionário", "Stack Overflow"),
    ("banco_mundial_pib_ppc_2024_2025.json",
     "https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.PP.CD?date=2024:2025&format=json&per_page=20000&source=2",
     "JSON/API", "nova", "Banco Mundial"),
    ("banco_mundial_paises.json",
     "https://api.worldbank.org/v2/country?format=json&per_page=400",
     "JSON/API", "apoio: códigos e regiões", "Banco Mundial"),
    ("banco_mundial_indicador_ppc.json",
     "https://api.worldbank.org/v2/indicator/NY.GDP.PCAP.PP.CD?format=json",
     "JSON/API", "apoio: metadados", "Banco Mundial"),
]


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def collect(source: tuple) -> dict:
    name, url, fmt, role, publisher = source
    target = RAW / name
    temp = target.with_suffix(target.suffix + ".part")
    original_hash = hashlib.sha256()
    size = 0
    session = requests.Session()
    session.mount("https://", HTTPAdapter(max_retries=Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])))
    collected = datetime.now(ZoneInfo("America/Sao_Paulo")).isoformat(timespec="seconds")
    with session.get(url, stream=True, timeout=(20, 180)) as response:
        response.raise_for_status()
        with temp.open("wb") as file:
            output = gzip.GzipFile(filename="", mode="wb", compresslevel=9, fileobj=file, mtime=0) if name.endswith(".gz") else file
            try:
                for chunk in response.iter_content(1024 * 1024):
                    if chunk:
                        output.write(chunk)
                        original_hash.update(chunk)
                        size += len(chunk)
            finally:
                if output is not file:
                    output.close()
        if name.endswith(".json"):
            payload = json.loads(temp.read_text(encoding="utf-8-sig"))
            if not isinstance(payload, list) or len(payload) != 2 or payload[0].get("pages") != 1:
                raise ValueError(f"Resposta ou paginação inesperada em {name}")
        else:
            opener = gzip.open if name.endswith(".gz") else open
            with opener(temp, "rt", encoding="utf-8-sig") as file:
                header = next(csv.reader(file))
            if name.startswith("stackoverflow") and header[0] != "ResponseId":
                raise ValueError(f"Cabeçalho inesperado (ou ponteiro Git LFS): {name}")
            if name.startswith("schema") and "qname" not in header:
                raise ValueError(f"Schema inesperado: {name}")
        temp.replace(target)
        record = {
            "arquivo": name, "url": url, "formato_original": fmt,
            "papel": role, "publicador": publisher, "coletado_em": collected,
            "bytes_originais": size, "sha256_original": original_hash.hexdigest(),
            "bytes_armazenados": target.stat().st_size, "sha256_arquivo": sha256(target),
            "compressao": "gzip sem perda; CSV original intacto" if name.endswith(".gz") else None,
        }
        print(f"{name}: {size:,} bytes originais; {target.stat().st_size:,} armazenados", flush=True)
        return record


def main() -> None:
    RAW.mkdir(parents=True, exist_ok=True)
    manifest = RAW / "manifesto_fontes.json"
    if manifest.exists():
        records = json.loads(manifest.read_text(encoding="utf-8"))["fontes"]
        for record in records:
            path = RAW / record["arquivo"]
            if not path.exists() or sha256(path) != record["sha256_arquivo"]:
                raise ValueError(f"Snapshot ausente ou alterado: {path}")
        print("Snapshot existente íntegro; nenhuma fonte foi sobrescrita.")
        return
    with ThreadPoolExecutor(max_workers=4) as executor:
        records = list(executor.map(collect, SOURCES))
    manifest.write_text(json.dumps({
        "repositorio_stack_overflow": "https://github.com/StackExchange/Survey",
        "commit_stack_overflow": COMMIT, "fuso_coleta": "America/Sao_Paulo", "fontes": records,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
