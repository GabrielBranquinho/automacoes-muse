# Metodologia de análise — Agente de Especificação

## Para que serve, em linguagem simples

Este arquivo diz **como medir se o portão de especificação vale o custo dele** — e como decidir, com número observado, se ele deve ser mantido, simplificado ou aposentado. O portão transforma ordem vaga em ficha de 6 campos, classifica risco em três níveis e fecha com verificação independente. Ele custa uma ficha por tarefa que o dispara; se esse custo não voltar em menos retrabalho, menos bloqueio e menos pergunta tardia, o portão é burocracia com nome bonito.

A regra de ouro: **número só se for estrutura contável, regra declarada ou observação registrada**, com denominador e janela ao lado. Estimativa é rotulada como estimativa; efeito esperado de literatura sobre especificação não é apresentado como medição local. Sem registro, escreve-se "não medido" — nunca se completa com o valor plausível.

## O que se mede: as quatro quantidades

### 1. Disparos — quantas ordens passaram pelo portão e quantas foram direto

**Definição:** ordens do período separadas em dispararam o portão (delegação, escrita externa, múltiplas frentes, critério vago, escopo novo) e executadas direto (pergunta simples, tarefa única reversível), com o total ao lado: disparadas + diretas = ordens registradas. As disparadas ainda se quebram por nível de risco: baixo + médio + alto = disparadas.

**Armadilha:** portão disparando em quase tudo indica disparador largo demais — e burocracia em tudo treina todo mundo a ignorá-la quando importa. Portão quase nunca disparando, com retrabalho alto, indica disparador estreito ou critério vago passando direto. A métrica mostra onde olhar; calibrar o disparador é decisão registrada, não ajuste silencioso.

### 2. Fechamento contra o "pronto quando" — confirmado, divergente, não verificável

**Definição:** itens de pronto quando das fichas fechadas no período, separados nos três estados, somando o total de itens: confirmado + divergente + não verificável = itens fechados. Item sem evidência nunca conta como confirmado; divergente e não verificável aparecem com o motivo nomeado.

**Leitura do dado:** divergente concentrado num tipo de item (por exemplo, contagem que não fecha) aponta onde a especificação nasce fraca. Não verificável recorrente aponta critério que exige dado inexistente ou acesso negado — o fechamento honesto é esse estado, não reescrever o critério no fim para caber no resultado.

### 3. Retrabalho e perguntas tardias — o custo que o portão existe para derrubar

**Definição:** correções pedidas depois da entrega e perguntas que precisaram voltar ao dono no meio da execução, por janela e com denominador (por exemplo, correções em quantas tarefas fechadas), comparadas com a linha de base congelada de antes do portão ou da janela anterior, no mesmo tipo de tarefa.

**Armadilha de amostra:** poucas tarefas fechadas fazem uma correção a mais mudar a taxa brutalmente. Amostra pequena é declarada insuficiente para aposentar ou consagrar o portão; declara-se o número e espera-se a janela fechar. Baseline trocado no meio sem registro invalida a comparação inteira.

### 4. Bloqueios, escopo novo e ciclos — as travas trabalhando

**Definição:** bloqueios com parada declarada (aprovação negada, limite de taxa, acesso, login), itens de escopo novo mandados para a fila em vez de absorvidos, e ciclos de revisão usados contra o limite prévio (padrão: até 3), cada um com o total de fichas do período ao lado.

**Falha conta:** frente paralela no mesmo recurso, retry em loop diante de bloqueio, escopo absorvido em silêncio e verificação assinada por quem implementou entram no relatório como falha do portão, mesmo num período "bom no geral". Falha escondida vira defeito repetido — e é exatamente a classe de erro que as travas mecânicas existem para eliminar.

## Como decidir o ajuste com esses números

- **Retrabalho e perguntas tardias caíram, custo da ficha aceitável:** manter o portão; remedir na próxima janela antes de alargar disparadores.
- **Nada melhorou na janela:** simplificar (ficha mais curta, disparador mais estreito) ou aposentar, registrando o motivo. O portão tem data de revisão, não é dogma.
- **Disparo em quase tudo, inclusive pergunta simples:** o defeito é calibragem, não excesso de cuidado. Estreitar o disparador devolve o portão aos casos em que ele paga o custo.
- **Divergente concentrado:** atacar a especificação daquele tipo de item (contagem, link, estado) antes de mexer no portão inteiro; o número mostra onde a ficha nasce fraca.

Limiares de decisão ("retrabalho não cair em 14 dias, simplificar") são escolha de quem opera, registrada antes de olhar a janela. Limiar inventado depois de ver o número é justificativa, não critério.

## Exemplo preenchido (fictício)

Período, loja e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Período fictício:** 14 dias, janela de medição registrada antes, baseline congelado da quinzena anterior.

**Disparos:** 30 ordens registradas; 12 dispararam o portão e 18 foram executadas direto (12+18 = 30). Das 12 fichas: risco baixo 5, médio 5, alto 2 (5+5+2 = 12). As 5 de risco médio trouxeram de 3 a 5 riscos completos nos sete campos; as 2 de risco alto tiveram análise completa e verificador antes do passo irreversível.

**Fechamento:** 40 itens de pronto quando nas fichas fechadas: 34 confirmados com evidência, 4 divergentes e 2 não verificáveis (34+4+2 = 40). Os 4 divergentes foram todos de contagem que não fechava; os 2 não verificáveis exigiam dado que a plataforma não expõe, declarados como tal.

**Retrabalho:** baseline de 9 correções em 30 tarefas; janela atual com 4 correções em 30 tarefas. Perguntas tardias ao dono: de 11 para 5 no mesmo denominador. Amostra declarada pequena para concluir sozinha; a leitura é manter e remedir, não consagrar.

**Travas:** 3 bloqueios com parada declarada e estado exato, nenhum retry em loop; 6 itens de escopo novo foram para a fila, nenhum absorvido; ciclos de revisão: 10 fichas fecharam em 1 ciclo, 2 em 2 ciclos, nenhuma passou do limite de 3 (10+2 = 12 fichas).

**Decisão registrada do exemplo:** manter o portão com os mesmos disparadores; reforçar a ficha no item de contagem (origem dos 4 divergentes); remedir em 14 dias contra estes números.

## Registro histórico (rotulado)

A operação original deste projeto tem registro histórico próprio: a janela inicial de medição com revisão datada para manter, simplificar ou aposentar, e o incidente observado que originou a trava de sequência — frentes paralelas no mesmo recurso movendo o estado durante a verificação, com limite de taxa interrompendo o verificador. O incidente é citado aqui como natureza do registro (observado), sem copiar números pessoais da operação original como resultado esperado: quem instala mede os próprios disparos, fechamentos, retrabalho e travas a partir das próprias fichas, como manda o método acima. Estrutura contável do método (6 campos, 3 níveis de risco, 3 a 5 riscos no nível médio, até 3 ciclos) é regra declarada, não medição — e é apresentada como regra.

## Limites desta metodologia

- **Métrica de processo não prova causa.** Retrabalho caiu depois do portão pode ser o portão ou pode ser quinzena com tarefas mais simples; a comparação declara o que mudou junto e mantém o tipo de tarefa comparável.
- **Ficha contada não é ficha boa.** A metodologia conta disparos, estados e ciclos; a qualidade do critério continua sendo julgamento conferido no fechamento item a item, não número.
- **O que não foi registrado não entra.** Ficha sem fechamento registrado é dado sobre a disciplina de registro, não buraco para preencher com chute. A qualidade da análise é a qualidade do registro que a alimenta.
