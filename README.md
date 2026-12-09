# Grupo 11 — Mercado de trabalho em TI

**Entrega final · Data Science · Engenharia de Software · UniEVANGÉLICA**

**Tema:** salários, tecnologias, modalidade de trabalho e contexto econômico dos países no Stack Overflow Developer Survey.

**Pergunta-guia:** como os salários declarados variam por país e edição e quais tecnologias se associam aos maiores salários no Brasil?

| Integrante | RA |
|---|---|
| Eduardo Fernandes Habib Vieira | 2310935 |
| Nícolas Amaral de Almeida | 2310794 |

**Repositório:** https://github.com/eduardofhabib/projeto-grupo11

## Entregáveis e situação atual

Os três notebooks e os documentos técnicos estão concluídos e executados. O material para gravar o pitch está pronto. **O vídeo real com fala e câmera dos dois integrantes ainda precisa ser gravado, publicado e testado sem login.**

<!-- VIDEO_FINAL_INICIO -->
**Vídeo final do pitch:** aguardando a gravação real de Eduardo e Nícolas e o link público por compartilhamento. O vídeo-base é apoio para gravar, não é o pitch final.
<!-- VIDEO_FINAL_FIM -->

| Entregável | Link / conteúdo |
|---|---|
| Notebook 01 concluído | [Extração e integração](notebooks/01_extracao_integracao.ipynb), nove operações auditadas e 112.160 respostas preservadas |
| Notebook 02 concluído | [ETL SQL](notebooks/02_etl_sql.ipynb), oito consultas e conferência SQL × Pandas |
| Notebook 03 concluído | [EDA e visualização](notebooks/03_eda_visualizacao.ipynb), hipóteses, seis gráficos de cinco tipos, sensibilidade, antes/depois e painel |
| SQL e banco | [Consultas comentadas](sql/consultas.sql), [esquema e VIEW](sql/schema.sql), [SQLite](dados/projeto.db) de 42,96 MB |
| Dicionário e fluxo | [Dicionário](docs/dicionario_dados.md), [fluxo explicado](docs/fluxo_etl.md), [diagrama PDF](docs/diagrama_fluxo.pdf) e [PNG](docs/diagrama_fluxo.png) |
| Resumo executivo | [Uma página: Big Idea, dois gráficos, recomendações e limitações](docs/resumo_executivo.pdf) |
| Slides do pitch | [PDF, oito slides](docs/pitch_slides.pdf) e [PowerPoint com as falas nas notas](docs/pitch_slides.pptx) |
| Roteiro dividido por integrante | [PDF](docs/roteiro_pitch.pdf) e [texto completo](docs/roteiro_pitch.md), com perguntas para ensaio de arguição |
| Vídeo-base para gravação | [MP4 sem narração, 6min10s e 1080p](docs/pitch_video/video_base_sem_narracao.mp4), com tempos e indicações de fala |
| Como gravar e publicar | [Instruções](docs/pitch_video/LEIA-ME.md), [estado do vídeo](docs/pitch_video/publicacao.json) e [texto para o AVA](docs/texto_para_ava.txt) |
| Conferências | [Checklist técnico e pendências reais](dados/tratados/eda/checklist_entrega_final.json) |

## Público, Big Idea e recomendações

**Público-alvo:** estudantes e profissionais de TI no Brasil e equipes de orientação de carreira, que precisam escolher referências salariais e avaliar propostas.

**Big Idea:** na amostra brasileira de 2025, a média salarial fica **40,0% acima da mediana**; use medianas com contexto de país e modalidade para orientar referências de carreira em TI.

1. **Orientação de carreira:** use medianas e quartis por país, modalidade e experiência, informando n e moeda para produzir referências comparáveis.
2. **Negociação:** compare salário, vínculo, moeda, benefícios e exigência presencial. A diferença observada para remoto não promete ganho individual ao mudar de modalidade.
3. **Escolha de tecnologia:** considere demanda de vagas, fundamentos e interesse de carreira. O ranking salarial por linguagem contém grupos sobrepostos e não isola seu efeito.

![Painel final](figuras/09_painel_final.png)

## Resultados e limitações

As cinco perguntas, hipóteses e critérios aparecem antes da leitura dos dados no notebook 03. Os status abaixo são descritivos nesta amostra, sem teste de significância ou interpretação causal.

