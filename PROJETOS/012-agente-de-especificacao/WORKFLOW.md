# Workflow — Agente de Especificação (portão antes da execução)

## Para que serve este arquivo, em linguagem simples

Este arquivo é o **roteiro de execução** do portão de especificação: o papel que o coordenador exerce antes de delegar, escrever externamente ou abrir várias frentes, para a ordem curta não virar retrabalho. Agente capaz executando ordem vaga produz critério de aceite difuso ("deixa perfeito"), frentes paralelas disputando o mesmo recurso, escopo crescendo durante a validação e ordem sem prioridade nem condição de parada. O defeito não é execução — é coordenação.

O portão transforma a ordem numa **ficha de 6 campos** — resultado, fora do escopo, pronto quando, ordem, limite e se bloquear —, classifica o risco em três níveis, aplica travas automáticas e fecha conferindo item a item contra o critério de pronto. A ficha custa minutos antes e economiza descobrir no fim que "pronto" significava coisas diferentes para quem pediu, quem fez e quem conferiu. A regra completa, com a entrevista de adaptação, está em [`SKILL.md`](SKILL.md); aqui está a sequência, com entrada, saída e portão de cada etapa.

## Antes de começar: o que precisa existir

- **Recursos que não podem ser disputados em paralelo** nomeados: repositório, conta, arquivo ou provedor que só aceita uma frente por vez.
- **O que é risco alto no seu contexto**, além do padrão — dinheiro, publicação, exclusão, credenciais e dado pessoal.
- **Limite padrão de ciclos de revisão** (o padrão da skill é até 3), para o loop de revisão não rodar para sempre.
- **Quem pode exercer o papel de verificador independente**: agente ou pessoa diferente do implementador, sempre.
- **Onde fichas e fila de escopo novo ficam registradas**, em estado externo legível — ficha que vive só na conversa não coordena ninguém.
- **Janela de medição** para decidir manter, simplificar ou aposentar o portão: ele tem data de revisão, não é dogma.

Sem essas respostas, cada tarefa reinventa o portão — e portão reinventado na hora é o primeiro a ser pulado quando importa.

## Fluxo passo a passo

### Etapa 1 — Decidir se a ordem dispara o portão

**Entrada:** ordem curta do dono. **Ação:** conferir os disparadores — delegação a outro agente, escrita externa, múltiplas frentes, critério vago ou escopo novo surgindo durante validação. Se nenhum dispara, executar direto, sem ficha. **Saída:** ordem roteada: execução direta ou ficha. **Portão:** aplicar ficha a pergunta simples ou tarefa única reversível é burocracia — e burocracia é abandonada justamente quando importa. Portão em tudo é defeito do método, não zelo.

### Etapa 2 — Preencher a ficha de 6 campos a partir do contexto

**Entrada:** ordem que disparou o portão. **Ação:** o coordenador preenche resultado conferível em uma frase; fora do escopo, nomeando o que a tarefa não faz; pronto quando mensurável, item a item; ordem de execução; limite de custo, tempo, tentativas e o que não pode ser tocado; e se bloquear, a parada declarada. A ficha é preenchida a partir do contexto disponível — não é questionário para o dono responder tudo de novo; ele corrige o que estiver errado. **Saída:** ficha registrada onde as fichas vivem. **Reprova se:** o "pronto quando" disser "perfeito" ou "completo" sem itens — critério vago atravessando o próprio portão é o motivo de o portão existir.

### Etapa 3 — Classificar o risco e listar os riscos do nível

**Entrada:** ficha da etapa 2. **Ação:** classificar. **Baixo:** executa direto. **Médio:** lista de 3 a 5 riscos. **Alto** — dinheiro, publicação, exclusão, credenciais, dado pessoal e o que a entrevista acrescentou — exige análise completa e verificador antes do passo irreversível. Cada risco relevante carrega os sete campos: **falha, causa, prevenção, detecção, plano A, plano B e parada**. Risco sem detecção é surpresa; risco sem parada é aposta. **Distinção que evita classificação errada:** publicação reversível e aprovada, com versão anterior para voltar, pode ser risco médio com os riscos listados; publicação irreversível, sem aprovação ou que expõe dado de terceiros é risco alto. O que decide o nível é a reversibilidade e a aprovação, não a palavra "publicar". **Saída:** nível de risco e, quando o nível exige, a lista completa na ficha.

