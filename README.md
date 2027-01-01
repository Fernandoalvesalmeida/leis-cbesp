# Legislação do Corpo de Bombeiros Militar de São Paulo em Markdown

![Legislação do Corpo de Bombeiros Militar de São Paulo](assets/banner-leis-cbesp.webp)

Acervo de **61 documentos** da legislação do Corpo de Bombeiros Militar do Estado de São Paulo
(CBPMESP): **1 lei complementar** (LC nº 1.257/2015), **1 decreto** (Decreto nº 69.118, de 9 de dezembro de 2024), **1 portaria** (Portaria nº CCB-021/812/2026) e **58 instruções
técnicas** (IT 01 a 45, incluindo partes; IT 01/2025 e IT 34/2025, demais de 2026). Todos foram
convertidos de PDFs locais para Markdown com cabeçalho YAML, mantendo a referência ao PDF
original e o SHA-256 de cada arquivo.

> [!IMPORTANT]
> Os textos têm caráter informativo e **não substituem a publicação no Diário Oficial**. São
> conversões automáticas de PDF, incluindo OCR de páginas escaneadas. Confira sempre a fonte
> indicada no cabeçalho antes de citar. Onde a leitura automática perdeu conteúdo visual ou
> exigiu adivinhação, a pendência deve ser resolvida contra o PDF em `_fonte/`.

## O que está aqui

| Caminho | Conteúdo |
| --- | --- |
| `estaduais/SP/decretos/2024/` | Decreto nº 69.118/2024, que institui o Regulamento de Segurança Contra Incêndios das edificações e áreas de risco no Estado de São Paulo. |
| `reguladores/cbesp/instrucoes-tecnicas/<ano>/` | Instruções Técnicas do CBPMESP, com partes numeradas quando o PDF traz mais de uma. |
| `_fonte/` | Cópia dos arquivos-fonte originais, no mesmo caminho relativo do Markdown. São 73.236.186 bytes. A pasta é ignorada pelo Git por padrão (ver `.gitignore`); o ZIP de entrega inclui os PDFs para conferência local. |
| `index.json` | Inventário dos 61 documentos: id, tipo, número, ano, título, ementa, caminhos `.md`/PDF, páginas, caracteres e SHA-256 de cada arquivo. |
| `assets/` | Imagem de capa (`banner-leis-cbesp.webp`) e `figuras/<id>/`: 435 figuras extraídas dos PDFs-fonte, incorporadas ao fim de cada documento que as contém; `figuras-dxf/<id>/`: 328 versões vetoriais em DXF dos desenhos técnicos de linha (fotos, gráficos e tabelas excluídos; escala arbitrária, largura da imagem = 100 unidades); as 30 figuras de tabela/texto têm transcrição em Markdown após a imagem (25 transcrições conferidas visualmente; 5 imagens em branco). |
| `scripts/` | Download sem Git (`baixar.py`/`.bat`/`.sh`), normalização de cabeçalhos, relatórios, validação e vetorização das figuras. |
| `CONSULTOR.md` | Prompt pronto para transformar uma IA em consultora especialista nesta legislação, usando este repositório como fonte principal. |
| `AGENTS.md` | Instruções equivalentes para agentes de terminal (lidas automaticamente ao clonar). |
| `INDICE-TEMATICO.md` | Índice por assunto: tema → norma. |
| `CHANGELOG.md` | Mudanças relevantes do acervo. |
| `CONTRIBUTING.md` | Como sugerir correção ou norma ausente. |
| `MANUAL.md` | Manual completo: para que serve cada diretório e cada arquivo, formato, consulta e manutenção. |
| `COBERTURA.md` | Contagem por tipo/ano e o que ficou fora do escopo. |
| `PROGRESSO.md` | Registro de execução, validações e pendências. |
| `progresso.svg` | Barra de progresso gerada a partir do `index.json`. |

