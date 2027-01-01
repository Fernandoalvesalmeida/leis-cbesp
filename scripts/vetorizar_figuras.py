"""Classifica as figuras extraídas e vetoriza os desenhos técnicos de linha para DXF.

Uso: python3 scripts/vetorizar_figuras.py [--somente-classificar]
Requer opencv-python-headless e numpy. Saída: assets/figuras-dxf/<id>/<nome>.dxf
e assets/figuras-dxf/classificacao.json. Fotos, gráficos e tabelas/texto ficam de fora.
Escala arbitrária: largura da imagem = 100 unidades de desenho (sem escala real).
"""
import json, os, sys
import cv2
import numpy as np

RAIZ = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))

# Classificação manual validada visualmente (folhas de contato por documento).
GRAFICOS = {
    "idcbesp0003": {"pagina-14-1.jpg"},
    "idcbesp0019": {"pagina-06-1.jpg"},
    "idcbesp0034": {"pagina-06-1.jpg","pagina-09-1.jpg","pagina-09-2.jpg","pagina-09-3.jpg",
                    "pagina-12-1.jpg","pagina-19-1.jpg","pagina-19-2.jpg","pagina-20-1.jpg",
                    "pagina-21-1.jpg","pagina-21-2.jpg","pagina-22-1.jpg","pagina-25-1.jpg"},
    "idcbesp0035": {"pagina-02-1.jpg"},
    "idcbesp0048": {"pagina-05-1.jpg"},
}
TABELAS = {  # tabelas, formulários e páginas de texto escaneadas
    "idcbesp0003": {"pagina-10-1.jpg"},
    "idcbesp0014": {"pagina-34-1.jpg","pagina-35-1.jpg"},
    "idcbesp0019": {"pagina-04-2.jpg","pagina-07-1.jpg","pagina-07-2.jpg","pagina-08-1.jpg",
                    "pagina-08-2.jpg","pagina-09-1.jpg","pagina-09-2.jpg","pagina-10-1.jpg",
                    "pagina-11-1.jpg","pagina-12-1.jpg","pagina-12-2.jpg","pagina-22-1.jpg"},
    "idcbesp0020": {"pagina-11-1.jpg"},
    "idcbesp0021": {"pagina-03-1.jpg","pagina-03-2.jpg"},
    "idcbesp0026": {"pagina-17-1.jpg","pagina-18-1.jpg"},
    "idcbesp0032": {"pagina-14-1.jpg"},
    "idcbesp0034": {"pagina-49-2.jpg","pagina-52-2.jpg"},
    "idcbesp0042": {"pagina-06-1.jpg","pagina-16-1.jpg","pagina-16-2.jpg"},
    "idcbesp0045": {"pagina-05-1.jpg"},
    "idcbesp0058": {"pagina-24-1.jpg"},
    # imagens praticamente em branco (DXF sairia vazio)
    "idcbesp0002": {"pagina-40-1.jpg"},
    "idcbesp0015": {"pagina-04-1.jpg"},
}
# IT 02 é majoritariamente fotográfica: só estes são desenhos/esquemas.
DESENHOS_IT02 = {"pagina-11-1.jpg","pagina-12-1.jpg","pagina-18-1.jpg","pagina-19-1.jpg",
                 "pagina-20-1.jpg","pagina-25-1.jpg","pagina-32-1.jpg","pagina-33-2.jpg",
                 "pagina-36-2.jpg","pagina-39-1.jpg","pagina-41-3.jpg","pagina-46-1.jpg",
                 "pagina-46-3.jpg"}
