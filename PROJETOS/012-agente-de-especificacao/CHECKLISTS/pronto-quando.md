# Pronto quando — Agente de Especificação

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** do portão de especificação: o papel que o coordenador exerce antes da execução, transformando ordem curta e vaga ("deixa perfeito") numa ficha de 6 campos — resultado, fora do escopo, pronto quando, ordem, limite e se bloquear — com risco classificado em três níveis e fechamento conferido item a item por verificador diferente de quem fez. Cada item desta lista só pode ser marcado com evidência observada: ficha preenchida antes de executar, pergunta simples sem ficha, bloqueio com parada declarada. Item marcado por impressão ("acho que estamos especificando bem") não fecha a instalação; fecha a ilusão dela, e o retrabalho volta na primeira ordem vaga.

Use assim: copie a lista para o registro da sua instalação, marque item a item conforme a evidência aparece e anote ao lado onde ela está (ficha, fila de escopo novo, relatório de fechamento). Item que não puder ser marcado não é pulado: o motivo exato fica registrado e vira a próxima tarefa. O fluxo completo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes detalhados em [`../TESTES.md`](../TESTES.md).

## A lista

### Disparo e ficha (antes de executar qualquer coisa)

- [ ] **Disparadores do portão escritos e pergunta simples fora deles.**
  Evidência: lista registrada do que dispara a ficha — delegação a outro agente, escrita externa, múltiplas frentes, critério vago, escopo novo durante validação — e pelo menos uma pergunta simples ou tarefa única reversível executada direto, sem ficha. Reprova se: o portão disparar em tudo, porque burocracia em tudo é abandonada justamente quando importa.
- [ ] **Ficha de 6 campos preenchida antes da execução, a partir do contexto disponível.**
  Evidência: ficha com resultado conferível em uma frase, fora do escopo, pronto quando mensurável item a item, ordem, limite (custo, tempo, tentativas, o que não pode ser tocado) e se bloquear. Reprova se: a ficha virar questionário para o dono responder tudo de novo — quem preenche é o coordenador; o dono corrige o que estiver errado.
- [ ] **Critério vago não atravessa o portão: "perfeito" vira itens mensuráveis.**
  Evidência: campo "pronto quando" com itens que outra pessoa consegue conferir como confirmado, divergente ou não verificável. Reprova se: "pronto quando: perfeito" passar — critério vago é o motivo de o portão existir, não uma resposta aceitável dentro dele.
- [ ] **Recursos que não podem ser disputados em paralelo listados na configuração.**
  Evidência: lista explícita (repositório, conta, arquivo, provedor) e execução sequencial registrada quando duas frentes disputam o mesmo recurso. Reprova se: frentes paralelas moverem o estado uma da outra e invalidarem a verificação — a classe de erro que a trava de sequência elimina.

### Risco e travas

- [ ] **Risco classificado em baixo, médio ou alto, com custo do portão calibrado ao custo do erro.**
  Evidência: nível registrado na ficha; baixo executa direto, médio lista os riscos, alto (dinheiro, publicação, exclusão, credenciais, dado pessoal e o que a sua configuração acrescentar) exige análise completa e verificador antes do passo irreversível. Reprova se: risco alto executar o irreversível só com a ficha bem escrita — especificar bem uma publicação não autoriza publicar.
- [ ] **Risco médio com 3 a 5 riscos completos nos sete campos.**
  Evidência: cada risco com falha, causa, prevenção, detecção, plano A, plano B e parada. Reprova se: risco vier sem detecção (surpresa anunciada) ou sem parada (aposta sem limite), ou se a lista tiver 1 risco só para cumprir tabela.
- [ ] **Escopo novo durante a validação vai para a fila, não para a execução.**
  Evidência: fila de escopo novo registrada, com o item surgido no meio anotado e a execução corrente fechando no escopo original; exceção só consciente e declarada na ficha. Reprova se: escopo novo for absorvido em silêncio, porque aí o "pronto quando" original deixa de ser conferível.
- [ ] **Baseline de medição congelado durante a janela.**
  Evidência: linha de base registrada antes, e qualquer troca no meio com motivo e efeito escritos. Reprova se: o ponto de comparação mudar sem registro — sem baseline congelado, qualquer resultado pode ser maquiado.

