# Metodologia de análise — Organização de conversas por frente

## Para que serve, em linguagem simples

Este arquivo diz **como medir se o mapa de conversas está funcionando** — e como decidir, com número observado, se ele deve encolher, crescer ou ser redesenhado. O mapa dá um chat principal para decisões, pessoal e sem dono, e um chat dedicado para cada frente ativa, com rotinas entregando na frente certa e regra de transbordo para assunto no chat errado.

A regra de ouro: **número só se for estrutura contável, regra declarada ou observação registrada**, com denominador e janela ao lado. Estimativa é rotulada como estimativa; efeito esperado — menos decisão perdida, menos relatório no lugar errado — não é apresentado como medição local antes de o registro existir. Sem registro, escreve-se "não medido" — nunca se completa com o valor plausível.

## O que se mede: as quatro quantidades

### 1. Mapa vigente — frentes, chats ativos e arquivados

**Definição:** frentes ativas reais do período, chats ativos no mapa (principal mais um por frente) e chats pontuais arquivados com data, com as contas fechando: chats ativos = 1 principal + frentes ativas; nenhum chat ativo fora do mapa. Frente morta que sai do mapa e frente nova que entra aparecem como mudança registrada, não como número solto.

**Armadilha:** contar chat criado como organização. Chat para frente imaginada fragmenta contexto e multiplica roteio; o número saudável não é o maior, é o que acompanha as frentes reais. Mapa que não acompanha frente que nasce ou morre vira ficção organizada — a contagem confere o mapa contra a realidade, não contra ele mesmo.

### 2. Transbordos — assunto no chat errado, respondido e continuado no certo

**Definição:** assuntos que chegaram no chat errado no período, separados em respondidos no lugar e continuados no chat dono do assunto, com aviso de roteio curto, sobre o total de transbordos registrados. Transbordo sem continuação no chat certo conta como falha de roteio, mesmo com resposta dada.

**Leitura do dado:** transbordo concentrado sempre no mesmo par de chats indica fronteira mal desenhada entre aquelas frentes — o que entra e o que não entra precisa ser reescrito ali. Transbordo raro e bem resolvido é o desenho funcionando: o atrito real é absorvido sem punir quem perguntou e sem enterrar a decisão no chat errado.

### 3. Entregas de rotina — relatório na frente certa ou no lugar errado

**Definição:** entregas de rotinas agendadas no período, separadas em entregues no chat da frente delas e entregues no chat errado, somando o total de entregas registradas. Relatório gerado certo e entregue errado conta como perdido: é a entrega, não a geração, que esta métrica mede.

**Armadilha:** conferir a rotina na configuração e nunca olhar a entrega real. Roteio perfeito com rotina apontada para o chat errado continua entregando no lugar errado; por isso a contagem é sobre entregas observadas, com a quebra por rotina ao lado do total.

### 4. Decisões registradas onde a outra frente lê

**Definição:** decisões tomadas num chat que afetam outra frente, separadas em registradas no estado externo da frente afetada e vivendo só no chat onde nasceram, sobre o total de decisões cruzadas registradas no período.

**Falha conta:** decisão importante só no chat, aviso de roteio repetindo o pedido inteiro, arquivar confundido com apagar e chat ativo fora do mapa entram no relatório como falha do sistema, mesmo num período "organizado no geral". Falha escondida vira defeito repetido — e decisão perdida na compactação do contexto é o defeito que o registro externo existe para evitar.

## Como decidir o ajuste com esses números

- **Transbordo concentrado num par de frentes:** reescrever a fronteira entre elas no mapa — o que entra e o que não entra — em vez de cobrar atenção de quem pergunta.
- **Entrega de rotina no chat errado:** corrigir o apontamento da rotina e conferir a próxima entrega real; mapa bonito com entrega errada é mapa reprovado.
- **Chats ativos crescendo sem frente nova real:** encolher o mapa; frente morta sai, categoria imaginada não ganha chat. O mapa segue frentes reais e encolhe quando uma frente morre.
- **Decisão cruzada vivendo só no chat:** reforçar o registro no estado da outra frente antes de qualquer redesenho; organização sem memória registrada é só arrumação.

Limiares de decisão ("transbordos acima de X, redesenhar fronteira") são escolha de quem opera, registrada antes de olhar o período. Limiar inventado depois de ver o número é justificativa, não critério.

## Exemplo preenchido (fictício)

Período, frentes e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Período fictício:** 14 dias, com mapa de uma pessoa fictícia que tem loja virtual, curso de fotografia, finanças da casa e mais duas frentes ativas.

**Mapa vigente:** 5 frentes ativas reais mais o principal = 6 chats ativos no mapa (1+5 = 6); 2 chats pontuais encerrados arquivados com data no período; nenhum chat ativo fora do mapa; nenhuma frente nasceu ou morreu.

**Transbordos:** 7 assuntos chegaram no chat errado; os 7 foram respondidos no lugar, registrados e continuados no chat dono do assunto, com aviso de roteio curto (7 de 7). Quatro dos 7 foram entre loja e casa — fronteira entre operação da loja e finanças da casa marcada para reescrita no mapa.

**Entregas de rotina:** 28 entregas registradas no período: 26 no chat da frente certa e 2 no chat errado (26+2 = 28), as 2 da mesma rotina, cujo apontamento foi corrigido e a entrega seguinte conferida no lugar certo.

**Decisões cruzadas:** 5 decisões tomadas num chat afetando outra frente; as 5 registradas no estado externo da frente afetada (5 de 5), nenhuma vivendo só no chat.

**Decisão registrada do exemplo:** manter o mapa com 6 chats ativos; reescrever a fronteira loja × casa; remedir em 14 dias contra estes números.

## Registro histórico (rotulado)

A operação original deste projeto tem registro histórico próprio: o mapa inicial montado sobre as frentes reais da época, com chats pontuais arquivados e renomeados para o padrão, e a regra de transbordo registrada como decisão — responder lá, continuar no certo. Números pessoais dessa operação não são copiados para cá como resultado esperado: quem instala conta as próprias frentes, transbordos, entregas e decisões a partir do próprio mapa, como manda o método acima. Estrutura do método (principal com papel definido, um chat por frente, aviso de roteio curto) é regra declarada, apresentada como regra, não como medição.

## Limites desta metodologia

- **Organização medida não prova memória guardada.** Transbordo resolvido e entrega certa mostram roteio funcionando; decisão registrada onde a outra frente lê é a métrica que protege contra perda, e mesmo ela não garante que o registro será relido na hora certa.
- **Amostra pequena oscila.** Poucos transbordos ou entregas fazem um caso mudar a taxa brutalmente; declara-se a amostra insuficiente em vez de redesenhar o mapa por um episódio.
- **O que não foi registrado não entra.** Transbordo sem registro é dado sobre a disciplina de registro, não buraco para preencher com chute. A qualidade da análise é a qualidade do registro que a alimenta.
