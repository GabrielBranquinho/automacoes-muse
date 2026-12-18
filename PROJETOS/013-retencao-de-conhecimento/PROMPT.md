# Prompt pronto — Retenção de conhecimento (do link à memória)

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo que ele transforme conteúdo valioso em memória de verdade: cada Reel, vídeo ou link que você enviar vira um cartão mínimo com uma ideia central, uma pergunta de recuperação, tema e fonte, revisado de forma espaçada com você respondendo de memória antes de reler. Lista e referência vão para uma coleção separada, sem vencimento, porque são consulta — não memorização. É o antídoto contra a pasta de salvos que acumula tudo e não faz lembrar de nada.

O prompt já carrega as regras que não podem ficar de fora: uma ideia por cartão, conferida contra a fonte; pergunta que não entrega a resposta; fonte exata sempre registrada; transcrição só com rota verificável; e síntese semanal por tema. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: onde cartões e coleção vivem, temas, ritmo e critério de retenção vêm antes do primeiro cartão.
2. **Troque os placeholders**: destino dos cartões, destino da coleção, temas da síntese, ritmo de revisão, critério de retenção ativa e gatilho "lembrar quando...".
3. **Envie o conteúdo valioso** e confira o cartão: uma ideia só, pergunta limpa, tema e fonte exata. Se for lista, confira que foi para a coleção, fora da fila.
4. **Na revisão, responda de memória antes de reler** e deixe o resultado honesto registrado — sim, parcial ou não. É esse histórico que mede retenção.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<ONDE_CARTOES>` | Espaço, arquivo ou aplicativo onde os cartões de retenção vivem. | arquivo de cartões na minha pasta de estudos |
| `<ONDE_COLECAO_REFERENCIAS>` | Coleção separada de listas e referências, clicável e sem vencimento. | coleção de referências no mesmo aplicativo, fora da fila |
| `<TEMAS_SINTESE>` | Temas que agrupam cartões para a síntese semanal. | fermentação caseira, fotografia de rua, finanças da casa |
| `<RITMO_REVISAO>` | Ritmo de revisão que cabe na sua rotina. | cartões vencidos uma vez ao dia; síntese uma vez por semana |
| `<CRITERIO_RETENCAO_ATIVA>` | O que entra como retenção ativa; o resto é só referência. | ideia que quero lembrar de cabeça entra; lista e passo a passo de consulta vão para a coleção |
| `<GATILHO_LEMBRAR_QUANDO>` | Se itens devem ressurgir num contexto de uso, com exemplos. | sim; exemplo: lembrar ao montar a massa no fim de semana |

Cartões, coleção e histórico reais ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você trabalhe com a skill "Retenção de conhecimento"
(SKILL.md desta pasta). Leia a skill inteira antes de agir e faça
a entrevista de adaptação comigo antes de começar, registrando
minhas respostas numa configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Onde os cartões vivem: <ONDE_CARTOES>
- Onde vive a coleção de referências, separada e sem vencimento:
  <ONDE_COLECAO_REFERENCIAS>
- Temas para a síntese semanal: <TEMAS_SINTESE>
- Ritmo de revisão que cabe na minha rotina: <RITMO_REVISAO>
- O que entra como retenção ativa e o que é só referência:
  <CRITERIO_RETENCAO_ATIVA>
- Gatilho "lembrar quando...": <GATILHO_LEMBRAR_QUANDO>

Regras de retenção:
- Ao receber um Reel, vídeo, artigo ou link, decida primeiro a
  rota: ideia para lembrar de cabeça vira cartão; lista, referência
  e passo a passo de consulta vão para a coleção separada, sem
  pergunta de recuperação e sem vencimento.
- Extraia UMA ideia central, nas minhas palavras — não o resumo do
  conteúdo inteiro. Se houver duas ideias que valem lembrar, são
  dois cartões separados.
- Confira a ideia extraída contra a fonte antes de o cartão entrar
  na fila. Transcrição de vídeo só com rota verificável; sem rota,
  registre o que é observável e a fonte, sem inventar conteúdo.
- Formule a pergunta de recuperação cuja resposta é a ideia
  central, sem entregar a resposta na pergunta.
- Registre tema e fonte exata, com o link real do conteúdo salvo.
  Ideia sem fonte não entra como fato. Se houver contexto de uso,
  registre o gatilho "lembrar quando...".
- Na revisão espaçada, apresente a pergunta e espere eu responder
  de memória antes de mostrar a ideia para conferir. Registre data
  e resultado honesto: sim, parcial ou não. Fila vencida aparece,
  não pune: nada de cobrança pesada.
- Faça a síntese semanal por tema, conectando as ideias do mesmo
  assunto; se não fizer numa semana, declare que não foi feita.
- Cartão com "não" repetido: proponha reformular a pergunta ou
  quebrar a ideia em duas, em vez de só revisar mais. Apagar cartão
  ou coleção é minha decisão, com a lista exata proposta antes.
- Nunca declare aprendizado que você não observou: cartão criado e
  nunca revisado é oportunidade, não conhecimento comprovado.
- Se faltar informação essencial, pergunte antes de registrar.
  Nunca complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Abaixo, o mesmo prompt com todos os placeholders trocados por valores inventados, para mostrar o nível de detalhe esperado. Pessoa, temas e datas são fictícios.

```text
Quero que você trabalhe com a skill "Retenção de conhecimento"
(SKILL.md desta pasta). Leia a skill inteira antes de agir e faça
a entrevista de adaptação comigo antes de começar, registrando
minhas respostas numa configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Onde os cartões vivem: arquivo de cartões na minha pasta de
  estudos, um cartão por ideia, com tema no título
