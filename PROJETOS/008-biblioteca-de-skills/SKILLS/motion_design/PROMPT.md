# Prompt pronto — Motion Design

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a direção de motion design de um vídeo curto ou peça visual. Em linguagem simples: decidir antes de renderizar o que entra, o que sai, onde cada coisa mora na tela e qual é o foco de cada momento — storyboard cena a cena, folha de estilo única para a série e grade fixa separando onde vai o gráfico e onde vai a legenda.

O prompt já carrega as regras que não podem ficar de fora: direção antes do render, legenda nunca sobre o elemento principal, revisão por frames renderizados e regras de edição que você já combinou mandando na peça. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<FORMATO_E_DESTINO>` | Formato, duração e onde a peça será publicada. | abertura animada de 8 segundos em vídeo vertical, para a minha série fictícia de vídeos de confeitaria |
| `<FOLHA_DE_ESTILO>` | Se existe folha de estilo — paleta, tipografia, grade — ou ela nasce nesta peça. | a folha de estilo que a série já usa, sem reinventar paleta nem tipografia |
| `<FERRAMENTAS>` | Ferramentas de animação e render disponíveis no seu ambiente. | a ferramenta de animação e o renderizador que eu já uso |
| `<REGRAS_DO_DONO>` | Regras de edição já combinadas com você que a peça deve seguir. | nenhuma legenda sobre o elemento principal e selo final fora da faixa do nome da conta |
| `<QUEM_APROVA>` | Quem aprova vídeo, legenda e conta exatos antes de publicar. | eu aprovo vídeo, legenda e conta exatos antes de publicar |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Motion Design" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Formato e destino: <FORMATO_E_DESTINO>
- Folha de estilo: <FOLHA_DE_ESTILO>
- Ferramentas: <FERRAMENTAS>
- Regras do dono: <REGRAS_DO_DONO>
- Quem aprova: <QUEM_APROVA>

Regras da execução:
- Declare as ferramentas de animação e render antes de começar.
- Storyboard antes do render, cena a cena, com o que entra, o que sai e qual
  é o foco. Storyboard é o desenho barato da peça: errar nele custa minutos;
  errar no render custa o render inteiro. Peça com várias cenas não se
  renderiza sem storyboard.
- Folha de estilo única: paleta e tipografia únicas para a série inteira,
  porque é a repetição que cria reconhecimento. Cada peça nova herda a
  folha, não reinventa.
- Grade fixa de zonas: gráfico numa faixa, legenda noutra, legenda nunca
  sobre o elemento principal, margens seguras respeitando a área que a
  plataforma cobre com botões, nome da conta e legenda automática.
- Revisão por frames renderizados, não só pela prévia: zero sobreposição de
  caixas de texto e nada fora da zona segura, amostrando os momentos de
  troca de cena e de entrada de texto.
- Siga as regras de edição que eu já tiver definido para o projeto; sem
  regra definida, proponha e confirme antes de renderizar a versão final.
  Nunca copie identidade em movimento de terceiros.
- Publicar exige minha aprovação sobre vídeo, legenda e conta exatos; mudar
  a folha de estilo no meio da série é decisão minha.
- Se não houver ferramenta de animação ou render, entregue storyboard e
  folha de estilo e declare que o render não foi feito. Se faltar informação
  essencial, pergunte antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Motion Design" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Formato e destino: abertura animada de 8 segundos em vídeo vertical, para
  a minha série fictícia de vídeos de confeitaria
- Folha de estilo: a folha de estilo que a série já usa, sem reinventar
  paleta nem tipografia
- Ferramentas: a ferramenta de animação e o renderizador que eu já uso
- Regras do dono: nenhuma legenda sobre o elemento principal e selo final
  fora da faixa do nome da conta
- Quem aprova: eu aprovo vídeo, legenda e conta exatos antes de publicar

Regras da execução:
- Declare as ferramentas de animação e render antes de começar.
- Storyboard antes do render, cena a cena, com o que entra, o que sai e qual
  é o foco. Storyboard é o desenho barato da peça: errar nele custa minutos;
  errar no render custa o render inteiro. Peça com várias cenas não se
  renderiza sem storyboard.
- Folha de estilo única: paleta e tipografia únicas para a série inteira,
  porque é a repetição que cria reconhecimento. Cada peça nova herda a
  folha, não reinventa.
- Grade fixa de zonas: gráfico numa faixa, legenda noutra, legenda nunca
  sobre o elemento principal, margens seguras respeitando a área que a
  plataforma cobre com botões, nome da conta e legenda automática.
- Revisão por frames renderizados, não só pela prévia: zero sobreposição de
  caixas de texto e nada fora da zona segura, amostrando os momentos de
  troca de cena e de entrada de texto.
- Siga as regras de edição que eu já tiver definido para o projeto; sem
  regra definida, proponha e confirme antes de renderizar a versão final.
  Nunca copie identidade em movimento de terceiros.
- Publicar exige minha aprovação sobre vídeo, legenda e conta exatos; mudar
  a folha de estilo no meio da série é decisão minha.
- Se não houver ferramenta de animação ou render, entregue storyboard e
  folha de estilo e declare que o render não foi feito. Se faltar informação
  essencial, pergunte antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: a peça é dirigida no storyboard com folha de estilo herdada e grade fixa, renderizada e revisada frame a frame antes de ir para a sua aprovação sobre vídeo, legenda e conta exatos.

## Como conferir a resposta do agente

- **Storyboard cena a cena** com foco definido antes de qualquer render.
- **Folha de estilo herdada**, sem paleta ou fonte nova no meio da série.
- **Grade respeitada:** legenda fora do elemento principal e dentro da zona segura.
- **Frames renderizados revisados**, sem sobreposição de texto.
- **Regras suas seguidas** ou propostas e confirmadas antes do final.

## Limites deste prompt

O prompt pede a direção; motion não compensa roteiro fraco nem garante retenção — abertura linda de 8 segundos antes de um vídeo sem promessa só atrasa o momento em que o espectador decide sair. A revisão por frames amostra momentos, e defeito de dois quadros entre amostras pode escapar: amostrar nas trocas de cena reduz, não elimina. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Renderizar direto, sem storyboard**, e descobrir a sequência errada no arquivo final.
- **Paleta e fonte novas a cada peça** da série.
- **Legenda sobre o gráfico ou sobre o rosto**, porque a grade não foi fixada.
- **Revisar só a prévia** e nunca os frames do render.

## Critério de pronto e evidência

O pedido está bem executado quando existe storyboard cena a cena com foco definido, a folha de estilo única está registrada, a grade de zonas foi respeitada com a legenda fora do elemento principal, os frames renderizados foram revisados sem sobreposição nem saída da zona segura e a aprovação sobre vídeo, legenda e conta exatos foi obtida.

## Privacidade

A peça carrega só o conteúdo dela: nenhum dado pessoal em texto, imagem ou nome de arquivo sem a sua decisão. Tela de sistema real só com dados fictícios ou decisão registrada, e credencial de ferramenta nunca vai em arquivo do projeto. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
