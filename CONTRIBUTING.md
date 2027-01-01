# Como contribuir

Obrigado pelo interesse em melhorar o `leis-cbesp`. Este repositório é um acervo em
Markdown da legislação de segurança contra incêndio do CBPMESP; a qualidade dele depende
de conferência contra a fonte oficial.

## Encontrou um erro de conversão?

Abra uma issue pelo modelo **“Erro de conversão”** informando:

- o arquivo (ex.: `reguladores/cbesp/instrucoes-tecnicas/2026/it-11-2026-idcbesp0013.md`);
- o item da norma (ex.: IT 11/2026, item 4.5.3.2);
- o trecho como está no repositório e como está no PDF oficial;
- o link da fonte oficial: https://cbaplang.corpodebombeiros.sp.gov.br/internetCB/#/LegislacaoConsulta

## Quer sugerir uma norma que falta?

Abra uma issue pelo modelo **“Norma ausente”** com o nome/número da norma, a data de
publicação e o link oficial. Minutas de consulta pública **não** entram como vigentes —
só textos publicados no Diário Oficial.

## Quer enviar uma correção (pull request)?

1. Faça fork e clone.
2. Altere apenas o necessário; não reformate o documento inteiro.
3. Se mexer em documento normativo, confira o trecho contra o PDF oficial e cite a fonte
   na descrição do PR. Atualize `index.json` (hashes/caracteres) quando o texto mudar.
4. Rode as conferências: `python3 -I scripts/plano.py` e `python3 -I scripts/normalizar.py`.
5. Descreva a mudança e a fonte. O passo a passo completo está na seção 10 do
   [`MANUAL.md`](MANUAL.md).

## Regras do acervo

- Nunca remova o aviso de que os textos não substituem a publicação oficial.
- A pasta `_fonte/` (PDFs originais) não é versionada.
- Código em `scripts/`: MIT. Textos das normas: atos oficiais do poder público.
