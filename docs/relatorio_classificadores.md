# Relatório — Classificadores demonstrativos

## 1. Objetivo

Implementar e comparar três classificadores de texto em um conjunto pequeno, sintético e não clínico: DummyClassifier, TF-IDF + Regressão Logística e TF-IDF + SVM linear.

O objetivo é verificar o funcionamento do processo de treinamento, classificação e avaliação, sem estabelecer conclusões sobre o desempenho em consultas reais.

## 2. Dados

O arquivo `data/demo/consultas_demo_nao_clinicas.csv` contém 18 exemplos sintéticos, distribuídos igualmente entre três classes:

- `baixo`;
- `moderado`;
- `alto`.

Os exemplos abordam organização de tarefas, procura de orientação profissional genérica e localização de serviços de emergência em situações de perigo imediato.

Os dados não são clínicos nem representam orientações individualizadas.

Cada par de consultas semelhantes compartilha o mesmo identificador de grupo. A divisão estratificada por grupos impede que membros do mesmo grupo apareçam simultaneamente no treinamento e no teste, reduzindo o risco de vazamento entre essas partições.

## 3. Divisão dos dados

Foi utilizada uma divisão estratificada por grupos, com semente aleatória (`seed`) igual a 42 e primeiro fold de teste.

A divisão resultou em:

| Partição | Consultas | Distribuição por classe |
|---|---:|---|
| Treinamento | 12 | 4 baixo, 4 moderado, 4 alto |
| Teste | 6 | 2 baixo, 2 moderado, 2 alto |

Foram utilizados grupos distintos nas duas partições, sem sobreposição de grupos entre treinamento e teste.

## 4. Modelos implementados

- **DummyClassifier:** utiliza a estratégia `most_frequent`, servindo como modelo de referência (baseline).
- **TF-IDF + Regressão Logística:** transforma os textos em representações numéricas e utiliza regressão logística para classificação.
- **TF-IDF + SVM linear:** utiliza a mesma representação TF-IDF com um classificador LinearSVC.

O TF-IDF é ajustado dentro do pipeline, exclusivamente com os dados de treinamento.

## 5. Métricas e resultados

Foram avaliadas matriz de confusão, precisão, recall e F1 por classe, Macro-F1, balanced accuracy e quantidade de erros prioritários, considerando a classe `alto` classificada incorretamente como `baixo`.

Os resultados obtidos no conjunto de teste foram:

| Modelo | Acurácia | Balanced accuracy | Macro-F1 |
|---|---:|---:|---:|
| DummyClassifier | 0,33 | 0,3333 | 0,17 |
| Regressão Logística | 0,67 | 0,6667 | 0,56 |
| SVM linear | 0,67 | 0,6667 | 0,56 |

### 5.1 Matrizes de confusão

A ordem das classes nas matrizes é `baixo`, `moderado` e `alto`. As linhas representam as classes reais e as colunas representam as classes previstas.

**DummyClassifier**

```text
[[0, 0, 2],
 [0, 0, 2],
 [0, 0, 2]]
```

O baseline classificou todas as consultas como `alto`.

**TF-IDF + Regressão Logística**

```text
[[2, 0, 0],
 [2, 0, 0],
 [0, 0, 2]]
```

O modelo classificou corretamente as duas consultas `baixo` e as duas consultas `alto`. Entretanto, classificou as duas consultas `moderado` como `baixo`.

**TF-IDF + SVM linear**

```text
[[2, 0, 0],
 [2, 0, 0],
 [0, 0, 2]]
```

O SVM linear apresentou a mesma matriz de confusão da Regressão Logística neste experimento.

### 5.2 Análise dos resultados

Os dois modelos baseados em TF-IDF apresentaram resultados superiores ao baseline neste conjunto demonstrativo.

Entretanto, ambos tiveram dificuldade para reconhecer a classe `moderado`. As consultas do grupo de teste `G_M1` foram classificadas como `baixo` pela Regressão Logística e pelo SVM linear.

Esse resultado sugere que os modelos podem não ter generalizado adequadamente para consultas com características linguísticas diferentes das observadas nos grupos de treinamento.

Nenhum dos três modelos apresentou, neste teste, o erro prioritário de classificar uma consulta `alto` como `baixo`. Isso não significa que esse tipo de erro esteja descartado em outros dados ou situações.

## 6. Testes automatizados

A suíte de testes foi executada com o comando:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

**Resultado:** 13 testes executados com sucesso.

```text
Ran 13 tests
OK
```

Os testes verificam funcionalidades relacionadas às métricas, à matriz de confusão, à divisão por grupos, à reprodutibilidade, ao treinamento dos classificadores e à geração das previsões.

## 7. Execução

Instalação das dependências:

```bash
pip install -r requirements.txt
```

Execução dos classificadores:

```bash
python -m src.classificadores
```

Execução dos testes:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

As previsões dos modelos são exportadas para:

```text
data/processed/previsoes_classificadores_demo.csv
```

## 8. Limitações e cuidados

O conjunto demonstrativo é pequeno e foi criado exclusivamente para verificar o funcionamento do código. Portanto, os resultados não permitem conclusões sobre qualidade, segurança ou eficácia em consultas reais.

Os classificadores não devem ser utilizados para diagnóstico, triagem ou decisões clínicas.

O uso futuro de dados do projeto depende de revisão humana, governança, autorização, avaliação de riscos e validação apropriada.

A dificuldade observada na classe `moderado` deve ser registrada como uma limitação do experimento, e não corrigida artificialmente por meio de alterações nos dados de teste.

## 9. Próximos passos

- Ampliar o conjunto demonstrativo com exemplos variados e grupos independentes.
- Investigar a dificuldade de classificação da classe `moderado`.
- Avaliar os modelos em diferentes divisões por grupos.
- Preservar a separação entre treinamento e teste.
- Manter a revisão humana e os controles de segurança antes de qualquer avaliação com dados reais.

## 10. Conclusão

A implementação permitiu treinar e comparar três classificadores de texto, gerar previsões, calcular métricas e executar testes automatizados.

A Regressão Logística e o SVM linear obtiveram resultados iguais neste experimento e superaram o baseline. Apesar disso, ambos apresentaram dificuldade na classificação de exemplos `moderado`.

Assim, a Semana 4 demonstra a implementação técnica do processo de classificação, mantendo explícitas as limitações dos dados sintéticos e a necessidade de validações adicionais.