## Usar com IA (consultor especialista)

Quer consultar esta legislação com uma IA? Copie o prompt de [`CONSULTOR.md`](CONSULTOR.md)
e cole no seu chat de IA: ela passa a responder como consultora especialista do CBPMESP,
consultando este repositório como fonte principal e citando norma e item. Em agentes de
terminal, basta clonar — o [`AGENTS.md`](AGENTS.md) já traz as instruções.

## Estrutura

```
leis-cbesp/
├── README.md
├── LICENSE
├── COBERTURA.md
├── PROGRESSO.md
├── progresso.svg
├── index.json
├── .gitignore
├── .gitattributes
├── estaduais/
│   └── SP/
│       ├── leis-complementares/2015/   # LC 1.257/2015 (Código Estadual)
│       ├── decretos/2024/              # Decreto 69.118/2024
│       └── resolucoes/2026/            # Portaria CCB-021/812/2026
├── reguladores/
│   └── cbesp/
│       └── instrucoes-tecnicas/
│           ├── 2025/                   # IT 01/2025 e IT 34/2025
│           └── 2026/                   # IT 02 a 45/2026 (56 documentos, com partes)
├── assets/
│   ├── banner-leis-cbesp.webp          # imagem de capa
│   ├── figuras/                        # 435 figuras extraídas dos PDFs
│   │   └── idcbespNNNN/pagina-NN-K.jpg # uma pasta por documento
│   └── figuras-dxf/                    # 328 desenhos técnicos vetorizados
│       ├── classificacao.json          # classe de cada figura (desenho/foto/gráfico/tabela)
│       └── idcbespNNNN/pagina-NN-K.dxf
├── _fonte/                         # PDFs originais (ignorado pelo Git por padrão)
│   ├── estaduais/SP/...
│   └── reguladores/cbesp/instrucoes-tecnicas/...
└── scripts/
    ├── baixar.py / baixar.bat / baixar.sh   # download sem Git
    ├── comum.py
    ├── normalizar.py
    ├── plano.py
    ├── progresso.py
    ├── relatorio.py
    ├── validar.py
    └── vetorizar_figuras.py
```

A pasta `estaduais/SP/leis-ordinarias/` está reservada para leis ordinárias futuras;
a IT 46 permanece em consolidação técnica e ainda não consta do acervo.

## Formato dos arquivos

Todo Markdown tem front matter YAML e, no corpo, o título em `#` seguido do texto da norma:

```markdown
---
titulo: "Instrução Técnica IT 08/2026 — Segurança Estrutural Contra Incêndio — Parte 1: Requisitos Gerais"
uf: "SP"
tipo: "Instrução Técnica"
numero: "08"
data: ""
ano: "2026"
ementa: "Segurança Estrutural Contra Incêndio — Parte 1: Requisitos Gerais"
situacao: "Em vigor"
revogada: false
versao_texto: "original"
publicacao: ""
fonte: "https://cbaplang.corpodebombeiros.sp.gov.br/internetCB/#/LegislacaoConsulta"
arquivo: "reguladores/cbesp/instrucoes-tecnicas/2026/IT-08-Parte_1.pdf"
baixado_em: 2026-12-23
---
# Instrução Técnica IT 08/2026 — ...
```

Campos:

- `titulo`, `tipo`, `numero`, `data`, `versao_texto`, `fonte` e `baixado_em` existem em todos;
- `uf` é `"SP"`; `ano` só aparece quando a fonte dá o ano;
- `data` fica vazia quando a fonte não informa a data completa;
- `arquivo` é o caminho relativo do PDF em `_fonte/`, com barras normais;
- `situacao` e `revogada` registram a situação indicada no documento; `revogada: false` é o padrão;
- `ementa` é a descrição curta usada em índices e relatórios.

A ordem dos campos é a definida em `scripts/normalizar.py` (`ORDEM_CAMPOS`), e o vocabulário
canônico de tipos está em `CANONICO` em `scripts/comum.py`.

