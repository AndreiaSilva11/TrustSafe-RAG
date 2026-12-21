# Relatório Técnico — Semana 3 e Tarefa 2A

# PARTE I — Semana 3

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

---

# PARTE II — Tarefa 2A

## Split reproduzível e auditoria de procedência

### 11. Objetivo

A Tarefa 2A teve como objetivo estabelecer uma estrutura reproduzível para avaliação dos classificadores, considerando a separação por grupos e a necessidade de auditoria da procedência dos dados.

### 12. Implementação do split

Foi criado o módulo `src/split_2a.py`, com implementação de divisão dos dados utilizando `StratifiedGroupKFold`.

A configuração adotada no experimento demonstrativo utiliza:

- Três folds;
- Embaralhamento dos dados;
- Semente aleatória fixa (`seed = 42`);
- Estratificação das classes;
- Separação por grupos, evitando que registros do mesmo grupo apareçam simultaneamente no treino e no teste.

O módulo também verifica a ausência de sobreposição de identificadores e grupos entre os conjuntos de treino e teste.

### 13. Prevenção de vazamento de dados

A avaliação utiliza um pipeline com TF-IDF e Logistic Regression.

O ajuste do TF-IDF ocorre somente com os dados de treinamento de cada fold. Dessa forma, o vocabulário e os parâmetros de transformação não são ajustados utilizando informações do conjunto de teste.

Essa organização busca reduzir o risco de vazamento de dados durante a avaliação.

### 14. Auditoria de procedência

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

### 15. Revisão de pares candidatos

A revisão humana registrada em `docs/revisao_seed_groups_2a (1).csv` contém oito pares analisados:

- Cinco pares classificados como `NAO`;
- Três pares classificados como `SIM`.

Foram identificados dois conjuntos candidatos:

- Q123, Q133 e Q178;
- Q136 e Q146.

Os demais 175 registros ainda não possuem grupos de procedência confirmados.

A similaridade textual, isoladamente, não é suficiente para comprovar uma origem comum. Por esse motivo, não foram atribuídos grupos definitivos aos registros sem evidências adequadas.

### 16. Situação da base

A auditoria não alterou os rótulos das consultas.

Como a procedência ainda não está confirmada para todos os registros, não foi estabelecido um split final da base de 180 consultas.

O split implementado e testado nesta etapa utiliza o conjunto demonstrativo não clínico, separado da base pendente de auditoria.

### 17. Testes automatizados e integração contínua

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

### 18. Documentação produzida

Durante a Tarefa 2A, foram adicionados os seguintes documentos:

- `docs/protocolo_split_2a.md` — descreve o protocolo de divisão dos dados e os critérios de avaliação;
- `docs/auditoria_procedencia_2a.md` — registra o estado da auditoria e as limitações encontradas;
- `docs/relatorio_tarefa_2a.md` — reúne os resultados técnicos e as atividades desenvolvidas.

Também foram adicionados o módulo de split, os testes correspondentes e a configuração de integração contínua.

### 19. Limitações e cuidados

O projeto permanece como um protótipo técnico de pesquisa, baseado em dados demonstrativos sintéticos para desenvolvimento e avaliação de procedimentos computacionais.

Os resultados não representam validação clínica, diagnóstico, triagem ou recomendação terapêutica.

A base de 180 consultas continua pendente de auditoria de procedência. Antes de sua utilização em experimentos definitivos, será necessária a confirmação das fontes, permissões, informações de coleta e grupos de procedência.

Também permanece necessária a revisão humana adequada, especialmente considerando os riscos associados ao uso de sistemas de inteligência artificial em contextos de saúde mental.

### 20. Conclusão

A Semana 3 permitiu estruturar a avaliação inicial dos classificadores, desenvolver métricas de avaliação e implementar testes automatizados utilizando dados artificiais.

Na Tarefa 2A, houve avanço na implementação de um procedimento reproduzível de divisão por grupos, na prevenção de vazamento de dados, na documentação da auditoria de procedência e na automatização dos testes.

A aprovação dos 25 testes demonstra que as verificações automatizadas implementadas foram executadas com sucesso. Entretanto, isso não significa que a base pendente esteja validada ou que o sistema esteja apto para utilização clínica.

As próximas etapas devem priorizar a conclusão da auditoria de procedência, a confirmação dos grupos e a revisão humana antes da realização de avaliações definitivas.
