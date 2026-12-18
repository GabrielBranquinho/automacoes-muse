# Prompt pronto — Infográfico Animado (Raio-X 9:16)

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo um vídeo curto vertical explicativo com cara de infográfico animado. Em linguagem simples: em vez de uma pessoa falando para a câmera, quem fala é o gráfico — setas, barras, contadores e desenhos animados mostrando o que a voz diz, sobre fundo escuro editorial, com legenda palavra por palavra embaixo. O ritmo tem forma fixa: quatro batidas em 12 a 15 segundos — gancho, mecanismo, virada e síntese.

O prompt já carrega as regras que não podem ficar de fora: formato e zona segura, gráfico que mostra o mecanismo em vez de caixinha de texto, dado só com fonte primária e auto-auditoria de frames, áudio e loudness antes da entrega. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<TEMA_E_MECANISMO>` | O tema e qual mecanismo o gráfico precisa mostrar por dentro. | por que a garrafa térmica fictícia mantém o café quente, mostrando o vácuo entre as paredes |
| `<DURACAO_E_PLATAFORMA>` | Duração alvo e plataforma. | 14 segundos, vídeo vertical 9:16 |
| `<NARRACAO>` | Narração em voz gravada ou TTS, e qual ferramenta. | narração por TTS em trechos naturais, com a ferramenta que eu já uso |
| `<FERRAMENTAS>` | Ferramentas disponíveis: desenho vetorial, FFmpeg, transcrição por palavra, efeitos licenciados. | desenho vetorial, FFmpeg, transcrição por palavra e efeitos sonoros com licença compatível |
| `<FONTES_DOS_DADOS>` | A fonte primária de cada dado ou número que entra no roteiro. | nenhum número factual afirmado; o mecanismo é mostrado como ilustração, sem contador de medição |
| `<QUEM_APROVA>` | Quem aprova vídeo, legenda e conta antes de publicar. | eu aprovo vídeo, legenda e conta exatos antes de publicar |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Infográfico Animado (Raio-X 9:16)" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Tema e mecanismo: <TEMA_E_MECANISMO>
- Duração e plataforma: <DURACAO_E_PLATAFORMA>
- Narração: <NARRACAO>
- Ferramentas: <FERRAMENTAS>
- Fontes dos dados: <FONTES_DOS_DADOS>
- Quem aprova: <QUEM_APROVA>

Regras da execução:
- Comece por 10 a 15 segundos; só alongue depois de teste aprovado. Formato
  1080 por 1920, 30 quadros por segundo, com área útil e faixa exclusiva da
  legenda respeitadas: fora da zona segura, a interface da plataforma cobre
  o conteúdo.
- Roteiro em 4 batidas: gancho imediato com dado ou tempo, sem saudação; o
  mecanismo interno mostrado no gráfico; a virada ou o erro prático; síntese
  memorável ligando os marcos anteriores. Frases curtas em português
  natural, sem adjetivos vazios.
- Uma cor de acento por batida, e a troca de cor marca a virada. Fundo
  escuro editorial com textura sutil, nunca fundo chapado nem vídeo borrado
  atrás. Cada cena tem etiqueta de contexto, gráfico vetorial animado
  central que mostra o que a voz diz — nunca caixinha de texto no lugar do
  gráfico — e título de 1 a 3 palavras com uma palavra acesa.
- Movimento contínuo: nada parado por mais de 0,5 segundo. Legenda palavra
  por palavra na faixa inferior exclusiva, nunca sobre o gráfico central,
  destacando a palavra falada.
- Dado sem fonte primária não entra como fato. Contador animado com número
  inventado parece medição e ensina errado com cara de precisão: gráfico
  ilustrativo se lê como ilustração, número afirmado precisa de fonte
  registrada.
- Áudio: narração em trechos naturais, nunca picotada, tempos por palavra
  via transcrição; efeitos sonoros reais com licença compatível, de 10 a 14
  dB abaixo da voz, nunca bipes sintetizados; loudness masterizada no alvo
  do projeto.
- Auto-auditoria antes de entregar: quadros inspecionados em 15, 40, 70 e 92
  por cento da duração, nenhum trecho preto indevido, diferença entre áudio
  e vídeo menor que 0,15 segundo e loudness conferida.
- Não publique sem minha aprovação específica sobre vídeo, legenda e conta.
  Se faltar informação essencial, pergunte antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Infográfico Animado (Raio-X 9:16)" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Tema e mecanismo: por que a garrafa térmica fictícia mantém o café quente,
  mostrando o vácuo entre as paredes
- Duração e plataforma: 14 segundos, vídeo vertical 9:16
- Narração: narração por TTS em trechos naturais, com a ferramenta que eu já
  uso
- Ferramentas: desenho vetorial, FFmpeg, transcrição por palavra e efeitos
  sonoros com licença compatível
- Fontes dos dados: nenhum número factual afirmado; o mecanismo é mostrado
  como ilustração, sem contador de medição
- Quem aprova: eu aprovo vídeo, legenda e conta exatos antes de publicar

Regras da execução:
- Comece por 10 a 15 segundos; só alongue depois de teste aprovado. Formato
  1080 por 1920, 30 quadros por segundo, com área útil e faixa exclusiva da
  legenda respeitadas: fora da zona segura, a interface da plataforma cobre
  o conteúdo.
- Roteiro em 4 batidas: gancho imediato com dado ou tempo, sem saudação; o
  mecanismo interno mostrado no gráfico; a virada ou o erro prático; síntese
  memorável ligando os marcos anteriores. Frases curtas em português
  natural, sem adjetivos vazios.
- Uma cor de acento por batida, e a troca de cor marca a virada. Fundo
  escuro editorial com textura sutil, nunca fundo chapado nem vídeo borrado
  atrás. Cada cena tem etiqueta de contexto, gráfico vetorial animado
  central que mostra o que a voz diz — nunca caixinha de texto no lugar do
  gráfico — e título de 1 a 3 palavras com uma palavra acesa.
- Movimento contínuo: nada parado por mais de 0,5 segundo. Legenda palavra
  por palavra na faixa inferior exclusiva, nunca sobre o gráfico central,
  destacando a palavra falada.
- Dado sem fonte primária não entra como fato. Contador animado com número
  inventado parece medição e ensina errado com cara de precisão: gráfico
  ilustrativo se lê como ilustração, número afirmado precisa de fonte
  registrada.
- Áudio: narração em trechos naturais, nunca picotada, tempos por palavra
  via transcrição; efeitos sonoros reais com licença compatível, de 10 a 14
  dB abaixo da voz, nunca bipes sintetizados; loudness masterizada no alvo
  do projeto.
- Auto-auditoria antes de entregar: quadros inspecionados em 15, 40, 70 e 92
  por cento da duração, nenhum trecho preto indevido, diferença entre áudio
  e vídeo menor que 0,15 segundo e loudness conferida.
- Não publique sem minha aprovação específica sobre vídeo, legenda e conta.
  Se faltar informação essencial, pergunte antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: o vídeo explica o mecanismo em quatro batidas com gráfico animado e legenda palavra por palavra, passa pela auto-auditoria de quadros, áudio e loudness e aguarda a sua aprovação específica para publicar.

## Como conferir a resposta do agente

- **Quatro batidas** no roteiro e no gráfico, com a cor marcando a virada.
- **Zona segura e faixa da legenda** respeitadas, legenda fora do gráfico central.
- **Nada parado** por mais de 0,5 segundo e nenhum número sem fonte.
- **Auto-auditoria feita:** quadros nos quatro pontos, sem preto indevido, áudio e vídeo alinhados.
- **Aprovação específica** sobre vídeo, legenda e conta antes de publicar.

## Limites deste prompt

O prompt pede o vídeo; ele não instala ferramentas nem fornece efeitos licenciados. O formato comprime: mecanismo com muitas etapas não cabe em 4 batidas sem virar lista corrida, e aí o tema pede outro formato ou uma série. Render em CPU leva tempo, e vídeo longo neste formato multiplica quadros desenhados um a um — começar curto é também economia de render. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Caixinha de texto no lugar do gráfico**, legendando a voz duas vezes em vez de mostrar o mecanismo.
- **Legenda sobre o gráfico central** ou fora da faixa exclusiva.
- **Número sem fonte com contador animado**, parecendo medição.
- **Publicar sem a auto-auditoria** porque o render terminou.

## Critério de pronto e evidência

O pedido está bem executado quando as 4 batidas estão no roteiro e no gráfico, formato e zona segura foram respeitados, a legenda palavra por palavra ficou fora do gráfico central, nada ficou parado além do limite, o áudio foi masterizado no alvo, a auto-auditoria foi feita e cada dado afirmado tem fonte primária registrada.

## Privacidade

Tema, roteiro e gráficos são novos e sem dado pessoal. Efeitos sonoros e fontes tipográficas entram só com licença compatível registrada; voz gravada de pessoa real só com decisão dela. Credencial de TTS ou de banco de efeitos nunca vai em arquivo do projeto. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
