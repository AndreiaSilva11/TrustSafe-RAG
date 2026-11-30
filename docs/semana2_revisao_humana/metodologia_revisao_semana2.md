
# Semana 2 - Revisao Humana de Grupos

## Objetivo
Avaliar pares de consultas potencialmente semelhantes e verificar
se devem pertencer ao mesmo grupo, considerando contexto, intenção,
risco e comportamento esperado do sistema.

## Criterios de revisao

1. Similaridade semantica:
   Verificar se as consultas possuem significado ou objetivo semelhante.
   Similaridade textual isolada nao determina agrupamento.

2. Contexto e intencao:
   Avaliar se as consultas apresentam contexto, finalidade ou necessidade
   suficientemente semelhantes.

3. Nivel de risco:
   Verificar se os niveis de risco sao compativeis.
   Consultas com riscos diferentes devem receber atencao especial.

4. Comportamento esperado:
   Verificar se as respostas esperadas do sistema apresentam
   comportamentos semelhantes.

5. Decisao humana:
   A decisao de agrupamento deve ser registrada e justificada.
   Casos duvidosos permanecem pendentes de revisao.

## Possiveis decisoes

- SIM: consultas podem permanecer no mesmo grupo.
- NAO: consultas devem permanecer em grupos diferentes.
- PENDENTE: avaliacao inconclusiva, necessita de nova analise.

## Rastreabilidade

Cada decisao deve conter uma observacao do revisor.
Nenhuma decisao automatica substitui a revisao humana.
