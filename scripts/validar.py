"""Valida o acervo: index.json, hashes, contagens, cabeçalhos e links internos.

Uso: python3 -I scripts/validar.py   (sai com código 1 se houver problema)
"""
import hashlib
import json
import os
import re
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))


def main():
    problemas = []
    idx = json.load(open(os.path.join(RAIZ, "index.json"), encoding="utf-8"))
    docs = idx["documentos"]
    if len({d["id"] for d in docs}) != len(docs):
        problemas.append("ids duplicados no index.json")
    for d in docs:
        caminho = os.path.join(RAIZ, d["md"])
        if not os.path.exists(caminho):
            problemas.append(f"{d['id']}: Markdown ausente ({d['md']})")
            continue
        texto = open(caminho, encoding="utf-8").read()
        if hashlib.sha256(texto.encode()).hexdigest() != d["sha256_md"]:
            problemas.append(f"{d['id']}: sha256_md diverge")
        corpo = texto.split("---\n", 2)[-1]
        if len(corpo) - 1 != d["chars"]:
            problemas.append(f"{d['id']}: chars diverge")
        if f"# {d['titulo']}" not in texto:
            problemas.append(f"{d['id']}: título # diverge do index.json")
    if idx["total_documentos"] != len(docs):
        problemas.append("total_documentos diverge")
    if idx["total_chars"] != sum(d["chars"] for d in docs):
        problemas.append("total_chars diverge")
    if idx["total_paginas"] != sum(d["paginas"] for d in docs):
        problemas.append("total_paginas diverge")
    for nome in ["README.md", "MANUAL.md", "CONSULTOR.md", "AGENTS.md",
                 "COBERTURA.md", "PROGRESSO.md", "CONTRIBUTING.md",
                 "CHANGELOG.md", "INDICE-TEMATICO.md"]:
        caminho = os.path.join(RAIZ, nome)
        if not os.path.exists(caminho):
            problemas.append(f"{nome} ausente")
            continue
        for link in re.findall(r"\]\(([^)]+)\)", open(caminho, encoding="utf-8").read()):
            if link.startswith(("http", "#", "mailto")):
                continue
            alvo = link.split("#")[0]
            if alvo and not os.path.exists(os.path.join(RAIZ, alvo)):
                problemas.append(f"{nome}: link quebrado -> {link}")
    if problemas:
        print("PROBLEMAS:")
        for p in problemas:
            print("-", p)
        return 1
    print(f"OK: {len(docs)} documentos, hashes, contagens e links conferem.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
