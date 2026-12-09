# Fluxo de extração, transformação e integração

```mermaid
flowchart TD
    A[Survey 2025 · CSV original] --> B[Reaplicar limpeza do Grupo 11]
    C[Survey 2024 · CSV original] --> D[Limpar tipos, ausentes e duplicidades]
    B --> E[Selecionar campos comuns e acrescentar ano]
    D --> E
    E --> F[concat · 112.160 respostas]
    G[Banco Mundial · JSON de países] --> H[Excluir agregados e preparar códigos]
    I[Banco Mundial · JSON de PIB PPC 2024–2025] --> J[Dimensão país e ano · 434 linhas]
    H --> J
    H --> K[Normalizar nomes e aplicar aliases explícitos]
    F --> K
    K --> L[left merge por país e ano]
    J --> L
    L --> M[indicator=True · validate=many_to_one]
    M --> N[112.160 respostas preservadas]
    M --> O[18.251 sem correspondência de chave]
    M --> P[395 com chave, mas sem PIB publicado]
    N --> Q[CSVs tratados e auditorias]
    O --> Q
    P --> Q
    R[Schemas CSV de 2024 e 2025] --> S[join por índice com inventário de colunas]
    S --> Q
    J --> T[inner auxiliar e outer de chaves distintas]
    K --> T
    T --> Q
```

**Extract:** as fontes oficiais são baixadas com URLs registradas e os CSVs grandes são comprimidos sem perda. O manifesto guarda SHA-256 do original e do arquivo armazenado.

**Transform:** a limpeza de 2025 reproduz o trabalho anterior; 2024 recebe regras compatíveis. A concatenação mantém o ano na chave do respondente. O país declarado é ligado ao código econômico por correspondência normalizada e aliases explícitos; não há fuzzy matching.

**Load do CP1:** bases tratadas e auditorias são gravadas em `dados/tratados/`. Nenhum resultado econômico ou salarial é inventado para preencher lacunas.

## Continuação no CP2

```mermaid
flowchart LR
    A[CSVs tratados e schemas] --> B[Preparar cinco tabelas relacionais]
    B --> C[CREATE TABLE com tipos e chaves]
    C --> D[sqlite3 e df.to_sql]
    D --> E[SQLite temporário]
    E --> F[Oito consultas comentadas]
    F --> G[Integridade, chaves e SQL x Pandas]
    G --> H[dados/projeto.db]
    G --> I[CSVs de resultados e auditorias]
```

O notebook 02 lê os dados do 01 em kernel independente. A carga recria o banco em um arquivo temporário, valida as contagens, as chaves e a equivalência com o CP1, e publica o banco final após as consultas. O esquema relacional está em [modelo_sqlite.md](modelo_sqlite.md).


## Entrega final: da VIEW à recomendação

```mermaid
flowchart LR
    A[dados/projeto.db] --> B[vw_survey_integrado]
    B --> C[03: cinco perguntas e hipóteses]
    C --> D[EDA uni, bi, multivariada e sensibilidade]
    D --> E[Seis gráficos de cinco tipos]
    E --> F[Antes/depois e painel final]
    F --> G[Resumo executivo e oito slides]
    G --> H[Roteiro e vídeo-base de 6min10s]
    H --> I[Gravação REAL dos dois integrantes]
    I --> J[Publicar e testar link sem login]
    J --> K[README e campo de texto do AVA]
```

O diagrama exportado está em [PDF](diagrama_fluxo.pdf) e [PNG](diagrama_fluxo.png). O notebook 03 consulta a VIEW em modo somente leitura, deriva agrupamentos em memória e salva estatísticas, PNGs e auditoria. Os documentos são gerados por `scripts/gerar_entrega_final.py`. O vídeo-base é apoio sem narração; sua existência não confirma a gravação ou a publicação do pitch real.
