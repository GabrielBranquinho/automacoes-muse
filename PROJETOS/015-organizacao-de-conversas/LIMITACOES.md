# Limitações — Organização de conversas por frente

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que o mapa de conversas — um chat principal para decisões, pessoal e sem dono, mais um chat dedicado para cada frente ativa — **não** faz, mesmo montado direito. Ele serve para você não confundir "assunto no chat certo" com "decisão guardada", nem "muitos chats organizados" com "contexto sob controle", e para reconhecer as armadilhas clássicas: chat para frente imaginada, principal virando depósito e rotina entregando no lugar errado.

## O que este projeto não promete

O mapa promete destino óbvio para cada assunto: frente ativa real tem exatamente um chat, com o que entra e o que não entra escrito; rotina agendada entrega no chat da frente dela; assunto no chat errado é respondido lá, registrado e continuado no certo, com aviso de roteio curto; pontual encerrado é arquivado com data. Ele não substitui memória registrada fora da conversa, não decide qual frente merece o seu tempo hoje e não cria frente que ainda não existe. Organização de chat é onde conversar; guardar o decidido é outro sistema.

## Limite 1 — Organização não substitui memória

**Caso concreto (fictício):** uma pessoa fictícia que mantém um ateliê de costura decide, no chat do ateliê, trocar o fornecedor de tecidos a partir do mês seguinte. A decisão nunca é registrada no arquivo da frente. O chat é arquivado numa limpeza, o contexto é compactado, e dois meses depois ninguém sabe se a troca foi decidida, cogitada ou sonhada — o pedido sai para o fornecedor antigo.

**Por que acontece:** contexto de chat não é memória compartilhada confiável: ele compacta, arquiva e some da vista. Mapa organiza onde a conversa acontece; ele não garante que o decidido foi guardado onde a frente lê depois.

**Mitigação e rede de segurança:** decisão importante nunca vive só no chat. Decisão tomada num chat que afeta outra frente é registrada no estado da outra frente, onde ela lê; decisão da própria frente vai para o registro dela, fora da conversa. Sem registro em estado externo, a decisão não está guardada — está apenas dita.

## Limite 2 — Chat demais também fragmenta

**Caso concreto (fictício):** animada com o mapa, a pessoa fictícia cria chats para frentes que ainda não existem: "futuro curso de violão", "talvez um brechó", "viagem um dia". São nove chats, três com trabalho real e seis vazios. Cada assunto novo exige decidir entre nove destinos, o roteio erra mais, e o contexto que antes se misturava num chat agora se espalha em nove.

**Por que acontece:** cada chat novo cobra custo de roteio e de memória de onde cada coisa foi dita. Categoria imaginada não tem trabalho acontecendo, então o chat dela só fragmenta — o mapa passa a seguir a imaginação, não as frentes reais.

**Mitigação e rede de segurança:** o mapa segue frentes ativas reais, as que têm trabalho acontecendo. Frente sem atividade real não entra; frente que morre sai, com o chat arquivado. Revisar o mapa quando uma frente nasce ou morre faz parte do método, e o mapa encolhe sem vergonha quando a vida encolhe uma frente.

## Limite 3 — Principal sem papel definido vira depósito

**Caso concreto (fictício):** o chat principal, criado para decisões que cruzam frentes, assunto pessoal e o que não tem dono, começa a receber também a operação detalhada do ateliê, do clube de leitura e das contas do condomínio — "já que estou aqui". Em pouco tempo, o principal é o chat único de antes com outro nome, e os chats dedicados viram enfeite vazio.

**Por que acontece:** rotear exige um instante de decisão; cair no chat aberto é grátis no momento e caro depois. Sem papel escrito e defendido, o principal absorve tudo por preguiça de rotear, e a mistura que o mapa existia para acabar volta pela porta da frente.

**Mitigação e rede de segurança:** o principal tem papel definido e escrito no mapa: decisão que cruza frentes, assunto pessoal e sem chat próprio; execução detalhada de frente com chat próprio não mora nele. Assunto que chega no lugar errado é respondido lá — ninguém fica sem resposta por formalismo —, mas registrado e continuado no chat certo, com aviso de roteio curto dizendo o que a mensagem é, para qual chat foi e onde o resultado cai, sem repetir o pedido inteiro.

