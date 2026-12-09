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
| `dados/tratados/consultas_sql/q1.csv` a `q8.csv` | Resultados completos das oito consultas, concluídas no CP3. |
| `dados/tratados/consultas_sql/auditoria_carga.csv` | Linhas dos DataFrames e do SQLite, conferidas tabela por tabela. |
| `dados/tratados/consultas_sql/tipos_e_chaves.csv` | Tipos, campos obrigatórios e chaves primárias lidos do próprio banco. |
| `dados/tratados/consultas_sql/resumo_cp2.json` | Contagens das tabelas, tamanho do banco e resultados das verificações SQL × Pandas. |

Os nomes das colunas da tabela fato foram adaptados para SQL no notebook 02, por exemplo `ResponseId → response_id`, `ConvertedCompYearly_limpo → salario_anual_usd_limpo`, `Country → pais_declarado` e `_merge → status_merge_cp1`. As demais correspondências estão no dicionário `renomear` do notebook. Os tipos concretos de todas as colunas estão no inventário `tipos_e_chaves.csv`.

Os schemas originais estão em `dados/brutos/schema_2024.csv` e `schema_2025.csv`. Os campos derivados pelo publicador nem sempre são descritos nesses arquivos. O significado da remuneração convertida também está na documentação da pesquisa. Não há data individual de resposta no recorte; não se cria uma data fictícia para satisfazer a junção.

## Variáveis e resultados da EDA — CP3 parcial

O notebook 03 lê `vw_survey_integrado` em modo somente leitura e deriva os recortes abaixo, sem alterar o banco.

| Campo / arquivo | Tipo, unidade e regra |
|---|---|
| `modalidade` | Categoria para Brasil/2025: `Remote` → Remoto, prefixo `Hybrid` → Híbrido, `In-person` → Presencial; demais e ausentes → Outras/não informado. |
| `modalidade_comparavel` | Mesma regra aplicada às duas edições, apenas para a tabela dinâmica; equivalência textual não garante a mesma composição ou frequência presencial. |
| `linguagem` | Texto separado de `linguagens` por `;`, com espaços retirados; uma linha por pessoa/linguagem após remover repetições. Os grupos se sobrepõem. |
| `n` / `salarios_validos` | Contagem de salários observados e limpos no grupo; não é o total de respondentes quando há ausências. |
| `mediana` / `media` | Salário anual em USD correntes, sem imputação e sem ajuste por inflação/câmbio. |
| `pib` | PIB per capita PPC do país em 2025, dólar internacional corrente/ano; usado separado do salário. |
| `hipoteses_cp3.csv` | Cinco linhas com `hipotese`, `status_provisorio` e `evidencia`; regras e mínimos definidos antes dos resultados no notebook. |
| `cobertura.csv` | Contagens por edição: respostas, salários, sinalizados, país/PIB ausentes e percentual de salários ausentes. |
| `descritivas_brasil_2025.csv` | Posição, dispersão, quantis, amplitude e assimetria dos salários limpos; inclui IQR em USD. Assimetria é adimensional e `count` é contagem. |
| `salarios_brasil_por_ano.csv` | Contagens e salários por edição; conferido contra a mediana SQL da Q5. |
| `modalidades_brasil_2025.csv` | Total de respostas, salários válidos e mediana por modalidade. |
| `paises_2025.csv` | Uma linha por país com ≥100 salários e PIB disponível; países têm o mesmo peso na correlação de postos. |
| `linguagens_brasil_2025.csv` | Medianas e contagens por linguagem com ≥30 salários no Brasil/2025; conferido contra Q8. |
| `pivot_modalidade_edicao.csv` | Medianas por modalidade e edição, em USD/ano. |
| `resumo_cp3.json` | Indicadores, hipóteses, metadados dos gráficos, Big Idea e SHA-256 do banco usado. |
| `checklist_cp3.json` | Registro da conferência dos notebooks, SQL, PNGs, PDF e hashes dos artefatos. |

Os arquivos de EDA ficam em `dados/tratados/eda/`, e os gráficos em `figuras/`. A regra 1,5 × IQR identifica candidatos adicionais a outlier na variável já limpa, mas não os remove. O limiar de Spearman ≥0,50 na H4 é um critério operacional descritivo, sem teste de significância.


## Aprofundamentos da entrega final

| Campo / arquivo | Regra / conteúdo |
|---|---|
| `experiencia_grupo` | Anos de programação limpos: até 5; >5 a 10; >10 a 20; >20 a 50. Inclui estudo; não é sinônimo de experiência profissional. Ausentes não recebem faixa. |
| `experiencia_brasil_2025.csv` | n e mediana salarial, em USD/ano, por faixa de tempo de programação. |
| `experiencia_modalidade_contagens.csv` | Número de salários em cada combinação de faixa e modalidade. |
| `experiencia_modalidade_medianas.csv` | Mediana salarial em USD/ano por combinação. A síntese remoto/híbrido exige ao menos 10 salários em cada grupo do estrato. |
| `sensibilidade_salarios.csv` | Compara salários originais positivos com salários limpos: contagens e medianas em USD/ano. O recorte original pode conter valores inferiores a USD 1.000. |
| `sensibilidade_paises.csv` | Países e correlação de postos com mínimos de 50, 100 e 200 salários por país em 2025, sempre exigindo PIB disponível. |
| `resumo_final_eda.json` | Indicadores, hipóteses, tipos de gráfico, metadados, sensibilidade e hash do banco. |
| `checklist_entrega_final.json` | Conferência técnica e pendências reais: vídeo, acesso e contribuição por integrante. |

No antes/depois, os dados são os mesmos; o painel ruim começa em USD 25.000 apenas para demonstrar o efeito enganoso de um eixo truncado. O painel final usa os gráficos analíticos corretos. Os arquivos `resumo_cp3.json` e `checklist_cp3.json` conservam nomes do checkpoint; a entrega atual usa `resumo_final_eda.json` e `checklist_entrega_final.json`.