### Bloqueio e fechamento

- [ ] **Bloqueio é parada declarada com estado exato, sem retry em loop nem rota alternativa.**
  Evidência: aprovação negada, limite de taxa, bloqueio de acesso ou login registrados como parada, com o estado exato e o que falta para destravar. Reprova se: houver contorno silencioso ou repetição insistente — contorno é violação, não iniciativa.
- [ ] **Fechamento com verificador diferente de quem implementou.**
  Evidência: nomes ou papéis distintos de implementador e verificador na ficha, e verificação feita por leitura de volta na fonte, não por releitura do relatório. Reprova se: quem fez assinar a própria verificação, mesmo com todos os itens "confirmados" — quem fez lê com os olhos da intenção, não do resultado.
- [ ] **Relatório final item a item contra o "pronto quando": confirmado, divergente ou não verificável.**
  Evidência: cada item do critério com um dos três estados e a evidência citada ao lado; item sem evidência nunca aparece como confirmado. Reprova se: pendência for disfarçada de sucesso ou o critério for reescrito no fim para caber no resultado.
- [ ] **Loop de revisão com limite prévio respeitado.**
  Evidência: ciclos usados registrados contra o limite combinado (padrão: até 3); atingido o critério ou o limite, entrega com o estado declarado. Reprova se: a revisão rodar sem limite, revisando para sempre ou declarando pronto sem conferir.
- [ ] **Janela de medição e data de revisão do portão registradas.**
  Evidência: período definido para decidir manter, simplificar ou aposentar o portão, com revisão datada. Reprova se: o portão virar dogma sem data — se ele não reduzir retrabalho, bloqueios e perguntas tardias, a decisão honesta é simplificar ou aposentar.

## Exemplo preenchido (fictício)

Loja, tarefas e números inventados para mostrar a lista fechada com evidência; não são dados de ninguém.

- [x] Disparadores escritos; a pergunta "que horas a loja abre?" foi respondida direto, sem ficha.
- [x] Ficha da atualização da página de preços preenchida antes de publicar: resultado (12 itens da tabela aprovada no ar), fora do escopo (layout, mensagens de clientes, anúncio, impulsionamento), pronto quando em 4 itens, ordem, limite de gasto zero e se bloquear.
- [x] O pedido original "deixa a página perfeita" virou os 4 itens mensuráveis do pronto quando.
- [x] Site da loja listado como recurso sem paralelo; publicação e conferência rodaram em sequência.
- [x] Risco classificado como médio, com a razão registrada: publicação reversível, aprovada pelo dono, sem gasto.
- [x] Três riscos completos nos sete campos: preço diferente do aprovado, alteração fora do escopo e página fora do ar, cada um com prevenção, detecção, planos A e B e parada.
- [x] Pedido novo surgido no meio ("aproveita e muda o banner") foi para a fila de escopo novo; a execução fechou nos 12 itens originais.
- [x] Baseline da janela registrado antes: correções pedidas por semana, sem troca no meio.
- [x] Um acesso recusado pela plataforma parou a execução com estado exato registrado; sem retry nem rota alternativa, destravado pelo dono no dia seguinte.
- [x] Implementador e verificador em papéis diferentes; verificador releu a página publicada e comparou os 12 itens com a tabela aprovada.
- [x] Relatório item a item: 4 itens do pronto quando, 4 confirmados com evidência citada; nenhum divergente, nenhum não verificável.
- [x] Ciclos de revisão usados: 1 de até 3.
- [x] Janela de medição de 14 dias registrada, com revisão datada para manter, simplificar ou aposentar o portão.

## O que esta lista não prova

Lista fechada prova que o portão foi instalado e operou nos casos conferidos; não prova que ele reduz retrabalho no seu contexto — isso é a medição da janela, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Também não prova que ficha boa conserte critério impossível: se o pronto quando exige dado que não existe ou acesso negado, o fechamento honesto continua sendo "não verificável" ou parada declarada. E o portão não decide prioridade entre tarefas; qual vem primeiro continua sendo decisão do dono, registrada no campo ordem.