## Limite 4 — Mapa bonito com rotina apontada errado entrega no lugar errado

**Caso concreto (fictício):** o mapa fictício está impecável, mas o relatório semanal de encomendas do ateliê continua agendado para o chat principal, e o fechamento mensal do condomínio cai no chat do clube de leitura. Os relatórios são gerados certos e lidos nunca: relatório no chat errado é relatório perdido, mesmo gerado certo.

**Por que acontece:** rotina agendada entrega onde foi apontada na criação, e reorganizar chats não reaponta rotinas sozinho. O mapa descreve a intenção; a rotina executa a configuração antiga.

**Mitigação e rede de segurança:** cada rotina agendada é apontada para o chat da sua frente, e conferir as rotinas faz parte de revisar o mapa — não é detalhe. O mapa registra, por chat, quais rotinas entregam ali; revisão que encontra entrega no chat errado reprova o mapa, por mais bonito que ele esteja.

## Limite 5 — Nome de tarefa envelhece; arquivar não é apagar

**Caso concreto (fictício):** chats nomeados pela tarefa do dia — "orçamento da encomenda de terça", "lista do sábado" — ficam ilegíveis uma semana depois, e ninguém sabe qual é o chat do ateliê. Na limpeza, um chat pontual encerrado é apagado em vez de arquivado, levando junto o histórico que provava um combinado com uma cliente fictícia.

**Por que acontece:** nome de tarefa descreve um dia; nome de frente continua verdade enquanto a frente existir. E arquivar e apagar parecem a mesma faxina, mas um preserva histórico e o outro destrói prova.

**Mitigação e rede de segurança:** chat se nomeia pela frente, não pela tarefa do dia. Pontual encerrado é arquivado com data e sai da lista ativa, mantendo o histórico; apagar conversa é outra ação e exige decisão expressa separada. Criar, renomear ou arquivar em massa é mudança estrutural: apresenta-se o mapa proposto e arquiva-se só com o dono confirmando a lista exata.

## Limite 6 — O mapa não decide prioridade nem ressuscita frente morta

**Caso concreto (fictício):** com o mapa funcionando, a pessoa fictícia espera que ele diga se hoje é dia de ateliê, clube de leitura ou condomínio. O mapa responde onde cada assunto vive — e nada sobre o que merece o tempo de hoje. Ao mesmo tempo, o chat de uma frente encerrada há meses continua ativo na lista, recebendo assunto que já não tem dono, porque ninguém revisou o mapa.

**Por que acontece:** mapa é estado externo de roteio, não de prioridade. E mapa que não acompanha as frentes reais vira ficção organizada: descreve uma vida que já mudou.

**Mitigação e rede de segurança:** qual frente merece o tempo de hoje continua sendo decisão do dono; o mapa só garante que, decidida a frente, o assunto cai no lugar certo. A revisão do mapa acompanha nascimento e morte de frente, com situação ativa ou arquivada com data por chat, e nenhum chat ativo fora do mapa. Quem pode alterar o mapa e quem aprova mudança de frente fica registrado na configuração.

## Como usar estes limites na prática

1. **Ao montar o mapa:** liste frentes reais, uma linha por chat, com o que entra, o que não entra, rotinas e situação. Frente imaginada fica fora — limite 2.
2. **Ao conversar:** assunto no chat errado se responde lá e continua no certo, com aviso curto. Principal não é depósito — limite 3.
3. **Ao decidir:** registre fora do chat, onde a frente afetada lê. Decisão só dita não está guardada — limite 1.
4. **Ao revisar:** confira rotinas entregando na frente certa, arquive pontual encerrado com data e tire frente morta da lista ativa — limites 4, 5 e 6.

## Resumo em uma frase

O mapa garante um chat por frente ativa real, principal com papel definido, rotina entregando na frente certa e transbordo respondido e registrado; ele não substitui memória fora da conversa, não decide prioridade e fragmenta se seguir categorias imaginadas em vez de frentes reais.
