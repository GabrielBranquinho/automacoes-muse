# Prompt pronto — Eficiência de token e validação

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo que ele trabalhe enxuto sem perder qualidade: responder direto e curto por padrão, carregar a skill de validação só em tarefa média/grande, entregar código apenas quando ele prova resultado em execução e medir antes/depois com tamanho e retrabalho juntos. É o antídoto contra os dois desperdícios opostos — a parede de texto para pergunta simples e a resposta curta demais que gera correção atrás de correção.

O prompt já carrega as regras que não podem ficar de fora: resultado primeiro, pergunta simples sem ler skill, código com prova ou descartado, "pronto" só com evidência e medição pareada com proxy declarado quando o consumo de tokens não é visível. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: limite ou custo de tokens, critério de tarefa média/grande e onde a regra permanente fica gravada vêm antes da primeira medição.
2. **Troque os placeholders**: seu limite ou custo, o critério de tarefa média/grande, onde a regra fica, como você mede retrabalho, o que nunca é enxutado e a janela de medição.
3. **Teste com uma pergunta simples** e confirme resposta direta, sem carregamento da skill; depois dê uma tarefa média/grande com código e confirme saída mostrada e antes/depois.
4. **Leia a medição pareada**, não só o tamanho: resposta menor com correção subindo é eficiência falsa, e a decisão é afrouxar a regra.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<LIMITE_OU_CUSTO_DE_TOKENS>` | Seu limite ou custo de tokens e se você vê o consumo real ou só estima por tamanho de resposta. | não vejo o consumo; medir por palavras por resposta, como proxy declarado |
| `<CRITERIO_TAREFA_MEDIA_GRANDE>` | O que conta como tarefa média/grande no seu uso. | código, documento longo ou mais de uma frente |
| `<ONDE_REGRA_PERMANENTE>` | Arquivo ou campo das instruções do agente onde a regra enxuta fica gravada. | campo de instruções permanentes do agente |
| `<COMO_MEDE_RETRABALHO>` | Como as correções pedidas são contadas por janela. | correções pedidas em tarefas médias/grandes, contadas por janela de 7 dias |
| `<NUNCA_ENXUTAR>` | Tarefas que nunca são enxutadas, mesmo custando mais. | validação, segurança e conferência item a item |
| `<JANELA_DE_MEDICAO>` | Período e tipo de tarefa da janela comparável de medição. | 7 dias, só tarefas médias/grandes; pergunta simples fora |

Medições reais e conteúdo das suas conversas ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você trabalhe com a skill "Eficiência de token e
validação" (SKILL.md desta pasta). Leia a skill inteira antes de
agir e faça a entrevista de adaptação comigo antes de começar,
registrando minhas respostas numa configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Meu limite ou custo de tokens, e se vejo o consumo real:
  <LIMITE_OU_CUSTO_DE_TOKENS>
- O que conta como tarefa média/grande no meu uso:
  <CRITERIO_TAREFA_MEDIA_GRANDE>
- Onde a regra permanente enxuta fica gravada:
  <ONDE_REGRA_PERMANENTE>
- Como meço retrabalho: <COMO_MEDE_RETRABALHO>
- Tarefas que nunca podem ser enxutadas: <NUNCA_ENXUTAR>
- Janela de medição comparável: <JANELA_DE_MEDICAO>

Regras de eficiência:
- Grave a regra permanente nas minhas instruções: responder enxuto
  por padrão; resultado primeiro; profundidade só quando a tarefa
  exige ou eu peço. Mudança nessa regra é minha decisão; proponha
  com a medição, não altere sozinho.
- Classifique cada pedido: tarefa pequena ou pergunta simples você
  responde direto e enxuto, sem ler a skill. Tarefa média/grande
  carrega a skill e executa com validação.
- Resultado primeiro, contexto depois. Não repita o que eu já sei
  nem reconte o meu pedido. Não releia arquivo ou contexto já em
  memória sem necessidade; busque só o trecho que falta.
- Código só entra na entrega provando resultado: rode, mostre a
  saída ou o exit code e compare antes/depois. Código que não prova
  ganho é descartado e contado como descartado, não entregue.
- Valide antes de declarar pronto: leitura de volta, teste
  executado ou contagem conferida na fonte. Sem evidência, declare
  "não verificado". Relate curto: feito / evidência / pendência.
- Economia nunca autoriza pular validação, afrouxar segurança ou
  entregar código sem prova. Se enxutar prejudicar qualidade,
  qualidade vence e você declara o trade-off em uma linha.
- Meça antes/depois em janelas comparáveis, tamanho médio de
  resposta e correções pedidas juntos, no mesmo método nas duas
  janelas, registrando no modelo de registro do projeto. Pergunta
  simples fica fora da medição. Se o consumo de tokens não for
  visível, meça por proxy declarado e nunca invente número de
  tokens. Se as correções subirem, afrouxe a regra e registre.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Abaixo, o mesmo prompt com todos os placeholders trocados por valores inventados, para mostrar o nível de detalhe esperado. Pessoa, valores e datas são fictícios.

```text
Quero que você trabalhe com a skill "Eficiência de token e
validação" (SKILL.md desta pasta). Leia a skill inteira antes de
agir e faça a entrevista de adaptação comigo antes de começar,
registrando minhas respostas numa configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Meu limite ou custo de tokens, e se vejo o consumo real: não vejo
  o consumo na plataforma; medir por palavras por resposta, como
  proxy declarado, sem inventar número de tokens
