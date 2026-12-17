# 018 — Checklist por projeto grande — do plano à manutenção

Painel único por projeto grande, derivado do plano completo até o objetivo final: colunas Feito, Fazer agora (o dono clica para autorizar), Rotina e Não mexer ainda com razão resumida, custo estimado por item e barra de progresso até a taxa de manutenção.

## Problema
Projeto grande com agente de IA gera plano longo e conversa longa. Para saber o que falta, o dono relê tudo; para autorizar o próximo passo, escreve o comando de novo. Cada retomada custa contexto dos dois lados.

## Solução
Um painel por projeto grande com quatro colunas — Feito (o agente marca conforme executa e verifica), Fazer agora (acionável naquele momento; o clique do dono é o comando), Rotina (recorrente, sem clique) e Não mexer ainda (bloqueado com a razão escrita embaixo) — mais custo estimado por item e progresso até a taxa de manutenção, definida por critério objetivo.

## Como reproduzir
1. Copie `SKILL.md` para a pasta de skills do seu agente.
2. Ajuste `CONFIG.example.yaml` aos seus limites.
3. Use `PROMPT.md` como pedido inicial e `CHECKLISTS/pronto-quando.md` para fechar.
4. Meça com a metodologia de `ANALISE/METODOLOGIA.md` — sem inventar número que você não observa.

## Arquivos
`SKILL.md` (regra completa), `WORKFLOW.md` (fluxo), `PROMPT.md`, `CONFIG.example.yaml`, `TEMPLATES/registro.md`, `CHECKLISTS/pronto-quando.md`, `ANALISE/METODOLOGIA.md` (dados e gráfico), `TESTES.md`, `LIMITACOES.md`, `PRIVACIDADE.md`.
