# 017 — Ferramentas complementares — skills avulsas num projeto só

Projeto agregador das skills complementares (infográfico animado, conto narrado, design, motion, Remotion/GSAP, teste de página e n8n) com skill roteadora que escolhe a ferramenta certa.

## Problema
Skill avulsa espalhada não é encontrada na hora do uso, duplica regra de qualidade e ninguém sabe qual ferramenta resolve o quê. Projeto por skill pequena infla o repositório sem ganho.

## Solução
Um projeto agregador com skill roteadora: descreve quando usar cada ferramenta, mantém as regras comuns (anunciar ferramenta, conferir render, não publicar sem aprovação) num lugar só e guarda cada skill individual em arquivo próprio baixável.

## Como reproduzir
1. Copie `SKILL.md` para a pasta de skills do seu agente.
2. Ajuste `CONFIG.example.yaml` aos seus limites.
3. Use `PROMPT.md` como pedido inicial e `CHECKLISTS/pronto-quando.md` para fechar.
4. Meça com a metodologia de `ANALISE/METODOLOGIA.md` — sem inventar número que você não observa.

## Arquivos
`SKILL.md` (regra completa), `WORKFLOW.md` (fluxo), `PROMPT.md`, `CONFIG.example.yaml`, `TEMPLATES/registro.md`, `CHECKLISTS/pronto-quando.md`, `ANALISE/METODOLOGIA.md` (dados e gráfico), `TESTES.md`, `LIMITACOES.md`, `PRIVACIDADE.md`.
