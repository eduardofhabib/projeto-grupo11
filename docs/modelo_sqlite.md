# CP2 — Nosso banco SQLite e as primeiras consultas

Continuamos o mesmo projeto do CP1. Pegamos os arquivos tratados, separamos as informações que se repetem por país e edição e carregamos as respostas em `dados/projeto.db`. O banco entregue tem **42.962.944 bytes (42,96 MB)**, abaixo do limite de 100 MB. Podemos reconstruí-lo executando os notebooks 01 e 02, nessa ordem.

## Como organizamos as tabelas

| Tabela | Linhas | Conteúdo | Chave primária |
|---|---:|---|---|
| `dim_edicao` | 2 | Edição, publicador, arquivo bruto, URL e instante real da coleta | `survey_year` |
| `dim_pais` | 218 | Economias do Banco Mundial e Taiwan, identificado na pesquisa | `country_code` |
| `pib_pais_ano` | 434 | PIB per capita PPC de 217 economias em dois anos; valores ausentes preservados | `country_code`, `survey_year` |
| `fato_resposta` | 112.160 | Respostas limpas e sua situação de integração, sem repetir o PIB em cada registro | `survey_year`, `response_id` |
| `dicionario_campos` | 286 | Colunas originais das duas edições e as perguntas encontradas nos schemas | `survey_year`, `campo` |

```mermaid
erDiagram
    dim_edicao ||--o{ fato_resposta : identifica_edicao
    dim_pais o|--o{ fato_resposta : contextualiza_pais
    dim_edicao ||--o{ pib_pais_ano : delimita_ano
    dim_pais ||--o{ pib_pais_ano : identifica_economia
    dim_edicao ||--o{ dicionario_campos : documenta_perguntas
```

Os tipos, `PRIMARY KEY`, `FOREIGN KEY`, `CHECK` e o índice por país/ano estão definidos em [sql/schema.sql](../sql/schema.sql). O notebook também apresenta os tipos e confere o resultado de `PRAGMA table_info`. O arquivo [tipos_e_chaves.csv](../dados/tratados/consultas_sql/tipos_e_chaves.csv) guarda esse inventário.

Usamos `INTEGER` para identificadores, ano, contagens e booleanos 0/1; `REAL` para valores numéricos; e `TEXT` para nomes, categorias e o instante de coleta em ISO 8601. A coleta da fonte não é uma data individual de resposta. Ausentes viram `NULL`, incluindo as respostas sem país e sem salário.

## Por que há país sem PIB?

Taiwan é uma opção declarada na pesquisa, mas não tem observação `TWN` no endpoint econômico utilizado. Incluímos seu nome na dimensão com `publicado_banco_mundial = 0`, sem inventar PIB ou região. Assim, o código pode ser uma chave estrangeira válida sem criar uma correspondência econômica inexistente. As outras 217 economias têm `publicado_banco_mundial = 1`, mesmo quando o valor de PIB não foi publicado.

Respostas sem país e `Nomadic` mantêm `country_code = NULL`. Não criamos uma chave estrangeira da resposta para a tabela de PIB, porque uma observação econômica ausente é uma lacuna esperada. País e edição continuam protegidos por chaves estrangeiras, ativadas com `PRAGMA foreign_keys = ON`.

A view `vw_survey_integrado` recompõe as respostas com edição, país e PIB. Comparamos as **112.160 linhas** da view com o resultado do CP1, por chave de respondente, código de país, valor do indicador e situação da junção. A presença de uma chave de país não é confundida com a disponibilidade de PIB.

## Nossas quatro consultas

O SQL comentado está em [sql/consultas.sql](../sql/consultas.sql). O notebook lê esse arquivo e executa cada bloco, sem manter uma segunda cópia das consultas.

| Consulta | O que queremos conferir | Recursos utilizados |
|---|---|---|
| Q1 | Quantas respostas e quantos salários observados temos em cada edição? | `COUNT`, `SUM`, `AVG`, `GROUP BY`; conferência completa com Pandas |
| Q2 | Como consultar respostas, país e PIB por país/ano? | **JOIN entre três tabelas**, `GROUP BY`, `HAVING`; pelo menos 100 salários válidos por grupo |
| Q3 | A carga introduziu duplicidades, chaves órfãs ou divergências de integração? | **Qualidade de dados**, `LEFT JOIN`, `COUNT DISTINCT`, `CASE WHEN`, nulos e chaves sem par |
| Q4 | Quantas respostas do Brasil temos por modalidade de trabalho e ano, e quantas têm salário válido? | `CASE WHEN`, `UPPER`, `TRIM`, filtro de país e agrupamentos |

Na Q2, `MAX` recupera o único PIB de cada país/ano. Não somamos o indicador econômico repetido por respondente. Na Q4, opções que mudaram entre as edições continuam separadas em “Outras opções”. As consultas são primeiros recortes de conferência e não demonstram causalidade ou representatividade populacional.

## O que validamos

- Contagem de todas as tabelas igual à dos DataFrames de carga.
- Tipos SQL iguais aos tipos definidos no notebook.
- Chaves primárias compostas para não confundir IDs de respostas de edições diferentes.
- `PRAGMA integrity_check = ok` e `foreign_key_check` sem ocorrências.
- Q3 com zero duplicidades, zero países órfãos, zero edições órfãs e zero divergências do merge.
- As mesmas 18.251 respostas sem observação econômica e 395 com chave encontrada, mas PIB ausente.
- Q1 igual ao agrupamento em Pandas, com tolerância apenas para arredondamento de ponto flutuante.
- View igual ao CP1 em todas as respostas, sem perdas nem multiplicação.

O [resumo de validação](../dados/tratados/consultas_sql/resumo_cp2.json), as saídas `q1.csv` a `q4.csv`, a auditoria de carga e os CSVs do modelo estão em `dados/tratados/`.

## Como repetimos a carga

Criamos o esquema em um arquivo temporário novo e carregamos com `sqlite3` e `df.to_sql(..., if_exists='append', dtype=...)`. `append` preserva as restrições criadas pelo DDL. A cada execução, esse banco temporário começa vazio; não acrescentamos novamente as respostas ao banco entregue. Só substituímos `dados/projeto.db` após as verificações e as quatro consultas. Isso mantém o banco anterior caso a execução falhe antes da publicação.

O notebook 02 é independente das variáveis do 01; ele lê os arquivos tratados em um kernel novo. O script `scripts/executar_notebook.py` executa os dois em sequência, com um kernel separado para cada um.

Referências de implementação: [DataFrame.to_sql — Pandas](https://pandas.pydata.org/pandas-docs/version/2.3/reference/api/pandas.DataFrame.to_sql.html) e [chaves estrangeiras — SQLite](https://www.sqlite.org/foreignkeys.html).

## Escopo da entrega

Esta é a versão parcial exigida no CP2: quatro consultas e banco funcional. O projeto final ainda pede oito ou mais consultas, incluindo CTE e função de janela, além da EDA e das visualizações. A amostra continua voluntária e os salários são autodeclarados. Salário em USD e PIB PPC em dólar internacional têm unidades diferentes e não são divididos diretamente nestas consultas.

**Prazo do CP2 no AVA: 06/12/2026, às 23h59, horário de Brasília.** O entregável é o link do repositório atualizado.
