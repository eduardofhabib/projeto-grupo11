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

**Load do CP1:** bases tratadas e auditorias são gravadas em `dados/tratados/`. SQLite pertence ao CP2. Nenhum resultado econômico ou salarial é inventado para preencher lacunas.
