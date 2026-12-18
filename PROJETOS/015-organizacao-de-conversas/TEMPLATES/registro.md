# Registro do mapa de conversas — modelo

Este arquivo é um **modelo para copiar e preencher** ao organizar as conversas com o agente por frente de trabalho. Ele serve para qualquer pessoa, com qualquer conjunto de frentes: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Tudo no mesmo chat mistura emprego, estudo, conteúdo e vida pessoal: o contexto degrada, a decisão se perde no meio de outro assunto, a rotina agendada entrega o relatório no lugar errado e o usuário vira o índice do próprio sistema — é ele quem precisa lembrar onde cada coisa foi dita.

Este registro é o **mapa de conversas**: qual chat cuida de qual frente, o que entra em cada um e, tão importante quanto, o que não entra. Com o mapa escrito, assunto novo tem destino óbvio, rotina entrega na frente certa e decisão tomada num chat que afeta outra frente é registrada onde a outra frente lê. Sem mapa, cada conversa nova é uma decisão nova — e decisão repetida é onde a mistura volta.

## Como preencher, campo a campo

Copie a tabela abaixo e acrescente uma linha por chat ativo. Abaixo dela, a explicação de cada coluna e as regras de transbordo.

```markdown
| Chat | Frente | O que entra | O que não entra | Rotinas que entregam aqui | Situação |
|---|---|---|---|---|---|
| principal | decisões, pessoal e sem dono | decisão que cruza frentes; assunto pessoal; o que não tem chat próprio | execução detalhada de frente que tem chat próprio | <rotinas do principal> | ativo |
| <nome do chat> | <frente> | <assuntos desta frente> | <assuntos de outras frentes> | <rotinas desta frente> | <ativo / arquivado em AAAA-MM-DD> |
```

- **Chat**: o nome do chat, dizendo a frente, não a tarefa do dia. Nome de tarefa ("resolver o formulário de hoje") envelhece em um dia e ninguém sabe mais o que aquele chat é; nome de frente continua verdade enquanto a frente existir.
- **Frente**: a área de trabalho ativa que o chat atende. Uma frente ativa, um chat dedicado; frente morta não ganha chat, e chat sem frente ativa é candidato a arquivamento.
- **O que entra**: os assuntos que pertencem àquela frente, escritos de um jeito que permita decidir o destino de um assunto novo em segundos. Se a fronteira não está clara no papel, ela não estará clara na hora de mandar a mensagem.
- **O que não entra**: os assuntos das outras frentes, nomeados. É a coluna que impede o "já que estou aqui" — nunca misturar contexto para aproveitar a conversa aberta, porque o custo aparece depois, quando a decisão da frente A está enterrada no chat da frente B.
- **Rotinas que entregam aqui**: quais automações agendadas reportam neste chat. Rotina entrega no chat da sua frente; relatório no chat errado é relatório perdido, mesmo tendo sido gerado certo.
- **Situação**: ativo ou arquivado com data. Chat pontual encerrado é arquivado; manter ativos só os do mapa. Arquivar não apaga histórico — tira da frente o que já terminou.

## O mecanismo por trás do registro (técnico)

Três regras mecânicas sustentam o mapa. **Principal com papel definido**: o chat principal é para decisões que cruzam frentes, assunto pessoal e o que não tem chat próprio — não é o chat "geral" onde tudo cai por preguiça de rotear. **Regra de transbordo**: assunto que chega no chat errado é respondido lá (não se deixa o usuário sem resposta por formalismo), mas registrado e continuado no chat certo, com aviso de roteio curto dizendo o que a mensagem é, para qual chat foi e onde o resultado cai — sem repetir o pedido inteiro. **Decisão registrada onde a outra frente lê**: decisão tomada num chat que afeta outra frente é anotada no estado da outra frente, porque contexto de chat não é memória compartilhada confiável. O mapa é revisado quando uma frente nasce ou morre — mapa que não acompanha as frentes reais vira ficção organizada.

## Limites, com caso concreto

- Organização não substitui memória: decisão importante precisa estar registrada fora do chat, em estado externo que sobreviva à conversa. Caso concreto: decisão tomada num chat dedicado e nunca registrada no arquivo da frente some quando o chat é arquivado ou o contexto é compactado — o mapa organiza onde conversar, não garante que o decidido foi guardado.
- Chat demais também fragmenta. Mapa segue frentes reais, não categorias imaginadas: criar chat para frente que ainda não existe espalha contexto e multiplica o roteio sem ganho.
- O mapa não decide prioridade entre frentes. Ele diz onde cada assunto vive; qual frente merece o tempo de hoje continua sendo decisão do dono.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
| Chat | Frente | O que entra | O que não entra | Rotinas que entregam aqui | Situação |
|---|---|---|---|---|---|
| principal | decisões e pessoal | decisão que cruza frentes; assunto pessoal; sem chat próprio | execução detalhada das frentes abaixo | resumo diário | ativo |
| emprego | busca de trabalho | triagem de vagas, candidaturas, entrevistas | estudo para concurso; conteúdo | checagem de portais; e-mail de recrutadores | ativo |
| concursos | estudo e editais | lista de concursos, plano de estudos, prazos | candidatura a vaga de emprego | atualização da lista a cada 4 dias | ativo |
| conteúdo | conta de vídeos | produção, QA, publicação, métricas | vida pessoal; emprego | produção diária; medição de resultado | ativo |
| formulário pontual | — | preenchimento único já concluído | qualquer assunto novo | nenhuma | arquivado em 2026-01-10 |
```

## Regras deste registro

- **Uma frente ativa, um chat.** Frente morta não ganha chat; chat pontual encerrado é arquivado com data.
- **Nome diz a frente**, não a tarefa do dia.
- **Assunto no chat errado**: responde lá, registra e continua no chat certo, com aviso de roteio curto.
- **Evidência de que o mapa funciona:** rotina entregando na frente certa e assunto roteado sem se perder, conferidos na revisão do mapa. Mapa bonito com entrega no chat errado é mapa reprovado.
- **Decisão que afeta outra frente** é registrada onde a outra frente lê — e decisão importante vive fora do chat, em estado externo.
