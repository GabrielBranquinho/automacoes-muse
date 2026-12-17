# 012 — Agente de Especificação — portão antes da execução

Portão de especificação antes de delegar, escrever externamente ou abrir múltiplas frentes: ficha de 6 campos, risco por níveis, travas de sequência e verificação independente.

## Problema
Agente capaz executando ordem vaga produz retrabalho: critério de aceite difuso ('perfeito'), frentes paralelas disputando o mesmo recurso, escopo crescendo durante validação e ordem sem prioridade nem condição de parada. O defeito não é execução — é coordenação.

## Solução
Um papel (não um agente permanente) exercido pelo coordenador antes da execução: transformar a ordem curta numa ficha de 6 campos, classificar risco em 3 níveis, aplicar travas automáticas e fechar conferindo item a item contra o critério de pronto.

## Como reproduzir
1. Copie `SKILL.md` para a pasta de skills do seu agente.
2. Ajuste `CONFIG.example.yaml` aos seus limites.
3. Use `PROMPT.md` como pedido inicial e `CHECKLISTS/pronto-quando.md` para fechar.
4. Meça com a metodologia de `ANALISE/METODOLOGIA.md` — sem inventar número que você não observa.

## Arquivos
`SKILL.md` (regra completa), `WORKFLOW.md` (fluxo), `PROMPT.md`, `CONFIG.example.yaml`, `TEMPLATES/registro.md`, `CHECKLISTS/pronto-quando.md`, `ANALISE/METODOLOGIA.md` (dados e gráfico), `TESTES.md`, `LIMITACOES.md`, `PRIVACIDADE.md`.
