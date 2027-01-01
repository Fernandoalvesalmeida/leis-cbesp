"""Gera `COBERTURA.md`: quantos documentos existem por tipo/ano e o que ficou fora.

Lei `index.json` (inventário gerado na conversão). Uso:

    python3 -I scripts/relatorio.py            # grava COBERTURA.md
    python3 -I scripts/relatorio.py --conferir # só imprime
"""
import collections
import json
import os
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
INDICE = os.path.join(RAIZ, "index.json")


def mil(n):
    return f"{n:,}".replace(",", ".")


def main(conferir=False):
    with open(INDICE, encoding="utf-8") as f:
        idx = json.load(f)
    docs = idx["documentos"]
    por_tipo = collections.Counter(d["tipo"] for d in docs)
    por_ano = collections.Counter(d.get("ano") or "nao-datado" for d in docs)

    por_it = collections.defaultdict(list)
    for d in docs:
        if d["tipo"] == "Instrução Técnica":
            por_it[d["numero"]].append(d)

    linhas = [
        "# Cobertura — CBESP 2026",
        "",
        "Gerado por `scripts/relatorio.py` a partir de `index.json`. Números de documentos "
        "Markdown convertidos.",
        "",
        f"Gerado em **{idx['gerado_em']}**. Acervo: **{mil(idx['total_documentos'])} documentos**, "
        f"**{mil(idx['total_paginas'])} páginas** de PDF e **{mil(idx['total_chars'])} caracteres** "
        f"de texto convertido.",
        "",
        "## Resumo",
        "",
        "| Categoria | Documentos | PDFs | Páginas |",
        "| --- | ---: | ---: | ---: |",
    ]
    for tipo in sorted(por_tipo, key=lambda x: (-por_tipo[x], x)):
        sub = [d for d in docs if d["tipo"] == tipo]
        linhas.append(f"| {tipo} | {mil(len(sub))} | {mil(len(sub))} | {mil(sum(d['paginas'] for d in sub))} |")
    linhas += [
        f"| **Total** | **{mil(len(docs))}** | **{mil(len(docs))}** | **{mil(idx['total_paginas'])}** |",
        "",
        "## Por ano",
        "",
        "| Ano | Documentos | Observação |",
        "| --- | ---: | --- |",
    ]
    for ano in sorted(por_ano, key=lambda x: (x == "nao-datado", x)):
        sub = [d for d in docs if (d.get("ano") or "nao-datado") == ano]
        obs = "sem data no PDF" if ano == "nao-datado" else ("decreto" if ano == "2024" else "")
        linhas.append(f"| {ano} | {mil(len(sub))} | {obs} |")
    linhas += ["", "## Instruções Técnicas", "",
              "| IT | Documentos | Partes | Páginas |",
              "| --- | ---: | --- | ---: |"]
    for num in sorted(por_it, key=lambda x: int(x) if x.isdigit() else 9999):
        sub = por_it[num]
        partes = sorted({d["md"].split("parte-")[-1].split("-")[0] for d in sub if "parte-" in d["md"]})
        p = ", ".join(partes) if partes else "—"
        linhas.append(f"| {num} | {mil(len(sub))} | {p} | {mil(sum(d['paginas'] for d in sub))} |")
    linhas += [
        "",
        "## Fora do escopo / sem PDF local",
        "",
        "| Item | Situação |",
        "| --- | --- |",
        "| Outras resoluções/portarias do CBPMESP | fora do acervo (só a Portaria CCB-021/812/2026 consta) |",
        "| Leis ordinárias estaduais | fora do escopo desta pasta |",
        "| Leis complementares estaduais | LC 1.257/2015 incluída; demais fora do escopo |",
        "| IT 46 | em consolidação técnica (Portaria CCB-021/812/2026, art. 3º); publicação futura |",
        "| Outros atos infralegais do CBPMESP | não há PDF no acervo fornecido |",
        "",
        "## Notas",
        "",
        "- `_fonte/` guarda os arquivos-fonte originais e é ignorado pelo Git por "
        "padrão; os SHA-256 estão em `index.json`.",
        '- `versao_texto: "original"` indica transcrição do PDF fornecido, sem consolidação legal posterior.',
        "- A numeração das ITs vai de 01 a 45 completa; a IT 46 segue em consolidação.",
        "",
    ]
    texto = "\n".join(linhas)
    if conferir:
        print(texto)
    else:
        with open(os.path.join(RAIZ, "COBERTURA.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(texto)
        print(texto)


if __name__ == "__main__":
    main("--conferir" in sys.argv)
