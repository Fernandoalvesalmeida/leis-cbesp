"""Normaliza pastas, valores de `tipo` e a ordem dos campos do cabeçalho.

Cada PDF foi convertido por um caminho próprio e poderia nomear o instrumento à sua
maneira ("IT", "Instrução Técnica", "Decreto"). Este script converge tudo para o
vocabulário fechado de `scripts/comum.py`, garante que `data` exista e coloca os campos
na ordem de `ORDEM_CAMPOS`.

Instrumentos distintos não são fundidos: decreto, resolução, lei ordinária e lei
complementar continuam em pastas/tipos diferentes.

Uso:

    python3 -I scripts/normalizar.py            # simulação: só relata
    python3 -I scripts/normalizar.py --aplicar  # grava
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from comum import CANONICO, normalizar_chave, yaml_str  # noqa: E402

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

PASTAS = {
    "instrucao-tecnica": "instrucoes-tecnicas",
    "instrucoes-tecnica": "instrucoes-tecnicas",
    "decreto": "decretos",
    "resolucao": "resolucoes",
    "lei-ordinaria": "leis-ordinarias",
    "lei-complementar": "leis-complementares",
}

TIPOS = {
    "IT": "Instrução Técnica",
    "IT 08/2026": "Instrução Técnica",
    "Instrução Técnica": "Instrução Técnica",
    "INSTRUÇÃO TÉCNICA": "Instrução Técnica",
    "Decreto": "Decreto",
    "DECRETO": "Decreto",
    "Resolução": "Resolução",
    "RESOLUÇÃO": "Resolução",
    "Lei Ordinária": "Lei Ordinária",
    "LEI ORDINÁRIA": "Lei Ordinária",
    "Lei Complementar": "Lei Complementar",
    "LEI COMPLEMENTAR": "Lei Complementar",
}

ORDEM_CAMPOS = [
    "titulo", "uf", "tipo", "numero", "data", "ano", "ementa", "situacao", "revogada",
    "versao_texto", "publicacao", "fonte", "arquivo", "baixado_em",
]

CAMPO = re.compile(r"^(\w+):(.*)$")


def renomear_pastas(aplicar, cont):
    """Normaliza os nomes de pasta para as formas canônicas, fundindo colisões com aviso."""
    for base in (os.path.join(RAIZ, "estaduais", "SP"), os.path.join(RAIZ, "reguladores", "cbesp")):
        if not os.path.isdir(base):
            continue
        for sub in sorted(os.listdir(base)):
            origem = os.path.join(base, sub)
            if not os.path.isdir(origem) or sub.startswith("_"):
                continue
            novo = PASTAS.get(sub) or CANONICO.get(normalizar_chave(sub), (None, None))[0]
            if not novo or novo == sub or not os.path.isdir(os.path.join(base, novo)):
                continue
            destino = os.path.join(base, novo)
            if os.path.exists(destino):
                for ano in sorted(os.listdir(origem)):
                    po, pd = os.path.join(origem, ano), os.path.join(destino, ano)
                    if not os.path.isdir(po):
                        continue
                    for f in os.listdir(po):
                        if os.path.exists(os.path.join(pd, f)):
                            print(f"  COLISÃO, não movido: {sub}/{ano}/{f}")
                            cont["colisao"] += 1
                            continue
                        if aplicar:
                            os.makedirs(pd, exist_ok=True)
                            os.replace(os.path.join(po, f), os.path.join(pd, f))
                        cont["movidos"] += 1
                if aplicar:
                    for raiz, _, arquivos in os.walk(origem, topdown=False):
                        if not arquivos:
                            os.rmdir(raiz)
            else:
                if aplicar:
                    os.rename(origem, destino)
                cont["pastas"] += 1
            print(f"  {sub} -> {novo}")


def normalizar_cabecalho(texto):
    """Devolve o texto com tipo canônico e campos na ordem padrão, ou None se não se aplica."""
    if not texto.startswith("---\n"):
        return None
    try:
        _, fm, corpo = texto.split("\n---\n", 2)
    except ValueError:
        return None
    campos = []
    for ln in fm.rstrip("\n").split("\n"):
        m = CAMPO.match(ln)
        if not m:
            return None  # cabeçalho fora do formato: não arrisca
        campos.append([m.group(1), m.group(2)])

    d = dict(campos)
    titulo = d.get("titulo", "").strip().strip('"')
    if titulo and corpo.strip() and not corpo.lstrip("\n").startswith("# "):
        corpo = f"# {titulo}\n\n" + corpo.lstrip("\n")
    if "tipo" in d:
        bruto = d["tipo"].strip().strip('"')
        tipo = TIPOS.get(bruto) or CANONICO.get(normalizar_chave(bruto), (None, bruto))[1]
        d["tipo"] = yaml_str(tipo)
    if d.get("ano", "").strip().strip('"') in ("nao-datado", ""):
        d.pop("ano", None)
    if "data" not in d:
        d["data"] = ' ""'
    if "fonte" not in d:
        d["fonte"] = ' "https://cbaplang.corpodebombeiros.sp.gov.br/internetCB/#/LegislacaoConsulta"'

    vistos = []
    for k in ORDEM_CAMPOS:
        if k in d:
            vistos.append(f"{k}:{d[k]}")
    for k in d:  # campos não previstos: preservados no fim
        if k not in ORDEM_CAMPOS:
            vistos.append(f"{k}:{d[k]}")
    novo = "---\n" + "\n".join(vistos) + "\n---\n" + corpo
    return novo if novo != texto else None


def main(aplicar):
    cont = collections.Counter()
    print("pastas:")
    renomear_pastas(aplicar, cont)
    print("\ncabeçalhos:")
    tipos = collections.Counter()
    alvos = []
    for base in (os.path.join(RAIZ, "estaduais"), os.path.join(RAIZ, "reguladores")):
        for dirpath, dirs, arquivos in os.walk(base):
            dirs[:] = [d for d in dirs if not d.startswith("_")]
            for f in arquivos:
                if f.endswith(".md") and f not in ("README.md", "COBERTURA.md", "PROGRESSO.md"):
                    alvos.append(os.path.join(dirpath, f))
    for p in sorted(alvos):
        with open(p, encoding="utf-8") as h:
            texto = h.read()
        cont["arquivos"] += 1
        novo = normalizar_cabecalho(texto)
        if novo is None:
            if not texto.startswith("---\n"):
                cont["sem_front_matter"] += 1
            continue
        cont["cabecalhos"] += 1
        if aplicar:
            tmp = p + ".tmp"
            with open(tmp, "w", encoding="utf-8", newline="\n") as h:
                h.write(novo)
            os.replace(tmp, p)
        m = re.search(r'^tipo: "(.*)"$', novo, re.M)
        if m:
            tipos[m.group(1)] += 1
    print(f"  arquivos: {cont['arquivos']}; cabeçalhos ajustados: {cont['cabecalhos']}; "
          f"sem front matter: {cont['sem_front_matter']}")
    print(f"  pastas renomeadas: {cont['pastas']}; arquivos movidos em fusão: {cont['movidos']}; "
          f"colisões: {cont['colisao']}")
    fora = {t: n for t, n in tipos.items() if t not in {"Decreto", "Instrução Técnica", "Resolução", "Lei Ordinária", "Lei Complementar"}}
    if fora:
        print("  AVISO, tipo fora do vocabulário:", fora)
    if not aplicar:
        print("\nsimulação — use --aplicar para gravar")


if __name__ == "__main__":
    main("--aplicar" in sys.argv)
