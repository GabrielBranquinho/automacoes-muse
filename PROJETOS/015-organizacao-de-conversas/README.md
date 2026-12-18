# 015 — Organização de conversas por frente

Tudo no mesmo chat mistura trabalho, estudo, conteúdo e vida pessoal: o contexto degrada, a decisão se perde no meio de outro assunto, a rotina agendada entrega o relatório no lugar errado e você vira o índice do próprio sistema — é você quem precisa lembrar onde cada coisa foi dita.

Este projeto é um **mapa de conversas por frente de trabalho**: um chat principal para decisões que cruzam frentes, assunto pessoal e o que não tem dono, mais um chat dedicado para cada frente ativa, com o que entra e o que não entra em cada um escrito. Assunto que chega no chat errado é respondido lá mesmo — ninguém fica sem resposta por formalismo — mas registrado e continuado no chat certo, com aviso de roteio curto. Chat pontual encerrado é arquivado com data; frente que ainda não existe não ganha chat. Serve para quem opera várias frentes com o mesmo agente e quer contexto limpo sem virar arquivista de conversa.

- Categoria: organização / método
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta; o mapa segue frentes reais e encolhe quando uma frente morre

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e copie para a pasta de skills do seu agente. Ela traz entrevista de adaptação, passo a passo, portões, configuração e modelo de mapa.
2. Responda à entrevista: suas frentes ativas reais hoje, rotinas agendadas e em qual frente cada uma entrega, o que fica no chat principal para você, chats pontuais encerrados para arquivar, onde o mapa fica registrado e quem pode alterá-lo.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com as suas frentes e rotinas, trocando cada `<...>`.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o fluxo de montar e revisar o mapa.
5. Aprove o mapa proposto antes de criar, renomear ou arquivar em massa: mudança estrutural de conversa é decisão sua, com a lista exata.
6. Revise o mapa quando uma frente nascer ou morrer, conferindo também para onde cada rotina entrega.

Nome de chat diz a frente, não a tarefa do dia: nome de tarefa envelhece em um dia; nome de frente continua verdade enquanto a frente existir.

## Exemplo de uso completo (fictício)

Pessoa, frentes e datas abaixo são inventadas para mostrar o método.

**Entrada.** Uma pessoa fictícia tem uma loja virtual pequena, um curso de fotografia em andamento e as finanças da casa para organizar. O mapa montado fica assim:

| Chat | Frente | O que entra | O que não entra | Rotinas que entregam aqui | Situação |
|---|---|---|---|---|---|
| principal | decisões e pessoal | decisão que cruza frentes; assunto pessoal; sem chat próprio | operação detalhada da loja ou do curso | resumo semanal | ativo |
| loja | loja virtual | pedidos, estoque, página de produtos, atendimento | estudo de fotografia; finanças da casa | relatório de pedidos do dia | ativo |
| fotografia | curso de fotografia | aulas, exercícios, dúvidas de técnica | pedidos da loja; contas da casa | lembrete de aula semanal | ativo |
| casa | finanças da casa | contas, orçamento mensal, compras grandes | operação da loja; curso | fechamento mensal | ativo |
| mudança de endereço | — | troca de endereço já concluída | qualquer assunto novo | nenhuma | arquivado em 2026-01-10 |

**O que acontece no transbordo.** A pessoa pergunta no chat da loja quanto falta para fechar o orçamento do mês. A resposta curta vem ali mesmo; o registro e a continuação vão para o chat "casa"; e o aviso diz só: "aviso de roteio — orçamento do mês continuado no chat casa; resultado cai lá". Sem repetir a pergunta inteira, sem deixar a pessoa sem resposta e sem enterrar a decisão de finanças no chat da loja. Se uma decisão tomada no chat da loja afetar as finanças, ela é registrada no estado da frente "casa", onde aquela frente lê — porque contexto de chat não é memória compartilhada confiável.

**Resultado entregue.** Quatro chats ativos com papel escrito, um pontual arquivado com data, rotinas entregando na frente certa e roteio visível sem gastar contexto.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: mapa, principal com papel definido, transbordo, arquivamento e revisão.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo de montar, usar e revisar o mapa.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — frentes ativas, rotinas por frente, principal e arquivamento comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do mapa e do registro de roteio, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada revisão do mapa, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir se a organização ajuda, sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: organização não substitui memória, chat demais fragmenta.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável, incluindo assunto no chat errado.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — mapa registra frentes e rotinas, não conteúdo pessoal das conversas.

## Como funciona por dentro

Três regras mecânicas sustentam o mapa. **Principal com papel definido** impede o chat principal de virar depósito: ele recebe decisão que cruza frentes, pessoal e sem dono — execução detalhada de frente com chat próprio não mora nele. **Regra de transbordo** resolve o atrito real sem punir quem perguntou: responde onde a pergunta chegou, continua onde o assunto vive, e o aviso curto e estruturado — o que a mensagem é, para qual chat foi, onde o resultado cai — mantém o roteio visível sem repetir o pedido inteiro. **Decisão registrada onde a outra frente lê** compensa o fato de contexto de chat não ser memória confiável: o que afeta outra frente é anotado no estado dela, fora da conversa. Arquivar não apaga histórico; apagar conversa é outra ação e exige decisão expressa separada.

## Limites principais

- **Organização não substitui memória.** Caso concreto: decisão tomada num chat dedicado e nunca registrada no arquivo da frente some quando o chat é arquivado ou o contexto é compactado. O mapa organiza onde conversar; não garante que o decidido foi guardado.
- **Chat demais fragmenta.** Criar chat para cada categoria imaginada espalha contexto e multiplica o roteio sem ganho; frente sem atividade real não entra no mapa.
- **O mapa não decide prioridade.** Ele diz onde cada assunto vive; qual frente merece o tempo de hoje continua sendo decisão sua.
- **Roteio perfeito com rotina apontada para o chat errado continua entregando no lugar errado.** Conferir as rotinas faz parte de revisar o mapa, não é detalhe.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

O mapa está pronto quando: cada chat ativo tem linha escrita com frente, o que entra, o que não entra, rotinas e situação; o principal tem papel definido e nenhuma frente imaginada ganhou chat; as rotinas entregam na frente certa, conferido na revisão; pontuais encerrados estão arquivados com data e nenhum chat ativo está fora do mapa. A evidência é o próprio mapa em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), conferível contra os chats reais.

## Privacidade

Mapa e registro de roteio guardam frentes, rotinas e destino de assunto — não o conteúdo pessoal das conversas. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
