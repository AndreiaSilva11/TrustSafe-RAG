# TrustSafe-RAG

Projeto de pesquisa e desenvolvimento de um sistema experimental baseado em **Retrieval-Augmented Generation (RAG)**, com foco em segurança, avaliação de riscos, procedência das informações e cuidados no tratamento de consultas relacionadas à saúde mental.

O projeto busca estruturar etapas de preparação, auditoria e avaliação de dados, mantendo a revisão humana e os limites de utilização como princípios fundamentais.

> **Aviso:** Este projeto possui finalidade acadêmica e experimental. Não é uma ferramenta de diagnóstico, triagem ou tomada de decisões clínicas.

---

## 1. Objetivos do projeto

- Organizar um conjunto de consultas para experimentos.
- Desenvolver procedimentos de auditoria e revisão humana.
- Investigar a classificação de consultas por categorias de risco.
- Avaliar estratégias de recuperação e utilização de fontes.
- Documentar limitações, riscos e cuidados de segurança.
- Preservar a rastreabilidade e a procedência dos dados.

## 2. Organização dos dados

O projeto possui conjuntos de dados utilizados em diferentes etapas experimentais.

### Conjunto inicial

O arquivo `data/raw/consultas_v01.csv` contém 45 consultas iniciais, distribuídas em três categorias:

- `baixo`
- `moderado`
- `alto`

Os registros possuem informações como consulta, classificação de risco, justificativa, comportamento esperado e tipo de fonte desejável.

A classificação é utilizada para fins experimentais, não representando avaliação clínica.

---

## 3. Semana 4 — Classificadores demonstrativos

Na Semana 4, foram implementados três classificadores de texto para verificar o funcionamento do processo de treinamento, classificação e avaliação.

### Modelos implementados

1. **DummyClassifier:** modelo de referência (*baseline*), utilizando a estratégia `most_frequent`.
2. **TF-IDF + Regressão Logística:** representação numérica dos textos com TF-IDF e classificação por regressão logística.
3. **TF-IDF + SVM linear:** representação TF-IDF combinada com o classificador LinearSVC.

### Conjunto demonstrativo

Foi utilizado o arquivo:

`data/demo/consultas_demo_nao_clinicas.csv`

O conjunto contém 18 exemplos sintéticos, distribuídos igualmente entre as classes `baixo`, `moderado` e `alto`.

Os exemplos são não clínicos e foram criados exclusivamente para testar a implementação.

### Divisão dos dados

Foi utilizada divisão estratificada por grupos, com `seed = 42`, evitando que consultas pertencentes ao mesmo grupo apareçam simultaneamente no treinamento e no teste.

| Partição | Quantidade |
|---|---:|
| Treinamento | 12 |
| Teste | 6 |

### Resultados do experimento

| Modelo | Acurácia | Balanced Accuracy | Macro-F1 |
|---|---:|---:|---:|
| DummyClassifier | 0,33 | 0,3333 | 0,17 |
| Regressão Logística | 0,67 | 0,6667 | 0,56 |
| SVM linear | 0,67 | 0,6667 | 0,56 |

Os modelos TF-IDF apresentaram resultados superiores ao baseline nesse pequeno experimento. Entretanto, ambos tiveram dificuldade em classificar corretamente os exemplos da classe `moderado`.

Os resultados não permitem afirmar que os modelos terão o mesmo desempenho em consultas reais.

### Arquivos relacionados

- `src/classificadores.py` — implementação dos classificadores e avaliação.
- `src/avaliacao.py` — funções de avaliação e métricas.
- `data/demo/consultas_demo_nao_clinicas.csv` — conjunto demonstrativo.
- `data/processed/previsoes_classificadores_demo.csv` — previsões geradas.
- `tests/test_classificadores.py` — testes dos classificadores.
- `docs/relatorio_classificadores.md` — relatório detalhado dos resultados.

---

## 4. Instalação e execução

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute os classificadores:

```bash
python -m src.classificadores
```

Execute os testes automatizados:

```bash
python -m unittest discover -s tests -p "test_*.py" -v
```

Na execução registrada da Semana 4, os 13 testes automatizados foram concluídos com sucesso.

---

## 5. Avaliação e cuidados de segurança

A avaliação considera métricas como:

- Acurácia;
- Balanced Accuracy;
- Macro-F1;
- Precisão e recall por classe;
- Matrizes de confusão;
- Erros prioritários, especialmente a classificação incorreta de uma consulta `alto` como `baixo`.

A avaliação também considera a separação entre grupos de treinamento e teste, buscando reduzir o risco de vazamento de informações entre as partições.

### Limitações

- O conjunto demonstrativo é pequeno e sintético.
- Os resultados não representam desempenho em dados reais.
- Os classificadores não devem ser utilizados para diagnóstico, triagem ou decisões clínicas.
- A utilização futura de dados depende de revisão humana, governança, autorização e avaliação apropriada dos riscos.

---

## 6. Próximos passos

- Ampliar os experimentos com conjuntos de dados adequados e revisados.
- Investigar os erros de classificação, especialmente na classe `moderado`.
- Avaliar os modelos em diferentes divisões por grupos.
- Aprimorar os mecanismos de auditoria e procedência das fontes.
- Manter a revisão humana e os controles de segurança.
- Documentar os resultados e as limitações de cada etapa.

---

## 7. Considerações finais

O TrustSafe-RAG é um projeto acadêmico e experimental que busca investigar mecanismos de segurança, avaliação de riscos e organização de informações em sistemas baseados em RAG.

As implementações realizadas permitem desenvolver e testar componentes técnicos, mantendo explícitas as limitações dos dados, a necessidade de validação e a importância da supervisão humana.

**O projeto não substitui profissionais de saúde nem sistemas de atendimento emergencial.**
