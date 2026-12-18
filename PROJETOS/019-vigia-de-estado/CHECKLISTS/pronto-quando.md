# Pronto quando — Vigia de estado (o vidro no vértice do L)

## Para que serve este arquivo, em linguagem simples

Este arquivo é a **conferência final da instalação** do vigia de estado — o script local que observa os arquivos de estado de uma tela ou painel por assinatura hash e acorda o agente quando algo muda, sem a pessoa precisar mandar mensagem avisando. Cada item abaixo é uma afirmação que só pode ser marcada com evidência observada: arquivo criado, simulação executada, latência medida. Item marcado por impressão ("acho que funciona") não fecha a instalação; fecha a ilusão dela.

Use assim: copie a lista para o registro da sua instalação, marque item a item conforme a evidência aparece e anote ao lado onde a evidência está (arquivo, registro de despertar, horário). Se um item não puder ser marcado, a instalação não está pronta — o motivo exato fica registrado e vira a próxima tarefa, nunca um item pulado em silêncio. O roteiro que produz essas evidências está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes detalhados em [`../TESTES.md`](../TESTES.md).

## A lista

### Superfície e desenho

- [ ] **Superfície e pasta de estado mapeadas; via oficial de leitura definida.**
  Evidência: as cinco respostas do mapa registradas na configuração — onde o estado mora, qual gesto importa e o que ele grava, via oficial de leitura, canal de entrega e exceções permanentes. Reprova se: a pasta de estado for chute ou o gesto não gravar nada no estado observado (gesto que não grava é invisível para qualquer vigia).
- [ ] **Pasta de controle fora da pasta de estado.**
  Evidência: caminhos distintos registrados na configuração. Reprova se: linha de base, último despertar ou marca de pendente morarem dentro da pasta observada — o vigia detectaria a própria escrita e acordaria em loop.
- [ ] **Caso de percepção declarado: polling com hash e debounce, ou evento do sistema com serviço residente.**
  Evidência: declaração registrada de qual caso é o seu. Evento literal (inotify no Linux, FSEvents no macOS) exige serviço residente escutando; onde quem acorda o agente é hook ou agendador em intervalo, hash sha256 com debounce de estabilidade é a solução eficiente dentro da arquitetura. Reprova se: a instalação prometer percepção instantânea sem serviço residente para ouvir o evento.

### Script adaptado

- [ ] **Placeholders do script modelo trocados; nenhum dado pessoal no que foi publicado ou compartilhado.**
  Evidência: script adaptado sem `< >` restante; varredura do que foi compartilhado sem caminho pessoal, canal real, comando real nem credencial. Reprova se: token ou senha estiverem escritos no script ou no comando de despertar — credencial fica no cofre ou variável do ambiente.
- [ ] **Assinatura por hash sha256 com debounce de duas passagens, nunca só metadados sem declarar o furo.**
  Evidência: simulação da troca de mesmo tamanho (um campo mudando de "fazer" para "feito") percebida pelo vigia. Data de modificação e tamanho perdem duas gravações no mesmo segundo com o mesmo tamanho; se a sua superfície não aceita nem ler os bytes localmente para hashear, metadados são a alternativa com esse furo declarado, não escondido.

### Dry-run e simulação (antes de habilitar)

- [ ] **Dry-run: linha de base registrada sem despertar e sem iniciar cooldown.**
  Evidência: arquivo de linha de base criado na pasta de controle de teste, nenhum despertar registrado, nenhum horário de último despertar iniciado. Reprova se: a primeira passagem acordar o agente — o primeiro gesto real esperaria à toa atrás de um cooldown que ninguém pediu.
- [ ] **Simulação sem mudança: silêncio e custo zero.**
  Evidência: passagens repetidas sem alteração, nenhum despertar, nenhum modelo chamado. Reprova se: qualquer despertar acontecer sem mudança de estado.
- [ ] **Simulação com mudança fora do cooldown: um despertar só, depois do hash estável.**
  Evidência: mudança detectada numa passagem, confirmada na seguinte com o hash igual (debounce), um único despertar — em dry-run, a mensagem de que acordaria. Reprova se: acordar no meio de gravação em duas etapas ou acordar duas vezes pela mesma mudança.
- [ ] **Simulação com mudança dentro do cooldown: pendente, sem rajada e sem perda.**
  Evidência: marca de mudança pendente gravada dentro da janela e despertar disparado na primeira passagem após o cooldown vencer, mesmo sem mudança nova. Reprova se: a mudança acordar em rajada ou ficar esquecida sem disparar na janela seguinte.

### Instrução de despertar e conduta do agente

