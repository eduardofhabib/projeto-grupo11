# Continuidade, escopo e pendências de entrega

## Evidências consultadas

1. [Disciplina DATA SCIENCE no AVA](https://avagrad.unievangelica.edu.br/course/view.php?id=16237).
2. Projeto Final — 3ª VA, Semana 15: exige manter o mesmo tema/dataset e a estrutura de pastas, com fontes sugeridas por grupo.
3. [Atividade avaliada da Semana 10](https://avagrad.unievangelica.edu.br/mod/assign/view.php?id=2965001): contém `Relatorio_Grupo11_Limpeza_Dados.pdf`, enviado em 14/10/2026, sobre **Stack Overflow Developer Survey 2025**.
4. [Notebook anterior indicado no relatório](https://colab.research.google.com/drive/1-DUp1DaCLsMZTkuLy4cOFMzO_mTXMVgW): foi recuperado para reaproveitar as decisões de limpeza.
5. [Tarefa CP1 da Semana 16](https://avagrad.unievangelica.edu.br/mod/assign/view.php?id=2981381): prazo de **02/12/2026 às 23h59** e entrega do link do repositório.

Os documentos do AVA exigem autenticação. Suas cópias de trabalho não são publicadas neste repositório. A data de coleta das fontes externas é nova; isso não altera os anos observados nem a fonte principal utilizada anteriormente.

## O que foi preservado e ajustado

- Mesma fonte principal e tema: Grupo 11, mercado de trabalho em TI, Survey 2025.
- Reaplicação da remoção de todas as respostas repetidas sem `ResponseId`, tratamento de ausentes, derivados, abreviações de países, linguagens, moedas e regras de outliers do notebook anterior.
- Conferência dos marcos anteriores: 49.191 linhas brutas, 47.344 limpas, 198 colunas e 823 salários sinalizados.
- Correção de um erro de digitação na célula de contagem de experiências do notebook recuperado; o CP1 foi executado novamente em kernel novo.
- Os rótulos especiais de anos de experiência em 2024 foram convertidos antes da aplicação dos limites. O ano foi acrescentado à chave para não confundir identificadores de pessoas de edições diferentes.
- A equivalência exata de todas as perguntas entre edições não é presumida. A EDA futura deve conferir redação, universo de respondentes e respostas possíveis nos schemas/questionários.

## Registros e pontos de entrega

- **Registros de commits:** o histórico contém commits de Eduardo (`eduardofhabib`) e de Nícolas (`nicollinoxx`). O commit de Nícolas é [93a132c](https://github.com/eduardofhabib/projeto-grupo11/commit/93a132cbb01a9f7ab6e9cbe172b78d4f1ab95e94), sem alterações de arquivos. O item da checklist sobre a presença de pelo menos um commit por integrante foi atualizado no README.
- **Composição do grupo:** esta entrega lista os dois nomes e RAs solicitados. O relatório anterior identificava quatro integrantes, e o enunciado determina que mudanças de grupo sejam autorizadas pelo professor. É necessário confirmar a regularização da composição para dois integrantes; o repositório não declara uma autorização não registrada.
- **Envio no AVA:** a tarefa recebe o link do GitHub. A existência do repositório não significa que o envio no AVA foi realizado.

As fontes usadas são as sugeridas expressamente para o Grupo 11. Não foi identificada nem criada evidência de uma aprovação individual do professor. Não foi enviada mensagem ao professor ou a outro integrante.

## Como registrar novas contribuições

1. Abra o repositório com a própria conta do GitHub.
2. Confira um resultado com a fonte e registre sua verificação em um arquivo, por exemplo `docs/revisao_nicolas.md`, indicando o que foi realmente conferido.
3. Envie a alteração com um commit da própria conta. Em um repositório público, também é possível usar fork e pull request.
4. Depois da integração da contribuição, confira a aba **Commits** e atualize o checklist do README.

## Próximos checkpoints

O CP1 foi ampliado para concluir todas as operações de integração do notebook 01. No CP2, acrescentamos `02_etl_sql.ipynb`, `sql/schema.sql`, `sql/consultas.sql` e `dados/projeto.db`, com as primeiras quatro consultas executadas. A documentação do banco e das verificações está em [modelo_sqlite.md](modelo_sqlite.md).

No CP3, concluímos o notebook 02 com oito consultas e conferências SQL × Pandas, e criamos a versão parcial do notebook 03 com cinco hipóteses, primeiras análises, público-alvo, Big Idea e painel de quatro gráficos. Os seis PNGs estão em `figuras/`, e o PDF do CP3 segue o padrão dos anteriores. Os três notebooks foram executados em kernels novos, sem erro. Painel definitivo, antes/depois visual, análise de sensibilidade, resumo executivo e pitch continuam para a entrega final. O prazo do CP2 informado na tarefa é **06/12/2026, às 23h59**. O envio no AVA é separado da publicação do repositório; esta atualização não registra um envio que não foi verificado.


## Situação na entrega final

Os três notebooks e os documentos técnicos foram concluídos. O notebook 03 inclui seis gráficos individuais de cinco tipos, análise por tempo de programação, estratificação por modalidade, sensibilidade aos filtros, antes/depois e painel final. O resumo executivo tem uma página e dois gráficos; há oito slides PDF/PPTX e roteiro com falas e tempo por integrante.

O grupo publicou a apresentação em https://youtu.be/__2wqp0l3gw. Em 09/12/2026, a consulta sem cookies ou login ao player do YouTube confirmou vídeo não listado, status OK e duração de 375 segundos (6min15s). O usuário confirmou que os dois integrantes falam e aparecem em câmera; essa participação é uma confirmação do grupo, não um reconhecimento automático de identidade. O link foi inserido no README, no texto para o AVA, no resumo executivo, nos slides e no documento de entrega de uma página.

O vídeo-base de 6min10s é preservado como material de ensaio. O histórico ainda requer contribuição efetiva de Nícolas: o commit existente não altera arquivos. Não foi produzido commit ou revisão fictícia em seu nome. O envio no AVA é separado da publicação no GitHub.
