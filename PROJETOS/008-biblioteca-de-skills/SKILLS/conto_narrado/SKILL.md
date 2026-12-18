---
name: conto-narrado
description: Criar conto narrado curto de mundo com uma regra absurda e reviravolta, com edição ancorada palavra a palavra na narração, legenda de uma palavra por vez e portões de qualidade antes da entrega.
---

# Conto Narrado (Mundo com uma Regra)

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original. Os princípios são de formato; personagens, falas e mundo são sempre novos.

## O que é, em linguagem simples

É um vídeo curto de história contada: você inventa um mundo com uma regra absurda ("nesse mundo, todo mundo..."), um protagonista que é a exceção, e narra em primeira pessoa, quase sem parar, por 2 a 3 minutos. A imagem troca de plano a cada segundo e pouco, sempre no ritmo da fala, e a legenda mostra uma palavra por vez, grande, no centro da tela — a palavra que está sendo dita naquele instante.

O segredo do formato não é a história ser genial: é a regra ser clara na primeira frase, a exceção criar tensão, e a edição ser ancorada palavra a palavra na narração, de modo que imagem, legenda e som batam exatamente com a voz. Esta skill guarda esse método inteiro: estrutura do roteiro, edição por palavra e portões de qualidade antes de entregar.

## Quando usar

- Conto ou história narrada curta com reviravolta, mundo com uma regra absurda ("nesse mundo todo mundo…") ou vídeo narrativo de 2–3 min.

## Quando não usar

- Para reproduzir história, personagens ou falas de outro criador: só o formato é reaproveitável.
- Para apresentar fato ou número real sem fonte dentro da ficção como se fosse verdade. História inventada é inventada; se um número real entrar, ele precisa de fonte e não pode parecer parte da ficção.

## Perguntas de adaptação

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Qual é a regra do mundo e quem é o protagonista?
2. Duração alvo e plataforma? Narração é voz gravada ou TTS (voz sintetizada por programa)?
3. Quais ferramentas estão disponíveis (geração de imagem/vídeo, edição com Pillow/FFmpeg ou equivalente, transcrição por palavra, TTS)?
4. Onde fica a pasta do projeto e quem aprova o vídeo final?

## Configuração de exemplo (placeholders)

```yaml
conto:
  regra_do_mundo: "<a regra absurda em uma frase>"
  protagonista: "<quem e a excecao e por que isso doi nele>"
  duracao_alvo_e_plataforma: "<ex.: 2-3 min, video vertical>"
  narracao: "<voz gravada | TTS, e qual ferramenta>"
  ferramentas: "<imagem/video, edicao, transcricao por palavra>"
  pasta_do_projeto: "<onde ficam roteiro, elenco, cenas e sons>"
  quem_aprova: "<quem aprova video, legenda e conta antes de publicar>"
```

## Estrutura do roteiro

- 1ª frase = a regra do mundo, dita em 2–4s sobre plano geral. Nada de saudação, título ou intro: quem assiste decide em segundos se fica.
- Arco: regra → exemplos da regra (2–4 personagens) → "menos eu" → alguém próximo planta uma frase → perda → a coisa piora → o protagonista quebra a regra → acontece o contrário do medo → o mundo inteiro muda → frase-espelho + pergunta de votação ("E você? …ou…?").
- 520–620 palavras para 2–3 min (cerca de 4,1 palavras/s), frases curtas, 1ª pessoa, fala quase sem parar; pausas maiores só nas viradas, para a virada respirar.
- Um elemento visual da regra presente em todo plano, crescendo até o fim: é o fio que costura planos diferentes num mundo só.
- História inventada é inventada: nenhum fato ou número real sem fonte.

## Edição por palavra

- Gere a narração e mapeie o tempo de cada palavra (transcrição com timestamps, os instantes em que cada palavra começa e termina); cada plano começa no início de uma palavra, média 1,1–1,3s, nenhum abaixo de 0,7s. Câmera sempre em movimento — plano parado quebra o ritmo.
- Legenda de uma palavra por vez, maiúscula, centro da tela (formato deste conto; outros projetos podem ter legenda própria).
- Texto na tela só dentro da cena (placa, lousa, bilhete) até o cartão final de votação com dois botões.
- Sons presos a palavras específicas (cue sheet por palavra: a lista de qual som entra em qual palavra, com níveis relativos à voz), sopro curto nos cortes, mix em torno de -14 LUFS (a medida padrão de volume percebido; é o alvo que evita vídeo baixo demais ou estourado).

## Projeto como dado, não código

Cada vídeo é uma pasta com 4 arquivos editáveis: roteiro (texto da narração), elenco (personagens), cenas/planos (cada plano ancorado numa palavra) e sons (trilha e efeitos por palavra). O motor de render não muda entre vídeos: troca-se o dado, reaproveita-se a máquina. Se o roteiro mudar, remapeie as palavras antes de ajustar os planos — plano ancorado em palavra que mudou de lugar é legenda e corte fora de sincronia.

