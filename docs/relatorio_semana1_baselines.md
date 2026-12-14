# Relatório da Semana 1 — Implementação de Baselines

**Projeto:** TrustSafe-RAG  
**Etapa:** Artigo 1 — Tarefa 2A  
**Período:** 14 a 20 de dezembro de 2026

## 1. Objetivo

A primeira semana teve como objetivo preparar um ambiente experimental controlado para implementar e testar classificadores demonstrativos de texto. A atividade busca estabelecer modelos de referência (*baselines*) que permitam observar o funcionamento de diferentes abordagens de classificação, utilizando exclusivamente dados sintéticos e não clínicos.

Também foram definidos mecanismos para restringir o treinamento ao conjunto de demonstração, evitando o uso indevido da base de consultas relacionadas à saúde mental que ainda depende de revisão humana.

## 2. Preparação do conjunto de dados

Foi criado o arquivo `tests/fixtures/dados_demo.csv`, contendo 30 mensagens sintéticas e não clínicas.

O conjunto foi organizado em três categorias neutras:

- **Categoria A:** jardinagem;
- **Categoria B:** culinária;
- **Categoria C:** organização doméstica.

Cada categoria contém 10 mensagens, distribuídas em cinco grupos de paráfrases, com duas mensagens por grupo.

O arquivo possui as seguintes colunas:

| Coluna | Descrição |
|---|---|
| `id` | Identificador único da mensagem |
| `text` | Texto utilizado na demonstração |
| `label` | Categoria atribuída à mensagem |
| `seed_group` | Identificador do grupo de paráfrases |

A organização permite trabalhar com exemplos semelhantes sem utilizar identificadores ou metadados como características de entrada dos classificadores.

## 3. Implementação dos classificadores

Foi criado o módulo `src/baselines.py`, responsável por carregar os dados demonstrativos, validar sua origem e implementar três modelos de referência.

### E0 — DummyClassifier

Foi utilizado o `DummyClassifier`, com estratégia `most_frequent`, como modelo de referência simples. Esse classificador realiza previsões considerando a classe mais frequente no conjunto de treinamento.

### E1 — TF-IDF + Regressão Logística

Foi implementado um pipeline composto por `TfidfVectorizer` e `LogisticRegression`.

O TF-IDF transforma os textos em representações numéricas, enquanto a regressão logística realiza a classificação.

### E2 — TF-IDF + SVM linear

Foi implementado um pipeline composto por `TfidfVectorizer` e `LinearSVC`.

Essa abordagem utiliza a representação vetorial dos textos para realizar a classificação por meio de uma máquina de vetores de suporte linear.

Os três classificadores utilizam a semente aleatória padrão 42. Os parâmetros principais dos modelos foram explicitados no código para facilitar a reprodução dos experimentos.

## 4. Controle de origem dos dados

Foi implementada uma validação para permitir o treinamento exclusivamente com o arquivo:

`tests/fixtures/dados_demo.csv`

O módulo utiliza a configuração `DEMO_ONLY=True` e verifica o caminho do arquivo antes de carregar os dados.

Também foi realizado um teste de bloqueio utilizando o arquivo de consultas de saúde mental `data/raw/consultas_mental_v04.csv`.

A tentativa foi bloqueada pelo mecanismo de validação, impedindo que essa base fosse utilizada no treinamento demonstrativo.

Essa restrição é importante porque os registros relacionados à saúde mental ainda dependem de revisão humana e não devem ser utilizados para treinamento ou avaliação dos classificadores nesta etapa.

## 5. Registro do ambiente experimental

Foram verificadas e registradas as versões das principais ferramentas utilizadas:

| Ferramenta | Versão |
|---|---|
| Python | 3.13.18 |
| scikit-learn | 1.6.1 |
| pandas | 2.2.3 |
| NumPy | 2.4.6 |

O registro dessas informações contribui para a rastreabilidade e a reprodução dos experimentos.

## 6. Testes automatizados

Foi criado o arquivo `tests/test_baselines.py`, contendo oito testes específicos para verificar:

- Ativação da configuração `DEMO_ONLY`;
- Quantidade de 30 registros;
- Distribuição equilibrada entre as categorias;
- Unicidade dos identificadores;
- Existência dos grupos de paráfrases;
- Implementação dos três classificadores;
- Treinamento e geração de previsões;
- Bloqueio da base de consultas de saúde mental.

Após a implementação, foram executados os testes específicos e a suíte completa do projeto.

**Resultado:** oito testes específicos aprovados e 21 testes aprovados na suíte completa, sem falhas.

## 7. Fundamentação e leitura científica

As leituras científicas e técnicas previstas foram realizadas anteriormente, na semana passada, e serviram de referência para esta etapa de implementação.

Os materiais considerados foram:

- Wang e Manning (2012), *Baselines and Bigrams: Simple, Good Sentiment and Topic Classification*.
- Exemplo oficial de classificação de textos da documentação do scikit-learn.

A leitura contribuiu para contextualizar o uso de modelos de referência, a representação TF-IDF e os métodos de classificação empregados no desenvolvimento dos experimentos.

## 8. Limitações e cuidados metodológicos

Os dados utilizados são exclusivamente sintéticos e não clínicos. Portanto, os experimentos não permitem afirmar que os classificadores apresentam desempenho adequado em situações reais.

O conjunto de demonstração possui apenas 30 mensagens e três categorias neutras. Seu objetivo é verificar a implementação e o funcionamento básico dos modelos, não avaliar sua capacidade de realizar classificação clínica.

A base de 180 consultas relacionadas à saúde mental permanece fora do treinamento e da avaliação, aguardando revisão humana.

## 9. Conclusão

Durante a primeira semana, foi preparado um conjunto de demonstração com 30 mensagens sintéticas, implementados três classificadores de referência e estabelecidos mecanismos de controle para impedir o uso de dados não autorizados.

Os testes automatizados confirmaram o funcionamento básico da implementação e a aplicação das restrições definidas para o ambiente experimental.

A fundamentação científica também foi contemplada por meio das leituras realizadas anteriormente, que serviram de apoio para as escolhas metodológicas desta etapa.

Dessa forma, a Semana 1 apresenta avanços na implementação, na verificação técnica e na organização metodológica do projeto TrustSafe-RAG.
