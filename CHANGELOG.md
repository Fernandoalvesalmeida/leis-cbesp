# Changelog

Mudanças relevantes do acervo, da mais recente para a mais antiga. O diário interno de
manutenção fica em [`PROGRESSO.md`](PROGRESSO.md).

## 2027-01-01 — tabelas/textos das figuras em Markdown

- As 30 imagens classificadas como tabela/texto foram convertidas para Markdown e
  inseridas na seção de figuras de cada documento, após a imagem correspondente:
  25 transcrições (tabelas, formulário, textos/cotas de desenho e o documento histórico
  da IT 02, este parcial) e 5 imagens praticamente em branco, apenas registradas.
  Na IT 15 parte 3, as faixas claras da Tabela 3 (Anexo C, páginas 7–11) e da Tabela 4
  (página 12) foram transcritas por completo a partir das páginas renderizadas do
  PDF-fonte. Conferência visual integral, célula a célula; trechos ilegíveis marcados
  como `[ilegível na imagem]`. A imagem original permanece como referência: confira na
  fonte oficial antes de citar valores.

## 2027-01-01 — figuras em DXF

- **328 desenhos técnicos de linha** vetorizados para `assets/figuras-dxf/<id>/` (DXF ASCII,
  camadas por cor: FIGURA-PRETO, FIGURA-VERMELHO etc.), com link ao lado de cada figura no
  documento. Classificação das 435 figuras: 328 desenhos, 61 fotos, 30 tabelas/texto e
  16 gráficos — só os desenhos foram vetorizados (`assets/figuras-dxf/classificacao.json`,
  gerado por `scripts/vetorizar_figuras.py`). Escala arbitrária (largura da imagem =
  100 unidades, sem escala real); textos e cotas viram contornos.

## 2026-12-31 — figuras dos PDFs

- **435 figuras** extraídas dos PDFs-fonte (42 documentos) para `assets/figuras/<id>/` e incorporadas na seção final “Figuras extraídas do PDF” de cada documento, com a página de origem. Logotipos, ícones, hachuras e marcas repetidas foram excluídos; camadas de desenho foram recompostas.

## 2026-12-31 — v1.0

- Acervo completo de ITs: incluída a **IT 34/2025** (Hidrante urbano), única que faltava
  para fechar IT 01–45.
- Incluída a **Portaria nº CCB-021/812/2026**, que atualiza as ITs para 2026 e mantém
  vigentes IT 01/2025 e IT 34/2025 (IT 46 em consolidação).
- Incluída a **Lei Complementar nº 1.257/2015** (Código Estadual de Proteção Contra
  Incêndios e Emergências).
- `CONSULTOR.md` (prompt de consultor especialista para chats de IA) e `AGENTS.md`
  (instruções para agentes de terminal).
- `INDICE-TEMATICO.md`, `CONTRIBUTING.md`, modelos de issue e validação automática
  (GitHub Actions) a cada push.
- Total: **61 documentos**.

## 2026-12-30 — publicação inicial

- Repositório público criado com 58 documentos: Decreto 69.118/2024 e 57 ITs
  (IT 01/2025 e demais de 2026).
- Fonte oficial registrada em todos os documentos (Consulta de Legislação do CBPMESP),
  imagem de capa e `MANUAL.md` completo.