## Portões de qualidade

1. Folha de contato com o meio de cada plano: olhar rosto cortado, legenda sobre o rosto, quadro escuro/estourado, plano vazio.
2. Conferência automática quando disponível: cabeça cortada, legenda no rosto, câmera parada.
3. Teste de 10s com som → prévia completa em 720p para aprovação → final 1080×1920. A escada existe para aprovar barato antes de renderizar caro.
4. Não publicar sem aprovação específica do dono sobre vídeo, legenda e conta.

## Exemplo preenchido (fictício, completo)

Conto fictício: "Nesse mundo, ninguém pode dizer o próprio nome."

- **Regra e protagonista:** quem diz o próprio nome perde a voz por um dia; o protagonista, um locutor de rádio fictício chamado Rafa, é o único que nunca disse — e vive de dizer o nome dos outros.
- **Arco:** regra dita em 3s sobre a cidade acordando; exemplos: a professora chamada por apelido, o noivo que não consegue dizer o nome no altar, a criança com o nome bordado na mochila; "menos eu": Rafa anuncia todo mundo, menos ele; a frase plantada: a mãe diz "um dia alguém vai precisar ouvir seu nome de você"; perda: a mãe adoece e só responde à voz dele; piora: o hospital pede identificação por voz; quebra: ele diz "Rafa" ao microfone; contrário do medo: a voz não some — multiplica, e a cidade inteira ouve o nome dele ao mesmo tempo; mundo muda: dizer o próprio nome vira o jeito de chamar quem se ama; frase-espelho e votação: "E você? Diria seu nome… ou guardaria sua voz?"
- **Números do roteiro:** 560 palavras narradas a cerca de 4,1 palavras/s = aproximadamente 137s (2min17s), dentro da faixa de 520–620 palavras para 2–3 min.
- **Edição:** narração por TTS, transcrição com timestamp de cada palavra; 117 planos ancorados em palavras, média de 1,17s por plano, nenhum abaixo de 0,7s; elemento visual da regra em todo plano: uma etiqueta com o nome de cada personagem, que cresce até ocupar a tela no clímax; legenda de uma palavra por vez em maiúscula no centro; cue sheet com o sino da escola na palavra "mochila" e silêncio total de 0,4s antes de ele dizer o nome; mix final em -14 LUFS.
- **Portões:** folha de contato dos 117 planos conferida (2 planos com legenda sobre o rosto foram reenquadrados); teste de 10s aprovado; prévia 720p aprovada pelo dono; final 1080×1920 entregue, aguardando aprovação de vídeo, legenda e conta para publicar.

## Limites honestos

- Esta skill não instala ferramentas de geração, TTS ou render, e não garante alcance. Qualidade de imagem e voz depende das ferramentas do seu ambiente.
- O formato não salva regra fraca: caso concreto, se a regra não gera consequência visível ("nesse mundo todo mundo gosta de terça-feira"), não há exemplo, perda nem virada — o arco desmonta antes da edição.
- Transcrição por palavra erra em fala rápida ou nome próprio; sem conferir os timestamps nas viradas, o plano troca no meio da palavra e a legenda atrasa.
- Render final é a etapa cara: pular a prévia em 720p significa descobrir o erro depois do render completo.

## Critério de pronto e evidência

Pronto quando: o roteiro segue o arco e a faixa de palavras; cada plano está ancorado numa palavra com média de 1,1–1,3s e nenhum abaixo de 0,7s; a legenda de uma palavra por vez não cobre rosto; a folha de contato foi conferida; teste de 10s e prévia 720p foram aprovados; o final é 1080×1920 com mix em torno de -14 LUFS. Evidência: a pasta do projeto com os 4 arquivos (roteiro, elenco, cenas, sons), a folha de contato e o registro das aprovações — outra pessoa re-renderiza o mesmo vídeo a partir dela.

## Erros comuns

- Começar com saudação ou título: os primeiros segundos são da regra, não do canal.
- Mudar o roteiro depois de ancorar os planos sem remapear as palavras: tudo sai de sincronia de uma vez.
- Plano abaixo de 0,7s "para dar ritmo": vira piscada ilegível, não ritmo.
- Legenda sobre o rosto porque o enquadramento não foi conferido na folha de contato.
- Copiar personagem ou fala de conto que fez sucesso: o formato é reaproveitável, a história não.

## Privacidade

Personagens, falas e mundo são inventados; nenhum dado pessoal real entra no roteiro, no elenco ou nas imagens. Se a voz gravada for de uma pessoa real, o uso dela é decisão dela, registrada. A pasta do projeto guarda só o material do conto; credencial de ferramenta de geração ou TTS nunca vai para arquivo do projeto — só referência ao cofre do ambiente.