FOTOS = {
    "idcbesp0013": {"pagina-24-1.jpg","pagina-26-1.jpg"},
    "idcbesp0043": {"pagina-05-1.jpg"},  # infográfico com fotos
    "idcbesp0047": {"pagina-02-1.jpg","pagina-03-1.jpg"},
    "idcbesp0054": {"pagina-06-1.jpg","pagina-06-2.jpg","pagina-13-1.jpg","pagina-13-2.jpg",
                    "pagina-14-1.jpg","pagina-19-1.jpg"},
}
DESENHO_FORCADO = {"idcbesp0042": {"pagina-19-2.jpg"},
                   "idcbesp0054": {"pagina-10-1.jpg","pagina-11-1.jpg","pagina-12-1.jpg"}}


def estatisticas(im):
    h, w = im.shape[:2]
    peq = cv2.resize(im, (min(w, 300), max(1, int(h * 300 / w)))) if w > 300 else im
    q = (peq // 24).reshape(-1, 3)
    chaves = q[:, 0].astype(int) * 121 + q[:, 1].astype(int) * 11 + q[:, 2].astype(int)
    _, cont = np.unique(chaves, return_counts=True)
    top5 = float(np.sort(cont)[::-1][:5].sum() / len(chaves))
    cinza = cv2.cvtColor(peq, cv2.COLOR_BGR2GRAY).astype(float)
    return top5, float(((cinza >= 100) & (cinza < 220)).mean()), float((cinza >= 240).mean())


def classificar(doc_id, nome, im):
    if nome in GRAFICOS.get(doc_id, ()): return "grafico"
    if nome in TABELAS.get(doc_id, ()): return "tabela_texto"
    if nome in FOTOS.get(doc_id, ()): return "foto"
    if doc_id == "idcbesp0003":
        return "desenho" if nome in DESENHOS_IT02 else "foto"
    if nome in DESENHO_FORCADO.get(doc_id, ()): return "desenho"
    top5, mid, branco = estatisticas(im)
    if top5 < 0.65 and mid > 0.22 and branco < 0.45:
        return "foto"
    return "desenho"


CAMADAS = [("FIGURA-PRETO", 7), ("FIGURA-VERMELHO", 1), ("FIGURA-VERDE", 3),
           ("FIGURA-AZUL", 5), ("FIGURA-AMARELO", 2), ("FIGURA-MAGENTA", 6),
           ("FIGURA-CINZA", 8)]


def mascaras(im):
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV)
    h, s, v = hsv[:, :, 0].astype(int), hsv[:, :, 1].astype(int), hsv[:, :, 2].astype(int)
    cinza = cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype(int)
    return {
        "FIGURA-PRETO": ((cinza < 115) & (s < 130)).astype(np.uint8) * 255,
        "FIGURA-VERMELHO": (((h < 10) | (h > 168)) & (s > 90) & (v > 55)).astype(np.uint8) * 255,
        "FIGURA-VERDE": ((h >= 35) & (h <= 92) & (s > 65) & (v > 45)).astype(np.uint8) * 255,
        "FIGURA-AZUL": ((h > 92) & (h <= 132) & (s > 65) & (v > 45)).astype(np.uint8) * 255,
        "FIGURA-AMARELO": ((h >= 10) & (h < 35) & (s > 95) & (v > 90)).astype(np.uint8) * 255,
        "FIGURA-MAGENTA": ((h > 132) & (h <= 168) & (s > 65) & (v > 45)).astype(np.uint8) * 255,
        "FIGURA-CINZA": ((cinza >= 115) & (cinza < 205) & (s < 55)).astype(np.uint8) * 255,
    }


def contornos(mascara, epsilon_px, area_min):
    mascara = cv2.morphologyEx(mascara, cv2.MORPH_CLOSE, np.ones((2, 2), np.uint8))
    achados, _ = cv2.findContours(mascara, cv2.RETR_CCOMP, cv2.CHAIN_APPROX_SIMPLE)
    saida = []
    total = mascara.shape[0] * mascara.shape[1]
    for c in achados:
        area = cv2.contourArea(c)
        if area < area_min or area > 0.985 * total:
            continue
        aprox = cv2.approxPolyDP(c, epsilon_px, True).reshape(-1, 2)
        if len(aprox) >= 3:
            saida.append(aprox)
    return saida


