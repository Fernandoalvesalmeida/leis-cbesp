"""Plano e verificação do acervo CBESP.

Define as duas categorias do repositório e confere que cada documento do `index.json`
tem Markdown e PDF correspondentes. Uso:

    python3 -I scripts/plano.py            # confere e imprime
    python3 -I scripts/plano.py --conferir # mesma coisa, sem escrever
"""
import json
import os
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
INDICE = os.path.join(RAIZ, "index.json")

CATEGORIAS = {
    "decretos": {
        "pasta": "estaduais/SP/decretos",
        "tipo": "Decreto",
        "descricao": "Decretos do estado que instituem ou regulam a segurança contra incêndio.",
    },
    "instrucoes-tecnicas": {
        "pasta": "reguladores/cbesp/instrucoes-tecnicas",
        "tipo": "Instrução Técnica",
        "descricao": "Instruções Técnicas do CBPMESP, com partes e versões 2025/2026/não datadas.",
    },
}


def main(conferir=False):
    with open(INDICE, encoding="utf-8") as f:
        idx = json.load(f)
    docs = idx["documentos"]
    faltantes = []
    for d in docs:
        md = os.path.join(RAIZ, d["md"])
        pdf = os.path.join(RAIZ, "_fonte", d["pdf"])
        if not os.path.isfile(md):
            faltantes.append(("md", d["id"], d["md"]))
        if not os.path.isfile(pdf):
            faltantes.append(("pdf", d["id"], d["pdf"]))

    print("Plano CBESP 2026")
    print("===============")
    for nome, meta in CATEGORIAS.items():
        n = sum(1 for d in docs if d["tipo"] == meta["tipo"])
        print(f"- {nome}: {n} documento(s) — {meta['descricao']}")
    print(f"- Total: {len(docs)} documentos; {idx['total_paginas']} páginas; "
          f"{idx['total_chars']} caracteres.")
    if faltantes:
        print(f"\nFALTAM {len(faltantes)} arquivo(s):")
        for tipo, ident, caminho in faltantes:
            print(f"  - {tipo}: {ident} -> {caminho}")
    else:
        print("\nOK: todos os documentos têm Markdown e PDF em `_fonte/`.")
    if not conferir and faltantes:
        sys.exit(1)


if __name__ == "__main__":
    main("--conferir" not in sys.argv)
