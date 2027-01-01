# Progresso — CBESP 2026

Gerado por `scripts/progresso.py` em **2026-12-30**.

## Status

- [x] Inventário dos 58 PDFs fornecidos.
- [x] Cópia dos PDFs em `_fonte/` com SHA-256.
- [x] Conversão para Markdown com front matter YAML.
- [x] Remoção de cabeçalhos/rodapés de página e numeração.
- [x] QA: 58 arquivos, 0 sem front matter, 0 colisões de nome.
- [x] `index.json` com 61 documentos e hashes.
- [x] IT 34/2025, Portaria CCB-021/812/2026 e LC 1.257/2015 incluídas (2026-12-31).
- [ ] Leis ordinárias e demais resoluções (sem PDF local).
- [x] Validação final no GitHub (repositório público leis-cbesp).

## Medições

| Métrica | Valor |
| --- | ---: |
| Documentos | 61 |
| Instruções Técnicas | 58 |
| Decretos | 1 |
| Documentos com parte | 16 |
| Páginas de PDF | 1.115 |
| Caracteres convertidos | 3.273.697 |
| Bytes de Markdown | 3.418.592 |
| Bytes de PDF em `_fonte/` | 73.236.186 |

## Registro

- 2026-12-31: incluídas IT 34/2025, Portaria CCB-021/812/2026 e LC 1.257/2015 (61 documentos); CONSULTOR.md, AGENTS.md, INDICE-TEMATICO.md, CONTRIBUTING.md, CHANGELOG.md, validação automática e verificação mensal de vigência.
- 2026-12-30: construção do acervo CBESP a partir dos PDFs da pasta 2026; conversão, `_fonte`, `index.json`, relatórios e validação local.

## Próximos passos

1. Inserir PDFs de resoluções e de leis ordinárias/complementares quando disponíveis.
2. Rodar `python3 -I scripts/normalizar.py --aplicar` após qualquer nova conversão.
3. Atualizar `index.json`, `COBERTURA.md` e `PROGRESSO.md`.
4. Validar o repositório no GitHub/Muse.

