# Auditoria de Procedência — Tarefa 2A

## 1. Objetivo

Documentar a situação dos metadados de procedência da base de 180 consultas e registrar os grupos candidatos identificados na revisão preliminar.

Esta auditoria não altera os rótulos, não define grupos automaticamente e não estabelece uma divisão definitiva entre treino e teste.

## 2. Base analisada

Arquivo de referência:

`docs/auditoria_escopo_v06.csv`

Quantidade de registros: 180.

Distribuição dos rótulos:

| Classe | Quantidade |
|---|---:|
| baixo | 60 |
| moderado | 60 |
| alto | 60 |
| **Total** | **180** |

Os 180 registros permanecem com status `PENDENTE`.

## 3. Situação dos metadados

A auditoria identificou a necessidade de confirmar os seguintes campos de procedência:

| Campo | Finalidade |
|---|---|
| `source_id` | Identificador da fonte |
| `source_title` | Título da fonte |
| `source_url` | Endereço da fonte |
| `source_version` | Versão do documento |
| `source_published_at` | Data de publicação |
| `collected_at` | Data de coleta |
| `collection_method` | Método de coleta |
| `license_or_permission` | Licença ou autorização de uso |
| `source_hash` | Identificação de integridade do arquivo |
| `provenance_responsible` | Responsável pela procedência |
| `seed_group` | Identificador do grupo de procedência |

Esses campos precisam ser confirmados com base nas fontes originais e nos registros de coleta.

A ausência de informação confirmada não deve ser preenchida por suposição.

## 4. Revisão preliminar dos grupos

Arquivo analisado:

`docs/revisao_seed_groups_2a (1).csv`

Foram avaliados oito pares de registros:

- Cinco pares receberam indicação `NAO` para pertencimento ao mesmo grupo.
- Três pares receberam indicação `SIM`.

Os três pares positivos formam dois componentes candidatos:

- Q123 — Q133 — Q178;
- Q136 — Q146.

Os cinco pares negativos registrados foram:

| Grupo candidato | Registros | Resultado |
|---|---|---|
| G001 | Q003 e Q048 | NAO |
| G002 | Q005 e Q025 | NAO |
| G003 | Q008 e Q034 | NAO |
| G004 | Q014 e Q025 | NAO |
| G005 | Q023 e Q046 | NAO |

Esses resultados representam apenas a revisão dos pares avaliados.

## 5. Limitações da revisão

A análise dos oito pares não permite concluir que os demais registros sejam independentes.

Os outros 175 registros não possuem atribuição de grupo confirmada nesta revisão.

A similaridade textual, isoladamente, não comprova origem comum. A confirmação de grupos depende de evidências de procedência, como fonte original, versão, documento de origem e histórico de coleta.

## 6. Decisões de auditoria

Nesta etapa:

- Os 180 registros continuam pendentes.
- Os rótulos `baixo`, `moderado` e `alto` foram preservados.
- Nenhum grupo definitivo foi atribuído automaticamente.
- Nenhum split definitivo foi realizado.
- Os componentes positivos são tratados como candidatos sujeitos à confirmação.
- Os pares negativos não comprovam independência de todos os demais registros.

## 7. Próximas ações

1. Recuperar e confirmar os metadados das fontes originais.
2. Revisar manualmente os grupos candidatos.
3. Documentar a justificativa de cada decisão.
4. Confirmar os valores de `seed_group` com evidências de procedência.
5. Somente depois da revisão, avaliar a possibilidade de uma divisão reproduzível da base.

## 8. Conclusão

A auditoria demonstra que a base possui uma estrutura inicial organizada, mas ainda depende da confirmação dos metadados de procedência e da revisão dos grupos.

A preservação do status pendente evita decisões prematuras e mantém a rastreabilidade do processo.
