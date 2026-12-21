# Protocolo de Split Reproduzível — Tarefa 2A

## 1. Objetivo

Este protocolo documenta o procedimento de divisão reproduzível dos dados demonstrativos, preservando a integridade dos grupos e reduzindo riscos de vazamento de informação.

A implementação é exclusivamente experimental e não representa uma divisão definitiva da base de 180 consultas pendentes.

## 2. Contrato dos dados

O conjunto demonstrativo utilizado está em:

`data/demo/consultas_demo_nao_clinicas.csv`

As colunas obrigatórias são:

- `id`: identificador único do registro;
- `consulta`: texto da consulta demonstrativa;
- `risco`: classe atribuída ao exemplo;
- `grupo`: identificador do grupo ao qual o registro pertence.

As classes esperadas são `baixo`, `moderado` e `alto`.

Os identificadores devem ser únicos e os campos obrigatórios não podem apresentar valores ausentes. A identificação dos grupos deve ter justificativa e procedência documentadas.

## 3. Configuração de reprodutibilidade

A implementação utiliza `StratifiedGroupKFold`, com os seguintes parâmetros:

- Número de folds: 3;
- Embaralhamento: habilitado;
- Semente aleatória: 42;
- Constante utilizada: `SEED_PADRAO = 42`.

Com os mesmos dados, a mesma versão do código e o mesmo ambiente, a semente permite reproduzir as divisões.

## 4. Integridade dos grupos

Os registros de um mesmo grupo devem permanecer na mesma partição.

A implementação verifica:

- ausência de IDs compartilhados entre treino e teste;
- ausência de grupos compartilhados entre treino e teste;
- existência de grupos suficientes para cada classe.

A integridade dos grupos tem prioridade. Não se deve separar registros de um mesmo grupo apenas para obter proporções idênticas entre as classes.

## 5. Estratificação e possíveis conflitos

O `StratifiedGroupKFold` tenta preservar a distribuição das classes entre os folds, respeitando a separação dos grupos.

Esses dois objetivos podem entrar em conflito. Por isso, não há garantia de proporções perfeitamente iguais em todas as partições.

Eventuais diferenças na distribuição das classes devem ser registradas e analisadas. Caso não existam grupos suficientes por classe, a implementação interrompe a execução com erro.

## 6. Prevenção de vazamento de dados

A transformação TF-IDF e o classificador são organizados em um `Pipeline`.

O ajuste é realizado exclusivamente com os dados de treinamento:

`modelo.fit(treino["consulta"], treino["risco"])`

O conjunto de teste é utilizado somente para gerar previsões e calcular as métricas.

Esse procedimento evita que o vocabulário e os pesos do TF-IDF sejam aprendidos a partir dos textos de teste.

## 7. Avaliação

A métrica utilizada na implementação é a acurácia balanceada (`balanced_accuracy`).

Os resultados devem ser interpretados considerando:

- o tamanho reduzido do conjunto demonstrativo;
- a natureza sintética dos exemplos;
- a distribuição das classes em cada fold;
- as limitações de generalização.

Os resultados não representam validação clínica nem autorizam decisões sobre pessoas.

## 8. Cuidados com a base pendente de 180 registros

A base registrada em `docs/auditoria_escopo_v06.csv` permanece pendente de revisão.

Nesta etapa:

- nenhum rótulo foi alterado;
- nenhum split definitivo foi estabelecido;
- os grupos ainda não confirmados não devem ser considerados independentes;
- a similaridade textual, isoladamente, não comprova pertencimento ao mesmo grupo.

Os campos de procedência que precisam ser confirmados incluem:

- `source_id`;
- `source_title`;
- `source_url`;
- `source_version`;
- `source_published_at`;
- `collected_at`;
- `collection_method`;
- `license_or_permission`;
- `source_hash`;
- `provenance_responsible`;
- `seed_group`.

A ausência dessas informações deve ser documentada antes de qualquer divisão definitiva.

## 9. Referência metodológica

A discussão sobre avaliação de modelos, transparência e riscos metodológicos considera a literatura de Kapoor e Narayanan (2023).

A aplicação ao projeto deve manter explícitas as limitações dos dados e evitar interpretações que ultrapassem o escopo experimental.

## 10. Salvaguardas de uso

Este protocolo não autoriza:

- diagnóstico ou triagem clínica;
- decisões automatizadas sobre pessoas;
- uso da base pendente como conjunto final de treinamento ou teste;
- atribuição automática de grupos sem evidência de procedência;
- alteração dos rótulos durante a auditoria.

Qualquer avanço para uma divisão definitiva depende de revisão humana, confirmação da procedência e documentação das decisões.
