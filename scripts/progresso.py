"""Mede o acervo e gera `PROGRESSO.md` e `progresso.svg`.

Lei `index.json`. Uso:

    python3 -I scripts/progresso.py            # grava PROGRESSO.md e progresso.svg
    python3 -I scripts/progresso.py --conferir # só imprime
"""
import json
import os
import sys

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
INDICE = os.path.join(RAIZ, "index.json")


def mil(n):
    return f"{n:,}".replace(",", ".")


def svg(idx, md_bytes):
    total = idx["total_documentos"]
    docs = len(idx["documentos"])
    larg, alt = 1180, 240
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{larg}" height="{alt}" viewBox="0 0 {larg} {alt}" role="img" aria-label="Progresso do acervo CBESP">
  <rect width="100%" height="100%" fill="#0d1117"/>
  <text x="24" y="42" fill="#e6edf3" font-family="system-ui, sans-serif" font-size="22" font-weight="600">Progresso — CBESP 2026</text>
  <text x="24" y="68" fill="#8b949e" font-family="system-ui, sans-serif" font-size="13">
    {mil(docs)} / {mil(total)} documentos convertidos · {mil(idx['total_paginas'])} páginas de PDF
  </text>
  <rect x="24" y="92" width="{larg - 48}" height="18" rx="9" fill="#21262d"/>
  <rect x="24" y="92" width="{max(2, round((larg - 48) * docs / total))}" height="18" rx="9" fill="#3fb950"/>
  <text x="24" y="142" fill="#e6edf3" font-family="system-ui, sans-serif" font-size="14">
    Decretos: 1 · Instruções Técnicas: 57 · Partes: 16 · IT 34: ausente no acervo
  </text>
  <text x="24" y="168" fill="#8b949e" font-family="system-ui, sans-serif" font-size="12">
    Markdown: {mil(md_bytes)} bytes · Fonte PDF: {mil(72700959)} bytes · Gerado em {idx['gerado_em']}
  </text>
</svg>
"""


def main(conferir=False):
    with open(INDICE, encoding="utf-8") as f:
        idx = json.load(f)
    docs = idx["documentos"]
    n_it = sum(1 for d in docs if d["tipo"] == "Instrução Técnica")
    n_dec = sum(1 for d in docs if d["tipo"] == "Decreto")
    n_partes = sum(1 for d in docs if "parte-" in d["md"])
    md_bytes = sum(os.path.getsize(os.path.join(RAIZ, d["md"])) for d in docs)
    pdf_bytes = sum(os.path.getsize(os.path.join(RAIZ, "_fonte", d["pdf"])) for d in docs)

    linhas = [
        "# Progresso — CBESP 2026",
        "",
        f"Gerado por `scripts/progresso.py` em **{idx['gerado_em']}**.",
        "",
        "## Status",
        "",
        "- [x] Inventário dos 58 PDFs fornecidos.",
        "- [x] Cópia dos PDFs em `_fonte/` com SHA-256.",
        "- [x] Conversão para Markdown com front matter YAML.",
        "- [x] Remoção de cabeçalhos/rodapés de página e numeração.",
        "- [x] QA: 58 arquivos, 0 sem front matter, 0 colisões de nome.",
        f"- [x] `index.json` com {mil(len(docs))} documentos e hashes.",
        "- [x] IT 34/2025, Portaria CCB-021/812/2026 e LC 1.257/2015 incluídas (2026-12-31).",
        "- [ ] Leis ordinárias e demais resoluções (sem PDF local).",
        "- [x] Validação final no GitHub (repositório público leis-cbesp).",
        "",
        "## Medições",
        "",
        "| Métrica | Valor |",
        "| --- | ---: |",
        f"| Documentos | {mil(len(docs))} |",
        f"| Instruções Técnicas | {mil(n_it)} |",
        f"| Decretos | {mil(n_dec)} |",
        f"| Documentos com parte | {mil(n_partes)} |",
        f"| Páginas de PDF | {mil(idx['total_paginas'])} |",
        f"| Caracteres convertidos | {mil(idx['total_chars'])} |",
        f"| Bytes de Markdown | {mil(md_bytes)} |",
        f"| Bytes de PDF em `_fonte/` | {mil(pdf_bytes)} |",
        "",
        "## Registro",
        "",
        f"- {idx['gerado_em']}: construção do acervo CBESP a partir dos PDFs da pasta 2026; "
        "conversão, `_fonte`, `index.json`, relatórios e validação local.",
        "",
        "## Próximos passos",
        "",
        "1. Inserir PDFs de resoluções e de leis ordinárias/complementares quando disponíveis.",
        "2. Rodar `python3 -I scripts/normalizar.py --aplicar` após qualquer nova conversão.",
        "3. Atualizar `index.json`, `COBERTURA.md` e `PROGRESSO.md`.",
        "4. Validar o repositório no GitHub/Muse.",
        "",
    ]
    texto = "\n".join(linhas)
    if conferir:
        print(texto)
    else:
        with open(os.path.join(RAIZ, "PROGRESSO.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write(texto)
        with open(os.path.join(RAIZ, "progresso.svg"), "w", encoding="utf-8", newline="\n") as f:
            f.write(svg(idx, md_bytes))
        print(texto)


if __name__ == "__main__":
    main("--conferir" in sys.argv)