| Hipótese | Status | Evidência |
|---|---|---|
| H1: média brasileira pelo menos 20% acima da mediana em 2025 | Confirmada | USD 40.775 versus USD 29.126/ano; +40,0%; n=609 |
| H2: mediana brasileira de 2025 supera 2024 | Confirmada | USD 24.243 → USD 29.126/ano; +20,1% nominal; n=673 e 609 |
| H3: remoto supera híbrido no Brasil em 2025 | Confirmada | USD 36.407 versus USD 27.306/ano; diferença USD 9.101; n=278 e 128 |
| H4: PIB PPC e mediana por país têm correlação de postos ≥0,50 | Confirmada | Spearman 0,90; 41 países em 2025 com ≥100 salários e PIB disponível |
| H5: Python supera JavaScript no Brasil em 2025 | Refutada | USD 27.852 versus USD 28.398/ano; n=306 e 393; 215 pessoas nos dois grupos |

O aprofundamento por tempo de programação inclui boxplot e tabela modalidade × experiência, com contagens. A mediana varia de USD 10.922/ano para até 5 anos de programação a USD 43.689 para mais de 20 anos. Tempo de programação inclui estudo e não equivale a experiência profissional.

Na sensibilidade, a mediana dos salários originais positivos é USD 27.306 (n=639), contra USD 29.126 no recorte limpo (n=609). A correlação entre países varia de 0,88 a 0,93 com mínimos de 50, 100 e 200 salários. Isso mostra influência dos filtros e estabilidade da direção observada nos recortes testados; não elimina viés de seleção.

**Limites:** pesquisa voluntária, salários autodeclarados, ausentes não aleatórios, exclusões da limpeza herdada e grupos com perfis diferentes. As edições não acompanham as mesmas pessoas. USD correntes não foram ajustados por inflação/câmbio. País/ano é contexto, não renda individual. Salário em USD e PIB em dólar internacional PPC têm unidades diferentes e não são divididos diretamente. Não fazemos inferência causal ou extrapolação automática para todos os profissionais de TI.

## Requisitos de EDA e visualização

| Gráfico individual | Tipo | Arquivo |
|---|---|---|
| Distribuição dos salários no Brasil/2025 | Histograma | [PNG](figuras/01_distribuicao_salarios_brasil_2025.png) |
| Mediana no Brasil por edição | Linha | [PNG](figuras/02_mediana_brasil_por_edicao.png) |
| Salário por modalidade no Brasil/2025 | Barras | [PNG](figuras/03_modalidade_brasil_2025.png) |
| PIB e mediana salarial por país/2025 | Dispersão | [PNG](figuras/04_pib_e_mediana_paises_2025.png) |
| Linguagens no Brasil/2025 | Barras | [PNG](figuras/05_linguagens_brasil_2025.png) |
| Tempo de programação no Brasil/2025 | Boxplot | [PNG](figuras/07_experiencia_brasil_2025.png) |

O [antes/depois](figuras/08_antes_depois_eixo.png) mostra como um eixo de barras truncado exagera diferenças; o exemplo ruim está explicitamente identificado como didático. Todos os gráficos analíticos de barras começam em zero. O [painel final](figuras/09_painel_final.png) reúne quatro evidências. Os gráficos têm títulos de conclusão, nomes e unidades nos eixos e fontes. Usamos **Matplotlib e Seaborn**.

## Banco e consultas SQL

O banco inclui `dim_edicao` (2 linhas), `dim_pais` (218), `pib_pais_ano` (434), `fato_resposta` (112.160) e `dicionario_campos` (286). A chave da resposta é ano + `response_id`. A VIEW `vw_survey_integrado` alimenta diretamente a EDA.

| Consulta | Recurso e finalidade |
|---|---|
| Q1 | COUNT/SUM/AVG por edição; conferência completa com Pandas |
| Q2 | JOIN de três tabelas e GROUP BY/HAVING; contexto por país/ano |
| Q3 | Qualidade: nulos, duplicidades, chaves órfãs e divergências de integração |
| Q4 | CASE WHEN, UPPER/TRIM; modalidades no Brasil |
| Q5 | CTE, ROW_NUMBER e COUNT OVER; medianas brasileiras conferidas com Pandas |
| Q6 | RANK OVER; países com ≥100 salários por edição |
| Q7 | CTEs e LAG; variação nominal dos países com ≥100 salários nos dois anos |
| Q8 | CTE recursiva, TRIM/SUBSTR e medianas por linguagem; também conferida na EDA |

