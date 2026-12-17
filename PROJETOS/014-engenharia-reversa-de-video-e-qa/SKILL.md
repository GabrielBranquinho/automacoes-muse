---
name: engenharia-reversa-de-video
description: Analisar vídeo de referência com JSON, timeline e frames para extrair regras de edição aplicáveis, e barrar entrega com portão de QA técnico, legenda, identidade e ritmo.
---

# Engenharia reversa de vídeo + QA gate

## Problema
Copiar 'o estilo' de um vídeo viral sem medir vira imitação vaga. E vídeo gerado entregue sem QA sai com legenda atrasada, identidade derivando, ritmo de metrônomo e afirmação sem prova — defeitos verificáveis que ninguém conferiu.

## Solução
Duas metades: (1) engenharia reversa mensurável — transcrição, timeline segundo a segundo, frames, separando medido de interpretação, terminando em regras concretas sem copiar roteiro nem identidade; (2) QA gate antes de entregar/publicar — técnica, legenda quadro a quadro, avatar/identidade, fundo/transições, ritmo e afirmações.

## Regras
- Diferenciar medido, estimativa, interpretação e não verificado em toda análise.
- Nunca inventar transcrição, timeline ou métrica de retenção.
- Levar estrutura e ritmo da referência; nunca roteiro, identidade ou promessa.
- QA técnico: resolução, codec, bitrate, rotação, faixas de áudio antes de entregar.
- Legenda conferida contra a fala: atraso, sobreposição, zona segura, caracteres por segundo.
- Identidade da referência listada e conferida em frames ao longo de todo o vídeo.
- Ritmo anti-metrônomo: variar cena, legenda e transição; medir a curva, não só o início.
- Afirmação sem prova sai; dado decorativo não finge ser evidência.
- Nota honesta contra a meta; teto da rota declarado em vez de inflar nota.
- Publicar só com aprovação do vídeo, legenda e conta exatos, pelo canal oficial.

## Fluxo
1. Vídeo de referência (arquivo local)
2. Extrair áudio, frames e metadados (FFmpeg/FFprobe)
3. Transcrever só com rota verificável
4. Timeline + JSON de análise
5. Regras de edição aplicáveis (sem copiar conteúdo)
6. Produzir com as regras
7. QA gate: técnica, legenda, identidade, ritmo, afirmações
8. Corrigir e re-checar; só então aprovar/publicar

## Limites
Análise não prova por que um vídeo performou: retenção real da plataforma não é observável de fora. QA reduz defeito verificável; não garante distribuição nem resultado.
