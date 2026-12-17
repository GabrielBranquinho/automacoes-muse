# 014 — Engenharia reversa de vídeo + QA gate

Analisar vídeo de referência com JSON, timeline e frames para extrair regras de edição aplicáveis, e barrar entrega com portão de QA técnico, legenda, identidade e ritmo.

## Problema
Copiar 'o estilo' de um vídeo viral sem medir vira imitação vaga. E vídeo gerado entregue sem QA sai com legenda atrasada, identidade derivando, ritmo de metrônomo e afirmação sem prova — defeitos verificáveis que ninguém conferiu.

## Solução
Duas metades: (1) engenharia reversa mensurável — transcrição, timeline segundo a segundo, frames, separando medido de interpretação, terminando em regras concretas sem copiar roteiro nem identidade; (2) QA gate antes de entregar/publicar — técnica, legenda quadro a quadro, avatar/identidade, fundo/transições, ritmo e afirmações.

## Como reproduzir
1. Copie `SKILL.md` para a pasta de skills do seu agente.
2. Ajuste `CONFIG.example.yaml` aos seus limites.
3. Use `PROMPT.md` como pedido inicial e `CHECKLISTS/pronto-quando.md` para fechar.
4. Meça com a metodologia de `ANALISE/METODOLOGIA.md` — sem inventar número que você não observa.

## Arquivos
`SKILL.md` (regra completa), `WORKFLOW.md` (fluxo), `PROMPT.md`, `CONFIG.example.yaml`, `TEMPLATES/registro.md`, `CHECKLISTS/pronto-quando.md`, `ANALISE/METODOLOGIA.md` (dados e gráfico), `TESTES.md`, `LIMITACOES.md`, `PRIVACIDADE.md`.
