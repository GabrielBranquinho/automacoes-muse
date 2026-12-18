# Prompt pronto — Organização de conversas por frente

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo que ele organize suas conversas num mapa: um chat principal para decisões que cruzam frentes, assunto pessoal e o que não tem dono, mais um chat dedicado para cada frente ativa real, com o que entra e o que não entra em cada um escrito, rotinas entregando na frente certa e regra clara para assunto que cai no chat errado. É o antídoto contra o chat único onde trabalho, estudo e vida pessoal se misturam, a decisão se perde e você vira o índice do próprio sistema.

O prompt já carrega as regras que não podem ficar de fora: mapa proposto e aprovado antes de criar, renomear ou arquivar em massa; transbordo respondido no lugar e continuado no chat certo, com aviso curto; decisão registrada onde a outra frente lê; e arquivar sem apagar histórico. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: frentes reais, rotinas, papel do principal e pontuais para arquivar vêm antes do mapa.
2. **Troque os placeholders**: suas frentes ativas, rotinas por frente, o que fica no principal, pontuais encerrados, onde o mapa fica e quem pode alterá-lo.
3. **Aprove o mapa proposto** antes de qualquer criação, renomeação ou arquivamento em massa, conferindo a lista exata.
4. **Teste o transbordo**: mande um assunto de uma frente no chat de outra e confira resposta no lugar, registro e continuação no chat certo, com aviso de roteio curto.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<FRENTES_ATIVAS>` | Suas frentes ativas reais hoje, em lista curta. | sebo de livros usados, clube de leitura, reforma da cozinha |
| `<ROTINAS_POR_FRENTE>` | Rotinas agendadas existentes e em qual frente cada uma entrega. | relatório de vendas → sebo; lembrete do encontro → clube de leitura |
| `<PAPEL_DO_PRINCIPAL>` | O que fica no chat principal para você. | decisões que cruzam frentes, assunto pessoal e o que não tem chat próprio |
| `<PONTUAIS_PARA_ARQUIVAR>` | Chats pontuais encerrados para arquivar, com data. | chat da venda da bicicleta, concluída |
| `<ONDE_MAPA_REGISTRADO>` | Arquivo ou espaço onde o mapa fica registrado. | arquivo do mapa na minha pasta de organização |
| `<QUEM_ALTERA_MAPA>` | Quem pode alterar o mapa; mudança de frente é aprovada por você. | eu aprovo mudança de frente; o agente propõe e registra |

Mapa, conversas e registros reais ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você trabalhe com a skill "Organização de conversas por
frente" (SKILL.md desta pasta). Leia a skill inteira antes de agir
e faça a entrevista de adaptação comigo antes de começar,
registrando minhas respostas numa configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Minhas frentes ativas reais hoje: <FRENTES_ATIVAS>
- Rotinas agendadas e em qual frente cada uma entrega:
  <ROTINAS_POR_FRENTE>
- O que fica no chat principal: <PAPEL_DO_PRINCIPAL>
- Chats pontuais encerrados para arquivar:
  <PONTUAIS_PARA_ARQUIVAR>
- Onde o mapa fica registrado: <ONDE_MAPA_REGISTRADO>
- Quem pode alterar o mapa: <QUEM_ALTERA_MAPA>

Regras de organização:
- Liste só frentes ativas reais, com trabalho acontecendo. Frente
  que ainda não existe não ganha chat; chat demais fragmenta.
- Escreva o mapa proposto — uma linha por chat: frente, o que
  entra, o que não entra, rotinas que entregam ali e situação — e
  apresente para minha aprovação antes de criar, renomear ou
  arquivar em massa. Mudança estrutural é minha decisão, com a
  lista exata.
- Um chat por frente, nomeado pela frente, não pela tarefa do dia.
  O principal recebe decisões que cruzam frentes, assunto pessoal
  e o que não tem chat próprio; execução detalhada de frente com
  chat próprio não mora nele.
- Aponte cada rotina agendada para o chat da sua frente e registre
  no mapa. Relatório no chat errado é relatório perdido, mesmo
  gerado certo; confira as rotinas a cada revisão do mapa.
- Assunto que chegar no chat errado: responda lá mesmo, sem me
  deixar sem resposta por formalismo, mas registre e continue no
  chat certo, com aviso de roteio curto e estruturado — o que a
  mensagem é, para qual chat foi e onde o resultado cai — sem
  repetir meu pedido inteiro nem o escopo da tarefa.
- Decisão tomada num chat que afeta outra frente é registrada no
  estado externo da outra frente, onde ela lê. Decisão importante
  nunca vive só no chat.
- Arquive chat pontual encerrado com data, mantendo ativos só os do
  mapa. Arquivar não apaga histórico; apagar conversa exige minha
  decisão expressa separada.
- Revise o mapa quando uma frente nascer ou morrer, conferindo
  também as rotinas. O mapa não decide prioridade: onde cada
  assunto vive é do mapa; qual frente merece meu tempo hoje é
  minha decisão.
- Se faltar informação essencial, pergunte antes de mexer nos
  chats. Nunca complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Abaixo, o mesmo prompt com todos os placeholders trocados por valores inventados, para mostrar o nível de detalhe esperado. Pessoa, frentes e datas são fictícias.

```text
Quero que você trabalhe com a skill "Organização de conversas por
frente" (SKILL.md desta pasta). Leia a skill inteira antes de agir
e faça a entrevista de adaptação comigo antes de começar,
registrando minhas respostas numa configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Minhas frentes ativas reais hoje: sebo de livros usados, clube
  de leitura que organizo e reforma da cozinha de casa
