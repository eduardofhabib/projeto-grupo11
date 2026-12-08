# Grupo 11 — Mercado de trabalho em TI

**CP3: Perguntas, hipóteses e rascunho do painel · Data Science · Engenharia de Software · UniEVANGÉLICA**

**Tema:** salários, tecnologias e contexto econômico dos países no Stack Overflow Developer Survey.

**Pergunta-guia:** como os salários declarados por desenvolvedores variam entre países e entre 2024 e 2025, em relação ao contexto de renda dos países, e quais tecnologias se associam aos maiores salários no Brasil?

| Integrante | RA |
|---|---|
| Eduardo Fernandes Habib Vieira | 2310935 |
| Nícolas Amaral de Almeida | 2310794 |


## CP3 — Entrega da Semana 18

**Repositório:** https://github.com/eduardofhabib/projeto-grupo11

**[PDF do CP3: mudanças, resultados e link do GitHub](docs/CP3%20-%20perguntas%20hipoteses%20e%20rascunho%20do%20painel.pdf)**, no padrão visual dos relatórios anteriores.

- [Notebook 02 concluído](notebooks/02_etl_sql.ipynb): **oito consultas SQL** comentadas e executadas, VIEW final `vw_survey_integrado` e conferência de Q1 e Q5 contra Pandas.
- [Notebook 03 — versão parcial](notebooks/03_eda_visualizacao.ipynb): **cinco perguntas e hipóteses antes dos resultados**, critérios descritivos, status provisórios e conclusões numéricas; análises univariada, bivariada, temporal e primeira tabela dinâmica por segmento.
- [Gráficos em PNG](figuras/): cinco gráficos individuais e [rascunho do painel com quatro gráficos](figuras/06_rascunho_painel_cp3.png), com títulos de conclusão, eixos, unidades e fontes. Usamos Matplotlib e Seaborn.
- Público-alvo e primeira Big Idea em células de texto no notebook 03; resultados e cobertura em [dados/tratados/eda/](dados/tratados/eda/).

**Público-alvo:** estudantes e profissionais de TI no Brasil e equipes de orientação de carreira.

**Big Idea provisória:** na amostra brasileira de 2025, a média salarial fica **40,0% acima da mediana**; use medianas com contexto de país e modalidade para orientar referências de carreira em TI.

| Hipótese | Status provisório | Evidência na amostra |
|---|---|---|
| H1: média brasileira pelo menos 20% acima da mediana em 2025 | Confirmada | USD 40.775 versus USD 29.126/ano; n=609 |
| H2: mediana brasileira de 2025 supera 2024 | Confirmada | USD 24.243 → USD 29.126/ano; +20,1% nominal; n=673 e 609 |
| H3: remoto supera híbrido no Brasil em 2025 | Confirmada | USD 36.407 versus USD 27.306/ano; n=278 e 128 |
| H4: PIB PPC e mediana salarial por país têm correlação de postos ≥0,50 | Confirmada | Spearman 0,90 em 41 países de 2025 com ≥100 salários e PIB disponível |
| H5: Python supera JavaScript no Brasil em 2025 | Refutada | USD 27.852 versus USD 28.398/ano; n=306 e 393; 215 pessoas nos dois grupos |

Esses status seguem critérios descritivos explícitos, sem teste de significância ou interpretação causal. A amostra é voluntária, as linguagens se sobrepõem e as diferenças não foram ajustadas por cargo/experiência. Valores em USD são nominais; o PIB PPC fica em eixo separado e não é divisor do salário.

![Rascunho do painel do CP3](figuras/06_rascunho_painel_cp3.png)

### Checklist do CP3

- [x] Três notebooks executados do início ao fim em kernels novos, sem erro (12, 15 e 10 células de código).
- [x] Oito consultas cobrem JOIN de três tabelas, GROUP BY/HAVING, CASE WHEN, CTE, janela, texto e qualidade.
- [x] VIEW final alimenta diretamente a EDA; Q1 e Q5 conferidas com Pandas, e Q8 conferida também no notebook 03.
- [x] Cinco perguntas e hipóteses antes dos resultados, cada uma com status provisório e evidência numérica.
- [x] Primeiras análises univariadas e bivariadas, com distribuição, dispersão e outliers.
- [x] Painel provisório com quatro gráficos e seis PNGs com títulos, eixos, unidades e fonte.
- [x] Público-alvo e Big Idea em texto no notebook 03.
- [x] PDF do CP3 com link clicável para o GitHub e registro das mudanças.

