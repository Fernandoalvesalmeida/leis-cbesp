"""Utilitários compartilhados pelo acervo CBESP: YAML, caminhos e vocabulário canônico.

O repositório de referência (ctresb/leis) mantém um `CANONICO` fechado para os tipos de
norma. Aqui o vocabulário é menor, mas a mesma lógica vale: uma fonte pode chamar o
instrumento de "IT", "Instrução Técnica" ou "IT 08/2026"; o acervo converge para
`Instrução Técnica`. `scripts/normalizar.py` aplica o mesmo mapa ao acervo já gravado.

Uso:

    python3 -I scripts/normalizar.py            # simulação: só relata
    python3 -I scripts/normalizar.py --aplicar  # grava
"""
import datetime as dt
import json
import os
import re

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
FONTE = os.path.join(RAIZ, "_fonte")

# Vocabulário canônico: (pasta relativa, tipo exibido). Os instrumentos distintos
# (decreto, resolução, lei ordinária etc.) continuam separados.
CANONICO = {
    "decreto": ("estaduais/SP/decretos", "Decreto"),
    "decreto federal": ("estaduais/SP/decretos", "Decreto"),
    "instrução técnica": ("reguladores/cbesp/instrucoes-tecnicas", "Instrução Técnica"),
    "instrucao tecnica": ("reguladores/cbesp/instrucoes-tecnicas", "Instrução Técnica"),
    "it": ("reguladores/cbesp/instrucoes-tecnicas", "Instrução Técnica"),
    "it 08/2026": ("reguladores/cbesp/instrucoes-tecnicas", "Instrução Técnica"),
    "resolução": ("estaduais/SP/resolucoes", "Resolução"),
    "resolucao": ("estaduais/SP/resolucoes", "Resolução"),
    "lei ordinária": ("estaduais/SP/leis-ordinarias", "Lei Ordinária"),
    "lei ordinaria": ("estaduais/SP/leis-ordinarias", "Lei Ordinária"),
    "lei complementar": ("estaduais/SP/leis-complementares", "Lei Complementar"),
}

_ACENTOS = str.maketrans(
    "áàâãäéèêëíìîïóòôõöúùûüçÁÀÂÃÄÉÈÊËÍÌÎÏÓÒÔÕÖÚÙÛÜÇ",
    "aaaaaeeeeiiiiooooouuuucAAAAAEEEEIIIIOOOOOUUUUC",
)


def normalizar_chave(s):
    """Minúsculas, sem acento e com um espaço entre palavras — a forma das chaves de CANONICO."""
    return re.sub(r"[^a-z0-9]+", " ", (s or "").translate(_ACENTOS).lower()).strip()


def yaml_str(v):
    """Serializa um valor YAML de forma segura (JSON aceita os escapes que o YAML aceita)."""
    return json.dumps(v if v is not None else "", ensure_ascii=False)


def slugify(s):
    s = re.sub(r"[^\w.-]+", "-", (s or "").strip().lower(), flags=re.UNICODE)
    return re.sub(r"-{2,}", "-", s).strip("-")


def canonico(bruto):
    """(pasta, tipo) canônicos a partir do nome que a fonte usa. Avisa quando não reconhece."""
    limpo = re.sub(r"\s*\(\d{4}\)\s*$", "", bruto or "")
    chave = normalizar_chave(limpo)
    if chave in CANONICO:
        return CANONICO[chave]
    print(f"[aviso] tipo fora do vocabulário canônico: {bruto!r}", flush=True)
    return slugify(bruto), bruto


def caminhos(pasta, ano, slug):
    """Caminho do Markdown e do PDF original, a partir da pasta, ano e slug."""
    return (
        os.path.join(RAIZ, pasta, str(ano), slug + ".md"),
        os.path.join(FONTE, pasta, str(ano), slug + ".pdf"),
    )


def gravar(md_path, fonte_path, fonte_bytes, meta, corpo_md):
    """Grava o PDF (se ainda não existir) e o .md com front matter, de forma atômica.

    `meta` é uma lista de pares (chave, valor). A ordem dos campos é respeitada.
    """
    os.makedirs(os.path.dirname(md_path), exist_ok=True)
    if fonte_bytes is not None:
        os.makedirs(os.path.dirname(fonte_path), exist_ok=True)
        if not os.path.exists(fonte_path):
            tmp = fonte_path + ".tmp"
            with open(tmp, "wb") as f:
                f.write(fonte_bytes)
            os.replace(tmp, fonte_path)

    linhas = ["---"]
    for k, v in meta:
        if isinstance(v, bool):
            linhas.append(f"{k}: {'true' if v else 'false'}")
        elif k == "revogada" and v is None:
            linhas.append("revogada: null")
        elif k == "data" and re.fullmatch(r"\d{4}-\d{2}-\d{2}", v or ""):
            linhas.append(f"{k}: {v}")
        else:
            linhas.append(f"{k}: {yaml_str(v)}")
    linhas += [f"baixado_em: {dt.date.today().isoformat()}", "---", ""]
    tmp = md_path + ".tmp"
    with open(tmp, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(linhas) + corpo_md)
    os.replace(tmp, md_path)


def ler_front_matter(texto):
    """Devolve (dict, corpo) ou (None, texto) se o arquivo não começar com front matter."""
    if not texto.startswith("---\n"):
        return None, texto
    partes = texto.split("\n---\n", 1)
    if len(partes) != 2:
        return None, texto
    meta = {}
    for linha in partes[0].splitlines()[1:]:
        if ":" not in linha:
            continue
        chave, valor = linha.split(":", 1)
        meta[chave.strip()] = valor.strip()
    return meta, partes[1]