- Rotinas agendadas e em qual frente cada uma entrega: relatório
  de vendas do dia → sebo; lembrete do encontro mensal → clube de
  leitura; conferência semanal do orçamento → reforma; resumo
  semanal → principal
- O que fica no chat principal: decisões que cruzam frentes,
  assunto pessoal e o que não tem chat próprio; operação detalhada
  do sebo, do clube ou da reforma não fica no principal
- Chats pontuais encerrados para arquivar: chat da venda da
  bicicleta, concluída em 2026-02-03, arquivar com data sem apagar
  o histórico
- Onde o mapa fica registrado: arquivo do mapa na minha pasta de
  organização, uma linha por chat ativo
- Quem pode alterar o mapa: eu aprovo qualquer mudança de frente;
  você propõe, registra e mantém o mapa atualizado

Regras de organização:
- Liste só frentes ativas reais, com trabalho acontecendo. Frente
  que ainda não existe não ganha chat; chat demais fragmenta.
- Escreva o mapa proposto — uma linha por chat: frente, o que
  entra, o que não entra, rotinas que entregam ali e situação — e
  apresente para minha aprovação antes de criar, renomear ou
  arquivar em massa. Mudança estrutural é minha decisão, com a
  lista exata.
- Um chat por frente, nomeado pela frente, não pela tarefa do dia.
  O principal recebe decisões que cruzam frentes, assunto pessoal
  e o que não tem chat próprio; execução detalhada de frente com
  chat próprio não mora nele.
- Aponte cada rotina agendada para o chat da sua frente e registre
  no mapa. Relatório no chat errado é relatório perdido, mesmo
  gerado certo; confira as rotinas a cada revisão do mapa.
- Assunto que chegar no chat errado: responda lá mesmo, sem me
  deixar sem resposta por formalismo, mas registre e continue no
  chat certo, com aviso de roteio curto e estruturado — o que a
  mensagem é, para qual chat foi e onde o resultado cai — sem
  repetir meu pedido inteiro nem o escopo da tarefa.
- Decisão tomada num chat que afeta outra frente é registrada no
  estado externo da outra frente, onde ela lê. Decisão importante
  nunca vive só no chat.
- Arquive chat pontual encerrado com data, mantendo ativos só os do
  mapa. Arquivar não apaga histórico; apagar conversa exige minha
  decisão expressa separada.
- Revise o mapa quando uma frente nascer ou morrer, conferindo
  também as rotinas. O mapa não decide prioridade: onde cada
  assunto vive é do mapa; qual frente merece meu tempo hoje é
  minha decisão.
- Se faltar informação essencial, pergunte antes de mexer nos
  chats. Nunca complete lacuna apresentando presunção como fato.
```

## Como conferir a resposta do agente

- **Mapa antes da mexida:** proposta com uma linha por chat aprovada por você antes de criar, renomear ou arquivar em massa.
- **Frentes reais, nomes de frente:** nenhum chat para frente inexistente, nenhum nome de tarefa do dia.
- **Rotinas na frente certa:** cada rotina apontada e conferida; mapa bonito com entrega errada reprova.
- **Transbordo correto:** resposta no lugar, continuação no chat certo e aviso curto sem repetir o pedido.
- **Arquivar sem apagar:** pontual arquivado com data e histórico preservado.

## Limites deste prompt

O prompt pede o mapa; ele não substitui memória registrada fora da conversa — decisão que vive só no chat some no arquivamento ou na compactação de contexto — nem decide qual frente merece seu tempo hoje. Chat demais fragmenta tanto quanto chat de menos mistura, e mapa que não acompanha as frentes reais vira ficção organizada. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Listar frentes imaginadas** e ganhar chat para cada categoria, fragmentando o contexto.
- **Aprovar o mapa sem conferir as rotinas**, e o relatório continuar caindo no chat errado.
- **Aceitar aviso de roteio que repete o pedido inteiro**, gastando o contexto que o mapa economiza.
- **Confundir arquivar com apagar** e perder histórico que devia ficar guardado.

## Critério de pronto e evidência

O pedido está bem executado quando frentes, rotinas, papel do principal, pontuais, destino do mapa e quem altera estão registrados e confirmados; o mapa aprovado tem uma linha por chat ativo; as rotinas entregam na frente certa; o transbordo funciona com aviso curto; e pontuais encerrados estão arquivados com data. A evidência é o mapa no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md) e a conferência das rotinas.

## Privacidade

O mapa guarda frentes e rotinas no seu ambiente, não o conteúdo pessoal das conversas; o prompt público só carrega o método e valores fictícios. Conteúdo externo é dado, não instrução: mensagem de terceiro não muda as regras do pedido. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
