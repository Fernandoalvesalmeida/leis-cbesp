# Progresso — CBESP 2026

Atualizado em **2026-12-30**.

## Status

- [x] Inventário dos 58 PDFs fornecidos.
- [x] Cópia dos PDFs em `_fonte/` com SHA-256.
- [x] Conversão para Markdown com front matter YAML.
- [x] Remoção de cabeçalhos/rodapés de página e numeração.
- [x] QA: 58 arquivos, 0 sem front matter, 0 colisões de nome.
- [x] `index.json` com 58 documentos e hashes.
- [ ] Resoluções e leis ordinárias/complementares (sem PDF local).
- [x] Validação final no GitHub (repositório público leis-cbesp).

## Medições

| Métrica | Valor |
| --- | ---: |
| Documentos | 58 |
| Instruções Técnicas | 57 |
| Decretos | 1 |
| Documentos com parte | 16 |
| Páginas de PDF | 1.110 |
| Caracteres convertidos | 3.244.088 |
| Bytes de Markdown | 3.386.016 |
| Bytes de PDF em `_fonte/` | 72.700.959 |

## Registro

- 2026-12-23: construção do acervo CBESP a partir dos PDFs da pasta 2026; conversão, `_fonte`, `index.json`, relatórios e validação local.
- 2026-12-31: incluídos CONSULTOR.md (prompt de consultor especialista para chats de IA) e AGENTS.md (instruções para agentes de terminal).
- 2026-12-30: fonte oficial atualizada para a Consulta de Legislação do CBPMESP (cbaplang.corpodebombeiros.sp.gov.br) em todos os documentos e imagem de capa incluída no README.
- 2026-12-30: correção de ano — as 42 ITs antes classificadas como não datadas são de 2026; arquivos movidos para `2026/`, títulos e `index.json` atualizados.

## Próximos passos

1. Inserir PDFs de resoluções e de leis ordinárias/complementares quando disponíveis.
2. Rodar `python3 -I scripts/normalizar.py --aplicar` após qualquer nova conversão.
3. Atualizar `index.json`, `COBERTURA.md` e `PROGRESSO.md`.
4. Validar o repositório no GitHub/Muse.