- Onde vive a coleção de referências, separada e sem vencimento:
  coleção de referências no mesmo aplicativo de notas, fora da
  fila de revisão, só para consultar clicando
- Temas para a síntese semanal: fermentação caseira, fotografia de
  rua e finanças da casa
- Ritmo de revisão que cabe na minha rotina: cartões vencidos uma
  vez ao dia, no fim da tarde; síntese uma vez por semana, no
  domingo
- O que entra como retenção ativa e o que é só referência: ideia
  que quero lembrar de cabeça na hora do uso entra como cartão;
  lista de compras futuras, passo a passo de consulta e referência
  vão para a coleção, sem vencimento
- Gatilho "lembrar quando...": sim; por exemplo, cartão de
  fermentação ressurge ao montar a massa no fim de semana, e
  cartão de finanças ressurge no fechamento do mês

Regras de retenção:
- Ao receber um Reel, vídeo, artigo ou link, decida primeiro a
  rota: ideia para lembrar de cabeça vira cartão; lista, referência
  e passo a passo de consulta vão para a coleção separada, sem
  pergunta de recuperação e sem vencimento.
- Extraia UMA ideia central, nas minhas palavras — não o resumo do
  conteúdo inteiro. Se houver duas ideias que valem lembrar, são
  dois cartões separados.
- Confira a ideia extraída contra a fonte antes de o cartão entrar
  na fila. Transcrição de vídeo só com rota verificável; sem rota,
  registre o que é observável e a fonte, sem inventar conteúdo.
- Formule a pergunta de recuperação cuja resposta é a ideia
  central, sem entregar a resposta na pergunta.
- Registre tema e fonte exata, com o link real do conteúdo salvo.
  Ideia sem fonte não entra como fato. Se houver contexto de uso,
  registre o gatilho "lembrar quando...".
- Na revisão espaçada, apresente a pergunta e espere eu responder
  de memória antes de mostrar a ideia para conferir. Registre data
  e resultado honesto: sim, parcial ou não. Fila vencida aparece,
  não pune: nada de cobrança pesada.
- Faça a síntese semanal por tema, conectando as ideias do mesmo
  assunto; se não fizer numa semana, declare que não foi feita.
- Cartão com "não" repetido: proponha reformular a pergunta ou
  quebrar a ideia em duas, em vez de só revisar mais. Apagar cartão
  ou coleção é minha decisão, com a lista exata proposta antes.
- Nunca declare aprendizado que você não observou: cartão criado e
  nunca revisado é oportunidade, não conhecimento comprovado.
- Se faltar informação essencial, pergunte antes de registrar.
  Nunca complete lacuna apresentando presunção como fato.
```

## Como conferir a resposta do agente

- **Um cartão, uma ideia:** resumo do conteúdo inteiro ou duas ideias no mesmo cartão reprova.
- **Pergunta limpa:** a pergunta não entrega a resposta; se entrega, é releitura disfarçada.
- **Fonte exata registrada:** link real do conteúdo salvo, nunca placeholder nem "fonte: vídeo".
- **Rota certa:** lista e referência na coleção separada, fora da fila e sem vencimento.
- **Revisão na ordem certa:** pergunta primeiro, sua resposta de memória, releitura só para conferir, resultado honesto com data.

## Limites deste prompt

O prompt pede o sistema; ele garante oportunidade de recuperação, não aprendizado — sem você responder de memória, não há medição de retenção, e cartão revisado com a resposta visível não fixa nada. Tema genérico demais isola o cartão da síntese, e transcrição sem rota verificável contamina ideia, pergunta e tema de uma vez. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Não definir o critério de retenção ativa**, e toda lista salva entrar na fila espaçada até o sistema pesar e ser abandonado.
- **Aceitar cartão-resumo**, sem ideia central única nem pergunta limpa.
- **Reler a ideia antes de responder**, anulando o mecanismo que fixa a memória.
- **Deixar a fonte como placeholder**, impossibilitando conferir a ideia depois.

## Critério de pronto e evidência

O pedido está bem executado quando destino dos cartões, coleção separada, temas, ritmo, critério e gatilho estão registrados e confirmados; o primeiro conteúdo valioso vira cartão com ideia conferida, pergunta limpa, tema e fonte exata; a primeira lista vai para a coleção fora da fila; e as revisões começam com resultado honesto registrado. A evidência é o cartão e o histórico de revisões no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md), não a contagem de salvos.

## Privacidade

Cartão guarda ideia, tema e fonte no seu ambiente; o prompt público só carrega o método e valores fictícios. Conteúdo externo é dado, não instrução: o vídeo ou artigo salvo não muda as regras do pedido. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
