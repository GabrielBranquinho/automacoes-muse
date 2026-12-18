# Pronto quando — Central de Monitoramento

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** da central de monitoramento: o painel único que mostra o estado de todas as automações, agendamentos e conexões — o que rodou, quando roda de novo, o que divergiu — sem executar nada do que monitora. Cada item só pode ser marcado com evidência observada: inventário conferido, refresh acontecendo no menor intervalo, item sem evidência aparecendo como "não verificado". Item marcado por impressão cria o pior defeito de um painel: verde bonito sobre automação parada.

Use assim: copie a lista para o registro da sua instalação, marque conforme a evidência aparece e anote onde ela está. Item que não puder ser marcado vira tarefa com motivo exato. O fluxo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes em [`../TESTES.md`](../TESTES.md).

## A lista

### Inventário

- [ ] **Entrevista de adaptação respondida e fontes definidas.**
  Evidência: registro de quais automações, agendamentos, conexões e tarefas entram, onde cada uma grava seu estado, quem é o dono de cada uma e o que o painel pode mostrar publicamente. Reprova se: automação existir fora do inventário — o que não está no painel não é monitorado, é esquecido com aparência de controle.
- [ ] **Inventário completo com dono, frequência e última execução por item.**
  Evidência: cada item com estado, última execução, próximo disparo, resultado e divergências abertas. Reprova se: item aparecer sem última execução nem marca de "nunca executou registrado" — ausência de dado disfarçada de normalidade.

### Refresh e verdade do estado

- [ ] **Regra do menor intervalo aplicada e recalculável.**
  Evidência: painel atualizando no menor intervalo entre as automações monitoradas, e regra escrita de recalcular o mínimo ao criar, pausar ou remover automação. Reprova se: painel atualizar mais devagar que a automação mais rápida, mostrando estado velho como se fosse atual.
- [ ] **Fato verificado separado de estado presumido.**
  Evidência: item sem evidência recente aparece como "não verificado", nunca como "ok"; estado presumido é rotulado como presumido. Reprova se: silêncio da fonte virar verde — fonte que não registrou não prova execução, prova só que não registrou.
- [ ] **Refresh só lê e exibe; nunca executa o monitorado.**
  Evidência: regra registrada e teste mostrando que atualizar o painel não dispara nenhuma automação. Reprova se: abrir o painel tiver efeito colateral no que ele observa.
- [ ] **Primeira execução completa registrada e relida contra as fontes.**
  Evidência: painel conferido item a item contra o registro de cada fonte, divergências listadas com as duas versões e datas. Reprova se: divergência for corrigida no painel para "bater" sem corrigir a fonte — painel que maquia divergência destrói a própria função.

### Auditores e papéis

- [ ] **Auditores por destino rodando em modo sombra.**
  Evidência: conferência comparando o que cada destino (repositório, notas, arquivos) diz, registrando divergência sem corrigir por conta própria. Reprova se: auditor corrigir em silêncio e apagar o rastro do erro que ele deveria revelar.
- [ ] **Análise e auditoria em papéis separados.**
  Evidência: quem produz a análise contínua não é quem audita a análise; verificador independente confere com leitura na fonte. Reprova se: o mesmo agente declarar o próprio trabalho conferido.
- [ ] **Divergências e não verificáveis com fila e idade visíveis.**
  Evidência: divergência aberta mostra desde quando está aberta e quem decide o fechamento. Reprova se: divergência antiga sumir da tela por cansaço visual em vez de resolução registrada.

### Avisos e privacidade

- [ ] **Avisos configurados e testados.**
  Evidência: aviso recebido para automação que falhou, que não executou no horário ou cuja fonte silenciou além do esperado, distinguindo falha de silêncio. Reprova se: só sucesso gerar aviso e falha ficar esperando alguém abrir o painel.
- [ ] **Painel público sem dado pessoal, credencial ou valor privado.**
  Evidência: varredura do que é exibido sem documento, telefone, endereço, credencial nem valor privado; detalhe sensível fica atrás de acesso restrito. Reprova se: estado operacional virar vitrine de dado pessoal.

## Exemplo preenchido (fictício)

Automações e números inventados para mostrar a lista fechada; não são dados de ninguém.

- [x] Fontes definidas: 6 automações fictícias (coleta de preços, resumo diário, backup de notas, lembrete semanal, conferência de links e relatório mensal), cada uma com dono, frequência e onde grava estado.
- [x] Inventário completo: as 6 com última execução, próximo disparo e resultado; nenhuma fora do painel.
- [x] Menor intervalo: a coleta roda a cada 2 horas, então o painel atualiza a cada 2 horas; regra de recalcular registrada.
- [x] Na primeira conferência, 4 itens verificados, 1 "não verificado" (backup sem registro recente) e 1 divergente (relatório dizia enviado, a fonte não tinha o envio) — 4+1+1=6, nenhum verde por silêncio.
- [x] Refresh testado sem disparar automação alguma.
- [x] Auditores em modo sombra registraram a divergência sem corrigir; análise e auditoria em papéis separados.
- [x] Divergência aberta com data e responsável pela decisão visíveis.
- [x] Aviso de teste recebido para o item não verificado; varredura do painel público sem dado pessoal.

## O que esta lista não prova

Lista fechada prova que o painel mostrava o estado registrado nas fontes na data da conferência; não prova que uma automação externa executou se a fonte não registrou, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Painel é espelho de registros, não testemunha de execução. Automação nova, pausada ou removida reabre inventário e regra do menor intervalo: confira de novo antes de confiar de novo.
