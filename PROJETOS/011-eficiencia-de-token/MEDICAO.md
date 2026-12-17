# Medição antes/depois

O que dá para medir com honestidade (token exato nem sempre é exposto ao usuário):
- Tamanho médio das respostas em pergunta simples (caracteres).
- Retrabalho: nº de correções/repetições pedidas por semana.
- Em tarefa média/grande: % de código entregue com prova de execução (saída/exit code).

## Baseline (antes, dez/2026)
A preencher a partir do histórico: amostrar respostas a perguntas simples da semana anterior à regra.

## Depois (a partir de 16/12/2026)
Amostrar a mesma quantidade, mesmo tipo de pergunta, após 7 dias.

## Critério de sucesso
Resposta simples menor, sem aumento de retrabalho. Se retrabalho subir, a regra falhou — revisar, não defender.

## Estimativa por proxy das configurações de 16/12/2026
Acordadas de agente/dia e bytes de contexto fixo antes/depois, com tabela
rotina a rotina, o que não foi cortado e como medir de verdade depois:
ver `ANALISE/ESTIMATIVA_ECONOMIA.md`. Resumo: 45 → ~21 acordadas/dia nas
rotinas listadas (−53%) e 50.477 → 47.212 bytes de contexto por turno
(−6,5%). É estimativa por proxy, não token medido.
