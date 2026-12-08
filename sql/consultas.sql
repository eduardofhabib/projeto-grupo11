-- CP3 · Grupo 11 — oito consultas, executadas no notebook 02.
-- Banco: dados/projeto.db. Os salários são USD/ano; PIB PPC é dólar internacional corrente.
-- As consultas não dividem salário em USD por PIB PPC, pois as unidades são diferentes.
-- Cada bloco identificado por "consulta: Qn" contém uma consulta SELECT independente.

-- consulta: Q1
-- Pergunta: quantas respostas e salários observados carregamos em cada edição?
-- Contamos os salários limpos sem preencher ausentes; a média usa apenas valores observados.
-- Conferimos todos os números deste resultado com o mesmo cálculo em Pandas no notebook.
SELECT
    survey_year,
    COUNT(*) AS respostas,
    COUNT(salario_anual_usd_original) AS salarios_originais_informados,
    COUNT(salario_anual_usd_limpo) AS salarios_validos,
    SUM(salario_sinalizado) AS salarios_sinalizados,
    AVG(salario_anual_usd_limpo) AS media_salario_anual_usd
FROM fato_resposta
GROUP BY survey_year
ORDER BY survey_year;

-- consulta: Q2
-- Pergunta: como consultar respostas, país e contexto econômico juntos, sem multiplicar pessoas?
-- JOIN explícito entre TRÊS tabelas: fato_resposta, dim_pais e pib_pais_ano.
-- Usamos LEFT para preservar respostas de economias sem PIB; país ausente não entra neste
-- quadro por país, mas continua na tabela fato e é contado na consulta de qualidade Q3.
-- Exibimos países com pelo menos 100 salários válidos em cada edição, sem extrapolar a amostra.
-- MAX do PIB recupera o único valor do país/ano; não somamos PIB repetido por respondente.
SELECT
    r.survey_year,
    r.country_code,
    d.nome_pais,
    COUNT(*) AS respostas,
    COUNT(r.salario_anual_usd_limpo) AS salarios_validos,
    ROUND(AVG(r.salario_anual_usd_limpo), 2) AS media_salario_anual_usd,
    MAX(p.pib_per_capita_ppc_int_dolar) AS pib_per_capita_ppc_int_dolar
FROM fato_resposta AS r
JOIN dim_pais AS d ON d.country_code = r.country_code
LEFT JOIN pib_pais_ano AS p
    ON p.country_code = r.country_code AND p.survey_year = r.survey_year
GROUP BY r.survey_year, r.country_code, d.nome_pais
HAVING COUNT(r.salario_anual_usd_limpo) >= 100
ORDER BY r.survey_year, salarios_validos DESC, r.country_code;

-- consulta: Q3
-- Pergunta: a carga introduziu duplicidades, chaves órfãs ou perdas de correspondência?
-- As quatro primeiras verificações de erro devem ser zero: duplicatas, país órfão,
-- edição órfã e diferença entre o merge do CP1 e o SQL.
-- País ausente, economia sem observação de PIB e PIB não publicado são lacunas conhecidas.
-- Não tratamos essas lacunas esperadas como falha de integridade referencial.
SELECT
    r.survey_year,
    COUNT(*) AS respostas,
    COUNT(*) - COUNT(DISTINCT r.response_id) AS respostas_duplicadas,
    SUM(CASE WHEN r.country_code IS NOT NULL AND d.country_code IS NULL THEN 1 ELSE 0 END) AS pais_orfao,
    SUM(CASE WHEN e.survey_year IS NULL THEN 1 ELSE 0 END) AS edicao_orfa,
    SUM(CASE WHEN r.status_merge_cp1 <>
        CASE WHEN p.survey_year IS NULL THEN 'left_only' ELSE 'both' END
        THEN 1 ELSE 0 END) AS divergencias_merge_cp1_sql,
    SUM(CASE WHEN r.country_code IS NULL THEN 1 ELSE 0 END) AS sem_codigo_pais,
    SUM(CASE WHEN p.survey_year IS NULL THEN 1 ELSE 0 END) AS sem_observacao_pib,
    SUM(CASE WHEN p.survey_year IS NOT NULL AND p.pib_per_capita_ppc_int_dolar IS NULL
        THEN 1 ELSE 0 END) AS chave_encontrada_pib_ausente,
    SUM(CASE WHEN r.salario_anual_usd_limpo IS NULL THEN 1 ELSE 0 END) AS salario_limpo_ausente
FROM fato_resposta AS r
LEFT JOIN dim_edicao AS e ON e.survey_year = r.survey_year
LEFT JOIN dim_pais AS d ON d.country_code = r.country_code
LEFT JOIN pib_pais_ano AS p
    ON p.country_code = r.country_code AND p.survey_year = r.survey_year
GROUP BY r.survey_year
ORDER BY r.survey_year;

-- consulta: Q4
-- Pergunta: quantas respostas do Brasil temos por ano e modalidade de trabalho, e quantas
-- informaram salário válido? Este é um primeiro recorte; não prova efeito causal do trabalho remoto.
-- Padronizamos texto com UPPER/TRIM e criamos grupos com CASE WHEN.
-- Opções que mudaram entre edições continuam separadas em "Outras opções";
-- não presumimos que rótulos novos de 2025 sejam equivalentes aos de 2024.
SELECT
    survey_year,
    CASE
        WHEN modalidade_trabalho IS NULL OR TRIM(modalidade_trabalho) = '' THEN 'Não informado'
        WHEN UPPER(TRIM(modalidade_trabalho)) = 'REMOTE' THEN 'Remoto'
        WHEN UPPER(TRIM(modalidade_trabalho)) LIKE 'HYBRID%' THEN 'Híbrido'
        WHEN UPPER(TRIM(modalidade_trabalho)) = 'IN-PERSON' THEN 'Presencial'
        ELSE 'Outras opções'
    END AS modalidade_agrupada,
    COUNT(*) AS respostas,
    COUNT(salario_anual_usd_limpo) AS salarios_validos,
    ROUND(AVG(salario_anual_usd_limpo), 2) AS media_salario_anual_usd
