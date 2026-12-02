# Grupo 11 — Mercado de trabalho em TI

**CP1: fontes de dados e primeiro merge validado · Data Science · Engenharia de Software · UniEVANGÉLICA**

**Tema:** salários, tecnologias e contexto econômico dos países no Stack Overflow Developer Survey.

**Pergunta-guia:** como os salários declarados por desenvolvedores variam entre países e entre 2024 e 2025, em relação ao contexto de renda dos países, e quais tecnologias se associam aos maiores salários no Brasil?

| Integrante | RA |
|---|---|
| Eduardo Fernandes Habib Vieira | 2310935 |
| Nícolas Amaral de Almeida | 2310794 |

## Continuidade com a atividade de limpeza

A fonte principal é a **edição de 2025**, a mesma do relatório `Relatorio_Grupo11_Limpeza_Dados.pdf`, entregue na atividade da Semana 10. O [notebook anterior do Grupo 11](https://colab.research.google.com/drive/1-DUp1DaCLsMZTkuLy4cOFMzO_mTXMVgW) foi recuperado e suas decisões de limpeza foram reaplicadas no notebook deste repositório. A validação reproduz **49.191 → 47.344 linhas**, **198 colunas antes de acrescentar o ano** e **823 salários sinalizados** em 2025.

Os números são verificações da continuidade, não uma nova análise exploratória. O notebook completo de extração e integração está em [notebooks/01_extracao_integracao.ipynb](notebooks/01_extracao_integracao.ipynb).

O [PDF do CP1: fontes aprovadas e primeiro merge validado](docs/CP1%20-%20fontes%20aprovadas%20e%20primeiro%20merge%20validado.pdf) apresenta nosso projeto, as fontes, os resultados da integração e a checklist desta entrega.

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

Ambiente validado: **Python 3.10.11**, com versões das dependências em `requirements.txt`.

No PowerShell, a partir da pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/executar_notebook.py
```

O script abre um kernel novo, limpa as saídas anteriores, executa todas as **11 células de código** e grava o notebook executado. Erros interrompem a execução. Para trabalhar pela interface, abra o notebook no VS Code/Jupyter, selecione o Python de `.venv` e use **Restart Kernel and Run All**.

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
│   └── tratados/               # bases limpas, integração e auditorias
├── notebooks/
│   └── 01_extracao_integracao.ipynb
├── sql/                       # reservado ao CP2
├── figuras/                   # reservado aos gráficos dos próximos checkpoints
├── scripts/
│   ├── coletar_dados.py
│   └── executar_notebook.py
└── docs/
    ├── dicionario_dados.md
    ├── fluxo_etl.md
    ├── continuidade_e_pendencias.md
    └── licencas_e_atribuicao.md
```

`dados/projeto.db`, `02_etl_sql.ipynb`, `03_eda_visualizacao.ipynb`, consultas, gráficos, resumo executivo e pitch serão acrescentados nas etapas seguintes. O CP1 pede a versão parcial do notebook 01; esses entregáveis finais não são apresentados como concluídos.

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