- [ ] **Instrução do despertar inclui reivindicação anti-duplicação, progressão visível e silêncio sem item pendente.**
  Evidência: texto da instrução fixa registrado, com marcar que pegou o item e reler o estado antes de executar. A reivindicação não é atômica — dois despertares simultâneos podem ler antes da marca um do outro — e isso é declarado; cooldown e releitura tornam a janela mínima, não inexistente.
- [ ] **Exceções permanentes dentro da instrução do vigia.**
  Evidência: gastar qualquer valor e comercial/proposta/sensível nomeados na instrução como itens que nunca executam pelo despertar automático e viram proposta para decisão da pessoa, mesmo autorizados no painel. Reprova se: a exceção depender de o agente lembrar — ela mora no texto que acorda o agente.
- [ ] **Despertar vazio encerra em silêncio, com custo declarado.**
  Evidência: registro de um despertar sem item pendente encerrado sem execução e sem aviso. Custo zero vale para o script parado; o despertar gasta o token de acordar e conferir, e esse custo entra na medição em vez de ser fingido como zero.

### Teste real e operação

- [ ] **Teste real com gesto da pessoa, latência medida e registrada.**
  Evidência: registro de despertar ([`../TEMPLATES/registro.md`](../TEMPLATES/registro.md)) com gesto, horário do gesto, horário do início da execução e latência como número medido. Fora do cooldown, o esperado é entre um e dois intervalos de observação, mais a entrega do comando — o debounce confirma na segunda passagem. Reprova se: a latência for declarada a partir do intervalo teórico, sem medição, ou se "pronto" for declarado só com simulação.
- [ ] **Redes de segurança mantidas.**
  Evidência: conferência ao início de cada turno do projeto e coleta periódica continuam ativas e nomeadas. O vigia encurta a espera; não é a única linha de defesa, porque gesto que não grava no estado observado continua invisível para ele.
- [ ] **Medição ligada: latência, despertares úteis e vazios, custo e falhas registrados.**
  Evidência: registros de despertar acumulando para a análise de [`../ANALISE/METODOLOGIA.md`](../ANALISE/METODOLOGIA.md). Ajuste de intervalo e cooldown se decide com esses números, não por preferência abstrata. Falha — gesto que não acordou ninguém — também registra; nunca some do relatório.
- [ ] **Regra registrada: superfície nova com gesto da pessoa ganha vigia no mesmo ciclo.**
  Evidência: regra escrita no projeto, não só combinada em conversa. Superfície criada sem vigia é gesto novo nascendo sem vidro.

## Exemplo preenchido (fictício)

Instalação, painel e números abaixo são inventados para mostrar uma lista fechada com evidência; não são dados de ninguém.

- [x] Superfície mapeada: painel fictício de aprovações de biblioteca comunitária; estado em pasta local de teste, um arquivo por solicitação; gesto de aprovar grava o status; leitura pela ação oficial do painel; canal é a conversa fictícia do projeto; exceção nomeada: compra de livros.
- [x] Pasta de controle fora da pasta de estado: caminhos fictícios distintos registrados na configuração de teste.
- [x] Percepção declarada: polling a cada 15 segundos com hash sha256 e debounce de duas passagens; sem serviço residente, evento do sistema não se aplica.
- [x] Placeholders trocados; varredura do compartilhado sem caminho pessoal nem credencial.
- [x] Troca de mesmo tamanho simulada ("fazer" para "feito") e percebida pelo hash.
- [x] Dry-run: linha de base criada, nenhum despertar, cooldown não iniciado.
- [x] Sem mudança: três passagens em silêncio.
- [x] Fora do cooldown: um despertar só, após hash estável em duas passagens.
- [x] Dentro do cooldown de 600 segundos: marca de pendente gravada e despertar na primeira passagem após a janela, sem mudança nova.
- [x] Instrução de despertar com reivindicação e releitura, progressão visível e silêncio sem item pendente.
- [x] Exceções permanentes na instrução, incluindo compra de livros como gasto.
- [x] Despertar vazio registrado e encerrado em silêncio.
- [x] Teste real: aprovação às 10:00:00, execução começando às 10:00:27, latência medida de 27 segundos registrada.
- [x] Redes de segurança nomeadas e ativas: conferência a cada turno e coleta periódica.
- [x] Registros de despertar acumulando para medição de latência, vazios, custo e falhas.
- [x] Regra de superfície nova registrada no projeto fictício.

## O que esta lista não prova

Lista fechada prova que a instalação passou pelos portões na data da conferência; não prova que nunca vai falhar. Gesto que não grava, reivindicação não atômica, latência maior que zero e despertar vazio continuam existindo como limites do desenho, descritos em [`../LIMITACOES.md`](../LIMITACOES.md). Mudança de superfície, de pasta de estado ou de comando de despertar reabre os itens afetados: confira de novo antes de confiar de novo.
