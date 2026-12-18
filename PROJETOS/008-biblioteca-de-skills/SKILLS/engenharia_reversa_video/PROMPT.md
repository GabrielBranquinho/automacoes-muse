# Prompt pronto — Engenharia Reversa de Vídeo

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a análise mensurável de um vídeo de referência. Em linguagem simples: desmontar um vídeo que funcionou para entender por quê, medindo em vez de achar — quantos cortes por segundo, em que instante a legenda troca, onde o gancho termina — e sair com regras de edição concretas para o seu próprio conteúdo, com a sua cara e o seu roteiro.

O prompt já carrega a regra de ouro que não pode ficar de fora: separar o tempo todo o que foi medido, o que é estimativa, o que é interpretação e o que ficou não verificado. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<FONTE>` | Você tem o arquivo do vídeo ou só o link; sem arquivo, a limitação é declarada. | tenho o arquivo local de um vídeo fictício de 40 segundos de uma conta de culinária rápida |
| `<OBJETIVO>` | O que você quer aprender: ritmo, gancho, legenda, estrutura ou visual. | ritmo de cortes e comportamento da legenda, para aplicar nos meus vídeos de receitas |
| `<FERRAMENTAS>` | Ferramentas disponíveis: FFmpeg e ffprobe, transcrição, extração de frames. | FFmpeg e ffprobe, transcrição com tempos e extração de frames amostrados |
| `<ONDE_REGISTRO>` | Onde ficam o registro da análise e os frames amostrados. | na pasta de análises do projeto, com registro estruturado, resumo e frames |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Engenharia Reversa de Vídeo" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Fonte: <FONTE>
- Objetivo: <OBJETIVO>
- Ferramentas: <FERRAMENTAS>
- Onde ficam registro e frames: <ONDE_REGISTRO>

Regras da execução:
- Declare as ferramentas antes de medir: análise sem ferramenta declarada
  vira opinião com roupa de dado.
- Meça com o arquivo local e gere registro estruturado, resumo em Markdown e
  frames amostrados para olhar composição e legenda sem assistir de novo.
- Transcreva só com rota verificável de transcrição; nunca invente
  transcrição, timeline ou retenção.
- Analise as camadas: visual, áudio, edição, narrativa, cinematografia,
  gráficos, retenção potencial, técnica e timeline segundo a segundo quando
  mensurável.
- Rotule cada afirmação relevante como medido, estimativa, interpretação ou
  não verificado, explicitamente. O arquivo mostra o vídeo, não a audiência:
  retenção e alcance vivem nas métricas da plataforma, que só o dono da
  conta enxerga.
- Termine em regras concretas de edição para o meu conteúdo, sem copiar
  roteiro, identidade, falas ou promessas do criador analisado: leva-se o
  formato e a técnica, nunca o conteúdo.
- Baixar ou republicar material de terceiros respeita direitos e termos da
  plataforma; análise não é licença de reuso. Publicar a análise nomeando o
  criador é decisão minha, com os rótulos mantidos.
- Se só houver link, declare o que ficou limitado em vez de apresentar
  número inventado. Se faltar informação essencial, pergunte antes de
  executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Engenharia Reversa de Vídeo" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Fonte: tenho o arquivo local de um vídeo fictício de 40 segundos de uma
  conta de culinária rápida
- Objetivo: ritmo de cortes e comportamento da legenda, para aplicar nos
  meus vídeos de receitas
- Ferramentas: FFmpeg e ffprobe, transcrição com tempos e extração de frames
  amostrados
- Onde ficam registro e frames: na pasta de análises do projeto, com registro estruturado,
  resumo e frames

Regras da execução:
- Declare as ferramentas antes de medir: análise sem ferramenta declarada
  vira opinião com roupa de dado.
- Meça com o arquivo local e gere registro estruturado, resumo em Markdown e
  frames amostrados para olhar composição e legenda sem assistir de novo.
- Transcreva só com rota verificável de transcrição; nunca invente
  transcrição, timeline ou retenção.
- Analise as camadas: visual, áudio, edição, narrativa, cinematografia,
  gráficos, retenção potencial, técnica e timeline segundo a segundo quando
  mensurável.
- Rotule cada afirmação relevante como medido, estimativa, interpretação ou
  não verificado, explicitamente. O arquivo mostra o vídeo, não a audiência:
  retenção e alcance vivem nas métricas da plataforma, que só o dono da
  conta enxerga.
- Termine em regras concretas de edição para o meu conteúdo, sem copiar
  roteiro, identidade, falas ou promessas do criador analisado: leva-se o
  formato e a técnica, nunca o conteúdo.
- Baixar ou republicar material de terceiros respeita direitos e termos da
  plataforma; análise não é licença de reuso. Publicar a análise nomeando o
  criador é decisão minha, com os rótulos mantidos.
- Se só houver link, declare o que ficou limitado em vez de apresentar
  número inventado. Se faltar informação essencial, pergunte antes de
  executar.
```

Resultado esperado desse pedido, em linguagem simples: a análise entrega números medidos com rótulos separados, frames amostrados e regras de edição aplicáveis ao seu conteúdo, declarando o que ficou não verificado em vez de inventar retenção.

## Como conferir a resposta do agente

- **Ferramentas declaradas** e registro estruturado com resumo e frames guardados.
- **Rótulos presentes:** medido, estimativa, interpretação e não verificado separados.
- **Nenhuma retenção afirmada** sem métrica da conta analisada.
- **Regras aplicáveis ao seu conteúdo**, sem fala nem promessa copiadas.
- **Limitação declarada** quando só há link ou falta ferramenta.

## Limites deste prompt

O prompt pede a análise; sem arquivo e sem métricas da plataforma, retenção e desempenho são estimativa ou não verificados — com só o link, contagem de cortes e tempos de legenda viram chute, e a análise precisa declarar isso. Detecção automática de cortes erra em transição suave e movimento rápido, e um vídeo é uma amostra de um: regra extraída dele é hipótese de trabalho, não lei do formato. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Apresentar interpretação como medição**, afirmando queda de retenção sem métrica nenhuma.
- **Inventar transcrição ou timeline** quando não há ferramenta.
- **Copiar a fala e a promessa do criador** em vez da técnica.
- **Tirar regra definitiva de um único vídeo.**

## Critério de pronto e evidência

O pedido está bem executado quando as ferramentas estão declaradas, existe registro estruturado e resumo com frames amostrados guardados, cada afirmação relevante está rotulada e as regras finais são aplicáveis ao seu conteúdo sem copiar o criador — quem lê depois distingue dado de opinião sem confiar na memória de quem analisou.

## Privacidade

O arquivo analisado é material de terceiro: fica no ambiente de análise, não é republicado, e os frames servem ao estudo interno. Se o vídeo mostrar pessoas, placas ou documentos, a análise descreve a técnica sem reproduzir dado pessoal, e registro e frames ficam fora de pasta pública. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