FROM fato_resposta
WHERE country_code = 'BRA'
GROUP BY survey_year, modalidade_agrupada
ORDER BY survey_year, respostas DESC, modalidade_agrupada;

-- consulta: Q5
-- Pergunta: como a mediana salarial observada no Brasil varia entre as edições?
-- CTE e janelas ordenam salários; AVG dos dois postos centrais calcula também a mediana par.
-- O ano representa a edição, não o acompanhamento das mesmas pessoas; sem ajuste de inflação.
WITH ordenados AS (
    SELECT survey_year, salario_anual_usd_limpo,
        ROW_NUMBER() OVER (PARTITION BY survey_year ORDER BY salario_anual_usd_limpo, response_id) AS posicao,
        COUNT(*) OVER (PARTITION BY survey_year) AS n
    FROM vw_survey_integrado
    WHERE country_code = 'BRA' AND salario_anual_usd_limpo IS NOT NULL
)
SELECT survey_year, MAX(n) AS salarios_validos,
    AVG(salario_anual_usd_limpo) AS mediana_salario_anual_usd
FROM ordenados
WHERE posicao IN ((n + 1) / 2, (n + 2) / 2)
GROUP BY survey_year
ORDER BY survey_year;

-- consulta: Q6
-- Pergunta: quais países têm as maiores médias declaradas em cada edição?
-- HAVING exige pelo menos 100 salários. RANK preserva empates de média sem arredondamento.
-- Ranking da amostra, sujeito à composição dos respondentes e aos valores extremos restantes.
WITH paises AS (
    SELECT survey_year, country_code, nome_pais, COUNT(*) AS salarios_validos,
        AVG(salario_anual_usd_limpo) AS media_salario_anual_usd
    FROM vw_survey_integrado
    WHERE country_code IS NOT NULL AND salario_anual_usd_limpo IS NOT NULL
    GROUP BY survey_year, country_code, nome_pais
    HAVING COUNT(*) >= 100
)
SELECT *, RANK() OVER (PARTITION BY survey_year ORDER BY media_salario_anual_usd DESC) AS posicao_media
FROM paises
ORDER BY survey_year, posicao_media, country_code;

-- consulta: Q7
-- Pergunta: quanto mudou a média nominal dos países com ao menos 100 salários NOS DOIS anos?
-- CTE retém o mesmo conjunto de países; LAG busca a edição anterior de cada país.
-- Uma variação entre cortes transversais não mede aumento salarial individual nem ganho real.
WITH anual AS (
    SELECT survey_year, country_code, AVG(salario_anual_usd_limpo) AS media_salario_anual_usd,
        COUNT(*) AS salarios_validos
    FROM vw_survey_integrado
    WHERE country_code IS NOT NULL AND salario_anual_usd_limpo IS NOT NULL
    GROUP BY survey_year, country_code
    HAVING COUNT(*) >= 100
), comparaveis AS (
    SELECT country_code FROM anual GROUP BY country_code HAVING COUNT(*) = 2
), anterior AS (
    SELECT a.*, LAG(a.media_salario_anual_usd) OVER (
        PARTITION BY a.country_code ORDER BY a.survey_year) AS media_anterior_usd
    FROM anual AS a JOIN comparaveis AS c ON c.country_code = a.country_code
)
SELECT *, 100.0 * (media_salario_anual_usd / media_anterior_usd - 1) AS variacao_nominal_pct
FROM anterior
ORDER BY country_code, survey_year;

-- consulta: Q8
-- Pergunta: quais linguagens se associam às maiores medianas no Brasil em 2025 (n >= 30)?
-- CTE recursiva separa respostas múltiplas; TRIM limpa tokens; DISTINCT evita repetição por pessoa.
-- Um respondente pode pertencer a várias linguagens. As contagens não são somáveis entre grupos.
-- Associação não equivale a remuneração causada pela linguagem; sem controle de experiência/cargo.
WITH RECURSIVE tokens(response_id, salario, linguagem, restante) AS (
    SELECT response_id, salario_anual_usd_limpo, '', linguagens || ';'
    FROM vw_survey_integrado
    WHERE country_code = 'BRA' AND survey_year = 2025
        AND salario_anual_usd_limpo IS NOT NULL AND linguagens IS NOT NULL
    UNION ALL
    SELECT response_id, salario, TRIM(SUBSTR(restante, 1, INSTR(restante, ';') - 1)),
        SUBSTR(restante, INSTR(restante, ';') + 1)
    FROM tokens WHERE restante <> ''
), unicos AS (
    SELECT DISTINCT response_id, salario, linguagem FROM tokens WHERE linguagem <> ''
), ordenados AS (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY linguagem ORDER BY salario, response_id) AS posicao,
        COUNT(*) OVER (PARTITION BY linguagem) AS n
    FROM unicos
)
SELECT linguagem, MAX(n) AS salarios_validos,
    AVG(salario) AS mediana_salario_anual_usd
FROM ordenados
WHERE posicao IN ((n + 1) / 2, (n + 2) / 2)
GROUP BY linguagem
HAVING MAX(n) >= 30
ORDER BY mediana_salario_anual_usd DESC, linguagem;
