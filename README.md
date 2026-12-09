# Grupo 11 — Mercado de trabalho em TI

**Entrega final · Data Science · Engenharia de Software · UniEVANGÉLICA**

| Integrante | RA |
|---|---|
| Eduardo Fernandes Habib Vieira | 2310935 |
| Nícolas Amaral de Almeida | 2310794 |

**Tema:** salários, tecnologias e modalidade de trabalho no Stack Overflow Developer Survey 2024/2025, com contexto econômico do Banco Mundial.

**Pergunta-guia:** como os salários declarados variam por país e edição e quais tecnologias se associam aos maiores salários no Brasil?

## Links da entrega

**Repositório:** https://github.com/eduardofhabib/projeto-grupo11

<!-- VIDEO_FINAL_INICIO -->
**Vídeo do pitch:** [assistir à apresentação de Eduardo e Nícolas — 6min15s](https://youtu.be/__2wqp0l3gw).
<!-- VIDEO_FINAL_FIM -->

O vídeo está não listado. Duração e disponibilidade sem autenticação foram conferidas pelos metadados do YouTube. O grupo confirmou a participação dos dois em fala e câmera. [Registro da conferência](docs/pitch_video/publicacao.json).

**Para o AVA:** [documento de entrega de uma página](docs/entrega_final_ava.pdf) e [texto para copiar no campo da tarefa](docs/texto_para_ava.txt). O campo de texto deve conter os dois links acima; publicar no GitHub não envia a tarefa no AVA.

## O que está no projeto

| Item pedido | Arquivo / conteúdo |
|---|---|
| 1. Três notebooks concluídos | [01 — extração e integração](notebooks/01_extracao_integracao.ipynb), [02 — ETL SQL](notebooks/02_etl_sql.ipynb) e [03 — EDA e visualização](notebooks/03_eda_visualizacao.ipynb). O 03 tem cinco hipóteses, seis gráficos de cinco tipos, antes/depois e painel final. |
| 2. SQL completo | [sql/consultas.sql](sql/consultas.sql): oito consultas comentadas, JOIN de três tabelas, HAVING, CASE WHEN, CTE, janela, texto e qualidade. [VIEW final](sql/schema.sql) usada pela EDA; resultados conferidos com Pandas. |
| 3. Banco SQLite | [dados/projeto.db](dados/projeto.db), 42,96 MB; reconstruído pelo notebook 02. |
| 4. Dicionário e fluxo | [Dicionário](docs/dicionario_dados.md), [fluxo explicado](docs/fluxo_etl.md) e [diagrama PDF](docs/diagrama_fluxo.pdf) / [PNG](docs/diagrama_fluxo.png). |
| 5. Resumo executivo | [docs/resumo_executivo.pdf](docs/resumo_executivo.pdf): uma página, Big Idea, dois gráficos, recomendações e limitações. |
| 6. Slides | [docs/pitch_slides.pdf](docs/pitch_slides.pdf): oito slides. |
| 7. Vídeo do pitch | [YouTube — 6min15s](https://youtu.be/__2wqp0l3gw), com link também no texto do AVA. |
| 8. README final | Tema, integrantes, fontes, execução e apresentação neste arquivo. |

## Público, achados e recomendações

**Público-alvo:** estudantes e profissionais de TI no Brasil e equipes de orientação de carreira.

**Big Idea:** na amostra brasileira de 2025, a média salarial fica **40,0% acima da mediana**; use medianas com contexto de país e modalidade para orientar referências de carreira em TI.

| Hipótese | Status descritivo | Evidência |
|---|---|---|
| Média brasileira pelo menos 20% acima da mediana em 2025 | Confirmada | USD 40.775 versus USD 29.126/ano; +40,0%; n=609 |
| Mediana brasileira de 2025 supera 2024 | Confirmada | USD 24.243 → USD 29.126/ano; +20,1% nominal; n=673 e 609 |
| Remoto supera híbrido no Brasil em 2025 | Confirmada | USD 36.407 versus USD 27.306/ano; n=278 e 128 |
| PIB PPC e mediana por país têm correlação de postos ≥0,50 | Confirmada | Spearman 0,90; 41 países com ≥100 salários e PIB disponível |
| Python supera JavaScript no Brasil em 2025 | Refutada | USD 27.852 versus USD 28.398/ano; n=306 e 393; 215 pessoas nos dois grupos |

Recomendamos comparar medianas e quartis por perfil, avaliar o pacote total de uma proposta e combinar salário com vagas e fundamentos ao escolher tecnologias.

**Limites:** amostra voluntária, salários autodeclarados, ausentes e cortes de limpeza. As edições têm pessoas diferentes; os valores em USD são nominais, sem ajuste de inflação/câmbio. Não inferimos causalidade. PIB PPC e salário em USD são unidades distintas e não são divididos diretamente. O notebook 03 inclui sensibilidade aos filtros e estratificação por experiência.

## Gráficos

Usamos Matplotlib e Seaborn. Os gráficos têm títulos de conclusão, eixos com unidade e fontes. As barras analíticas começam em zero; o eixo truncado aparece apenas no exemplo ruim identificado como didático.

| Tipo | Gráfico exportado |
|---|---|
| Histograma | [Distribuição salarial no Brasil/2025](figuras/01_distribuicao_salarios_brasil_2025.png) |
| Linha | [Mediana por edição](figuras/02_mediana_brasil_por_edicao.png) |
| Barras | [Modalidade](figuras/03_modalidade_brasil_2025.png) e [linguagens](figuras/05_linguagens_brasil_2025.png) |
| Dispersão | [PIB e mediana por país](figuras/04_pib_e_mediana_paises_2025.png) |
| Boxplot | [Tempo de programação](figuras/07_experiencia_brasil_2025.png) |

[Exercício de antes/depois](figuras/08_antes_depois_eixo.png) · [Painel final com quatro gráficos](figuras/09_painel_final.png)

![Painel final](figuras/09_painel_final.png)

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

Python 3.10, com dependências fixadas em `requirements.txt`. Os dados estão no repositório e os notebooks usam arquivos locais.

No PowerShell, a partir da pasta do projeto:

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe scripts/executar_notebook.py
.\.venv\Scripts\python.exe scripts/gerar_entrega_final.py
.\.venv\Scripts\python.exe scripts/verificar_entrega_final.py
```

Em Linux/macOS, use `.venv/bin/python`. Os notebooks executam na ordem 01 → 02 → 03, em kernels novos, com 12, 15 e 13 células de código. No Jupyter/VS Code, use **Restart Kernel and Run All** na mesma ordem. O notebook 02 reconstrói o banco sem duplicar respostas, e o 03 exporta estatísticas e PNGs.

`gerar_entrega_final.py` recria os PDFs e o documento do AVA. `verificar_entrega_final.py` confere notebooks, SQL, banco, gráficos, PDFs e links. O [checklist](dados/tratados/eda/checklist_entrega_final.json) distingue os arquivos aprovados de requisitos ainda pendentes. O GitHub Actions repete a execução completa.

## Conferência antes de enviar

- [x] Três notebooks executados do início ao fim sem erro.
- [x] Oito consultas SQL, VIEW final, banco, dicionário e diagrama.
- [x] Seis gráficos de cinco tipos, antes/depois, painel, resumo de uma página e slides.
- [x] Dados reais e públicos com links e manifesto de coleta.
- [x] Vídeo de 6min15s, com disponibilidade sem autenticação verificada e participação dos dois confirmada pelo grupo.
- [x] Link do vídeo no README, no documento de entrega e no texto preparado para o AVA.
- [ ] Registrar uma contribuição efetiva de Nícolas pela própria conta: o commit existente não altera arquivos. [Detalhes](docs/contribuicoes.md).
- [ ] Colar os links e concluir o envio no AVA.

**Prazos da atividade:** Turma A, 09/12/2026 às 19h; Turma B, 11/12/2026 às 19h, horário de Brasília.

Os checkpoints anteriores e os materiais de ensaio foram preservados em `docs/`. O vídeo-base não é o vídeo de entrega. [Continuidade do trabalho](docs/continuidade_e_pendencias.md) · [Licenças e atribuição](docs/licencas_e_atribuicao.md).
