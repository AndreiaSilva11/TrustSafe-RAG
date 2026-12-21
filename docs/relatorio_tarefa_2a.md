# Relatório Técnico — Tarefa 2A

## Split Reproduzível, Auditoria de Procedência e Testes Automatizados

### 1. Objetivo

A Tarefa 2A teve como objetivo implementar uma estratégia reproduzível de divisão dos dados, respeitando os grupos de procedência, reduzir o risco de vazamento de informações entre treino e teste e ampliar as verificações automatizadas do projeto TrustSafe-RAG.

A etapa também contemplou a documentação do protocolo experimental e a configuração de integração contínua com GitHub Actions.

### 2. Implementação

Foi criado o módulo `src/split_2a.py`, com as seguintes funcionalidades:

- Carregamento e validação do conjunto de dados demonstrativo;
- Divisão estratificada por grupos com `StratifiedGroupKFold`;
- Utilização da seed padrão 42;
- Verificação de que os grupos não se repetem entre treino e teste;
- Verificação de que os IDs não se repetem entre as partições;
- Registro da distribuição das classes em cada partição;
- Avaliação com TF-IDF e Regressão Logística;
- Ajuste do TF-IDF exclusivamente nos dados de treino, por meio de Pipeline;
- Cálculo da Balanced Accuracy para avaliação demonstrativa.

### 3. Dados utilizados

A implementação e os testes da Tarefa 2A utilizam exclusivamente o conjunto demonstrativo artificial:

`data/demo/consultas_demo_nao_clinicas.csv`

O conjunto contém 18 registros, distribuídos em três classes (`baixo`, `moderado` e `alto`), com seis registros por classe e nove grupos.

Os dados são destinados exclusivamente à demonstração técnica. Não representam dados clínicos e não devem ser utilizados para diagnóstico ou tomada de decisão em saúde.

### 4. Estratégia de divisão dos dados

Foi implementada a estratégia `StratifiedGroupKFold`, configurada com três partições e seed 42.

A estratégia busca preservar a distribuição das classes e, simultaneamente, impedir que registros pertencentes ao mesmo grupo apareçam nas partições de treino e teste.

A implementação registra, para cada fold:

- Número do fold;
- Seed utilizada;
- Distribuição das classes no treino;
- Distribuição das classes no teste;
- IDs dos registros de treino e teste;
- Grupos presentes em cada partição;
- Resultado da avaliação.

A reprodutibilidade é verificada por testes automatizados.

### 5. Auditoria de procedência

A documentação da auditoria foi organizada nos arquivos:

- `docs/protocolo_split_2a.md`;
- `docs/auditoria_procedencia_2a.md`.

A base de auditoria possui 180 registros, distribuídos igualmente entre as três classes, com 60 registros por classe.

Entretanto, os registros permanecem com status de revisão pendente. A análise de pares semelhantes identificou candidatos a agrupamento, mas a similaridade textual, isoladamente, não comprova procedência comum.

Portanto, não foi considerada concluída a atribuição de grupos de procedência para toda a base. A utilização dessa base em experimentos definitivos permanece condicionada à revisão humana e à confirmação das informações de procedência.

### 6. Testes automatizados

Foram implementados testes para verificar:

1. Carregamento dos dados demonstrativos;
2. Separação dos grupos entre treino e teste;
3. Ausência de interseção de IDs;
4. Reprodutibilidade da divisão;
5. Tratamento de grupos ausentes;
6. Tratamento de IDs duplicados;
7. Distribuição das classes por fold.

Os testes da Tarefa 2A foram integrados aos testes das etapas anteriores do projeto.

### 7. Integração contínua com GitHub Actions

Foi criado o workflow `.github/workflows/main.yml` para automatizar a execução dos testes.

O workflow é acionado em operações de `push` nas branches `main` e `tarefa-2a-split-procedencia`, além de Pull Requests direcionados à branch `main`.

O ambiente de execução utiliza Python 3.11, instala as dependências do projeto e executa:

`python -m pytest -v`

Na execução registrada para a Tarefa 2A, foram obtidos os seguintes resultados:

- 25 testes coletados;
- 25 testes aprovados;
- Nenhuma falha;
- Tempo de execução dos testes: 1,25 segundo.

A execução do GitHub Actions foi concluída com status `Success`.

### 8. Limitações e próximos passos

Apesar da aprovação dos testes automatizados, os resultados demonstram apenas o funcionamento técnico da implementação no conjunto artificial.

As próximas etapas incluem:

- Continuar a revisão humana da base de 180 registros;
- Confirmar as informações de procedência;
- Completar a atribuição dos grupos de procedência;
- Reavaliar a estratégia de divisão quando a base estiver devidamente revisada;
- Manter a documentação e os testes atualizados.

A utilização de dados reais e qualquer aplicação relacionada à saúde mental dependem de revisão, autorização e supervisão humana apropriadas.

### 9. Conclusão

A Tarefa 2A ampliou a estrutura experimental do TrustSafe-RAG com uma estratégia de divisão reproduzível e estratificada por grupos, verificações contra vazamento entre partições, documentação de procedência e integração contínua.

A aprovação dos 25 testes confirma o funcionamento das verificações automatizadas implementadas. Entretanto, a base principal permanece pendente de revisão de procedência, não sendo considerada liberada para experimentos definitivos.

Os resultados desta etapa são demonstrativos e não representam validação clínica do sistema.
