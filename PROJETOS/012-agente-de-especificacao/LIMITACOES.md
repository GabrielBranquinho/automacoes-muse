# Limitações — Agente de Especificação (portão antes da execução)

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que o portão de especificação — ficha de 6 campos, risco por níveis, travas de sequência e verificação independente — **não** faz, mesmo aplicado direito. Ele serve para você não confundir "tarefa bem especificada" com "tarefa autorizada", nem "ficha preenchida" com "resultado garantido", e para reconhecer as armadilhas clássicas: portão em tudo, critério vago atravessando o próprio portão e escopo novo absorvido em silêncio.

## O que este projeto não promete

O portão promete coordenação antes da execução: ordem vaga vira resultado conferível, fora do escopo, pronto quando mensurável, ordem, limite e conduta se bloquear; risco classificado calibra o custo da análise; mesmo recurso roda em sequência; quem faz não verifica o próprio trabalho. Ele não promete que a tarefa seja a certa, não decide prioridade entre tarefas, não substitui aprovação do dono e tem custo declarado: uma ficha por tarefa que o dispara. Se, na janela de medição, ele não reduzir retrabalho, bloqueios e perguntas tardias, a decisão é simplificar ou aposentar — a skill tem data de revisão, não é dogma.

## Limite 1 — Portão em tudo vira burocracia, e burocracia é abandonada

**Caso concreto (fictício):** uma pessoa que coordena o agente de uma papelaria fictícia passa a exigir ficha de 6 campos para tudo, inclusive "que horas fecha a loja hoje?" e leitura de um arquivo. Em duas semanas, a ficha vira carimbo copiado sem ler. Quando chega a tarefa que importava — delegar a reorganização do catálogo fictício a outro agente —, a ficha é preenchida no automático e o critério vago passa.

**Por que acontece:** o portão custa minutos por tarefa. Aplicado fora dos disparadores, ele treina todo mundo a ignorá-lo; o custo é pago onde não há risco e a atenção falta onde há.

**Mitigação e rede de segurança:** o portão só dispara em delegação a outro agente, escrita externa, múltiplas frentes, critério vago ou escopo novo surgindo durante validação. Pergunta simples e tarefa única reversível executam direto. A janela de medição decide manter, simplificar ou aposentar com dado — retrabalho, bloqueios e perguntas tardias —, não com fé no método.

## Limite 2 — Ficha boa não conserta critério impossível nem dado que não existe

**Caso concreto (fictício):** a ficha de uma migração fictícia de planilhas define "pronto quando: todos os 40 arquivos migrados e conferidos". No meio, descobre-se que 6 arquivos estão num formato que a ferramenta não abre e o acesso ao original foi negado. O fechamento honesto é "34 confirmados, 6 não verificáveis, parada declarada nos 6" — não reescrever o critério no fim para "os arquivos acessíveis", fingindo que sempre foi esse o combinado.

**Por que acontece:** especificação organiza o que se sabe antes; ela não cria acesso, dado nem ferramenta. Critério que exige o impossível só pode ser cumprido no papel, e critério reescrito depois do resultado destrói o valor da conferência.

**Mitigação e rede de segurança:** o fechamento é item a item contra o "pronto quando" original: confirmado, divergente ou não verificável, com leitura de volta na fonte citada. Item sem evidência nunca é "confirmado". Bloqueio — aprovação negada, limite de taxa, bloqueio de acesso, login — é parada declarada com estado exato, sem tentativa repetida em loop nem rota alternativa para contornar.

## Limite 3 — Especificar bem não autoriza executar

**Caso concreto (fictício):** a ficha de um anúncio fictício está impecável: resultado, fora do escopo, pronto quando, limite de gasto zero, riscos com prevenção e parada. O agente, satisfeito com a ficha, publica. Mas ninguém aprovou o texto exato do anúncio — e o texto tinha um preço errado. A ficha especificou a tarefa; ela nunca foi a aprovação do conteúdo.

**Por que acontece:** ficha e aprovação respondem perguntas diferentes. A ficha diz o que seria feito e como conferir; a aprovação diz que o dono quer aquilo, com aquele conteúdo e destino exatos. Confundir as duas transforma organização em autorização presumida.