A carga usa `sqlite3` e `df.to_sql` sobre um banco temporário novo, com tipos, chaves e restrições explícitas. Só substitui o banco entregue após validar contagens e integridade. Reexecutar não duplica respostas. As lacunas conhecidas permanecem: 18.251 respostas sem observação econômica e 395 com chave encontrada, mas sem valor de PIB. Há zero duplicidades, chaves órfãs e divergências da integração. [Modelo e validação](docs/modelo_sqlite.md).

## Fontes e coleta

Todas as fontes foram coletadas em **01/12/2026**, no fuso `America/Sao_Paulo`. O ano da coleta difere do ano observado: usamos as edições 2024 e 2025. O [manifesto](dados/brutos/manifesto_fontes.json) contém os horários, as URLs exatas, os tamanhos e os hashes SHA-256. Os arquivos do Stack Overflow estão fixados ao commit `9dd5c163b7ec09ce5503f711c37a99dbd80ff3c7` do repositório oficial.

| Papel | Fonte e publicador | Link oficial / download | Coleta | Formato armazenado |
|---|---|---|---|---|
| Principal | Developer Survey 2025 — Stack Overflow | [Publicação](https://github.com/StackExchange/Survey/tree/main/packages/archive/2025) · [CSV original](https://media.githubusercontent.com/media/StackExchange/Survey/9dd5c163b7ec09ce5503f711c37a99dbd80ff3c7/packages/archive/2025/results.csv) | 01/12/2026 | CSV comprimido sem perda: `stackoverflow_2025.csv.gz` |
| Nova 1 | Developer Survey 2024 — Stack Overflow | [Publicação](https://github.com/StackExchange/Survey/tree/main/packages/archive/2024) · [CSV original](https://media.githubusercontent.com/media/StackExchange/Survey/9dd5c163b7ec09ce5503f711c37a99dbd80ff3c7/packages/archive/2024/results.csv) | 01/12/2026 | CSV comprimido sem perda: `stackoverflow_2024.csv.gz` |
| Nova 2 | PIB per capita PPC, `NY.GDP.PCAP.PP.CD`, 2024–2025 — **Banco Mundial** | [Indicador](https://data.worldbank.org/indicator/NY.GDP.PCAP.PP.CD) · [API utilizada](https://api.worldbank.org/v2/country/all/indicator/NY.GDP.PCAP.PP.CD?date=2024:2025&format=json&per_page=20000&source=2) | 01/12/2026 | JSON/API |
| Nova 3: metadados | Schema do Survey 2025 — Stack Overflow | [CSV original](https://media.githubusercontent.com/media/StackExchange/Survey/9dd5c163b7ec09ce5503f711c37a99dbd80ff3c7/packages/archive/2025/schema.csv) | 01/12/2026 | CSV |
| Apoio | Schema do Survey 2024 — Stack Overflow | [CSV original](https://media.githubusercontent.com/media/StackExchange/Survey/9dd5c163b7ec09ce5503f711c37a99dbd80ff3c7/packages/archive/2024/schema.csv) | 01/12/2026 | CSV |
| Apoio | Códigos de economias, nomes e regiões — Banco Mundial | [API utilizada](https://api.worldbank.org/v2/country?format=json&per_page=400) | 01/12/2026 | JSON/API |
| Apoio | Definição e proveniência do indicador — Banco Mundial | [API utilizada](https://api.worldbank.org/v2/indicator/NY.GDP.PCAP.PP.CD?format=json) | 01/12/2026 | JSON/API |

Assim, há **duas fontes novas de dados**, além dos schemas, e uma delas tem publicador diferente da principal. Pesquisa de outro ano, schemas e Banco Mundial são as fontes **sugeridas para o Grupo 11 no enunciado**. Não se declara uma aprovação individual do professor que não tenha sido registrada.

Os dois CSVs originais somam aproximadamente 300 MB; os arquivos gzip em `dados/brutos/` preservam os bytes originais e ocupam aproximadamente 33 MB juntos. O notebook lê gzip diretamente e roda **sem acesso à internet** quando o repositório foi clonado com os arquivos de dados. Dados brutos não são editados pela limpeza.

## Como executar

Ambiente local validado: Python 3.10.6. As dependências têm versões fixadas em `requirements.txt`. A execução usa os dados locais e não faz chamadas às APIs das fontes.

No PowerShell, a partir da pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/executar_notebook.py
.\.venv\Scripts\python.exe scripts/gerar_entrega_final.py
.\.venv\Scripts\python.exe scripts/verificar_entrega_final.py
```

Os três notebooks executam em kernels novos e separados, na ordem 01 → 02 → 03, com **12, 15 e 13 células de código**, respectivamente. O script limpa as saídas anteriores e interrompe se ocorrer erro. Para rodar só a EDA: `python scripts/executar_notebook.py 03_eda_visualizacao.ipynb`. Pela interface do Jupyter/VS Code, use **Restart Kernel and Run All** na mesma ordem.

`gerar_entrega_final.py` recria resumo executivo, slides PDF/PPTX, roteiro e diagrama. O vídeo-base já está incluído; para renderizá-lo novamente:

```powershell
.\.venv\Scripts\python.exe scripts/gerar_video_base.py
```

O vídeo-base é renderizado localmente com FFmpeg e tem 6min10s, 1920×1080 e 24 fps, sem narração. Ele indica os tempos de cada integrante. Usem o PowerPoint com notas ou o MP4 como apoio para a gravação real. [Instruções completas](docs/pitch_video/LEIA-ME.md).

Depois de gravar, publicar e testar o link sem login, `scripts/registrar_video.py` registra a duração do vídeo real e as confirmações manuais de participação/acesso, e atualiza README e texto do AVA. A conferência estrita é `python scripts/verificar_entrega_final.py --exigir-entrega-completa`; ela acusa vídeo ou contribuição pendentes em vez de declarar uma entrega completa sem evidência.

Em Linux/macOS, use `.venv/bin/python`. `python scripts/coletar_dados.py` verifica os hashes do snapshot quando o manifesto está presente. O GitHub Actions executa os três notebooks e confere os artefatos; a aprovação técnica não substitui gravar/publicar o vídeo ou enviar a tarefa no AVA.

## Estrutura

```text
projeto-grupo11/
├── README.md
├── requirements.txt
├── dados/
│   ├── brutos/                    # originais, schemas, JSON e manifesto
│   ├── tratados/                  # bases, auditorias, SQL e EDA
│   └── projeto.db                 # SQLite final, 42,96 MB
├── notebooks/
│   ├── 01_extracao_integracao.ipynb
│   ├── 02_etl_sql.ipynb
│   └── 03_eda_visualizacao.ipynb
├── sql/
│   ├── schema.sql
│   └── consultas.sql
├── figuras/                       # gráficos, antes/depois e painel
├── scripts/                       # execução, PDFs, vídeo e conferências
└── docs/
    ├── dicionario_dados.md
    ├── fluxo_etl.md
    ├── diagrama_fluxo.pdf
    ├── resumo_executivo.pdf
    ├── pitch_slides.pdf
    ├── pitch_slides.pptx
    ├── roteiro_pitch.md
    ├── roteiro_pitch.pdf
    ├── texto_para_ava.txt
    └── pitch_video/               # vídeo-base, slides, roteiro e estado da publicação
```

## Checklist e envio

- [x] Notebooks 01, 02 e 03 concluídos e executados integralmente em kernels novos.
- [x] Oito consultas cobrindo todos os requisitos, VIEW final e conferência com Pandas.
- [x] Seis gráficos de cinco tipos, antes/depois e painel final, com eixos e fontes.
- [x] Dados reais e públicos, dicionário e diagrama do pipeline.
- [x] Resumo executivo de uma página com dois gráficos, Big Idea, recomendações e limites.
- [x] Oito slides e roteiro por integrante, com vídeo-base de 6min10s.
- [ ] Gravar as falas reais, com Eduardo e Nícolas falando e aparecendo em câmera.
- [ ] Publicar o vídeo, testar seu link anônimo e registrá-lo no README e texto do AVA.
- [ ] Nícolas registrar uma contribuição real com alterações, pela própria conta. O commit existente é vazio; [registro e orientação](docs/contribuicoes.md).
- [ ] Enviar o link do repositório e do vídeo no AVA.

**Prazos informados:** Turma A, **09/12/2026 às 19h**; Turma B, **11/12/2026 às 19h**, horário de Brasília. Confiram a turma na tarefa. A publicação no GitHub não faz o envio no AVA.

Os PDFs CP1, CP2 e CP3 em `docs/` preservam o registro histórico dos checkpoints. O projeto mantém a fonte principal de 2025 e as decisões de limpeza anteriores; a integração e os limites são documentados em [continuidade](docs/continuidade_e_pendencias.md) e [licenças e atribuição](docs/licencas_e_atribuicao.md). Revisem as interpretações e ensaiem a arguição: qualquer integrante pode ser perguntado sobre os resultados.
