# Pronto quando — Checklist por projeto grande

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** do painel de checklist por projeto grande: um painel único derivado do plano completo até o objetivo final, com quatro colunas — **Feito**, **Fazer agora** (o dono clica para autorizar, e o clique é o comando registrado), **Rotina** (recorrente que roda sozinha e só aparece no relatório) e **Não mexer ainda** (bloqueados, cada um com a razão resumida embaixo). Cada item mostra custo estimado e o painel mostra o progresso até a taxa de manutenção: o ponto em que a rotina roda estável sem mudança nova nem validação extra.

Cada item desta lista só pode ser marcado com evidência observada: painel derivado do plano e relido, item autorizado executado com progressão visível, feito marcado só com verificação. Item marcado por impressão ("acho que o painel está andando") não fecha a instalação; painel sem plano completo vira lista de tarefas solta e progresso vira número inventado.

Use assim: copie a lista para o registro da sua instalação, marque item a item conforme a evidência aparece e anote ao lado onde ela está (plano completo, painel, evidência do item feito, relatório de rotina). Item que não puder ser marcado não é pulado: o motivo exato fica registrado e vira a próxima tarefa. O fluxo completo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes detalhados em [`../TESTES.md`](../TESTES.md).

## A lista

### Plano e painel (antes do primeiro clique)

- [ ] **Plano completo até o objetivo final escrito, e painel derivado dele.**
  Evidência: plano discriminado registrado como fonte, painel como vista derivada, com objetivo final e critério de manutenção escritos no painel. Reprova se: o painel nascer sem plano — sem plano completo, checklist é lista solta e denominador de progresso não existe.
- [ ] **Um painel por projeto grande; projeto pequeno sem painel.**
  Evidência: painel ligado a um projeto grande nomeado; projetos pequenos fora do sistema. Reprova se: painel for criado onde o custo de manter é maior que o ganho, porque painel abandonado ensina a ignorar painel quando importa.
- [ ] **Item novo entra primeiro no plano, depois no painel.**
  Evidência: item surgido no caminho registrado no plano completo antes de aparecer em qualquer coluna. Reprova se: item entrar direto no painel, porque aí o progresso passa a medir um denominador que o plano não conhece.
- [ ] **Quatro colunas com o significado escrito: Feito, Fazer agora, Rotina, Não mexer ainda.**
  Evidência: colunas nomeadas no painel com a regra de cada uma visível para quem abre. Reprova se: coluna virar depósito genérico — em especial Fazer agora recebendo o que não pode ser executado naquele momento.

### Colunas na prática

- [ ] **Fazer agora só contém item executável naquele momento.**
  Evidência: itens da coluna sem depender de intervalo externo, data ou outra etapa; item de decisão com campo para o dono escrever a decisão ali mesmo. Reprova se: item que espera plataforma, data ou dependência ficar em Fazer agora — ele pertence a Não mexer ainda, com a razão.
- [ ] **Todo bloqueado tem a razão resumida embaixo do item.**
  Evidência: cada item de Não mexer ainda com razão nomeada — regra da plataforma, dependência, data, decisão pendente. Reprova se: bloqueado sem razão escrita existir, porque vira esquecimento ou retrabalho quando alguém tenta de novo sem saber por que parou.
- [ ] **Rotina roda sem pedir clique e reporta em lote.**
  Evidência: recorrentes na coluna Rotina executando no ritmo definido e aparecendo só no relatório periódico. Reprova se: rotina pedir clique toda vez — nesse caso ela vira item de Fazer agora ou é redesenhada, não continua fingindo ser rotina.
- [ ] **Custo estimado por item, rotulado como estimativa.**
  Evidência: cada item com custo estimado no recurso escasso (tokens, tempo do dono ou dinheiro, o que for) e a palavra estimativa visível, conferido contra o consumo real no relatório periódico. Reprova se: estimativa for apresentada como medição, ou item sem custo estimado disputar autorização no escuro.

### Autorização, execução e progresso

- [ ] **Autorização é ordem de execução imediata, com progressão dinâmica visível.**
  Evidência: item autorizado pelo dono executado sem ficar parado, com percentual e nota atualizados durante a execução, não só no fim; se não puder executar, aviso do motivo exato no mesmo turno. Reprova se: item autorizado ficar parado em 0% sem aviso — clique que não vira execução treina o dono a não clicar.
