# 007 — Sistema operacional do agente

Método de coordenação do agente: portão de especificação antes de delegar ou escrever fora, análise de risco por níveis, sequência obrigatória no mesmo recurso, verificação independente e fila de ideias com portão de validação.

- Categoria: Governança / método
- Dificuldade: Alta
- Status: Implementada (em medição com revisão datada)
- Atualizado em: 2026-12-15

## Evidência e estado real
Método real em uso diário, com janela de medição definida e revisão agendada para decidir manter, simplificar ou aposentar se virar burocracia. Nasceu de defeitos observados: critério de aceite vago, paralelismo onde devia ser sequência e escopo crescendo durante validação.

## Como reproduzir
Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela fará a entrevista de adaptação e executará adaptado à sua realidade. [`WORKFLOW.md`](WORKFLOW.md) descreve o fluxo completo, [`PROMPT.md`](PROMPT.md) traz o prompt reproduzível e [`CONFIG.example.yaml`](CONFIG.example.yaml) as variáveis.

## Legado
Sem pasta legada neste repositório; nasce direto em `PROJETOS/`.

## Limites
Método reduz retrabalho de coordenação; não garante resultado externo nem substitui aprovação onde ela é exigida.
