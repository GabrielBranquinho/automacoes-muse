---
name: conto-narrado
description: Criar conto narrado curto de mundo com uma regra absurda e reviravolta, com edição ancorada palavra a palavra na narração, legenda de uma palavra por vez e portões de qualidade antes da entrega.
---

# Conto Narrado (Mundo com uma Regra)

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original. Os princípios são de formato; personagens, falas e mundo são sempre novos.

## Quando usar

- Conto ou história narrada curta com reviravolta, mundo com uma regra absurda ("nesse mundo todo mundo…") ou vídeo narrativo de 2–3 min.

## Quando não usar

- Para reproduzir história, personagens ou falas de outro criador: só o formato é reaproveitável.
- Para apresentar fato ou número real sem fonte dentro da ficção como se fosse verdade.

## Perguntas de adaptação

1. Qual é a regra do mundo e quem é o protagonista?
2. Duração alvo e plataforma? Narração é voz gravada ou TTS?
3. Quais ferramentas estão disponíveis (geração de imagem/vídeo, edição com Pillow/FFmpeg ou equivalente, transcrição por palavra, TTS)?

## Estrutura do roteiro

- 1ª frase = a regra do mundo, dita em 2–4s sobre plano geral. Nada de saudação, título ou intro.
- Arco: regra → exemplos da regra (2–4 personagens) → "menos eu" → alguém próximo planta uma frase → perda → a coisa piora → o protagonista quebra a regra → acontece o contrário do medo → o mundo inteiro muda → frase-espelho + pergunta de votação ("E você? …ou…?").
- 520–620 palavras para 2–3 min (cerca de 4,1 palavras/s), frases curtas, 1ª pessoa, fala quase sem parar; pausas maiores só nas viradas.
- Um elemento visual da regra presente em todo plano, crescendo até o fim.
- História inventada é inventada: nenhum fato ou número real sem fonte.

## Edição por palavra

- Gere a narração e mapeie o tempo de cada palavra (transcrição com timestamps); cada plano começa no início de uma palavra, média 1,1–1,3s, nenhum abaixo de 0,7s. Câmera sempre em movimento.
- Legenda de uma palavra por vez, maiúscula, centro da tela (formato deste conto; outros projetos podem ter legenda própria).
- Texto na tela só dentro da cena (placa, lousa, bilhete) até o cartão final de votação com dois botões.
- Sons presos a palavras específicas (cue sheet por palavra, níveis relativos à voz), sopro curto nos cortes, mix em torno de -14 LUFS.

## Projeto como dado, não código

Cada vídeo é uma pasta com 4 arquivos editáveis: roteiro (texto da narração), elenco (personagens), cenas/planos (cada plano ancorado numa palavra) e sons (trilha e efeitos por palavra). O motor de render não muda entre vídeos. Se o roteiro mudar, remapeie as palavras antes de ajustar os planos.

## Portões de qualidade

1. Folha de contato com o meio de cada plano: olhar rosto cortado, legenda sobre o rosto, quadro escuro/estourado, plano vazio.
2. Conferência automática quando disponível: cabeça cortada, legenda no rosto, câmera parada.
3. Teste de 10s com som → prévia completa em 720p para aprovação → final 1080×1920.
4. Não publicar sem aprovação específica do dono sobre vídeo, legenda e conta.

## Limites honestos

Esta skill não instala ferramentas de geração, TTS ou render, e não garante alcance. Qualidade de imagem e voz depende das ferramentas do seu ambiente.