**Mitigação e rede de segurança:** risco alto — dinheiro, publicação, exclusão, credenciais, dado pessoal — só executa o passo irreversível depois de análise completa e verificador, e, onde houver gasto, publicação, exclusão ou mensagem a terceiros, com aprovação do dono sobre conteúdo e destino exatos. Ficha completa sem aprovação é tarefa pronta para decidir, não tarefa liberada.

## Limite 4 — Frentes paralelas no mesmo recurso invalidam a verificação uma da outra

**Caso concreto (fictício):** duas frentes fictícias editam o mesmo arquivo de catálogo ao mesmo tempo: uma corrige preços, outra reorganiza categorias. Cada uma lê o arquivo no início, grava no fim e sobrescreve o trabalho da outra. As duas relatam "confirmado" com leitura de volta — de versões diferentes do arquivo. O estado final não é o de nenhuma das duas.

**Por que acontece:** recurso disputado — repositório, conta, arquivo, provedor — tem um estado só. Frentes paralelas movem esse estado uma da outra, e a verificação de cada uma confere um mundo que já mudou.

**Mitigação e rede de segurança:** mesmo recurso, execução sequencial, sempre: uma frente fecha, com verificação, antes de a outra abrir. A configuração lista os recursos que não podem ser disputados em paralelo, e o campo ordem da ficha declara a sequência. Paralelismo só entre recursos independentes de verdade — e a independência é declarada na ficha, não presumida.

## Limite 5 — Escopo novo durante a validação corrói o critério de pronto

**Caso concreto (fictício):** durante a validação de uma reorganização fictícia de pastas, surge a ideia de também renomear todos os arquivos e apagar duplicados. Absorvido em silêncio, o escopo novo muda o que "pronto" significa no meio da conferência: itens antigos ficam sem verificação porque a atenção migrou, e a exclusão de duplicados — risco alto — entra sem análise nem aprovação.

**Por que acontece:** ideia boa no meio do caminho parece gratuita. Mas cada acréscimo durante a validação invalida parte do que já foi conferido e mistura riscos de níveis diferentes na mesma tarefa.

**Mitigação e rede de segurança:** escopo novo vai para a fila, registrado, e vira tarefa própria com ficha própria. Exceção só consciente e declarada na ficha, com efeito no critério de pronto escrito — nunca absorvida em silêncio. A fila fica onde a configuração manda, para a ideia não se perder nem atropelar a validação corrente.

## Limite 6 — Quem faz não enxerga o próprio erro do mesmo jeito

**Caso concreto (fictício):** o agente que migrou as planilhas fictícias relê o próprio relatório e marca tudo "confirmado". Um verificador diferente relê na fonte e encontra 3 arquivos com soma divergente que o implementador tinha lido como certa — porque ele lia a intenção do que fez, não o resultado que ficou.

**Por que acontece:** quem implementou conhece o plano e tende a ver o plano no resultado. Verificação é leitura de volta na fonte, não releitura do relatório; e olhos diferentes leem o resultado, não a intenção.

**Mitigação e rede de segurança:** fechamento exige verificador em papel diferente do implementador, conferindo item a item contra o "pronto quando" na fonte. Risco médio lista de 3 a 5 riscos, cada um com falha, causa, prevenção, detecção, plano A, plano B e parada; risco alto exige análise completa e verificador antes do passo irreversível. Linha de base de medição em andamento fica congelada: trocar o ponto de comparação no meio só com motivo e efeito registrados, para o resultado não ser maquiado.

## Como usar estes limites na prática

1. **Ao receber a ordem:** pergunte se dispara o portão. Não dispara, executa direto — limite 1.
2. **Ao preencher a ficha:** "pronto quando" mensurável, item a item. "Perfeito" sem itens é o critério vago que o portão existe para barrar.
3. **Antes do passo irreversível:** risco alto pede análise, verificador e aprovação do dono no conteúdo exato — limite 3.
4. **Durante a execução:** mesmo recurso em sequência e escopo novo na fila — limites 4 e 5.
5. **Ao fechar:** verificador diferente, item a item, sem reescrever critério — limites 2 e 6.

## Resumo em uma frase

O portão garante ordem vaga transformada em ficha conferível, risco calibrado, sequência no mesmo recurso e verificação independente; ele não autoriza gasto nem publicação, não conserta critério impossível, não decide prioridade e é simplificado ou aposentado se a medição não mostrar ganho.
