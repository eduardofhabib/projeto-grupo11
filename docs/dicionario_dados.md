# Dicionário da base integrada

Arquivo: `dados/tratados/survey_integrado_2024_2025.csv.gz`. Uma linha por resposta de uma edição, inclusive sem país ou salário. Chave primária lógica: (`survey_year`, `ResponseId`). Chave econômica: (`country_code`, `survey_year`), com relação muitos-para-um. CSV não armazena dtypes; os tipos abaixo são os utilizados pelo notebook.

| Coluna | Tipo no notebook | Origem | Descrição e unidade |
|---|---|---|---|
| `survey_year` | Int64 | Edição do Stack Overflow | Ano da edição, 2024 ou 2025; não é uma data individual de resposta. |
| `ResponseId` | Int64 | Stack Overflow | Identificador anônimo dentro da edição; pode repetir em outro ano. |
| `Country` | string | Stack Overflow + limpeza anterior | País declarado, com abreviações legíveis herdadas do notebook anterior; ausentes preservados. |
| `MainBranch` | string | Stack Overflow | Relação do respondente com programação; texto original. |
| `Age` | string | Stack Overflow | Faixa etária original. |
| `Age_num` | float | Limpeza anterior | Aproximação da faixa: 16, 21, 29,5, 39,5, 49,5, 59,5 ou 70 anos; não é idade exata. |
| `EdLevel` | string | Stack Overflow + limpeza | Escolaridade; ausência rotulada `Other/Underdeclared`. |
| `Employment` | string | Stack Overflow + limpeza | Situação de trabalho; ausência rotulada `Not Specified`; pode conter múltiplas opções conforme a edição. |
| `DevType` | object/string | Stack Overflow | Atuação profissional. A seleção mudou entre os anos; não tratar como categoria uniforme sem compatibilização adicional. |
| `RemoteWork` | string | Stack Overflow | Modalidade de trabalho informada. |
| `YearsCode` | object | Stack Overflow | Anos programando, como na fonte; 2024 inclui rótulos textuais. |
| `YearsCode_limpo` | Float64 | Transformação | Anos programando numéricos; menos de um ano = 0,5; valores fora de 0–50 ficam ausentes. |
| `WorkExp` | float | Stack Overflow | Campo original de experiência; a redação da pergunta depende da edição. |
| `WorkExp_limpo` | Float64 | Transformação | Experiência numérica em anos no intervalo 0–50; fora do intervalo fica ausente. |
| `ConvertedCompYearly` | float | Stack Overflow | Remuneração anual convertida pelo publicador para USD; original, sem imputação. |
| `ConvertedCompYearly_limpo` | float | Limpeza anterior | Salário em USD/ano, ausente se menor que 1.000 ou acima do IQR superior em log10 da edição; ausência original preservada. |
| `comp_outlier` | bool | Limpeza anterior | Verdadeiro se salário declarado foi sinalizado pela regra acima; salário ausente não é outlier. |
| `Currency_code` | object/string | `Currency` do Stack Overflow | Código de três letras extraído do início do campo; não é taxa cambial. |
| `JobSat` | float | Stack Overflow | Satisfação com o trabalho; consultar pergunta e domínio de cada edição; ausência preservada. |
| `LanguageHaveWorkedWith` | object/string | Stack Overflow | Linguagens declaradas, separadas por `;`; campo original. |
| `n_linguagens` | float | Transformação | Quantidade de itens no campo de linguagens; ausência continua ausente. |
| `AISelect` | object/string | Stack Overflow | Resposta original sobre uso de IA. |
| `usa_ia` | boolean anulável | Limpeza anterior | Se `AISelect` começa com `Yes`; outras opções são falsas, inclusive intenção futura; ausência é `<NA>`. |
| `remoto` | boolean anulável | Limpeza anterior | Verdadeiro quando `RemoteWork == 'Remote'`; ausência preservada. |
| `faixa_experiencia` | string | Transformação | Faixas `(0,2]`, `(2,5]`, `(5,10]`, `(10,20]`, `(20,50]`; rótulos herdados `1-2 anos`, etc.; zero fica sem faixa. |
| `faixa_salarial` | string | Transformação | Faixas de remuneração limpa em USD/ano: até 30k, 30–60k, 60–100k, 100–150k, 150k+. |
| `salario_mensal_usd` | float | Transformação | Salário anual limpo dividido por 12; média mensal aritmética, sem ajuste a 13º salário ou calendário de pagamentos. |
| `country_code` | string | Mapa de países e Banco Mundial | Código de três letras da economia; aliases explícitos. `XKX` é a convenção do Banco Mundial para Kosovo; Taiwan recebe `TWN`, sem observação no endpoint. |
| `pib_per_capita_ppc_int_dolar` | Float64 | Banco Mundial | `NY.GDP.PCAP.PP.CD`: PIB por habitante em dólares internacionais correntes, ajustado por PPC; pode faltar mesmo com chave encontrada. |
| `pais_banco_mundial` | string/object | Banco Mundial | Nome oficial da economia no snapshot consultado. |
| `regiao_banco_mundial` | string/object | Banco Mundial | Região associada à economia; classificação do snapshot, não reconstrução histórica. |
| `_merge` | category | Pandas | `both` ou `left_only`; `right_only` não aparece na tabela produzida por `left`. |
| `situacao_integracao` | object/string | Auditoria | Diferencia indicador disponível, PIB não publicado, país não informado, `Nomadic` e economia sem observação na API. |

