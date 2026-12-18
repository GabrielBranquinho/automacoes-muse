# Prompt pronto — Vídeo com Remotion

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo um vídeo programático vertical com Remotion — a ferramenta que faz vídeo com código: em vez de arrastar clipes numa linha do tempo, as cenas são descritas em componentes e o programa renderiza quadro a quadro. Em linguagem simples: trocou o texto, o número ou a cor, renderiza de novo e sai a mesma peça atualizada, sem remontar nada na mão — o formato certo para série.

O prompt já carrega as regras que não podem ficar de fora: cenas curtas com movimento, legenda em slot fixo e zona segura, gancho no primeiro frame, teste curto antes do render completo e verificação com ffprobe e frames. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<TEMA_E_DURACAO>` | Tema, roteiro e duração alvo do vídeo. | vídeo de 18 segundos anunciando a contagem regressiva do lançamento de um livro de receitas da minha editora fictícia |
| `<NARRACAO>` | Narração em voz gravada, TTS ou sem voz. | sem voz, só texto e movimento, com trilha instrumental licenciada |
| `<FORMATO_E_DESTINO>` | Formato de saída e onde será publicado. | vertical 1080 por 1920, para publicar na conta da editora |
| `<FERRAMENTAS>` | Se Remotion, FFmpeg e ffprobe e transcrição por palavra já estão disponíveis. | Remotion, FFmpeg e ffprobe disponíveis no ambiente; sem narração, transcrição não é necessária nesta peça |
| `<QUEM_APROVA>` | Quem aprova vídeo, legenda e conta exatos antes de publicar. | eu aprovo vídeo, legenda e conta exatos antes de publicar |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Vídeo com Remotion" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Tema e duração: <TEMA_E_DURACAO>
- Narração: <NARRACAO>
- Formato e destino: <FORMATO_E_DESTINO>
- Ferramentas: <FERRAMENTAS>
- Quem aprova: <QUEM_APROVA>

Regras da execução:
- Declare Remotion e ferramentas de verificação antes de começar.
- Composição vertical 1080 por 1920, cenas de 2 a 3,5 segundos com movimento
  em toda cena; cada cena é um componente com entrada, permanência e saída
  definidos.
- Legenda de 2 a 4 palavras em slot fixo e zona segura, sempre no mesmo
  lugar, sincronizada com a fala quando houver narração pela transcrição por
  palavra; sem narração, trocando no ritmo das cenas, nunca adiantada em
  relação ao visual que ela nomeia.
- Estrutura da peça: gancho no frame 0, microganchos ao longo da peça,
  payoff e CTA único no fechamento.
- Teste curto antes do render completo: renderizar os primeiros segundos
  para conferir movimento e legenda custa minutos; descobrir o erro no
  render inteiro custa a hora.
- Verifique o render com ffprobe e frames extraídos antes de entregar:
  resolução, codec, áudio, sobreposição, zona segura e cena parada. O código
  estar certo não garante o arquivo certo; quem se entrega é o arquivo.
- Nunca finja sincronia labial que não existe. Dado factual no roteiro
  precisa de fonte; sem fonte, não entra como fato. Publicar exige minha
  aprovação sobre vídeo, legenda e conta exatos.
- Se o Remotion não estiver no ambiente, declare isso em vez de entregar
  código como se fosse o vídeo. Se faltar informação essencial, pergunte
  antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Vídeo com Remotion" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Tema e duração: vídeo de 18 segundos anunciando a contagem regressiva do
  lançamento de um livro de receitas da minha editora fictícia
- Narração: sem voz, só texto e movimento, com trilha instrumental
  licenciada
- Formato e destino: vertical 1080 por 1920, para publicar na conta da
  editora
- Ferramentas: Remotion, FFmpeg e ffprobe disponíveis no ambiente; sem
  narração, transcrição não é necessária nesta peça
- Quem aprova: eu aprovo vídeo, legenda e conta exatos antes de publicar

Regras da execução:
- Declare Remotion e ferramentas de verificação antes de começar.
- Composição vertical 1080 por 1920, cenas de 2 a 3,5 segundos com movimento
  em toda cena; cada cena é um componente com entrada, permanência e saída
  definidos.
- Legenda de 2 a 4 palavras em slot fixo e zona segura, sempre no mesmo
  lugar, sincronizada com a fala quando houver narração pela transcrição por
  palavra; sem narração, trocando no ritmo das cenas, nunca adiantada em
  relação ao visual que ela nomeia.
- Estrutura da peça: gancho no frame 0, microganchos ao longo da peça,
  payoff e CTA único no fechamento.
- Teste curto antes do render completo: renderizar os primeiros segundos
  para conferir movimento e legenda custa minutos; descobrir o erro no
  render inteiro custa a hora.
- Verifique o render com ffprobe e frames extraídos antes de entregar:
  resolução, codec, áudio, sobreposição, zona segura e cena parada. O código
  estar certo não garante o arquivo certo; quem se entrega é o arquivo.
- Nunca finja sincronia labial que não existe. Dado factual no roteiro
  precisa de fonte; sem fonte, não entra como fato. Publicar exige minha
  aprovação sobre vídeo, legenda e conta exatos.
- Se o Remotion não estiver no ambiente, declare isso em vez de entregar
  código como se fosse o vídeo. Se faltar informação essencial, pergunte
  antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: o vídeo é montado por componentes reproduzíveis, com teste curto antes do render completo e verificação do arquivo final antes de ir para a sua aprovação.

## Como conferir a resposta do agente

- **Composição no formato combinado**, cenas curtas com movimento em toda cena.
- **Legenda em slot fixo** e zona segura, sincronizada quando há narração.
- **Teste curto feito** antes do render completo.
- **Arquivo final verificado** com ffprobe e frames, sem sobreposição nem cena parada.
- **Aprovação obtida** sobre vídeo, legenda e conta exatos.

## Limites deste prompt

O prompt pede o vídeo; ele não instala o Remotion e não garante desempenho. Render em CPU pode ser lento, e composição com efeito pesado em todos os quadros leva muito mais tempo do que a duração sugere. Componente reutilizável propaga acerto e erro: legenda fora da zona segura no componente sai errada em todos os episódios até alguém conferir um frame. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Renderizar a peça inteira sem teste curto** e descobrir o erro no fim.
- **Legenda mudando de lugar a cada cena**, obrigando o olho a caçar texto.
- **Cena parada** porque o componente só tem entrada e nenhum movimento de permanência.
- **Conferir o código e a prévia**, nunca o arquivo exportado.

## Critério de pronto e evidência

O pedido está bem executado quando a composição está no formato combinado, as cenas curtas têm movimento, a legenda está em slot fixo e zona segura e sincronizada quando há narração, há gancho no frame 0, payoff e CTA único, ffprobe e frames do arquivo final foram conferidos e dado factual tem fonte ou ficou fora.

## Privacidade

A peça carrega só o conteúdo dela: nenhum dado pessoal em texto, imagem ou nome de arquivo sem a sua decisão. Credencial de render ou TTS nunca vai no código do projeto — só referência ao cofre, porque código de vídeo costuma ser compartilhado e segredo dentro dele viaja junto. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