## Convenções de nome

- Markdown do decreto: `decreto-<n>-<aaaa-mm-dd>-idcbesp<sequencia>.md`.
- Markdown de IT: `it-<n>-<aaaa>[-parte-<p>]-idcbesp<sequencia>.md`.
- O sufixo `idcbesp<sequencia>` é sequencial no catálogo (`idcbesp0001`…`idcbesp0061`) e não
  repete dentro do repositório.
- `_fonte/` espelha o caminho relativo do Markdown e mantém o nome original do PDF.
- As ITs vão para a pasta do ano da versão (2025 ou 2026); `data` fica vazia quando o PDF não traz a data completa.

## Fontes e integridade

- `fonte: "https://cbaplang.corpodebombeiros.sp.gov.br/internetCB/#/LegislacaoConsulta"` em todos os documentos.
- O PDF original está em `_fonte/` no mesmo caminho relativo; o SHA-256 está em `index.json`.
- A conversão remove cabeçalhos/rodapés de página e numeração de página, preserva o texto
  corrido e a estrutura de artigos/incisos quando o PDF a expõe.
- `versao_texto: "original"` indica que o texto é a transcrição do PDF fornecido, sem
  consolidação legal posterior.
- O decreto 69.118/2024 é a norma-âncora do acervo; as ITs são atos infralegais que a
  aplicam.

## Cobertura e progresso

- **61 documentos**: 1 lei complementar + 1 decreto + 1 portaria + 58 instruções técnicas.
- **1.115 páginas** nos PDFs; **3.329.895 caracteres** de texto convertido.
- **56 ITs de 2026**, **1 de 2025** e **1 decreto de 2024**.
- Partes: IT 08/2026 em 2 partes, IT 15/2026 em 9 partes, IT 25/2026 em 5 partes.
- A IT 46 (edificações superaltas) permanece em consolidação técnica e ainda não consta do acervo.
- `COBERTURA.md` detalha contagens e pendências; `PROGRESSO.md` registra as validações.

## Baixar o material

Sem Git, use os scripts em `scripts/`:

```bash
python scripts/baixar.py            # repositório completo (main), baixa e extrai
python scripts/baixar.py --release  # ZIP da release v1.0, com os PDFs-fonte
python scripts/baixar.py --figuras  # ZIP só das figuras
```

No Windows, `scripts\baixar.bat` (aceita `release` ou `figuras`); no Linux/macOS,
`scripts/baixar.sh`. Alternativas do próprio GitHub: botão **Code → Download ZIP**,
`git clone https://github.com/Fernandoalvesalmeida/leis-cbesp.git` ou os ZIPs da
[release v1.0](https://github.com/Fernandoalvesalmeida/leis-cbesp/releases/tag/v1.0).

## Uso

```bash
# conferir a estrutura sem gravar nada
python3 -I scripts/normalizar.py
python3 -I scripts/progresso.py --conferir
python3 -I scripts/relatorio.py --conferir

# aplicar normalização de cabeçalhos (com backup/versionamento no Git)
python3 -I scripts/normalizar.py --aplicar
```

Os scripts são leitura por padrão; `--aplicar` grava. Abra qualquer Markdown diretamente ou
publique a pasta no GitHub; não há build nem dependência externa.

Para versionar também os PDFs, remova a linha `_fonte/` do `.gitignore`. São 72.700.959 bytes
(≈ 69,3 MiB), o que é viável em um repositório, mas o padrão do repositório de referência é
manter `_fonte/` fora do versionamento e conferir localmente.

## Licença

O código em `scripts/` é licenciado sob MIT, ver `LICENSE`. Os textos das normas são atos
oficiais do poder público e, nos termos do art. 8º, I, da Lei nº 9.610/98, não são objeto de
proteção autoral. A licença MIT não se aplica aos textos.
