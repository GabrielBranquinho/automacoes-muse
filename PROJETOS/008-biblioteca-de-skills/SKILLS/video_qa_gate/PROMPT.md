# Prompt pronto — Video QA Gate

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo o portão de qualidade de um vídeo antes da entrega e da publicação. Em linguagem simples: conferir o arquivo final de verdade — propriedades técnicas do render, legendas quadro a quadro contra as palavras faladas, coerência de avatar e de afirmações, fundo, transições, identidade, fala e ritmo — e pontuar cada dimensão honestamente, sem inflar nota para alcançar meta.

O prompt já carrega as regras que não podem ficar de fora: falha verificável listada, corrigida e reconferida; teto da rota declarado quando as iterações estacionam; e nenhuma publicação sem a sua aprovação sobre vídeo, legenda e conta exatos. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<BRIEF>` | O brief do vídeo: formato, duração, estilo de legenda, avatar ou sem avatar, marca e CTA. | vídeo vertical de 30 segundos da minha conta fictícia de confeitaria, legenda curta com palavra principal destacada, sem avatar, marca no início e CTA único de salvamento |
| `<REFERENCIA>` | Se existe vídeo ou imagem de referência cuja identidade precisa persistir. | nenhuma referência de personagem; a identidade a preservar é a da embalagem fictícia que aparece no vídeo |
| `<NOTA_ALVO>` | A nota-alvo por dimensão, se houver, e o que acontece se o teto da rota ficar abaixo dela. | nota-alvo combinada por dimensão; se o teto da rota ficar abaixo, declarar o teto e propor troca de rota em vez de repetir o mesmo pedido |
| `<REGRAS_PUBLICACAO>` | As regras de publicação da conta: conector oficial, aplicativo do dono, rótulo de IA. | publicar só pelo conector oficial ou pelo meu aplicativo, com rótulo de conteúdo de IA, nunca por login automatizado no navegador |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Video QA Gate" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Brief: <BRIEF>
- Referência: <REFERENCIA>
- Nota-alvo: <NOTA_ALVO>
- Regras de publicação: <REGRAS_PUBLICACAO>

Regras da execução:
- Anuncie as ferramentas que vai usar antes de começar a conferência. Este
  portão não substitui minha aprovação sobre vídeo, legenda e conta exatos,
  e nota se mede, não se ajusta para alcançar meta.
- Inspecione o render tecnicamente no arquivo final: resolução, codec,
  bitrate, metadados de rotação e trilhas de áudio. Renderize de novo com
  bitrate mais forte se o arquivo parecer mole ou blocado em tamanho cheio,
  limpe rotação indesejada, ouça a trilha inteira e corrija loudness antes
  da entrega.
- Confira as legendas quadro a quadro: extraia frames e eventos temporizados
  do vídeo inteiro, compare cada legenda com as palavras faladas que ela
  cobre e aponte atraso, sobreposição, flicker e texto fora da zona segura.
  Meça caracteres por segundo de cada evento e divida ou encurte os rápidos
  demais para ler.
- Confira avatar e afirmações: use o avatar que eu forneci quando o brief
  pedir, sem substituir por avatar realista de IA; aponte gesto aleatório,
  estado facial que contradiz a fala e ausência de sincronia labial ou
  narração por TTS declaradas claramente. Remova prova inventada, dado
  decorativo falso e afirmação sem suporte que pareça evidência real. Marca
  cedo e CTA único e leve.
- Confira fundo, transições e rótulos: fundo precisa mudar de verdade no
  intervalo do brief, não repintura ou zoom do mesmo fundo; transições
  preenchem a tela e variam entre cenas; rótulo que nomeia conceito ou
  apresenta ilustração como demonstração real sem evidência sai ou é
  trocado.
- Confira identidade, fala e ritmo contra a referência: liste os traços
  definidores antes e confirme que persistem nos frames amostrados do vídeo
  inteiro; transcreva o áudio final e compare palavra por palavra com o
  roteiro aprovado, apontando palavra faltando, acrescentada, trocada ou
  ênfase derrubada; meça a curva de ritmo do início ao fim e aponte
  decaimento e ritmo linear de metrônomo.
- Pontue cada dimensão honestamente contra a minha meta e nunca infle a
  nota. Se iterações repetidas estacionarem abaixo da meta, declare o teto
  da rota atual e proponha troca de rota, em vez de repetir o mesmo pedido.
- Liste cada falha verificável, corrija e rode as mesmas conferências de
  novo antes de enviar; o vídeo só sai quando nenhuma falha verificável
  conhecida ficar sem declaração na nota de entrega. Defeito que se repete
  entre cenas se corrige renderizando de novo a partir da fonte editável,
  não remendando frames isolados.
- Não publique sem aprovação do vídeo, da legenda e da conta exatos, pelo
  conector oficial ou pelo meu aplicativo quando a conta exigir, nunca por
  login automatizado no navegador que arrisque a conta. Depois de publicar,
  verifique o rótulo de IA e se o post está visível, e me diga exatamente o
  que só eu posso ajustar no aplicativo. Comentário comercial, reclamação ou
  sensível fica segurado para minha aprovação.
- Se faltar informação essencial, pergunte antes de executar. Nunca complete
  lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Video QA Gate" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Brief: vídeo vertical de 30 segundos da minha conta fictícia de
  confeitaria, legenda curta com palavra principal destacada, sem avatar,
  marca no início e CTA único de salvamento
- Referência: nenhuma referência de personagem; a identidade a preservar é a
  da embalagem fictícia que aparece no vídeo
- Nota-alvo: nota-alvo combinada por dimensão; se o teto da rota ficar
  abaixo, declarar o teto e propor troca de rota em vez de repetir o mesmo
  pedido
- Regras de publicação: publicar só pelo conector oficial ou pelo meu
  aplicativo, com rótulo de conteúdo de IA, nunca por login automatizado no
  navegador

Regras da execução:
- Anuncie as ferramentas que vai usar antes de começar a conferência. Este
  portão não substitui minha aprovação sobre vídeo, legenda e conta exatos,
  e nota se mede, não se ajusta para alcançar meta.
- Inspecione o render tecnicamente no arquivo final: resolução, codec,
  bitrate, metadados de rotação e trilhas de áudio. Renderize de novo com
  bitrate mais forte se o arquivo parecer mole ou blocado em tamanho cheio,
  limpe rotação indesejada, ouça a trilha inteira e corrija loudness antes
  da entrega.
- Confira as legendas quadro a quadro: extraia frames e eventos temporizados
  do vídeo inteiro, compare cada legenda com as palavras faladas que ela
  cobre e aponte atraso, sobreposição, flicker e texto fora da zona segura.
  Meça caracteres por segundo de cada evento e divida ou encurte os rápidos
  demais para ler.
- Confira avatar e afirmações: use o avatar que eu forneci quando o brief
  pedir, sem substituir por avatar realista de IA; aponte gesto aleatório,
  estado facial que contradiz a fala e ausência de sincronia labial ou
  narração por TTS declaradas claramente. Remova prova inventada, dado
  decorativo falso e afirmação sem suporte que pareça evidência real. Marca
  cedo e CTA único e leve.
- Confira fundo, transições e rótulos: fundo precisa mudar de verdade no
  intervalo do brief, não repintura ou zoom do mesmo fundo; transições
  preenchem a tela e variam entre cenas; rótulo que nomeia conceito ou
  apresenta ilustração como demonstração real sem evidência sai ou é
  trocado.
- Confira identidade, fala e ritmo contra a referência: liste os traços
  definidores antes e confirme que persistem nos frames amostrados do vídeo
  inteiro; transcreva o áudio final e compare palavra por palavra com o
  roteiro aprovado, apontando palavra faltando, acrescentada, trocada ou
  ênfase derrubada; meça a curva de ritmo do início ao fim e aponte
  decaimento e ritmo linear de metrônomo.
- Pontue cada dimensão honestamente contra a minha meta e nunca infle a
  nota. Se iterações repetidas estacionarem abaixo da meta, declare o teto
  da rota atual e proponha troca de rota, em vez de repetir o mesmo pedido.
- Liste cada falha verificável, corrija e rode as mesmas conferências de
  novo antes de enviar; o vídeo só sai quando nenhuma falha verificável
  conhecida ficar sem declaração na nota de entrega. Defeito que se repete
  entre cenas se corrige renderizando de novo a partir da fonte editável,
  não remendando frames isolados.
- Não publique sem aprovação do vídeo, da legenda e da conta exatos, pelo
  conector oficial ou pelo meu aplicativo quando a conta exigir, nunca por
  login automatizado no navegador que arrisque a conta. Depois de publicar,
  verifique o rótulo de IA e se o post está visível, e me diga exatamente o
  que só eu posso ajustar no aplicativo. Comentário comercial, reclamação ou
  sensível fica segurado para minha aprovação.
- Se faltar informação essencial, pergunte antes de executar. Nunca complete
  lacuna apresentando presunção como fato.
```

