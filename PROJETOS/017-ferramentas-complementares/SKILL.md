---
name: ferramentas-complementares
description: Projeto agregador das skills complementares (infográfico animado, conto narrado, design, motion, Remotion/GSAP, teste de página e n8n) com skill roteadora que escolhe a ferramenta certa.
---

# Ferramentas complementares — skills avulsas num projeto só

## Problema
Skill avulsa espalhada não é encontrada na hora do uso, duplica regra de qualidade e ninguém sabe qual ferramenta resolve o quê. Projeto por skill pequena infla o repositório sem ganho.

## Solução
Um projeto agregador com skill roteadora: descreve quando usar cada ferramenta, mantém as regras comuns (anunciar ferramenta, conferir render, não publicar sem aprovação) num lugar só e guarda cada skill individual em arquivo próprio baixável.

## Regras
- Uma ferramenta por saída; combinar só quando uma limita e a outra cobre a lacuna.
- Anunciar a ferramenta antes de começar, para o usuário saber o que roda.
- Conferir sempre o artefato final (frames, página, fluxo), nunca só o código.
- Não publicar nada sem aprovação específica do item exato.
- Ferramenta local/isolada quando a skill pede; sem credencial sem aprovação.
- Skill nova entra aqui se for complementar; vira projeto próprio se ganhar operação e métrica próprias.

## Fluxo
1. Pedido chega
2. Roteadora identifica a ferramenta pelo tipo de saída
3. Carrega só a skill daquela ferramenta
4. Regras comuns valem para todas
5. Conferir o resultado renderizado/executado
6. Entregar com estado declarado

## Limites
Agregador não aprofunda cada ferramenta: skill individual continua sendo a fonte do detalhe. Ferramenta instalada localmente pode não existir no ambiente de quem reproduz — cada skill declara o que precisa.
