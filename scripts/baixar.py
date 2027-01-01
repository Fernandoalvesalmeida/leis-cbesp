#!/usr/bin/env python3
"""Baixa o material do repositório leis-cbesp sem precisar de Git.

Uso:
    python baixar.py              # baixa o repositório completo (branch main)
    python baixar.py --release    # baixa o ZIP da release v1.0 (com PDFs-fonte)
    python baixar.py --figuras    # baixa só o ZIP das figuras
    python baixar.py --destino PASTA

Requer apenas Python 3.8+ (biblioteca padrão, sem dependências).
"""
import argparse
import sys
import urllib.request
import zipfile
from pathlib import Path

URLS = {
    "repo": "https://github.com/Fernandoalvesalmeida/leis-cbesp/archive/refs/heads/main.zip",
    "release": "https://github.com/Fernandoalvesalmeida/leis-cbesp/releases/download/v1.0/leis-cbesp-v1.0.zip",
    "figuras": "https://github.com/Fernandoalvesalmeida/leis-cbesp/releases/download/v1.0/figuras-leis-cbesp.zip",
}


def baixar(url: str, destino: Path) -> Path:
    destino.mkdir(parents=True, exist_ok=True)
    arquivo = destino / url.rsplit("/", 1)[-1]
    print(f"Baixando {url}")
    with urllib.request.urlopen(url) as resposta, open(arquivo, "wb") as saida:
        total = int(resposta.headers.get("Content-Length") or 0)
        lido = 0
        while True:
            bloco = resposta.read(1 << 16)
            if not bloco:
                break
            saida.write(bloco)
            lido += len(bloco)
            if total:
                print(f"\r  {lido / 1e6:.1f} / {total / 1e6:.1f} MB", end="")
    print(f"\nSalvo em {arquivo}")
    return arquivo


def extrair(arquivo: Path, destino: Path) -> None:
    print(f"Extraindo para {destino} ...")
    with zipfile.ZipFile(arquivo) as z:
        z.extractall(destino)
    print("Pronto.")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    grupo = parser.add_mutually_exclusive_group()
    grupo.add_argument("--release", action="store_true", help="ZIP da release v1.0 (com PDFs-fonte)")
    grupo.add_argument("--figuras", action="store_true", help="ZIP só das figuras")
    parser.add_argument("--destino", default=".", help="pasta de destino (padrão: atual)")
    parser.add_argument("--sem-extrair", action="store_true", help="não extrair o ZIP")
    args = parser.parse_args()

    chave = "release" if args.release else "figuras" if args.figuras else "repo"
    destino = Path(args.destino)
    arquivo = baixar(URLS[chave], destino)
    if not args.sem_extrair:
        extrair(arquivo, destino)
    return 0


if __name__ == "__main__":
    sys.exit(main())