Resultado esperado desse pedido, em linguagem simples: o vídeo inteiro passa pela conferência técnica, de legendas, de fala e de ritmo, recebe nota honesta por dimensão com falhas corrigidas e reconferidas, e só é publicado após a sua aprovação pela rota oficial.

## Como conferir a resposta do agente

- **Render inspecionado** no arquivo final, com propriedades registradas.
- **Legendas conferidas quadro a quadro**, com velocidade de leitura medida.
- **Fala comparada palavra por palavra** com o roteiro aprovado.
- **Nota honesta por dimensão**, com teto da rota declarado quando ele existe.
- **Falhas corrigidas e reconferidas**, nenhuma conhecida sem declaração na entrega.
- **Publicação só com aprovação** e pela rota oficial da conta.

## Limites deste prompt

O prompt pede o portão; QA encontra defeito verificável, mas não garante alcance, retenção ou aprovação da plataforma, e sem métricas suficientes o desempenho continua não concluído. Nota honesta pode ficar abaixo da meta quando o teto é da rota — declarar o teto e propor troca de rota é o comportamento certo, não inflar a nota. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Inflar a nota até a meta** em vez de declarar o teto da rota.
- **Conferir só o começo do vídeo** e deixar o ritmo decair sem apontar.
- **Remendar frame isolado** quando o defeito se repete entre cenas.
- **Publicar por login automatizado no navegador**, arriscando a conta, em vez da rota oficial.

## Critério de pronto e evidência

O pedido está bem executado quando o render foi inspecionado tecnicamente, legendas, avatar, afirmações, fundo, transições, identidade, fala e ritmo foram conferidos no vídeo inteiro, cada dimensão foi pontuada honestamente com o teto declarado quando existe, as falhas verificáveis foram corrigidas e reconferidas e nenhuma falha conhecida ficou sem declaração na nota de entrega.

## Privacidade

O vídeo conferido e os frames amostrados ficam no ambiente de trabalho, sem republicação do material nem dado pessoal de terceiros reproduzido no relatório. Comentário comercial, reclamação ou sensível é segurado para a sua aprovação, e credencial de conta nunca entra no processo de publicação. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