Evidências: [checklist_cp3.json](dados/tratados/eda/checklist_cp3.json). O workflow do GitHub executa os três notebooks, gera o PDF e confere os resultados. Para repetir a conferência: `python scripts/verificar_cp3.py`.

Esta é a versão parcial do notebook 03 pedida no CP3. O painel definitivo, o exercício visual antes/depois, o resumo executivo e o pitch continuam para a entrega final. **O envio no AVA é separado da publicação no GitHub.**

## Continuidade com a atividade de limpeza

A fonte principal é a **edição de 2025**, a mesma do relatório `Relatorio_Grupo11_Limpeza_Dados.pdf`, entregue na atividade da Semana 10. O [notebook anterior do Grupo 11](https://colab.research.google.com/drive/1-DUp1DaCLsMZTkuLy4cOFMzO_mTXMVgW) foi recuperado e suas decisões de limpeza foram reaplicadas no notebook deste repositório. A validação reproduz **49.191 → 47.344 linhas**, **198 colunas antes de acrescentar o ano** e **823 salários sinalizados** em 2025.

Os números são verificações da continuidade, não uma nova análise exploratória. O notebook completo de extração e integração está em [notebooks/01_extracao_integracao.ipynb](notebooks/01_extracao_integracao.ipynb).

O [PDF do CP1: fontes aprovadas e primeiro merge validado](docs/CP1%20-%20fontes%20aprovadas%20e%20primeiro%20merge%20validado.pdf) apresenta nosso projeto, as fontes, os resultados da integração e a checklist desta entrega.

## Banco SQLite — criado no CP2 e concluído no CP3

Nesta etapa, continuamos a integração do CP1 e carregamos os dados tratados no SQLite. O [notebook 01](notebooks/01_extracao_integracao.ipynb) está concluído, com as nove operações de integração registradas e explicadas. O [notebook 02](notebooks/02_etl_sql.ipynb) contém a carga e nossas **oito consultas SQL**, todas comentadas e executadas. Q1 a Q4 foram entregues no CP2 e Q5 a Q8 foram acrescentadas no CP3.

O [PDF do CP2: Banco SQLite e primeiras consultas](docs/CP2%20-%20banco%20SQLite%20e%20primeiras%20consultas.pdf) reúne o resumo da entrega, o checklist e o link clicável deste repositório para envio no AVA.

- [Banco SQLite: dados/projeto.db](dados/projeto.db) — **42,96 MB**, incluído no repositório, abaixo do limite de 100 MB.
- [Consultas comentadas: sql/consultas.sql](sql/consultas.sql) — Q1 a Q8; a Q2 faz JOIN entre três tabelas e a Q3 verifica a qualidade dos dados.
- [Tipos, chaves e view: sql/schema.sql](sql/schema.sql).
- [Modelo do banco e nossas conferências](docs/modelo_sqlite.md).
- [Resultados completos e auditorias das consultas](dados/tratados/consultas_sql/).

| Tabela | Linhas | O que guardamos |
|---|---:|---|
| `dim_edicao` | 2 | Edições de 2024 e 2025 e suas fontes |
| `dim_pais` | 218 | Economias identificadas, incluindo Taiwan declarado na pesquisa |
| `pib_pais_ano` | 434 | Observações econômicas por país/ano, com ausentes preservados |
| `fato_resposta` | 112.160 | Respostas limpas, com chave ano + respondente |
| `dicionario_campos` | 286 | Colunas originais e perguntas encontradas nos schemas |

A view `vw_survey_integrado` recompõe a integração. Conferimos suas **112.160 respostas** contra o CP1 e comparamos a Q1 com o agrupamento em Pandas. Encontramos **zero duplicidades, zero chaves órfãs e zero divergências de integração**. As 18.251 respostas sem observação econômica e as 395 com chave encontrada, mas sem valor de PIB, continuam preservadas.

| Consulta | O que respondemos nesta primeira versão |
|---|---|
| Q1 | Quantas respostas e salários observados temos em cada edição? |
| Q2 | Como consultar respostas, país e contexto econômico com JOIN entre três tabelas? |
| Q3 | A carga introduziu duplicidades, chaves órfãs ou diferenças em relação ao merge do CP1? |
| Q4 | Quantas respostas do Brasil temos por modalidade de trabalho e ano, e quantas informaram salário válido? |
| Q5 | Como variam as medianas brasileiras entre edições? CTE e janelas; conferência com Pandas. |
| Q6 | Quais países lideram a média por edição? RANK e HAVING com n≥100. |
| Q7 | Quanto mudou a média nominal nos países com n≥100 nos dois anos? CTE e LAG. |
| Q8 | Quais linguagens se associam às maiores medianas no Brasil em 2025? CTE recursiva, TRIM e n≥30. |

O banco é reconstruído em um arquivo temporário novo e só substitui o arquivo entregue após passar nas verificações. A repetição da carga não duplica as respostas. SQLite não exige instalação de servidor; usamos o módulo `sqlite3` do Python e `df.to_sql` com nomes e tipos definidos.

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

## Resultado da integração validada

| Operação | Linhas antes | Linhas depois | Resultado |
|---|---:|---:|---|
| Limpeza do Survey 2025 | 49.191 | 47.344 | 1.847 respostas repetidas removidas pela regra anterior |
| Limpeza do Survey 2024 | 65.437 | 64.816 | 621 respostas repetidas removidas |
| `concat` das duas edições | 64.816 + 47.344 | 112.160 | Chave do respondente: ano + `ResponseId` |
| `left merge` com o PIB PPC | 112.160 | 112.160 | `indicator=True`, `validate='many_to_one'`; sem multiplicação |
| `inner merge` auxiliar | 112.160 | 93.909 | Mantém apenas as chaves encontradas; não substitui a base principal |

No `left merge`, **93.909** respostas receberam correspondência de país/ano e **18.251** ficaram em `left_only`:

- **17.793:** país não informado;
- **72:** resposta `Nomadic`, sem país fixo;
- **386:** Taiwan, sem observação `TWN` no endpoint consultado.

Entre as chaves encontradas, **395** respostas têm PIB não publicado. Isso é diferente de uma chave sem correspondência. Restam **93.514** respostas com indicador econômico disponível; ninguém foi excluído da base principal por essa ausência. Os motivos, as contagens por ano e a explicação em texto estão no notebook e nos [dados de auditoria](dados/tratados/resumo_validacao.json).

Também há junção por índice entre o inventário de colunas e os schemas, auditoria `outer` das chaves distintas e conferência do Brasil nos dois anos contra a fonte econômica.

## Como executar

Ambientes validados: **Python 3.10.11** e **Python 3.10.6 no Windows**, com versões das dependências em `requirements.txt`.

No PowerShell, a partir da pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/executar_notebook.py
.\.venv\Scripts\python.exe scripts/gerar_pdf_cp3.py
.\.venv\Scripts\python.exe scripts/verificar_cp3.py
```

O script executa os notebooks **01 (12 células de código)**, **02 (15 células)** e **03 (10 células)**, cada um em um kernel novo. Limpa as saídas anteriores, interrompe em caso de erro e salva os notebooks executados. A execução reconstrói `dados/projeto.db`, exporta estatísticas e salva gráficos. Pela interface, use o Python de `.venv` e **Restart Kernel and Run All**, na ordem 01 → 02 → 03.

Depois da execução, `verificar_cp3.py` confere os três notebooks, a auditoria das nove operações de integração, as contagens e a integridade do banco. Executa as oito consultas no banco entregue e compara com os CSVs, além de conferir hipóteses, PNGs e o link clicável do PDF. Os registros incluem hashes SHA-256. `checklist_cp2.json` mantém a conferência da base SQL, atualizada para oito consultas, e `dados/tratados/eda/checklist_cp3.json` reúne a entrega atual. A conferência também roda no GitHub Actions.

Para gerar novamente o PDF com os resultados atuais e conferir a entrega:

```powershell
.\.venv\Scripts\python.exe scripts/gerar_pdf_cp3.py
.\.venv\Scripts\python.exe scripts/verificar_cp3.py
```

Para executar apenas o notebook 02 usando os CSVs tratados já incluídos no repositório:

```powershell
.\.venv\Scripts\python.exe scripts/executar_notebook.py 02_etl_sql.ipynb
```

Em Linux/macOS, substitua `.\.venv\Scripts\python.exe` por `.venv/bin/python`.

Para conferir o snapshot de coleta:

```powershell
.\.venv\Scripts\python.exe scripts/coletar_dados.py
```

Com o manifesto presente, esse comando apenas verifica os arquivos existentes. A coleta não substitui silenciosamente o snapshot. As URLs do README e do manifesto permitem baixar os originais separadamente.

## Estrutura

```text
projeto-grupo11/
├── README.md
├── requirements.txt
├── dados/
│   ├── brutos/                 # originais gzip, schemas, JSONs e manifesto
│   ├── tratados/               # bases limpas, modelo SQL, resultados e auditorias
│   └── projeto.db              # banco SQLite do CP2
├── notebooks/
│   ├── 01_extracao_integracao.ipynb
│   ├── 02_etl_sql.ipynb
│   └── 03_eda_visualizacao.ipynb
├── sql/
│   ├── schema.sql              # tipos, chaves, índice e view
│   └── consultas.sql           # oito consultas comentadas
├── figuras/                   # cinco gráficos e rascunho do painel em PNG
├── scripts/
│   ├── coletar_dados.py
│   ├── executar_notebook.py
│   ├── verificar_cp2.py
│   ├── gerar_pdf_cp3.py
│   └── verificar_cp3.py
└── docs/
    ├── dicionario_dados.md
    ├── modelo_sqlite.md
    ├── fluxo_etl.md
    ├── continuidade_e_pendencias.md
    └── licencas_e_atribuicao.md
```

Os notebooks 01 e 02 estão concluídos; o 03 atende à versão parcial do CP3. Resumo executivo, painel definitivo, antes/depois visual e pitch continuam para a etapa final. Os PDFs CP1 e CP2 preservam o registro histórico das entregas anteriores.

## Decisões e limitações

- Preservamos salários originais e respostas sem salário. As versões imputadas da limpeza anterior não são usadas como observações reais.
- País/ano é uma chave de contexto: vários respondentes recebem o mesmo PIB, sem transformar o PIB em medida individual.
- **USD correntes e dólares internacionais PPC são unidades diferentes.** Não calculamos uma razão direta entre salário e PIB PPC. Comparações de poder de compra exigem conversão monetária compatível.
- As edições não acompanham as mesmas pessoas. `ResponseId` só é único dentro de um ano.
- A amostra é voluntária e os salários são autodeclarados. Perguntas, escalas e opções podem mudar entre edições.
- A regra de remover respostas idênticas e os limites de outliers foram herdados do trabalho anterior; semelhança não prova duplicidade de pessoa, e limites estatísticos podem sinalizar valores legítimos.

Ver [dicionário](docs/dicionario_dados.md), [diagrama](docs/fluxo_etl.md), [continuidade e pendências](docs/continuidade_e_pendencias.md) e [licenças e atribuição](docs/licencas_e_atribuicao.md).

## Checklist do CP1

- [x] Tema, pergunta-guia, integrantes e RAs registrados.
- [x] Fonte principal anterior e pelo menos duas fontes novas documentadas.
- [x] Pelo menos uma nova fonte de outro publicador.
- [x] Arquivos brutos e links oficiais disponíveis.
- [x] Tipos, textos, ausentes, duplicidades e granularidade tratados.
- [x] Merge com `indicator=True` e `validate=`; contagens e motivos apresentados.
- [x] Nenhuma resposta multiplicada pelo merge.
- [x] Notebook executado integralmente em kernel novo, sem erro.
- [x] Todo integrante tem pelo menos um commit real no repositório.

**Prazo do CP1 no AVA: 02/12/2026, às 23h59, horário de Brasília.** A entrega consiste em enviar o link deste repositório na tarefa.

## Checklist do CP2

- [x] Notebook 01 concluído, com `inner`, `left`, `concat` e `join` validados e explicados.
- [x] Notebook 02 com carga `sqlite3` + `df.to_sql`, nomes e tipos definidos.
- [x] Quatro consultas SQL comentadas e executadas.
- [x] JOIN entre três tabelas na Q2 e consulta de qualidade na Q3.
- [x] Consultas preservadas em `sql/consultas.sql`.
- [x] Banco `dados/projeto.db` incluído, com tamanho abaixo de 100 MB.
- [x] Os dois notebooks executados integralmente em kernels novos, sem erro.
- [x] Dados tratados, tabelas do modelo e saídas das consultas salvos em `dados/tratados/`.
- [x] Contagens da carga e resultado SQL conferidos contra Pandas.

**Prazo do CP2 no AVA: 06/12/2026, às 23h59, horário de Brasília.** O entregável é o link deste repositório atualizado: **https://github.com/eduardofhabib/projeto-grupo11**. O envio no AVA é uma etapa separada da publicação do código.