def gerar_dxf(im, fonte, epsilon_px=1.0):
    altura, largura = im.shape[:2]
    escala = 100.0 / largura
    area_min = max(10.0, largura * altura * 0.000008)
    entidades = []
    for camada, _cor in CAMADAS:
        for pts in contornos(mascaras(im)[camada], epsilon_px, area_min):
            coords = [(round(float(x) * escala, 3), round((altura - float(y)) * escala, 3))
                      for x, y in pts]
            # remove pontos repetidos consecutivos
            coords = [p for i, p in enumerate(coords) if i == 0 or p != coords[i - 1]]
            if len(coords) < 3:
                continue
            linhas = ["0", "LWPOLYLINE", "100", "AcDbEntity", "8", camada,
                      "100", "AcDbPolyline", "90", str(len(coords)), "70", "1"]
            for x, y in coords:
                linhas += ["10", f"{x:.3f}", "20", f"{y:.3f}"]
            entidades.append("\n".join(linhas))
    cab = ["999", f"Vetorizacao automatica de {fonte} (leis-cbesp)",
           "999", "Escala arbitraria: largura da imagem = 100 unidades. Sem escala real.",
           "999", "Textos e cotas viram contornos; confira sempre no JPG/PDF original.",
           "0", "SECTION", "2", "HEADER", "9", "$ACADVER", "1", "AC1015",
           "9", "$INSUNITS", "70", "0", "0", "ENDSEC",
           "0", "SECTION", "2", "TABLES", "0", "TABLE", "2", "LAYER", "70", str(len(CAMADAS))]
    for nome, cor in CAMADAS:
        cab += ["0", "LAYER", "100", "AcDbSymbolTableRecord", "100", "AcDbLayerTableRecord",
                "2", nome, "70", "0", "62", str(cor), "6", "CONTINUOUS"]
    cab += ["0", "ENDTAB", "0", "ENDSEC", "0", "SECTION", "2", "ENTITIES"]
    return "\n".join(cab + entidades + ["0", "ENDSEC", "0", "EOF"]) + "\n", len(entidades)


def main():
    idx = json.load(open(os.path.join(RAIZ, "index.json"), encoding="utf-8"))
    classificacao, contagem = {}, {}
    for doc in idx["documentos"]:
        for fig in doc.get("figuras", []):
            im = cv2.imread(os.path.join(RAIZ, fig))
            classe = classificar(doc["id"], os.path.basename(fig), im)
            classificacao[fig] = classe
            contagem[classe] = contagem.get(classe, 0) + 1
            if classe != "desenho" or "--somente-classificar" in sys.argv:
                continue
            destino = os.path.join(RAIZ, "assets/figuras-dxf", doc["id"],
                                   os.path.splitext(os.path.basename(fig))[0] + ".dxf")
            os.makedirs(os.path.dirname(destino), exist_ok=True)
            dxf, n = gerar_dxf(im, fig)
            eps = 1.0
            while len(dxf.encode()) > 450_000 and eps < 12:  # simplifica até caber
                eps *= 1.7
                dxf, n = gerar_dxf(im, fig, eps)
            with open(destino, "w", encoding="ascii") as fh:
                fh.write(dxf)
    os.makedirs(os.path.join(RAIZ, "assets/figuras-dxf"), exist_ok=True)
    with open(os.path.join(RAIZ, "assets/figuras-dxf/classificacao.json"), "w", encoding="utf-8") as fh:
        json.dump({"criterio": "desenho tecnico de linha/esquema vetorizado; foto, grafico e "
                               "tabela_texto excluidos (heuristica de cor + validacao visual)",
                   "contagem": contagem, "figuras": classificacao}, fh, ensure_ascii=False, indent=1)
    print(contagem)


if __name__ == "__main__":
    main()