### Etapa 4 — Executar em sequência no mesmo recurso, com escopo novo na fila

**Entrada:** ficha, riscos e ordem. **Ação:** executar uma frente por vez em cada recurso disputado — mesmo repositório, conta, arquivo ou provedor nunca roda em paralelo, porque duas frentes movem o estado uma da outra e invalidam a verificação. Escopo novo que surge durante a validação entra na fila registrada; exceção só consciente e declarada na ficha, nunca absorvida em silêncio. Baseline de medição em andamento fica congelado: trocar a linha de base no meio só com motivo e efeito registrados. **Saída:** execução com estado registrado fora da conversa. **Portão:** bloqueio — aprovação negada, limite de taxa (429), bloqueio de acesso (403), login — é parada declarada com estado exato, sem retry em loop nem rota alternativa para contornar.

### Etapa 5 — Verificação independente e fechamento item a item

**Entrada:** trabalho executado e o "pronto quando" da ficha. **Ação:** quem verifica é papel diferente de quem implementou, relendo o resultado na fonte — a página no ar, o arquivo publicado, o registro gravado — e não no relato de quem fez. O relatório fecha item a item: **confirmado, divergente ou não verificável**, com evidência. **Saída:** fechamento registrado, no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com link exibido quando o item é publicação — "confirmado com link" sem mostrar o link não é evidência. **Reprova se:** o implementador assinar a própria verificação, ou item sem evidência aparecer como "confirmado".

### Etapa 6 — Respeitar o limite de ciclos e medir o portão

**Entrada:** fechamento e registros da janela. **Ação:** loop de revisão com o limite prévio da entrevista; atingido o critério ou o limite, entregar com o estado declarado, sem revisar para sempre nem declarar pronto sem conferir. Na janela de medição combinada, conferir se o portão reduziu retrabalho, bloqueios e perguntas tardias; se não reduziu, simplificar ou aposentar. **Saída:** decisão de revisão registrada com os números da janela. **Limite declarado:** a ficha não decide prioridade entre tarefas nem substitui aprovação — especificar bem uma publicação não autoriza publicar; a aprovação do conteúdo exato continua do dono.

## Portões de aprovação (resumo)

- Risco alto só executa o passo irreversível depois de análise completa e verificador — e, onde houver gasto, publicação, exclusão ou mensagem a terceiros, com aprovação do dono sobre o conteúdo e o destino exatos.
- Critério vago não passa pelo portão; "perfeito" sem itens não é resposta aceitável para "pronto quando".
- Bloqueio é parada declarada com estado exato; contorno silencioso é violação, não iniciativa.
- Fechamento sem verificador diferente está incompleto, mesmo com todos os itens "confirmados" pelo implementador.
- Escopo novo vai para a fila; baseline de medição não muda no meio sem registro.

## Exemplo preenchido (fictício)

Loja, valores, link e datas abaixo são inventados para mostrar o roteiro inteiro; não são dados de nenhum negócio real.

**Etapas 1 e 2 — portão dispara e ficha.** Uma oficina de bicicletas fictícia pede: "atualiza o catálogo do site com os preços novos". É escrita externa, então o portão dispara. A ficha registra: resultado é o catálogo publicado com os 18 itens da tabela aprovada, conferido por leitura de volta; fora do escopo ficam mudar o layout, responder mensagens de clientes e anunciar a mudança; pronto quando lista itens conferíveis — os 18 preços iguais à tabela, nenhum item fora da tabela alterado, página abrindo sem erro, registro com link e data gravado; ordem é aprovar tabela, publicar, reler, registrar, um site por vez; limite é gasto zero e uma tentativa de publicação; se bloquear, parada declarada com estado exato, sem rota alternativa.

