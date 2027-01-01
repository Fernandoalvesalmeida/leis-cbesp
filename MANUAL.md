# Manual do repositório `leis-cbesp`

Manual completo do repositório público [Fernandoalvesalmeida/leis-cbesp](https://github.com/Fernandoalvesalmeida/leis-cbesp):
o que ele contém, para que serve cada diretório e cada arquivo, como os documentos estão
organizados, como consultar, como manter e como incluir uma norma nova.

> [!IMPORTANT]
> Os textos têm caráter informativo e **não substituem a publicação no Diário Oficial**.
> São conversões automáticas de PDF, incluindo OCR de páginas escaneadas. Antes de citar
> qualquer trecho em projeto, memorial ou parecer, confira a fonte oficial indicada no
> campo `fonte` de cada documento: a [Consulta de Legislação do Corpo de Bombeiros Militar
> do Estado de São Paulo](https://cbaplang.corpodebombeiros.sp.gov.br/internetCB/#/LegislacaoConsulta).

## 1. Visão geral

O `leis-cbesp` é um acervo em Markdown da legislação de segurança contra incêndio do
Corpo de Bombeiros Militar do Estado de São Paulo (CBPMESP), modelado no repositório
[ctresb/leis](https://github.com/ctresb/leis), mas restrito a São Paulo. Em vez de PDFs
soltos, cada norma é um arquivo `.md` com cabeçalho YAML (front matter) e o texto integral
convertido, o que permite buscar, comparar versões no Git, citar trechos e processar o
acervo com scripts ou ferramentas de IA.

- **61 documentos**: 1 lei complementar, 1 decreto, 1 portaria e 58 Instruções Técnicas (IT 01 a 45, com partes).
- **1.115 páginas** de PDF convertidas e **3.329.895 caracteres** de texto.
- **IT 01/2025**, **IT 34/2025** e **56 documentos de IT de 2026** (IT 02 a 45, exceto 01 e 34).
- Fonte oficial de consulta registrada em todos os documentos: a Consulta de Legislação do CBPMESP (endereço acima).
- Os PDFs originais **não** são versionados: ficam na pasta local `_fonte/`, fora do Git (ver seção 3).

## 2. Árvore do repositório

```
leis-cbesp/
├── README.md                  # página principal
├── MANUAL.md                  # este manual
├── CONSULTOR.md               # prompt de consultor especialista para IA
├── AGENTS.md                  # instruções para agentes de terminal
├── COBERTURA.md               # contagens e lacunas do acervo
├── PROGRESSO.md               # registro de execução e medições
├── LICENSE                    # licença MIT dos scripts
├── index.json                 # inventário máquina-legível dos 61 documentos
├── progresso.svg               # imagem de progresso gerada do index.json
├── .gitignore                 # o que fica fora do Git
├── .gitattributes             # regras de texto/binário e fim de linha
├── assets/
│   └── banner-leis-cbesp.webp # imagem de capa do README
├── estaduais/SP/
│   ├── decretos/2024/         # Decreto 69.118/2024 em Markdown
│   ├── leis-complementares/2015/ # LC 1.257/2015
│   ├── leis-ordinarias/       # reservado (só .gitkeep)
│   └── resolucoes/2026/       # Portaria CCB-021/812/2026
├── reguladores/cbesp/instrucoes-tecnicas/
│   ├── 2025/                  # IT 01/2025
│   └── 2026/                  # IT 02 a 45/2026 (56 documentos, com partes)
├── scripts/                   # utilitários Python de manutenção
└── _fonte/                    # PDFs originais (local, ignorado pelo Git)
```

## 3. Diretórios: para que serve cada um

| Diretório | Para que serve |
| --- | --- |
| `assets/` | Guarda as imagens do repositório. Hoje contém só a imagem de capa exibida no topo do `README.md`. Não guarda normas nem documentos técnicos. |
| `estaduais/` | Agrupa a legislação estadual paulista que fundamenta o sistema de segurança contra incêndio. Dentro dela, tudo fica sob `SP/` (unidade federativa), para o padrão poder ser replicado em outros estados no futuro. |
| `estaduais/SP/` | Raiz da legislação do estado de São Paulo, separada por tipo de instrumento: decretos, leis complementares, leis ordinárias e resoluções. |
| `estaduais/SP/decretos/` | Decretos estaduais de segurança contra incêndio. Cada decreto fica na pasta do seu ano de publicação. |
| `estaduais/SP/decretos/2024/` | Contém o Decreto nº 69.118/2024, o regulamento vigente de segurança contra incêndio das edificações e áreas de risco em São Paulo — a norma-âncora que as ITs aplicam. |
| `estaduais/SP/leis-complementares/` | Leis complementares estaduais pertinentes, por ano. Contém a LC nº 1.257/2015 (Código Estadual de Proteção Contra Incêndios e Emergências), em `2015/`. |
| `estaduais/SP/leis-ordinarias/` | Pasta reservada para leis ordinárias estaduais pertinentes. Hoje só tem um `.gitkeep`, pelo mesmo motivo. |
| `estaduais/SP/resolucoes/` | Resoluções e portarias estaduais/CBPMESP, organizadas por ano. |
| `estaduais/SP/resolucoes/2026/` | Reservada às resoluções de 2026. Hoje só tem um `.gitkeep`. |
| `reguladores/` | Agrupa os atos dos órgãos reguladores/fiscalizadores. No padrão do repositório de referência, é aqui que ficam as normas infralegais de cada corpo de bombeiros. |
| `reguladores/cbesp/` | Tudo o que é do Corpo de Bombeiros Militar do Estado de São Paulo enquanto órgão regulador (CBESP/CBPMESP). |
| `reguladores/cbesp/instrucoes-tecnicas/` | As Instruções Técnicas (ITs) do CBPMESP, separadas por ano da versão. É o coração do acervo: 58 dos 61 documentos. |
| `reguladores/cbesp/instrucoes-tecnicas/2025/` | Versões de 2025 mantidas em vigor. Contém apenas a IT 01/2025 (Procedimentos Administrativos). |
| `reguladores/cbesp/instrucoes-tecnicas/2026/` | Versões de 2026: 56 documentos, da IT 02 à IT 45, incluindo as partes da IT 08 (2 partes), IT 15 (9 partes) e IT 25 (5 partes). |
| `scripts/` | Utilitários em Python (sem dependências externas) para normalizar cabeçalhos, conferir o acervo e gerar os relatórios `COBERTURA.md`, `PROGRESSO.md` e `progresso.svg`. São leitura por padrão; só gravam com `--aplicar` onde indicado. |
| `_fonte/` | Cópia local dos arquivos-fonte originais, espelhando o caminho de cada Markdown. Serve para conferência contra a conversão (tabelas, figuras, OCR). É ignorada pelo Git (`.gitignore`), portanto **não aparece no GitHub**; quem clona o repositório recebe os textos em Markdown e as figuras extraídas (`assets/figuras/`), mas deve baixar os PDFs da fonte oficial para conferência integral. |

## 4. Arquivos da raiz e de apoio

| Arquivo | Para que serve |
| --- | --- |
| `README.md` | Página principal do repositório no GitHub. Apresenta o acervo, a imagem de capa, a estrutura de pastas, o formato dos arquivos, as convenções de nome, a fonte oficial e os números de cobertura. É o primeiro arquivo que um visitante lê. |
| `CONSULTOR.md` | Prompt pronto para copiar e colar em um chat de IA, transformando-a em consultora especialista na legislação do CBPMESP com este repositório como fonte principal e obrigatória; traz instruções de uso, exemplos e limitações. |
| `AGENTS.md` | Instruções equivalentes para agentes de terminal (Claude Code, Codex, Gemini CLI etc.), lidas automaticamente ao clonar o repositório: como consultar o acervo, regras de fidelidade e manutenção. |
| `INDICE-TEMATICO.md` | Índice por assunto: tema → norma, com links para os textos. |
| `CHANGELOG.md` | Mudanças relevantes do acervo, voltadas ao usuário. |
| `CONTRIBUTING.md` | Como sugerir correção de conversão ou norma ausente. |
| `.github/workflows/validar.yml` | Validação automática a cada push/PR: cabeçalhos, relatórios e `scripts/validar.py`. |
| `.github/workflows/vigencia-mensal.yml` | Todo dia 1º, abre issue para conferir vigência das ITs na fonte oficial. |
| `.github/ISSUE_TEMPLATE/` | Modelos de issue: erro de conversão e norma ausente. |
| `scripts/validar.py` | Valida hashes, contagens, títulos e links internos; usado pela validação automática. |
| `scripts/baixar.py` | Baixa e extrai o material sem Git (Python 3.8+, só biblioteca padrão): repositório completo por padrão, `--release` para o ZIP da v1.0 com PDFs-fonte, `--figuras` só as figuras, `--destino` e `--sem-extrair` opcionais. |
| `scripts/baixar.bat` / `scripts/baixar.sh` | Equivalentes para Windows (PowerShell) e Linux/macOS (curl/wget + unzip); aceitam `release` ou `figuras` como argumento. |
| `MANUAL.md` | Este manual. Explica cada diretório e cada arquivo, o formato dos documentos, como consultar e como manter o acervo. |
| `COBERTURA.md` | Relatório de cobertura gerado por `scripts/relatorio.py` a partir do `index.json`: contagem por categoria e por ano, tabela de ITs com partes e páginas, e o que ficou fora do escopo (IT 46, leis ordinárias). Serve para saber, de relance, o que o acervo tem e o que falta. |
| `PROGRESSO.md` | Registro de execução do acervo: status das etapas (inventário, conversão, QA), medições (documentos, páginas, caracteres, bytes) e o histórico de construção/correções com datas. Serve como diário de manutenção. |
| `LICENSE` | Licença MIT aplicada **somente ao código** em `scripts/`. Os textos das normas são atos oficiais do poder público e, pelo art. 8º, I, da Lei nº 9.610/98, não são objeto de proteção autoral — a licença não se aplica a eles. |
| `index.json` | Inventário máquina-legível dos 61 documentos. Para cada um: `id` sequencial (`idcbesp0001`…`idcbesp0061`), tipo, número, ano, data, título, ementa, caminho do Markdown (`md`), caminho do PDF em `_fonte/` (`pdf`), páginas, caracteres e SHA-256 do PDF e do Markdown. No topo: totais do acervo e a `fonte` oficial. É a base dos scripts de relatório e de qualquer automação sobre o acervo. |
| `progresso.svg` | Imagem vetorial de progresso (documentos convertidos, páginas, bytes), gerada por `scripts/progresso.py` a partir do `index.json`. Serve como selo visual do estado do acervo. |
| `.gitignore` | Define o que o Git ignora: `_fonte/` (PDFs originais, ~72,7 MB), pastas locais de índice/referências, logs, caches de Python e arquivos temporários. É ele que mantém o repositório leve, só com texto. |
| `.gitattributes` | Regras de tratamento de arquivos no Git: PDFs como binário e Markdown/Python/JSON/SVG como texto com fim de linha LF. Preserva bytes e quebras de linha para os SHA-256 continuarem conferindo em qualquer sistema operacional. |
| `assets/banner-leis-cbesp.webp` | Imagem de capa (banner) exibida no topo do `README.md`: capacete de bombeiro, normas e silhueta de São Paulo. É ilustração gerada para o repositório, sem texto nem brasão oficial; não tem valor normativo. |
| `estaduais/SP/leis-ordinarias/.gitkeep` | Idem, para a pasta de leis ordinárias. |

## 5. Scripts (`scripts/`)

| Arquivo | Para que serve |
| --- | --- |
| `scripts/comum.py` | Biblioteca compartilhada: leitura/escrita de front matter YAML, caminhos do repositório e o vocabulário canônico de tipos de norma (por exemplo, converge “IT”, “Instrução Técnica” e “IT 08/2026” para `Instrução Técnica`). Não é executado diretamente; os outros scripts importam dele. |
| `scripts/normalizar.py` | Normaliza os cabeçalhos YAML de todos os documentos: ordem dos campos, tipo canônico, título em `#` no corpo e fonte padrão. Sem argumentos, só simula e relata; com `--aplicar`, grava. Use depois de incluir ou converter documentos novos. |
| `scripts/plano.py` | Confere o plano do acervo: verifica se cada documento do `index.json` tem o Markdown e o PDF correspondentes nos caminhos registrados. Só lê e imprime; não escreve nada. |
| `scripts/progresso.py` | Mede o acervo a partir do `index.json` e gera `PROGRESSO.md` e `progresso.svg`. Com `--conferir`, só imprime o relatório sem gravar. |
| `scripts/relatorio.py` | Gera o relatório de cobertura (`COBERTURA.md`) a partir do `index.json`: totais, contagem por ano e tabela de ITs. Com `--conferir`, só imprime sem gravar. |

Uso típico, na raiz do repositório:

```bash
# conferir sem gravar nada
python3 -I scripts/plano.py
python3 -I scripts/normalizar.py
python3 -I scripts/progresso.py --conferir
python3 -I scripts/relatorio.py --conferir

# aplicar a normalização de cabeçalhos (com o Git como rede de segurança)
python3 -I scripts/normalizar.py --aplicar
```

## 6. Documentos normativos (61 arquivos)

Cada arquivo abaixo é o texto integral convertido de um PDF oficial, com front matter YAML
(seção 7) seguido do título em `#` e do corpo da norma. O sufixo `idcbesp<sequencia>` é o
identificador estável do documento no catálogo (`index.json`) e não muda mesmo se o arquivo
for movido ou renomeado.

### 6.1 Decreto estadual

| Arquivo | Documento | Páginas do PDF |
| --- | --- | ---: |
| `estaduais/SP/leis-complementares/2015/lei-complementar-1257-2015-01-06-idcbesp0061.md` | Lei Complementar nº 1.257, de 6 de janeiro de 2015 — institui o Código Estadual de Proteção Contra Incêndios e Emergências. | 0 |
| `estaduais/SP/decretos/2024/decreto-69118-2024-12-09-idcbesp0001.md` | Decreto nº 69.118, de 9 de dezembro de 2024 — institui o Regulamento de Segurança Contra Incêndios das edificações e áreas de risco no Estado de São Paulo. É a norma-âncora do acervo; as ITs a aplicam. | 55 |

### 6.2 Portaria

| Arquivo | Documento | Páginas do PDF |
| --- | --- | ---: |
| `estaduais/SP/resolucoes/2026/portaria-ccb-021-812-2026-2026-12-07-idcbesp0060.md` | Portaria nº CCB-021/812/2026, de 7 de dezembro de 2026 — atualiza as ITs para 2026, mantém IT 01/2025 e IT 34/2025, IT 46 em consolidação. | 0 |

### 6.3 Instruções Técnicas

| Arquivo | Documento | Páginas do PDF |
| --- | --- | ---: |
| `reguladores/cbesp/instrucoes-tecnicas/2025/it-01-2025-03-20-idcbesp0002.md` | Instrução Técnica IT 01/2025 — Procedimentos Administrativos | 44 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-02-2026-idcbesp0003.md` | Instrução Técnica IT 02/2026 — Conceitos Básicos de Segurança Contra Incêndio | 52 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-03-2026-idcbesp0004.md` | Instrução Técnica IT 03/2026 — Terminologia de Segurança Contra Incêndio | 58 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-04-2026-idcbesp0005.md` | Instrução Técnica IT 04/2026 — Símbolos Gráficos para Projeto de Segurança Contra Incêndio | 20 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-05-2026-idcbesp0006.md` | Instrução Técnica IT 05/2026 — Segurança Contra Incêndio — Urbanística | 3 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-06-2026-idcbesp0007.md` | Instrução Técnica IT 06/2026 — Acesso de Viatura na Edificação e Áreas de Risco | 5 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-07-2026-idcbesp0008.md` | Instrução Técnica IT 07/2026 — Separação entre Edificações (Isolamento de Risco) | 14 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-08-2026-parte-1-idcbesp0009.md` | Instrução Técnica IT 08/2026 — Segurança Estrutural Contra Incêndio — Parte 1: Requisitos Gerais | 14 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-08-2026-parte-2-idcbesp0010.md` | Instrução Técnica IT 08/2026 — Segurança Estrutural Contra Incêndio — Parte 2: Sistemas Construtivos em Madeira | 9 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-09-2026-idcbesp0011.md` | Instrução Técnica IT 09/2026 — Compartimentação Horizontal e Compartimentação Vertical | 22 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-10-2026-idcbesp0012.md` | Instrução Técnica IT 10/2026 — Controle de Materiais de Acabamento e de Revestimento | 9 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-11-2026-idcbesp0013.md` | Instrução Técnica IT 11/2026 — Saídas de Emergência | 36 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-12-2026-idcbesp0014.md` | Instrução Técnica IT 12/2026 — Centros Esportivos e de Exibição e Ocupações Temporárias — Requisitos de Segurança Contra Incêndio | 41 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-13-2026-idcbesp0015.md` | Instrução Técnica IT 13/2026 — Pressurização de Escada de Segurança | 27 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-14-2026-idcbesp0016.md` | Instrução Técnica IT 14/2026 — Carga de Incêndio nas Edificações e Áreas de Risco | 39 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-15-2026-parte-1-idcbesp0017.md` | Instrução Técnica IT 15/2026 — Controle de Fumaça — Parte 1: Regras Gerais | 8 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-15-2026-parte-2-idcbesp0018.md` | Instrução Técnica IT 15/2026 — Controle de Fumaça — Parte 2: Conceitos, Definições e Componentes do Sistema | 7 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-15-2026-parte-3-idcbesp0019.md` | Instrução Técnica IT 15/2026 — Controle de Fumaça — Parte 3: Controle de Fumaça Natural em Edificações Comerciais, Industriais e Depósitos | 23 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-15-2026-parte-4-idcbesp0020.md` | Instrução Técnica IT 15/2026 — Controle de Fumaça — Parte 4: Controle de Fumaça Natural nas Demais Ocupações | 12 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-15-2026-parte-5-idcbesp0021.md` | Instrução Técnica IT 15/2026 — Controle de Fumaça — Parte 5: Controle de Fumaça Mecânico | 11 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-15-2026-parte-6-idcbesp0022.md` | Instrução Técnica IT 15/2026 — Controle de Fumaça — Parte 6: Rotas de Fuga e Subsolos | 6 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-15-2026-parte-7-idcbesp0023.md` | Instrução Técnica IT 15/2026 — Controle de Fumaça — Parte 7: Átrios | 8 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-15-2026-parte-8-idcbesp0024.md` | Instrução Técnica IT 15/2026 — Controle de Fumaça — Parte 8: Aspectos de Segurança | 5 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-15-2026-parte-9-idcbesp0025.md` | Instrução Técnica IT 15/2026 — Controle de Fumaça — Parte 9: Subsolos e Edificações sem Janelas | 5 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-16-2026-idcbesp0026.md` | Instrução Técnica IT 16/2026 — Gerenciamento de Riscos de Incêndio | 18 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-17-2026-idcbesp0027.md` | Instrução Técnica IT 17/2026 — Brigada de Incêndio | 27 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-18-2026-idcbesp0028.md` | Instrução Técnica IT 18/2026 — Iluminação de Emergência | 3 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-19-2026-idcbesp0029.md` | Instrução Técnica IT 19/2026 — Sistema de Detecção e Alarme de Incêndio | 10 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-20-2026-idcbesp0030.md` | Instrução Técnica IT 20/2026 — Sinalização de Emergência | 34 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-21-2026-idcbesp0031.md` | Instrução Técnica IT 21/2026 — Sistema de Proteção por Extintores de Incêndio | 4 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-22-2026-idcbesp0032.md` | Instrução Técnica IT 22/2026 — Sistemas de Hidrantes e de Mangotinhos para Combate a Incêndio | 28 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-23-2026-idcbesp0033.md` | Instrução Técnica IT 23/2026 — Sistemas de Chuveiros Automáticos | 37 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-24-2026-idcbesp0034.md` | Instrução Técnica IT 24/2026 — Chuveiros Automáticos para Áreas de Depósito | 86 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-25-2026-parte-1-idcbesp0035.md` | Instrução Técnica IT 25/2026 — Líquidos Igníferos — Parte 1: Generalidades e Requisitos Básicos | 21 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-25-2026-parte-2-idcbesp0036.md` | Instrução Técnica IT 25/2026 — Líquidos Igníferos — Parte 2: Armazenamento em Tanques Estacionários | 18 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-25-2026-parte-3-idcbesp0037.md` | Instrução Técnica IT 25/2026 — Líquidos Igníferos — Parte 3: Proteção Contra Incêndio para Tanques Estacionários e Plataformas de Carregamento/Descarregamento | 14 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-25-2026-parte-4-idcbesp0038.md` | Instrução Técnica IT 25/2026 — Líquidos Igníferos — Parte 4: Armazenamento Fracionado | 63 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-25-2026-parte-5-idcbesp0039.md` | Instrução Técnica IT 25/2026 — Líquidos Igníferos — Parte 5: Operações | 17 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-26-2026-idcbesp0040.md` | Instrução Técnica IT 26/2026 — Sistema Fixo de Gases para Combate a Incêndio | 3 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-27-2026-idcbesp0041.md` | Instrução Técnica IT 27/2026 — Armazenamento em Silos | 8 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-28-2026-idcbesp0042.md` | Instrução Técnica IT 28/2026 — Manipulação, Armazenamento, Comercialização e Utilização de Gás Liquefeito de Petróleo (GLP) | 26 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-29-2026-idcbesp0043.md` | Instrução Técnica IT 29/2026 — Gás Natural e Biometano: Comercialização, Distribuição, Utilização e Produção | 8 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-30-2026-idcbesp0044.md` | Instrução Técnica IT 30/2026 — Fogos de Artifício | 6 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-31-2026-idcbesp0045.md` | Instrução Técnica IT 31/2026 — Segurança Contra Incêndio para Heliponto e Heliporto | 5 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-32-2026-idcbesp0046.md` | Instrução Técnica IT 32/2026 — Produtos Perigosos em Edificações e Áreas de Risco | 5 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-33-2026-idcbesp0047.md` | Instrução Técnica IT 33/2026 — Cobertura de Sapé, Piaçava e Similares | 5 |
| `reguladores/cbesp/instrucoes-tecnicas/2025/it-34-2025-idcbesp0059.md` | Instrução Técnica IT 34/2025 — Hidrante urbano | 5 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-35-2026-idcbesp0048.md` | Instrução Técnica IT 35/2026 — Túnel Rodoviário | 14 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-36-2026-idcbesp0049.md` | Instrução Técnica IT 36/2026 — Pátio de Contêineres | 8 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-37-2026-idcbesp0050.md` | Instrução Técnica IT 37/2026 — Subestação Elétrica | 12 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-38-2026-idcbesp0051.md` | Instrução Técnica IT 38/2026 — Segurança Contra Incêndio em Cozinha Profissional | 2 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-39-2026-idcbesp0052.md` | Instrução Técnica IT 39/2026 — Estabelecimentos Destinados à Restrição de Liberdade | 3 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-40-2026-idcbesp0053.md` | Instrução Técnica IT 40/2026 — Edificações Históricas, Museus e Instituições Culturais com Acervos Museológicos | 4 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-41-2026-idcbesp0054.md` | Instrução Técnica IT 41/2026 — Instalações Elétricas de Baixa Tensão — Inspeção Visual, Requisitos Gerais e Sistemas de Alimentação, Geração e Armazenamento de Energia Elétrica | 23 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-42-2026-idcbesp0055.md` | Instrução Técnica IT 42/2026 — Projeto Técnico Simplificado (PTS) | 19 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-43-2026-idcbesp0056.md` | Instrução Técnica IT 43/2026 — Adaptação às Normas de Segurança Contra Incêndio — Edificações Existentes | 14 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-44-2026-idcbesp0057.md` | Instrução Técnica IT 44/2026 — Proteção ao Meio Ambiente | 3 |
| `reguladores/cbesp/instrucoes-tecnicas/2026/it-45-2026-idcbesp0058.md` | Instrução Técnica IT 45/2026 — Segurança Contra Incêndio para Sistemas de Transporte sobre Trilhos | 29 |

Observações sobre o conjunto:

- A **IT 01** é a única versão de **2025**; todas as demais são de **2026**.
- A numeração IT 01–45 está completa; a **IT 46** (superaltas) segue em consolidação — ver `COBERTURA.md`.
- ITs em partes: **IT 08** (2 partes), **IT 15** (9 partes) e **IT 25** (5 partes). Cada parte é um arquivo próprio, com `id` próprio.
- O campo `data` fica vazio quando o PDF não traz a data completa de publicação; o `ano` indica a versão.

## 7. Formato de cada documento

Todo documento normativo segue o mesmo formato:

```markdown
---
titulo: "Instrução Técnica IT 11/2026 — Saídas de Emergência"
uf: "SP"
tipo: "Instrução Técnica"
numero: "11"
data: ""
ano: "2026"
ementa: "Saídas de Emergência"
situacao: "Em vigor"
revogada: false
versao_texto: "original"
publicacao: ""
fonte: "https://cbaplang.corpodebombeiros.sp.gov.br/internetCB/#/LegislacaoConsulta"
arquivo: "reguladores/cbesp/instrucoes-tecnicas/2026/IT-11.pdf"
baixado_em: 2026-12-23
---

# Instrução Técnica IT 11/2026 — Saídas de Emergência

(texto integral da norma)
```

| Campo | Significado |
| --- | --- |
| `titulo` | Título completo do documento, com número, ano e assunto. É o mesmo texto do título `#` no corpo. |
| `uf` | Unidade federativa: sempre `"SP"` neste repositório. |
| `tipo` | Tipo do instrumento no vocabulário canônico: `Decreto` ou `Instrução Técnica`. |
| `numero` | Número da norma, como texto para preservar zeros à esquerda (ex.: `"08"`). |
| `data` | Data completa de publicação (`AAAA-MM-DD`) quando conhecida; vazia quando o PDF não a informa. |
| `ano` | Ano da versão (ex.: `"2026"`). Define a pasta do documento. |
| `ementa` | Descrição curta do assunto, usada em índices e relatórios. |
| `situacao` | Situação indicada no documento (ex.: `Em vigor`). |
| `revogada` | `true` se a norma foi revogada; `false` é o padrão. |
| `versao_texto` | Natureza do texto: `original` indica transcrição do PDF, sem consolidação legal posterior. |
| `publicacao` | Referência de publicação oficial, quando registrada no PDF. |
| `fonte` | Fonte oficial de consulta: a Consulta de Legislação do CBPMESP (endereço na seção 1). |
| `arquivo` | Caminho relativo do PDF original dentro de `_fonte/`, espelhando a pasta do Markdown. |
| `baixado_em` | Data em que o PDF foi obtido para conversão. |

A ordem dos campos é a definida em `scripts/normalizar.py` (`ORDEM_CAMPOS`). A conversão
remove cabeçalhos/rodapés e numeração de página do PDF e preserva o texto corrido e a
estrutura de artigos, incisos e itens quando o PDF a expõe. As figuras relevantes dos PDFs foram extraídas para `assets/figuras/<id>/` (435 imagens em 42 documentos; logotipos, ícones e marcas repetidas excluídos) e incorporadas na seção final “Figuras extraídas do PDF” de cada documento, com a página de origem. Os desenhos técnicos de linha (328 das 435 figuras; fotos, gráficos e tabelas/texto excluídos pela classificação em `assets/figuras-dxf/classificacao.json`) têm versão vetorial em `assets/figuras-dxf/<id>/`, gerada por `scripts/vetorizar_figuras.py`: DXF ASCII com camadas por cor, escala arbitrária (largura da imagem = 100 unidades, sem escala real) e textos/cotas como contornos. As 30 figuras classificadas como tabela/texto foram transcritas para Markdown logo após a imagem correspondente (25 transcrições com conferência visual integral, célula a célula, incluindo a Tabela 3 do Anexo C e a Tabela 4 da IT 15 parte 3 transcritas das páginas renderizadas do PDF-fonte; 5 imagens praticamente em branco, sem transcrição; trechos ilegíveis marcados como `[ilegível na imagem]`). Tabelas complexas e símbolos ainda podem perder formatação: confira no PDF/fonte oficial antes de citar.

## 8. Convenções de nome

- Decreto: `decreto-<numero>-<aaaa-mm-dd>-idcbesp<sequencia>.md`
  (ex.: `decreto-69118-2024-12-09-idcbesp0001.md`).
- Instrução Técnica: `it-<numero>-<ano>[-parte-<p>]-idcbesp<sequencia>.md`
  (ex.: `it-11-2026-idcbesp0013.md`, `it-15-2026-parte-1-idcbesp0017.md`).
- A IT 01, por ter data completa, inclui a data: `it-01-2025-03-20-idcbesp0002.md`.
- O sufixo `idcbesp<sequencia>` é sequencial e único no catálogo; documento novo recebe o próximo número livre, nunca um já usado.
- Em `_fonte/`, o PDF mantém o nome original e fica na mesma pasta relativa do Markdown.

## 9. Como consultar

1. **Pelo GitHub**: abra o repositório, entre em `reguladores/cbesp/instrucoes-tecnicas/2026/`
   (ou `2025/`) e clique no arquivo da IT. O GitHub renderiza o Markdown e a busca do
   repositório (`/` ou campo de busca) encontra texto dentro de todas as normas.
2. **Pelo `index.json`**: para automação, filtre por `numero`, `ano` ou `tipo` e abra o
   caminho em `md`. Os SHA-256 permitem verificar integridade.
3. **Localmente**: clone o repositório e use a busca do seu editor ou `grep -R "termo" reguladores/`
   para pesquisar em todas as ITs de uma vez.
4. **Para citar**: confira o trecho na fonte oficial (campo `fonte`) ou no Diário Oficial;
   o Markdown é instrumento de consulta, não a publicação oficial.

## 10. Como incluir ou atualizar uma norma

1. Baixe o PDF oficial da Consulta de Legislação do CBPMESP e guarde-o em `_fonte/`,
   na pasta relativa correspondente (ex.: `_fonte/reguladores/cbesp/instrucoes-tecnicas/2026/IT-34.pdf`).
2. Converta o PDF para Markdown com o front matter da seção 7, salvando na pasta do ano
   com o nome da seção 8 e o próximo `idcbesp` livre. Se a pasta era reservada, remova o `.gitkeep`.
3. Acrescente o documento ao `index.json` (id, tipo, número, ano, título, ementa, caminhos,
   páginas, caracteres e SHA-256 do PDF e do Markdown) e atualize os totais.
4. Rode as conferências: `python3 -I scripts/plano.py`, `python3 -I scripts/normalizar.py`,
   `python3 -I scripts/relatorio.py --conferir` e `python3 -I scripts/progresso.py --conferir`.
5. Regenere `COBERTURA.md`/`PROGRESSO.md`/`progresso.svg` e registre a inclusão no `PROGRESSO.md`.
6. Faça commit com mensagem descritiva (ex.: `Inclui IT 46/2027`) e envie para a branch `main`.

Para **atualizar uma versão** (nova edição de uma IT), não sobrescreva a antiga sem registro:
o histórico do Git é o que permite comparar o que mudou entre versões. Descreva a troca na
mensagem de commit e no `PROGRESSO.md`.

## 11. Limitações e cuidados

- Conversão automática de PDF (com OCR onde necessário): tabelas, fórmulas e
  símbolos gráficos podem estar incompletos ou deformados. O PDF em `_fonte/` e a fonte
  oficial prevalecem.
- `versao_texto: "original"` significa transcrição do PDF obtido, sem consolidação de
  alterações posteriores. Vigência e revogações devem ser confirmadas na fonte oficial.
- Lacunas atuais: IT 46 (em consolidação), leis ordinárias e demais resoluções (ver `COBERTURA.md`).
- A ausência de uma norma neste acervo **não** significa que ela esteja revogada.

## 12. Licença

Código em `scripts/`: MIT (ver `LICENSE`). Textos das normas: atos oficiais do poder
público, fora de proteção autoral pelo art. 8º, I, da Lei nº 9.610/98.