- [ ] **Clique vale para o item exato autorizado, e exceções permanentes estão visíveis no painel.**
  Evidência: autorização registrada com data sobre o item exato; gastar qualquer valor e comercial, proposta ou sensível marcados no painel como decisão sempre do dono, mesmo após autonomia ampliada por teste aprovado. Reprova se: autorização de um item for estendida a outro, ou exceção permanente executar por efeito colateral de item vizinho.
- [ ] **Feito marcado só com verificação e evidência, nunca por intenção.**
  Evidência: cada item em Feito com leitura de volta, execução real ou evidência citada, marcado a partir do plano completo e não de memória solta. Reprova se: item migrar para Feito porque "foi trabalhado" — intenção não é verificação, e progresso inventado é pior que progresso lento.
- [ ] **Progresso calculado sobre a fundação, sem rotina no denominador.**
  Evidência: barra mostrando fundação feita sobre fundação total planejada, com a conta ao lado e rotina fora dos dois lados. Reprova se: rotina entrar no denominador inflando ou travando o progresso — rotina não termina, fundação termina, e misturar os dois esconde os dois.
- [ ] **Limitação do clique declarada e mitigada: o painel é conferido ao início de cada turno do projeto.**
  Evidência: regra registrada de que, onde o clique não acorda o agente sozinho, o quadro é conferido ao início de cada conversa do projeto e item autorizado parado executa antes de outra resposta, com coleta periódica só como rede de segurança. Reprova se: a instalação prometer execução imediata sem declarar como o clique chega ao agente — promessa sem mecanismo é o defeito que esta lista existe para barrar.
- [ ] **Taxa de manutenção com critério objetivo escrito; atingido, o desenho congela.**
  Evidência: critério no painel (por exemplo, semanas de rotina estável, aprovações dentro do orçamento de tempo, zero bloqueio, métricas sem lacuna) e, ao atingir, declaração de manutenção com só rotina e lote periódico. Reprova se: manutenção for declarada por cansaço, sem critério, ou o desenho continuar mudando depois do critério atingido sem decisão do dono ou sinal novo relevante.

## Exemplo preenchido (fictício)

Projeto, itens e números inventados para mostrar a lista fechada com evidência; não são dados de ninguém.

- [x] Plano completo de uma horta comunitária fictícia escrito até o objetivo final; painel derivado dele, com objetivo e critério de manutenção no topo.
- [x] Um painel só para este projeto grande; a compra pontual de sementes ficou fora, sem painel.
- [x] Item novo surgido no caminho — canteiro de ervas — entrou primeiro no plano, depois no painel.
- [x] Quatro colunas nomeadas com a regra de cada uma escrita no painel.
- [x] Fazer agora com 4 itens executáveis hoje, um deles de decisão com campo para o dono escrever a escolha do fornecedor fictício.
- [x] Não mexer ainda com 2 itens bloqueados, cada um com a razão embaixo: um espera a data combinada de entrega, outro depende de decisão pendente do dono.
- [x] Rotina com 3 recorrentes — rega programada, conferência semanal e relatório do mês — rodando sem clique e reportando em lote.
- [x] Custo estimado por item no tempo do dono, rotulado como estimativa e conferido no relatório do período.
- [x] Item autorizado executado no mesmo turno, com progressão atualizada durante o trabalho; um item que não pôde executar gerou aviso do motivo exato no mesmo turno, sem ficar parado em 0%.
- [x] Autorização registrada com data sobre o item exato; gasto e proposta comercial marcados no painel como decisão sempre do dono.
- [x] Feito com 4 itens, cada um com evidência citada — foto do canteiro pronto e leitura de volta do registro, conforme o item.
- [x] Progresso da fundação: 4 feitos de 10 itens de fundação planejados (4 em Fazer agora e 2 bloqueados completam os 10; 4+4+2 = 10), ou seja, 40%; as 3 rotinas fora do denominador.
- [x] Limitação declarada no painel: o clique não acorda o agente sozinho neste ambiente fictício, então o quadro é conferido ao início de cada conversa do projeto, com coleta diária só como rede de segurança.
- [x] Critério de manutenção escrito: 2 semanas de rotina estável sem bloqueio novo; ainda não atingido neste exemplo, declarado como não atingido.

## O que esta lista não prova

Lista fechada prova que o painel foi instalado e operou nos casos conferidos; não prova que o projeto vai atingir o objetivo final — painel organiza autorização e estado, não executa o trabalho nem decide prioridade, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Custo estimado continua estimativa até ser conferido contra o consumo real, e progresso de fundação não mede qualidade do que foi feito: item feito com evidência fraca continua sendo evidência fraca, agora com check ao lado. Plano que muda de objetivo reabre os itens afetados: confira de novo antes de confiar de novo.
