# Prompt pronto — Conto Narrado (Mundo com uma Regra)

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo um conto narrado curto de mundo com uma regra absurda e reviravolta. Em linguagem simples: um mundo onde todo mundo segue uma regra estranha, um protagonista que é a exceção, narração em primeira pessoa quase sem parar por 2 a 3 minutos, imagem trocando de plano no ritmo da fala e legenda de uma palavra por vez, grande, no centro da tela.

O prompt já carrega as regras que não podem ficar de fora: regra clara na primeira frase, arco completo, edição ancorada palavra a palavra na narração, projeto como dado editável e portões de qualidade antes da entrega. Personagens, falas e mundo são sempre novos — só o formato é reaproveitável. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<REGRA_E_PROTAGONISTA>` | A regra absurda do mundo em uma frase e quem é o protagonista exceção. | nesse mundo, quem dorme acorda no corpo de quem pensou nele por último; a protagonista é uma vigia noturna fictícia que nunca dorme no horário dos outros |
| `<DURACAO_E_PLATAFORMA>` | Duração alvo e plataforma de publicação. | 2 a 3 minutos, vídeo vertical |
| `<NARRACAO>` | Narração em voz gravada ou TTS (voz sintetizada por programa), e qual ferramenta. | narração por TTS, com a ferramenta que eu já uso |
| `<FERRAMENTAS>` | Ferramentas disponíveis: geração de imagem ou vídeo, edição, transcrição por palavra, TTS. | geração de imagem, edição com FFmpeg ou equivalente e transcrição com tempo de cada palavra |
| `<PASTA_E_APROVACAO>` | Onde fica a pasta do projeto e quem aprova o vídeo final. | na pasta do projeto do conto; eu aprovo vídeo, legenda e conta antes de publicar |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Conto Narrado (Mundo com uma Regra)" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Regra e protagonista: <REGRA_E_PROTAGONISTA>
- Duração e plataforma: <DURACAO_E_PLATAFORMA>
- Narração: <NARRACAO>
- Ferramentas: <FERRAMENTAS>
- Pasta e aprovação: <PASTA_E_APROVACAO>

Regras da execução:
- A primeira frase é a regra do mundo, dita em 2 a 4 segundos sobre plano
  geral. Nada de saudação, título ou intro: quem assiste decide em segundos
  se fica.
- Siga o arco: regra, exemplos da regra com 2 a 4 personagens, "menos eu",
  alguém próximo planta uma frase, perda, a coisa piora, o protagonista
  quebra a regra, acontece o contrário do medo, o mundo inteiro muda, frase-
  espelho e pergunta de votação. Roteiro de 520 a 620 palavras para 2 a 3
  minutos, cerca de 4,1 palavras por segundo, frases curtas em primeira
  pessoa.
- Um elemento visual da regra presente em todo plano, crescendo até o fim: é
  o fio que costura planos diferentes num mundo só.
- História inventada é inventada: nenhum fato ou número real sem fonte
  dentro da ficção como se fosse verdade. Nunca reproduza história,
  personagens ou falas de outro criador.
- Gere a narração e mapeie o tempo de cada palavra; cada plano começa no
  início de uma palavra, média de 1,1 a 1,3 segundo por plano, nenhum abaixo
  de 0,7 segundo, câmera sempre em movimento. Legenda de uma palavra por
  vez, maiúscula, no centro da tela. Texto na tela só dentro da cena até o
  cartão final de votação.
- Sons presos a palavras específicas, com lista de qual som entra em qual
  palavra e níveis relativos à voz, mix em torno de -14 LUFS. Se o roteiro
  mudar, remapeie as palavras antes de ajustar os planos.
- Cada vídeo é uma pasta com 4 arquivos editáveis — roteiro, elenco, cenas e
  sons — e o motor de render não muda entre vídeos: troca-se o dado,
  reaproveita-se a máquina.
- Portões de qualidade antes de entregar: folha de contato com o meio de
  cada plano conferida, teste de 10 segundos com som, prévia completa em
  720p aprovada e só então o final em 1080 por 1920. Não publique sem minha
  aprovação específica sobre vídeo, legenda e conta. Se faltar informação
  essencial, pergunte antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Conto Narrado (Mundo com uma Regra)" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Regra e protagonista: nesse mundo, quem dorme acorda no corpo de quem
  pensou nele por último; a protagonista é uma vigia noturna fictícia que
  nunca dorme no horário dos outros
- Duração e plataforma: 2 a 3 minutos, vídeo vertical
- Narração: narração por TTS, com a ferramenta que eu já uso
- Ferramentas: geração de imagem, edição com FFmpeg ou equivalente e
  transcrição com tempo de cada palavra
- Pasta e aprovação: na pasta do projeto do conto; eu aprovo vídeo, legenda
  e conta antes de publicar

Regras da execução:
- A primeira frase é a regra do mundo, dita em 2 a 4 segundos sobre plano
  geral. Nada de saudação, título ou intro: quem assiste decide em segundos
  se fica.
- Siga o arco: regra, exemplos da regra com 2 a 4 personagens, "menos eu",
  alguém próximo planta uma frase, perda, a coisa piora, o protagonista
  quebra a regra, acontece o contrário do medo, o mundo inteiro muda, frase-
  espelho e pergunta de votação. Roteiro de 520 a 620 palavras para 2 a 3
  minutos, cerca de 4,1 palavras por segundo, frases curtas em primeira
  pessoa.
- Um elemento visual da regra presente em todo plano, crescendo até o fim: é
  o fio que costura planos diferentes num mundo só.
- História inventada é inventada: nenhum fato ou número real sem fonte
  dentro da ficção como se fosse verdade. Nunca reproduza história,
  personagens ou falas de outro criador.
- Gere a narração e mapeie o tempo de cada palavra; cada plano começa no
  início de uma palavra, média de 1,1 a 1,3 segundo por plano, nenhum abaixo
  de 0,7 segundo, câmera sempre em movimento. Legenda de uma palavra por
  vez, maiúscula, no centro da tela. Texto na tela só dentro da cena até o
  cartão final de votação.
- Sons presos a palavras específicas, com lista de qual som entra em qual
  palavra e níveis relativos à voz, mix em torno de -14 LUFS. Se o roteiro
  mudar, remapeie as palavras antes de ajustar os planos.
- Cada vídeo é uma pasta com 4 arquivos editáveis — roteiro, elenco, cenas e
  sons — e o motor de render não muda entre vídeos: troca-se o dado,
  reaproveita-se a máquina.
- Portões de qualidade antes de entregar: folha de contato com o meio de
  cada plano conferida, teste de 10 segundos com som, prévia completa em
  720p aprovada e só então o final em 1080 por 1920. Não publique sem minha
  aprovação específica sobre vídeo, legenda e conta. Se faltar informação
  essencial, pergunte antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: o conto nasce com a regra na primeira frase, arco completo, planos ancorados palavra a palavra e a escada folha de contato, teste de 10 segundos, prévia 720p e final, aguardando a sua aprovação para publicar.

## Como conferir a resposta do agente

- **Regra na primeira frase**, sem saudação nem título, e arco completo até a votação.
- **Contagem do roteiro** dentro da faixa de palavras para a duração alvo.
- **Planos ancorados em palavras**, média e mínimo respeitados, legenda sem cobrir rosto.
- **Escada de aprovação:** folha de contato, teste de 10 segundos, prévia 720p, final.
- **Nada copiado:** personagens e falas novos, nenhum número real sem fonte.

## Limites deste prompt

O prompt pede o conto; ele não instala ferramentas de geração, TTS ou render e não garante alcance. O formato não salva regra fraca: se a regra não gera consequência visível, não há exemplo, perda nem virada, e o arco desmonta antes da edição. Transcrição por palavra erra em fala rápida ou nome próprio, e render final é a etapa cara — pular a prévia descobre o erro depois do render completo. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Começar com saudação ou título**, gastando os segundos da regra com o canal.
- **Mudar o roteiro depois de ancorar os planos** sem remapear as palavras.
- **Plano abaixo de 0,7 segundo** para dar ritmo, virando piscada ilegível.
- **Copiar personagem ou fala** de conto que fez sucesso: o formato é reaproveitável, a história não.

## Critério de pronto e evidência

O pedido está bem executado quando o roteiro segue o arco e a faixa de palavras, cada plano está ancorado numa palavra dentro da média e do mínimo, a legenda de uma palavra por vez não cobre rosto, a folha de contato foi conferida, teste e prévia foram aprovados e o final está no formato com a mix no alvo — com a pasta do projeto permitindo re-renderizar o mesmo vídeo.

## Privacidade

Personagens, falas e mundo são inventados; nenhum dado pessoal real entra no roteiro, no elenco ou nas imagens. Voz gravada de pessoa real só com decisão dela, registrada. Credencial de ferramenta de geração ou TTS nunca vai para arquivo do projeto — só referência ao cofre. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