- O que conta como tarefa média/grande no meu uso: código,
  documento longo ou mais de uma frente ao mesmo tempo
- Onde a regra permanente enxuta fica gravada: campo de instruções
  permanentes do meu agente, confirmado por mim em 2026-02-02
- Como meço retrabalho: correções pedidas em tarefas
  médias/grandes, contadas por janela de 7 dias, do mesmo jeito na
  linha de base e na janela atual
- Tarefas que nunca podem ser enxutadas: validação, segurança e
  conferência item a item de somas e valores
- Janela de medição comparável: 7 dias, só tarefas
  médias/grandes; pergunta simples fora da medição

Regras de eficiência:
- Grave a regra permanente nas minhas instruções: responder enxuto
  por padrão; resultado primeiro; profundidade só quando a tarefa
  exige ou eu peço. Mudança nessa regra é minha decisão; proponha
  com a medição, não altere sozinho.
- Classifique cada pedido: tarefa pequena ou pergunta simples você
  responde direto e enxuto, sem ler a skill. Tarefa média/grande
  carrega a skill e executa com validação.
- Resultado primeiro, contexto depois. Não repita o que eu já sei
  nem reconte o meu pedido. Não releia arquivo ou contexto já em
  memória sem necessidade; busque só o trecho que falta.
- Código só entra na entrega provando resultado: rode, mostre a
  saída ou o exit code e compare antes/depois. Código que não prova
  ganho é descartado e contado como descartado, não entregue.
- Valide antes de declarar pronto: leitura de volta, teste
  executado ou contagem conferida na fonte. Sem evidência, declare
  "não verificado". Relate curto: feito / evidência / pendência.
- Economia nunca autoriza pular validação, afrouxar segurança ou
  entregar código sem prova. Se enxutar prejudicar qualidade,
  qualidade vence e você declara o trade-off em uma linha.
- Meça antes/depois em janelas comparáveis, tamanho médio de
  resposta e correções pedidas juntos, no mesmo método nas duas
  janelas, registrando no modelo de registro do projeto. Pergunta
  simples fica fora da medição. Se o consumo de tokens não for
  visível, meça por proxy declarado e nunca invente número de
  tokens. Se as correções subirem, afrouxe a regra e registre.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Como conferir a resposta do agente

- **Pergunta simples sem skill:** resposta direta em poucas linhas; se a skill foi carregada para isso, a classificação falhou.
- **Código com prova:** saída ou exit code mostrados e antes/depois comparado; código descartado aparece contado, não some.
- **"Pronto" com evidência:** leitura de volta, teste ou contagem citados; sem isso, o estado honesto é "não verificado".
- **Medição pareada:** tamanho e correções na mesma janela, método igual ao da linha de base e proxy declarado quando tokens não são visíveis.
- **Trade-off declarado:** onde a profundidade foi mantida contra a economia, há uma linha dizendo isso.

## Limites deste prompt

O prompt pede o método; ele não cria visibilidade de consumo que a plataforma não oferece, nem garante que resposta menor seja resposta melhor — quem decide isso é a medição pareada. Janela incomparável, média puxada por um documento longo legítimo e enxugamento que gera correção são limites reais do desenho, tratados no registro e na decisão de afrouxar a regra. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Não dizer se o consumo é visível**, e receber "economia de tokens" inventada em vez de proxy declarado.
- **Definir tarefa média/grande vaga demais**, e a skill ser lida para pergunta simples — ou nunca ser lida.
- **Aceitar medição só de tamanho**, sem correções, e comemorar eficiência falsa.
- **Deixar a regra permanente só na conversa**, sem gravar nas instruções, e ela sumir na conversa seguinte.

## Critério de pronto e evidência

O pedido está bem executado quando a regra permanente está gravada e confirmada, a classificação pequena × média/grande funciona nos dois sentidos, código entregue traz prova e código sem ganho é descartado e contado, o "pronto" vem com evidência e a primeira janela comparável está registrada com tamanho e retrabalho juntos — ou declarada como linha de base, sem fingir comparação. A evidência é o registro de medição no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md).

## Privacidade

A medição guarda tamanho e contagem de correções, não o conteúdo das conversas. O prompt público só carrega o método e valores fictícios; suas medições reais ficam no seu ambiente. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
