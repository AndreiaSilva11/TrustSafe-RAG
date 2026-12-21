# Relatório Técnico — Semana 3 e Tarefa 2A

## Semana 3 — Métricas, Verificação e Documentação

Na Semana 3, foi desenvolvida uma etapa inicial de avaliação dos classificadores de consultas sintéticas relacionadas à saúde mental, com foco na organização das métricas e na verificação do comportamento dos modelos.

### 1.1 Métricas implementadas

O módulo `src/avaliacao.py` foi utilizado para organizar a avaliação dos modelos, incluindo:

- Matriz de confusão 3 × 3;
- Precisão, recall e F1-score por classe;
- Macro-F1;
- Balanced Accuracy;
- Identificação de erros prioritários, considerando previsões da classe de maior risco como menor risco;
- Registro das previsões para análise posterior.

### 1.2 Experimento demonstrativo

Foi utilizado um pequeno conjunto demonstrativo, com seis identificadores de teste (T001 a T006).

Os resultados registrados nesse experimento foram:

| Métrica | Resultado |
|---|---:|
| Macro-F1 | 0,6556 |
| Balanced Accuracy | 0,6667 |
| Erros prioritários C → A | 1 |

Matriz de confusão registrada:

| Classe real / prevista | A | B | C |
|---|---:|---:|---:|
| A | 1 | 1 | 0 |
| B | 0 | 2 | 0 |
| C | 1 | 0 | 1 |

Esses resultados pertencem ao experimento demonstrativo da Semana 3 e não devem ser interpretados como validação clínica ou desempenho definitivo do sistema.

### 1.3 Testes e dificuldades

Foram desenvolvidos sete testes iniciais em `tests/test_2a.py`.

Também foram trabalhados os seguintes aspectos:

- Organização dos diretórios e caminhos dos arquivos;
- Separação entre dados sintéticos demonstrativos e bases ainda não revisadas;
- Organização das dependências do projeto;
- Necessidade de revisão humana e autorização adequada antes de qualquer utilização de dados reais.

## 2. Tarefa 2A — Split reproduzível e auditoria de procedência

A Tarefa 2A teve como objetivo estabelecer uma estrutura reproduzível para avaliação dos classificadores, considerando a separação por grupos e a necessidade de auditoria da procedência dos dados.

### 2.1 Implementação do split

Foi criado o módulo `src/split_2a.py`, com implementação de divisão dos dados utilizando `StratifiedGroupKFold`.

A configuração adotada no experimento demonstrativo utiliza:

- Três folds;
- Embaralhamento dos dados;
- Semente aleatória fixa (`seed = 42`);
- Estratificação das classes;
- Separação por grupos, evitando que registros do mesmo grupo apareçam simultaneamente no treino e no teste.

O módulo também verifica a ausência de sobreposição de identificadores e grupos entre os conjuntos de treino e teste.

### 2.2 Prevenção de vazamento de dados

A avaliação utiliza um pipeline com TF-IDF e Logistic Regression.

O ajuste do TF-IDF ocorre somente com os dados de treinamento de cada fold. Dessa forma, o vocabulário e os parâmetros de transformação não são ajustados utilizando informações do conjunto de teste.

Essa organização busca reduzir o risco de vazamento de dados durante a avaliação.

### 2.3 Auditoria de procedência

Foi realizada uma análise da base registrada em `docs/auditoria_escopo_v06.csv`, contendo 180 registros distribuídos em três classes:

| Classe | Quantidade |
|---|---:|
| Baixo | 60 |
| Moderado | 60 |
| Alto | 60 |
| **Total** | **180** |

Os registros permanecem com status `PENDENTE`, pois ainda dependem de confirmação de informações de procedência.

Foram considerados campos como:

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

### 2.4 Revisão de pares candidatos

A revisão humana registrada em `docs/revisao_seed_groups_2a (1).csv` contém oito pares analisados:

- Cinco pares classificados como `NAO`;
- Três pares classificados como `SIM`.

Foram identificados dois conjuntos candidatos:

- Q123, Q133 e Q178;
- Q136 e Q146.

Os demais 175 registros ainda não possuem grupos de procedência confirmados.

A similaridade textual, isoladamente, não é suficiente para comprovar uma origem comum. Por esse motivo, não foram atribuídos grupos definitivos aos registros sem evidências adequadas.

### 2.5 Situação da base

A auditoria não alterou os rótulos das consultas.

Como a procedência ainda não está confirmada para todos os registros, não foi estabelecido um split final da base de 180 consultas.

O split implementado e testado nesta etapa utiliza o conjunto demonstrativo não clínico, separado da base pendente de auditoria.

## 3. Testes automatizados e integração contínua

Foram adicionados testes para verificar:

- Carregamento e validação dos dados;
- Separação dos grupos entre treino e teste;
- Ausência de sobreposição de identificadores;
- Reprodutibilidade dos resultados;
- Tratamento de grupos ausentes;
- Identificadores duplicados;
- Distribuição das classes nos folds.

Também foi configurado o GitHub Actions por meio do arquivo `.github/workflows/main.yml`.

O fluxo automatizado instala as dependências do projeto e executa os testes com `pytest`.

Na execução registrada para a branch `tarefa-2a-split-procedencia`, o resultado foi:

- **25 testes aprovados**;
- Nenhuma falha;
- Execução concluída com sucesso.

## 4. Documentação produzida

Durante a Tarefa 2A, foram adicionados os seguintes documentos:

- `docs/protocolo_split_2a.md` — descreve o protocolo de divisão dos dados e os critérios de avaliação;
- `docs/auditoria_procedencia_2a.md` — registra o estado da auditoria e as limitações encontradas;
- `docs/relatorio_tarefa_2a.md` — reúne os resultados técnicos e as atividades desenvolvidas.

Também foram adicionados o módulo de split, os testes correspondentes e a configuração de integração contínua.

## 5. Limitações e cuidados

O projeto permanece como um protótipo técnico de pesquisa, baseado em dados demonstrativos sintéticos para desenvolvimento e avaliação de procedimentos computacionais.

Os resultados não representam validação clínica, diagnóstico, triagem ou recomendação terapêutica.

A base de 180 consultas continua pendente de auditoria de procedência. Antes de sua utilização em experimentos definitivos, será necessária a confirmação das fontes, permissões, informações de coleta e grupos de procedência.

Também permanece necessária a revisão humana adequada, especialmente considerando os riscos associados ao uso de sistemas de inteligência artificial em contextos de saúde mental.

## 6. Conclusão

A Semana 3 permitiu estruturar a avaliação inicial dos classificadores e organizar as métricas utilizadas no projeto.

Na Tarefa 2A, houve avanço na implementação de um procedimento reproduzível de divisão por grupos, na prevenção de vazamento de dados, na documentação da auditoria de procedência e na automatização dos testes.

A aprovação dos 25 testes demonstra que as verificações automatizadas implementadas foram executadas com sucesso. Entretanto, isso não significa que a base pendente esteja validada ou que o sistema esteja apto para utilização clínica.

As próximas etapas devem priorizar a conclusão da auditoria de procedência, a confirmação dos grupos e a revisão humana antes da realização de avaliações definitivas.
