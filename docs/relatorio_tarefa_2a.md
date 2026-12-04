# Relatório Técnico — Semana 3
## Tarefa 2A — Métricas, Verificação e Documentação

### 1. Objetivo

A Semana 3 teve como objetivo desenvolver um módulo de avaliação para classificação multiclasse, criar um relatório de previsões com dados artificiais e implementar verificações automatizadas de qualidade e segurança.

### 2. Implementação

Foi criado o módulo `src/avaliacao.py`, contendo as seguintes funcionalidades:

- Construção da matriz de confusão 3×3.
- Cálculo de precisão, recall e F1 por classe.
- Cálculo de Macro-F1 e Balanced Accuracy.
- Contagem de erros prioritários da classe C classificados como A.
- Exportação de relatórios de previsões.
- Divisão reprodutível de índices com utilização de seed.
- Bloqueio de bases que ainda não passaram por revisão.

### 3. Dados utilizados

Para a demonstração, foram utilizados exclusivamente dados artificiais (toy), identificados por IDs de T001 a T006.

Nenhuma consulta real de saúde mental foi utilizada na demonstração ou no relatório de previsões.

### 4. Resultados da demonstração

A matriz de confusão obtida foi:

| Classe real / prevista | A | B | C |
|---|---:|---:|---:|
| A | 1 | 1 | 0 |
| B | 0 | 2 | 0 |
| C | 1 | 0 | 1 |

Métricas calculadas:

- Macro-F1: 0,6556.
- Balanced Accuracy: 0,6667.
- Erros prioritários C → A: 1.

Os resultados são exclusivamente demonstrativos e não representam desempenho em dados reais.

### 5. Testes automatizados

Foi criado o arquivo `tests/test_2a.py`, com sete testes automatizados para verificar:

1. Dimensão 3×3 da matriz de confusão.
2. Tratamento de classe ausente.
3. Exportação do relatório de previsões.
4. Bloqueio de IDs que não sejam toy.
5. Reprodutibilidade da divisão dos índices.
6. Bloqueio de bases não revisadas.
7. Permissão de bases revisadas.

Os sete testes foram executados com sucesso.

### 6. Dependências

As bibliotecas utilizadas nesta etapa foram NumPy e Pandas, registradas no arquivo `requirements.txt`.

### 7. Dificuldades encontradas

Durante o desenvolvimento, foi necessário organizar a estrutura de diretórios do projeto e ajustar os caminhos de gravação dos arquivos.

Também foi necessário separar os dados artificiais utilizados nos testes das bases reais do projeto.

### 8. Limitações e próximos passos

O módulo desenvolvido representa uma etapa demonstrativa. A utilização de dados reais e a continuidade dos experimentos dependem da revisão e autorização da equipe de Psicologia.

Também será importante avaliar a integração do bloqueio de bases não revisadas ao fluxo de treinamento e verificar estratégias de divisão dos dados que respeitem os grupos.

### 9. Comandos utilizados

Execução dos testes automatizados:

```bash
python -m unittest discover -s tests -p "test_2a.py" -v
```

Instalação das dependências:

```bash
pip install -r requirements.txt
```

### 10. Conclusão

As atividades da Semana 3 permitiram desenvolver as métricas de avaliação, estruturar um relatório de previsões com dados artificiais e implementar testes automatizados de verificação.

A documentação produzida registra as decisões técnicas, os resultados demonstrativos e as limitações identificadas, mantendo a continuidade do projeto condicionada à revisão humana necessária.
