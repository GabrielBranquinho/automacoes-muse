# Prompt pronto — Produzir Vídeo Dinâmico

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo um vídeo curto dinâmico sem você aparecer na câmera. Em linguagem simples: a tela mostra diagrama, objeto, texto e movimento enquanto a narração conduz; prova ou gancho já no primeiro frame, cortes frequentes com ritmo variado, movimento em toda cena e legenda curta que acompanha a fala sem cobrir o conteúdo.

O prompt já carrega as regras que não podem ficar de fora: nada de introdução lenta, visual mostrando o mecanismo que a voz nomeia, CTA único e verificação do arquivo final com ffprobe e frames antes da entrega. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<TEMA_E_DURACAO>` | Tema, roteiro e duração alvo do vídeo. | vídeo de 24 segundos sobre organizar a despensa por ordem de uso, para a minha conta fictícia de organização doméstica |
| `<NARRACAO>` | Narração em voz gravada, TTS ou só texto na tela. | narração por TTS, com a ferramenta que eu já uso |
| `<FORMATO_E_PLATAFORMA>` | Formato de saída e plataforma de publicação. | vídeo vertical 1080 por 1920, para publicar na minha conta |
| `<IDENTIDADE_VISUAL>` | Identidade visual da conta — paleta, tipografia e grade — ou criar. | a identidade que a conta já usa, sem reinventar |
| `<FERRAMENTAS>` | Ferramentas disponíveis: renderizador, FFmpeg e ffprobe, diagramas, análise de áudio. | renderizador que eu já uso, FFmpeg e ffprobe para verificação e diagramas do mecanismo |
| `<REGRAS_DO_DONO>` | Regras de edição já combinadas com você, ou nenhuma. | legenda nunca sobre o elemento principal e nenhum dado factual sem fonte |
| `<QUEM_APROVA>` | Quem aprova vídeo, legenda e conta exatos antes de publicar. | eu aprovo vídeo, legenda e conta exatos antes de publicar |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Produzir Vídeo Dinâmico" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Tema e duração: <TEMA_E_DURACAO>
- Narração: <NARRACAO>
- Formato e plataforma: <FORMATO_E_PLATAFORMA>
- Identidade visual: <IDENTIDADE_VISUAL>
- Ferramentas: <FERRAMENTAS>
- Regras do dono: <REGRAS_DO_DONO>
- Quem aprova: <QUEM_APROVA>

Regras da execução:
- Declare renderizador e ferramentas de verificação antes de começar.
- Prova ou gancho no primeiro frame: quem abre o vídeo vê de imediato o
  resultado, o erro ou a promessa. Nada de introdução lenta com logo e
  saudação.
- Cortes com ritmo variado: corte até 2 segundos no início e cenas de 2 a
  3,5 segundos, com movimento em toda cena e sem metrônomo — corte sempre no
  mesmo intervalo vira relógio e o olho desliga.
- Legendas curtas de 2 a 4 palavras, sincronizadas com a fala, na faixa que
  a plataforma não cobre e sem tampar o elemento principal.
- Visual que mostra o mecanismo: diagramas e elementos mostram como a coisa
  funciona no instante em que a voz nomeia aquilo. Se o visual não ensina,
  ele está competindo com a narração.
- CTA único no fechamento, um pedido só, com razão para agir.
- Verifique antes de entregar com ffprobe e frames extraídos do arquivo
  final — resolução, codec, duração, áudio, zona segura e cena parada.
  Conferir o arquivo é conferir o que o público recebe, não a prévia do
  editor.
- Nunca finja sincronia labial que não existe. Dado factual no roteiro
  precisa de fonte; sem fonte, não entra como fato. Publicar exige minha
  aprovação sobre vídeo, legenda e conta exatos. Se faltar informação
  essencial, pergunte antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Produzir Vídeo Dinâmico" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Tema e duração: vídeo de 24 segundos sobre organizar a despensa por ordem
  de uso, para a minha conta fictícia de organização doméstica
- Narração: narração por TTS, com a ferramenta que eu já uso
- Formato e plataforma: vídeo vertical 1080 por 1920, para publicar na minha
  conta
- Identidade visual: a identidade que a conta já usa, sem reinventar
- Ferramentas: renderizador que eu já uso, FFmpeg e ffprobe para verificação
  e diagramas do mecanismo
- Regras do dono: legenda nunca sobre o elemento principal e nenhum dado
  factual sem fonte
- Quem aprova: eu aprovo vídeo, legenda e conta exatos antes de publicar

Regras da execução:
- Declare renderizador e ferramentas de verificação antes de começar.
- Prova ou gancho no primeiro frame: quem abre o vídeo vê de imediato o
  resultado, o erro ou a promessa. Nada de introdução lenta com logo e
  saudação.
- Cortes com ritmo variado: corte até 2 segundos no início e cenas de 2 a
  3,5 segundos, com movimento em toda cena e sem metrônomo — corte sempre no
  mesmo intervalo vira relógio e o olho desliga.
- Legendas curtas de 2 a 4 palavras, sincronizadas com a fala, na faixa que
  a plataforma não cobre e sem tampar o elemento principal.
- Visual que mostra o mecanismo: diagramas e elementos mostram como a coisa
  funciona no instante em que a voz nomeia aquilo. Se o visual não ensina,
  ele está competindo com a narração.
- CTA único no fechamento, um pedido só, com razão para agir.
- Verifique antes de entregar com ffprobe e frames extraídos do arquivo
  final — resolução, codec, duração, áudio, zona segura e cena parada.
  Conferir o arquivo é conferir o que o público recebe, não a prévia do
  editor.
- Nunca finja sincronia labial que não existe. Dado factual no roteiro
  precisa de fonte; sem fonte, não entra como fato. Publicar exige minha
  aprovação sobre vídeo, legenda e conta exatos. Se faltar informação
  essencial, pergunte antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: o vídeo nasce com prova no primeiro frame, cenas curtas com movimento, legendas em zona segura e verificação do arquivo final antes de ir para a sua aprovação.

## Como conferir a resposta do agente

- **Prova ou gancho no primeiro frame**, sem introdução lenta.
- **Cenas no ritmo combinado**, com movimento e sem metrônomo.
- **Legendas curtas e sincronizadas**, dentro da zona segura.
- **Visual ensinando o mecanismo** que a voz nomeia, não decorando.
- **Arquivo final verificado** com ffprobe e frames, e aprovação obtida.

## Limites deste prompt

O prompt pede o vídeo; ele não instala ferramentas de render e não garante alcance. Vídeo tecnicamente perfeito numa conta sem distribuição pode ter poucas visualizações, e trocar o formato a cada vídeo por causa disso impede qualquer aprendizado. Corte frequente não salva roteiro sem promessa: ritmo acelera o que existe, inclusive o vazio. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Introdução lenta** com logo e saudação antes da promessa.
- **Corte sempre no mesmo intervalo**, virando metrônomo.
- **Cena parada** esperando a narração acabar.
- **Entregar sem verificar o arquivo final**, só a prévia do editor.

## Critério de pronto e evidência

O pedido está bem executado quando há prova ou gancho no primeiro frame, as cenas estão no ritmo combinado com movimento variado, as legendas curtas estão sincronizadas e em zona segura, o visual mostra o mecanismo, o CTA é único, ffprobe e frames do arquivo final foram conferidos e dado factual tem fonte ou ficou fora do roteiro.

## Privacidade

Sem pessoa na câmera, o risco muda de lugar: foto de ambiente real pode mostrar endereço, documento, tela com dado pessoal ou rotina da casa. Use material próprio com a sua decisão sobre o que aparece, ou material fictício; voz gravada de pessoa real só com decisão dela. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
