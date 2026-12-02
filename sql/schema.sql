-- CP2 · Grupo 11 — estrutura do banco de mercado de trabalho em TI.
-- A carga ocorre em um banco temporário novo; não apagamos as tabelas do banco entregue.
-- Os CSVs tratados continuam sendo nossa fonte para reconstruir o SQLite.
PRAGMA foreign_keys = ON;

CREATE TABLE dim_edicao (
    survey_year INTEGER PRIMARY KEY CHECK (survey_year IN (2024, 2025)),
    pesquisa TEXT NOT NULL,
    publicador TEXT NOT NULL,
    arquivo_bruto TEXT NOT NULL,
    url TEXT NOT NULL,
    coletado_em TEXT NOT NULL
);

CREATE TABLE dim_pais (
    country_code TEXT NOT NULL PRIMARY KEY CHECK (length(country_code) = 3),
    nome_pais TEXT NOT NULL,
    regiao_banco_mundial TEXT,
    publicado_banco_mundial INTEGER NOT NULL CHECK (publicado_banco_mundial IN (0, 1))
);

CREATE TABLE pib_pais_ano (
    country_code TEXT NOT NULL REFERENCES dim_pais(country_code),
    survey_year INTEGER NOT NULL REFERENCES dim_edicao(survey_year),
    pib_per_capita_ppc_int_dolar REAL CHECK (pib_per_capita_ppc_int_dolar > 0),
    PRIMARY KEY (country_code, survey_year)
);

CREATE TABLE fato_resposta (
    survey_year INTEGER NOT NULL REFERENCES dim_edicao(survey_year),
    response_id INTEGER NOT NULL CHECK (response_id > 0),
    country_code TEXT REFERENCES dim_pais(country_code),
    pais_declarado TEXT,
    atividade TEXT,
    faixa_idade TEXT,
    idade_aproximada REAL,
    escolaridade TEXT,
    emprego TEXT,
    atuacao_profissional TEXT,
    modalidade_trabalho TEXT,
    anos_codigo_original TEXT,
    anos_codigo_limpo REAL CHECK (anos_codigo_limpo BETWEEN 0 AND 50),
    experiencia_original REAL,
    experiencia_limpa REAL CHECK (experiencia_limpa BETWEEN 0 AND 50),
    salario_anual_usd_original REAL,
    salario_anual_usd_limpo REAL CHECK (salario_anual_usd_limpo >= 1000),
    salario_sinalizado INTEGER NOT NULL CHECK (salario_sinalizado IN (0, 1)),
    moeda_declarada TEXT,
    satisfacao REAL,
    linguagens TEXT,
    n_linguagens INTEGER CHECK (n_linguagens >= 1),
    resposta_ia TEXT,
    usa_ia INTEGER CHECK (usa_ia IN (0, 1)),
    remoto INTEGER CHECK (remoto IN (0, 1)),
    faixa_experiencia TEXT,
    faixa_salarial TEXT,
    salario_mensal_usd REAL,
    status_merge_cp1 TEXT NOT NULL CHECK (status_merge_cp1 IN ('both', 'left_only')),
    situacao_integracao TEXT NOT NULL,
    PRIMARY KEY (survey_year, response_id)
);

CREATE TABLE dicionario_campos (
    survey_year INTEGER NOT NULL REFERENCES dim_edicao(survey_year),
    campo TEXT NOT NULL,
    pergunta_original TEXT,
    PRIMARY KEY (survey_year, campo)
);

CREATE INDEX idx_resposta_pais_ano ON fato_resposta(country_code, survey_year);

-- A view refaz a integração preservando todas as respostas, incluindo país ausente e Taiwan.
-- Não criamos uma FK de respostas para PIB: há economias/anos sem observação nessa fonte.
-- Encontrar o país/ano e encontrar um valor de PIB são situações diferentes.
CREATE VIEW vw_survey_integrado AS
SELECT
    r.*,
    e.pesquisa,
    d.nome_pais,
    d.regiao_banco_mundial,
    d.publicado_banco_mundial,
    p.pib_per_capita_ppc_int_dolar,
    CASE WHEN p.survey_year IS NULL THEN 'left_only' ELSE 'both' END AS status_merge_sql
FROM fato_resposta AS r
JOIN dim_edicao AS e ON e.survey_year = r.survey_year
LEFT JOIN dim_pais AS d ON d.country_code = r.country_code
LEFT JOIN pib_pais_ano AS p
    ON p.country_code = r.country_code AND p.survey_year = r.survey_year;