**Etapa 3 — risco médio, 4 riscos completos.** A publicação é reversível, aprovada e com a versão anterior guardada, então o risco é médio e são listados 4 riscos, cada um com falha, causa, prevenção, detecção, plano A, plano B e parada. Primeiro: preço publicado diferente do aprovado, por redigitação manual — prevenção, publicar a partir da tabela sem redigitar; detecção, leitura de volta dos 18 itens; plano A, corrigir o item e reler; plano B, voltar à versão anterior; parada, qualquer divergência de preço. Segundo: item fora do escopo alterado, por edição em bloco atingindo a seção vizinha — prevenção, editar só a seção do catálogo; detecção, reler as seções vizinhas; plano A, restaurar a seção; plano B, restaurar a página inteira; parada, qualquer mudança fora dos 18 itens. Terceiro: página fora do ar após publicar, por erro de publicação — prevenção, publicar em horário de baixo acesso combinado; detecção, abrir a página logo após; plano A, republicar a versão anterior; plano B, aviso temporário aprovado pelo dono; parada, página inacessível por mais de 15 minutos. Quarto: aprovação vencida entre aprovar e publicar, por demora — prevenção, confirmar a aprovação na ficha antes; detecção, conferir data e hora da aprovação; plano A, pedir nova aprovação; plano B, adiar; parada, sem aprovação vigente, nada publica.

**Etapas 4 e 5 — execução sequencial e verificação independente.** A publicação acontece sozinha no recurso site da oficina, sem frente paralela respondendo clientes no mesmo sistema. Um verificador independente relê a página publicada contra a tabela: 17 preços confirmados e 1 divergente, registrado com evidência, sem virar "passou". O item divergente é corrigido a partir da tabela, relido e confirmado — 17 + 1 = 18 de 18 — e o fechamento exibe o link conferido: https://exemplo.invalid/catalogo (link fictício deste exemplo), com a data da leitura de volta.

**Etapa 6 — ciclos e medição.** Foram usados 2 ciclos de revisão de até 3. Na janela de medição combinada de 30 dias, os registros mostram retrabalho, bloqueios e perguntas tardias das tarefas com ficha; a revisão decide manter o portão para escrita externa e simplificar o registro das tarefas de risco baixo.

**Resultado do exemplo:** catálogo publicado e conferido item a item, divergência encontrada pela verificação independente e corrigida antes do "pronto", link exibido como evidência e nenhum escopo novo absorvido em silêncio.

## Limites, com caso concreto

- **O portão custa uma ficha por tarefa que o dispara.** Caso concreto: se, na janela de medição, ele não reduzir retrabalho, bloqueios e perguntas tardias, a decisão correta é simplificar ou aposentar — a skill tem data de revisão, não é dogma.
- **Mau uso clássico: ficha para "que horas são?"** Fora dos disparadores, o portão só atrasa e treina todo mundo a ignorá-lo quando importa.
- **Ficha boa não conserta critério impossível.** Se o "pronto quando" exige dado que não existe ou acesso negado, o fechamento honesto é "não verificável" ou parada declarada — nunca reescrever o critério no fim para caber no resultado.
- **A ficha não decide prioridade.** Ela especifica cada tarefa; qual vem primeiro continua sendo decisão do dono, registrada no campo ordem.

Limites completos, com mitigação de cada um, em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns neste roteiro

- **"Pronto quando: perfeito"** — critério vago atravessando o próprio portão.
- **Frentes paralelas no mesmo repositório, conta ou arquivo**, invalidando a verificação uma da outra.
- **Escopo novo absorvido em silêncio** durante a validação, sem fila nem declaração na ficha.
- **Baseline trocado no meio da medição** sem registro, maquiando o resultado.
- **Retry em loop diante de 429, 403 ou login**, em vez de parada declarada com estado exato.
- **Quem faz assinando a própria verificação**, ou fechamento "confirmado com link" sem exibir o link.

## Critério de pronto e evidência

Uma tarefa coordenada está pronta quando: a ficha de 6 campos foi registrada antes da execução; o risco foi classificado e, no médio, de 3 a 5 riscos completos nos sete campos foram listados — no alto, análise completa com verificador antes do irreversível; a execução respeitou sequência no mesmo recurso, com escopo novo na fila e baseline congelado; o fechamento foi feito por verificador diferente, item a item como confirmado, divergente ou não verificável, com leitura de volta na fonte e link exibido quando houver publicação; e os ciclos de revisão ficaram dentro do limite prévio. A evidência é a ficha, a lista de riscos e o fechamento em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — estado externo legível, nunca a memória do coordenador.

## Privacidade

Ficha e fila registram tarefa, critério e estado — nunca credencial nem dado pessoal desnecessário. Credencial não entra nem como exemplo fictício com formato real: exemplo que reprova nomeia o tipo de dado sem exibir valor algum, porque formato real ensina o vazamento em vez de evitá-lo. Registros reais ficam no ambiente do dono; neste projeto público só entra o método, com loja e valores fictícios declarados. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
