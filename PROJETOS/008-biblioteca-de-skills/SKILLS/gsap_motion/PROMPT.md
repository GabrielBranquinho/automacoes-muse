# Prompt pronto — Motion com GSAP

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo uma animação curta e legível com GSAP — a biblioteca que move, amplia, apaga e revela textos e desenhos em páginas e vídeos feitos a partir de HTML, com controle fino de tempo e suavidade. Em linguagem simples: cada elemento tem entrada, ênfase e saída definidos, um foco por vez, como um apresentador que aponta para uma coisa de cada vez em vez de acenar para a tela inteira.

O prompt já carrega as regras que não podem ficar de fora: easing consistente, GSAP como arquivo local em produção, nunca CDN, e conferência dos frames renderizados. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<DESTINO_E_FORMATO>` | Onde a animação roda — vídeo renderizado, página ou apresentação — e em qual formato e duração. | vídeo vertical de 6 segundos explicando um diagrama, para publicar na minha conta fictícia de culinária |
| `<ELEMENTOS_E_FOCOS>` | Quais elementos animam e qual é o foco de cada momento. | quatro partes do diagrama da cafeteira, uma de cada vez, na ordem em que a água passa |
| `<GSAP_LOCAL>` | Se o GSAP já está disponível localmente no seu ambiente, e o caminho do arquivo. | arquivo local da biblioteca junto do projeto, na versão já registrada |
| `<RENDERIZADOR>` | Qual ferramenta renderiza o vídeo ou a página final. | renderizador HTML-para-vídeo com FFmpeg montando o arquivo final |
| `<QUEM_APROVA>` | Quem aprova o arquivo exato antes de publicar. | eu aprovo o arquivo final exato antes de publicar |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Motion com GSAP" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Destino e formato: <DESTINO_E_FORMATO>
- Elementos e focos: <ELEMENTOS_E_FOCOS>
- GSAP local: <GSAP_LOCAL>
- Renderizador: <RENDERIZADOR>
- Quem aprova: <QUEM_APROVA>

Regras da execução:
- Declare GSAP local e renderizador antes de começar.
- Um foco por vez: cada elemento tem entrada, ênfase e saída definidos, sem
  sobreposição de textos disputando a leitura. Se dois elementos precisam de
  atenção ao mesmo tempo, a sequência está errada, não o espectador.
- Easing consistente: a mesma família de curva de aceleração na peça
  inteira, durações curtas e legíveis, sem movimento decorativo que roube a
  leitura. O tempo parado no fim de cada entrada é onde a leitura acontece.
- GSAP como arquivo local em produção, nunca CDN: o render não pode depender
  de rede nem da disponibilidade de terceiros no meio do processo, e a
  animação precisa ser determinística — mesmo código, mesmos frames.
- Renderize e confira os frames dos momentos-chave: sobreposição, texto fora
  da zona segura e elemento parado sem intenção. Confira o arquivo
  exportado, não só a prévia no navegador.
- Esta skill cobre entrada, ênfase e saída de elementos; animação longa ou
  complexa de personagem está fora dela.
- Publicar exige minha aprovação sobre o arquivo exato; trocar a versão da
  biblioteca no meio de uma série é decisão minha, porque muda o movimento
  de todas as peças seguintes.
- Se GSAP ou renderizador não estiverem no ambiente, declare isso em vez de
  entregar código não renderizado como se fosse a peça. Se faltar informação
  essencial, pergunte antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Motion com GSAP" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Destino e formato: vídeo vertical de 6 segundos explicando um diagrama,
  para publicar na minha conta fictícia de culinária
- Elementos e focos: quatro partes do diagrama da cafeteira, uma de cada
  vez, na ordem em que a água passa
- GSAP local: arquivo local da biblioteca junto do projeto, na versão já
  registrada
- Renderizador: renderizador HTML-para-vídeo com FFmpeg montando o arquivo
  final
- Quem aprova: eu aprovo o arquivo final exato antes de publicar

Regras da execução:
- Declare GSAP local e renderizador antes de começar.
- Um foco por vez: cada elemento tem entrada, ênfase e saída definidos, sem
  sobreposição de textos disputando a leitura. Se dois elementos precisam de
  atenção ao mesmo tempo, a sequência está errada, não o espectador.
- Easing consistente: a mesma família de curva de aceleração na peça
  inteira, durações curtas e legíveis, sem movimento decorativo que roube a
  leitura. O tempo parado no fim de cada entrada é onde a leitura acontece.
- GSAP como arquivo local em produção, nunca CDN: o render não pode depender
  de rede nem da disponibilidade de terceiros no meio do processo, e a
  animação precisa ser determinística — mesmo código, mesmos frames.
- Renderize e confira os frames dos momentos-chave: sobreposição, texto fora
  da zona segura e elemento parado sem intenção. Confira o arquivo
  exportado, não só a prévia no navegador.
- Esta skill cobre entrada, ênfase e saída de elementos; animação longa ou
  complexa de personagem está fora dela.
- Publicar exige minha aprovação sobre o arquivo exato; trocar a versão da
  biblioteca no meio de uma série é decisão minha, porque muda o movimento
  de todas as peças seguintes.
- Se GSAP ou renderizador não estiverem no ambiente, declare isso em vez de
  entregar código não renderizado como se fosse a peça. Se faltar informação
  essencial, pergunte antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: a animação monta o diagrama um foco por vez, com easing consistente e biblioteca local, e os frames renderizados são conferidos antes de o arquivo final ir para a sua aprovação.

## Como conferir a resposta do agente

- **Um foco por vez**, com entrada, ênfase e saída de cada elemento definidos.
- **Easing único** na peça inteira e pausa de leitura no fim de cada entrada.
- **Arquivo local em produção**, nenhuma dependência de CDN no render.
- **Frames conferidos** sem sobreposição nem texto fora da zona segura.
- **Aprovação sobre o arquivo exportado**, não sobre a prévia.

## Limites deste prompt

O prompt pede a animação; ele não instala GSAP nem renderizador. A prévia no navegador pode rodar lisa e o render quadro a quadro, com a máquina sobrecarregada, pular o instante exato da ênfase — só o arquivo final mostra. Animação não conserta diagrama confuso: se a ordem não faz sentido parada, em movimento faz menos ainda. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Dois textos animando ao mesmo tempo** disputando leitura.
- **Movimento decorativo contínuo** que nunca deixa o olho pousar e ler.
- **CDN em produção**, e o render sair incompleto quando a rede falha.
- **Conferir só a prévia** e nunca o arquivo exportado.

## Critério de pronto e evidência

O pedido está bem executado quando cada elemento tem entrada, ênfase e saída com um foco por vez, o easing é consistente, o GSAP em produção é arquivo local, os frames dos momentos-chave foram conferidos sem sobreposição nem saída da zona segura e o arquivo final foi aprovado por você.

## Privacidade

A animação carrega só o conteúdo da peça: nenhum dado pessoal em texto, diagrama ou nome de arquivo. Tela de sistema real só com dados fictícios ou decisão sua sobre o que aparece, e nenhuma credencial entra no projeto. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