## Outros arquivos tratados

| Arquivo | Conteúdo |
|---|---|
| `stackoverflow_2025_limpo.csv.gz` | Todas as 198 colunas da limpeza anterior reproduzida, mais `survey_year`; variáveis preenchidas são auxiliares, não salários observados. |
| `pib_ppc_pais_ano.csv` | Dimensão econômica única por país/ano, sem agregados de países. |
| `mapa_paises.csv` | País declarado, nome normalizado, código econômico e regra aplicada. |
| `campos_e_schemas.csv` | Inventário das colunas brutas de cada edição unido aos schemas por índice; ausência de descrição não inventada. |
| `auditoria_limpeza.csv` | Linhas antes/depois, exclusões, ausências e limites salariais por edição. |
| `auditoria_merges.csv` | Contagens dos merges `left` e `inner`; no `inner`, `left_only` registra quantas respostas ficaram fora, calculadas por diferença. |
| `auditoria_chaves_pais_ano.csv` | Auditoria `outer` de chaves distintas; cada linha representa economia/ano, não respondente. |
| `respondentes_sem_correspondencia.csv` | Identificadores e motivos dos casos `left_only`. |
| `respondentes_com_chave_sem_pib.csv` | Respostas `both` cujo indicador econômico não foi publicado. |
| `resumo_validacao.json` | Números finais da execução integral. |
| `auditoria_juncoes.csv` | Conferência de todas as operações de integração: dois joins de linguagens, concatenações, join com schemas, merges left/inner e auditoria outer de chaves. |

## Modelo SQLite acrescentado no CP2

As tabelas relacionais, seus tipos e suas chaves estão descritos em [modelo_sqlite.md](modelo_sqlite.md) e definidos em [sql/schema.sql](../sql/schema.sql). A carga do banco usa os arquivos tratados e preserva as 112.160 respostas.

| Local | Conteúdo |
|---|---|
| `dados/projeto.db` | Banco SQLite com cinco tabelas e a view `vw_survey_integrado`. |
| `dados/tratados/modelo_sql/` | CSVs de `dim_edicao`, `dim_pais`, `pib_pais_ano`, `fato_resposta` (gzip) e `dicionario_campos`, usados na carga. |
| `dados/tratados/consultas_sql/q1.csv` a `q4.csv` | Resultados completos das quatro primeiras consultas. |
| `dados/tratados/consultas_sql/auditoria_carga.csv` | Linhas dos DataFrames e do SQLite, conferidas tabela por tabela. |
| `dados/tratados/consultas_sql/tipos_e_chaves.csv` | Tipos, campos obrigatórios e chaves primárias lidos do próprio banco. |
| `dados/tratados/consultas_sql/resumo_cp2.json` | Contagens das tabelas, tamanho do banco e resultados das verificações SQL × Pandas. |

Os nomes das colunas da tabela fato foram adaptados para SQL no notebook 02, por exemplo `ResponseId → response_id`, `ConvertedCompYearly_limpo → salario_anual_usd_limpo`, `Country → pais_declarado` e `_merge → status_merge_cp1`. As demais correspondências estão no dicionário `renomear` do notebook. Os tipos concretos de todas as colunas estão no inventário `tipos_e_chaves.csv`.

Os schemas originais estão em `dados/brutos/schema_2024.csv` e `schema_2025.csv`. Os campos derivados pelo publicador nem sempre são descritos nesses arquivos. O significado da remuneração convertida também está na documentação da pesquisa. Não há data individual de resposta no recorte; não se cria uma data fictícia para satisfazer a junção.
