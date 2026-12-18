# Workflow — Vigia de estado (o vidro no vértice do L)

## Para que serve este arquivo, em linguagem simples

Este arquivo é o **roteiro de instalação e operação** do vigia de estado: um script local que observa os arquivos de estado de uma tela ou painel — onde ficam registradas autorizações, aprovações, respostas e mudanças de status — e acorda o agente quando algo muda, sem a pessoa precisar mandar mensagem avisando. É o vidro no vértice do corredor em L: duas pessoas nas pontas não enxergam o gesto uma da outra; o vidro faz uma ver o gesto da outra no momento em que ele acontece.

A regra completa está em [`SKILL.md`](SKILL.md). Aqui está a ordem de execução: o que fazer, em que sequência, o que cada etapa entrega e o que reprova cada uma. Quem segue este roteiro sem pular os portões chega a um vigia testado; quem habilita direto, sem dry-run e sem simulação, descobre o defeito pelo gesto real perdido.

## Antes de começar: o que precisa existir

- **Uma superfície onde o gesto grava estado.** Autorizar, aprovar, responder ou mudar status precisa gravar algo num arquivo (ou pasta) local observável. Gesto que não grava nada é invisível para qualquer vigia — nesse caso, o problema é anterior ao vigia.
- **Uma via oficial de leitura.** O agente, ao acordar, lê e interpreta o estado pelas ações, API ou leitura do painel da própria superfície, com as permissões dela. O script nunca interpreta conteúdo: ele só assina os bytes por hash.
- **Um mecanismo que chama o script em intervalo** (hook, cron ou agendador equivalente) e **um comando que acorda o agente** no seu ambiente. O intervalo é do agendador, não do script.
- **Decisão registrada sobre o que pode executar.** O vigia encurta o caminho entre o gesto já autorizado e a execução; ele não amplia autonomia. Gastar qualquer valor e comercial/proposta/sensível nunca executam pelo despertar automático — viram proposta para decisão da pessoa.

Se o estado mora só num serviço remoto, sem arquivo local, o script modelo não tem o que assinar: declare a adaptação (observar um sinal leve equivalente) em vez de fingir o mesmo desenho.

## Etapa 1 — Mapear a superfície

**O que fazer:** responder por escrito, antes de tocar no script:

1. Onde o estado mora (pasta e arquivos que mudam quando a pessoa age)?
2. Qual gesto importa (autorizar, aprovar, responder, mudar status) e o que ele grava?
3. Qual é a via oficial de leitura que o agente usa ao acordar?
4. Em qual canal o agente acorda, e com qual instrução fixa?
5. Quais itens nunca executam pelo despertar automático (exceções permanentes)?

**Entrega da etapa:** essas cinco respostas registradas na configuração do projeto (modelo em [`CONFIG.example.yaml`](CONFIG.example.yaml)). **Reprova se:** a pasta de estado for chute — pasta errada observa arquivo que nunca muda e o clique real passa despercebido para sempre.

Detalhe técnico que decide aqui: a pasta de controle do vigia (linha de base, último despertar, marca de pendente) fica **fora** da pasta de estado. Controle dentro do estado faz o próprio vigia detectar a própria escrita e acordar em loop.

## Etapa 2 — Adaptar o script modelo

**O que fazer:** copiar [`TEMPLATES/vigia-modelo.sh`](TEMPLATES/vigia-modelo.sh) e trocar os placeholders: `<PASTA_DE_ESTADO>`, `<PASTA_DE_CONTROLE_DO_VIGIA>` e `<COMANDO_QUE_ACORDA_O_AGENTE>`, além de ajustar `COOLDOWN_SEGUNDOS` (tempo mínimo entre despertares; ponto de partida: 600s, ou seja, 10 minutos).

**Como o mecanismo funciona, em resumo técnico:** a cada passagem, o script monta a assinatura do estado — caminho + hash sha256 do conteúdo de cada arquivo, ordenado — e compara com a linha de base guardada. Só o hash é guardado; o conteúdo é lido localmente para hashear, não sai do script nem é registrado. Observar só data de modificação e tamanho tem um furo concreto: duas gravações no mesmo segundo com o mesmo tamanho passam batido — trocar um campo de "fazer" para "feito", por exemplo. O hash enxerga qualquer byte mudado. E a mudança só confirma com **debounce de estabilidade**: o hash igual em duas passagens seguidas, para gravação em duas etapas (arquivo temporário, depois renomeação) não acordar o agente no meio.

Evento do sistema operacional (inotify no Linux, FSEvents no macOS) é a campainha ideal onde existe um serviço residente para escutá-la. Onde quem acorda o agente é um hook ou agendador que confere em intervalo, evento literal exige manter esse serviço vivo e não encurta o caminho sozinho; nesse caso, hash com debounce no polling é a solução eficiente dentro da arquitetura. Declare qual caso é o seu.

**Entrega da etapa:** script adaptado, sem placeholder restante e sem nenhum dado pessoal ou credencial no que for publicado ou compartilhado. **Reprova se:** o comando de despertar carregar token ou senha escritos no arquivo — credencial fica no cofre ou variável do ambiente, nunca no script.

## Etapa 3 — Dry-run: linha de base sem despertar

**O que fazer:** rodar o script em modo seco (`DRY_RUN=1`). A primeira passagem registra a assinatura atual como linha de base e sai **sem acordar ninguém e sem iniciar o cooldown** — o primeiro gesto real não pode esperar à toa. Passagens seguintes sem mudança: silêncio, custo zero, nenhum modelo chamado.

**Entrega da etapa:** arquivo de linha de base criado na pasta de controle, nenhum despertar registrado. **Reprova se:** a primeira passagem acordar o agente, iniciar o cooldown ou guardar conteúdo em vez de só o hash.

Aviso prático do modelo: em dry-run, quando uma mudança confirmada acordaria o agente, o script imprime que acordaria, mas já atualizou a linha de base e o horário do último despertar. Use pastas de estado e de controle de teste, descartáveis — nunca a pasta de controle de produção para simular.

## Etapa 4 — Simulação dos casos

**O que fazer:** com pastas de teste, simular um a um, nesta ordem:

1. **Sem mudança:** passagens repetidas, silêncio total.
2. **Mudança fora do cooldown:** alterar um arquivo de estado de teste — inclusive a troca de mesmo tamanho, como "fazer" virando "feito" — e confirmar um único despertar (em dry-run, a mensagem de que acordaria), depois do hash estável em duas passagens.
3. **Mudança dentro do cooldown:** logo após um despertar, mudar de novo e confirmar que não há rajada: grava a marca de mudança pendente e o despertar dispara na primeira passagem após o cooldown vencer, mesmo sem mudança nova. Nada se perde.
4. **Despertar vazio:** mudança causada pela progressão do próprio agente, sem item pendente — o agente lê pela via oficial e encerra em silêncio.

**Entrega da etapa:** os quatro casos observados e registrados (roteiro detalhado em [`TESTES.md`](TESTES.md)). **Reprova se:** acordar no meio de gravação em duas etapas, perder a troca de mesmo tamanho, acordar em rajada dentro do cooldown ou esquecer a mudança pendente. Defeito achado em simulação se corrige antes de produção, não depois da reclamação.

## Etapa 5 — Habilitar no agendador

**O que fazer:** ligar o script no mecanismo local de hooks ou agendamento, no intervalo de observação escolhido. Ponto de partida: 15 a 30 segundos para espera curta; 60 segundos para o mínimo de passagens. O intervalo define a latência típica: como o debounce confirma na segunda passagem, fora do cooldown o despertar acontece entre um e dois intervalos depois do gesto, mais o tempo de o comando entregar a instrução e o agente começar.

**Entrega da etapa:** agendador chamando o script no intervalo registrado na configuração, com a instrução fixa de despertar completa: ler o estado pela via oficial, reivindicar o item antes de executar, executar com progressão visível, encerrar em silêncio sem item pendente e respeitar as exceções permanentes. **Reprova se:** a instrução de despertar não trouxer reivindicação anti-duplicação ou exceção permanente — despertar sem essas regras executa duplicado ou executa o que era decisão da pessoa.

## Etapa 6 — Teste real com gesto de verdade

**O que fazer:** a pessoa faz o gesto real na superfície — clica em autorizar, aprova, responde — e mede-se o tempo entre o gesto e o início da execução (a progressão saindo do zero). Registra-se o despertar no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md): gesto, horários, latência medida, item encontrado, reivindicação e evidência de conclusão.

**Entrega da etapa:** registro datado com latência medida, não estimada. **Reprova se:** declarar pronto só com simulação — simulação aprovada não é produção aprovada; só o gesto real prova o caminho inteiro, do clique à execução reivindicada.

## Etapa 7 — Operação

O ciclo de cada despertar, já em produção:

1. O script detecta mudança confirmada (hash estável em duas passagens) fora do cooldown — ou mudança pendente cuja janela venceu — e executa o comando que acorda o agente.
2. O agente lê o estado **pela via oficial** e procura o item autorizado ou alterado.
3. **Reivindica antes de executar:** marca que pegou o item (por exemplo, progressão inicial com nota "executando") e relê o estado. Se outro despertar já pegou, encerra em silêncio. A reivindicação não é atômica: dois despertares simultâneos podem ler antes da marca um do outro; cooldown e releitura tornam a janela mínima, não inexistente.
4. Executa com **progressão visível** durante o trabalho, não só no fim — a pessoa vê no painel que o gesto dela foi visto.
5. Verifica por **leitura de volta** antes de declarar concluído e registra o despertar.
6. Sem item pendente, encerra em silêncio. Despertar vazio é esperado — a própria progressão do agente muda o estado — e precisa ser barato e mudo; o custo dele é declarado, não fingido como zero.
7. Exceções permanentes nunca executam pelo vigia: gastar qualquer valor e comercial/proposta/sensível viram proposta para decisão da pessoa, mesmo se o item estiver autorizado no painel.

As redes de segurança anteriores continuam valendo: conferência ao início de cada turno do projeto e coleta periódica. O vigia encurta a espera; não é a única linha de defesa.

## Etapa 8 — Superfície nova ganha vigia no mesmo ciclo

Toda superfície nova que nasce com gesto da pessoa — painel, fila, formulário, checklist — ganha vigia equivalente no mesmo ciclo em que é criada, seguindo este roteiro desde a etapa 1. Superfície criada sem vigia é gesto novo nascendo sem vidro: a pessoa age e ninguém vê até ela reclamar. A regra fica registrada no projeto para não depender de alguém lembrar.

## Exemplo preenchido (fictício)

Painel, pastas, comando e tempos abaixo são inventados para mostrar o roteiro inteiro executado; não são dados de ninguém.

**Etapa 1 — mapa.** Superfície fictícia: painel de aprovações de uma biblioteca comunitária. Estado: pasta local de teste com um arquivo por solicitação. Gesto: aprovar grava o status no arquivo da solicitação. Via oficial: leitura do painel pela ação própria dele. Canal: conversa do projeto da biblioteca. Exceções: compra de livros (gasto) nunca executa pelo despertar.

**Etapa 2 — adaptação.** Placeholders trocados pelas pastas fictícias de estado e de controle (controle fora do estado), comando de despertar fictício do ambiente de teste, cooldown de 600 segundos. Intervalo do agendador: 15 segundos.

**Etapa 3 — dry-run.** Primeira passagem: linha de base registrada, nenhum despertar, cooldown não iniciado. Três passagens sem mudança: silêncio nas três.

**Etapa 4 — simulação.** Troca de "fazer" para "feito" num arquivo de teste: primeira passagem detecta assinatura nova e aguarda estabilidade; segunda passagem, hash igual, confirma e imprime que acordaria — um despertar só, troca de mesmo tamanho percebida. Segunda mudança 2 minutos depois, dentro do cooldown de 10 minutos: marca de pendente gravada, nenhum despertar; na primeira passagem após os 10 minutos, o despertar dispara sem mudança nova. Mudança de progressão sem item pendente: agente lê, não acha item, encerra em silêncio.

**Etapas 5 e 6 — habilitar e teste real.** Agendador ligado a cada 15 segundos. Às 10:00:00 a pessoa aprova uma solicitação de verdade; a passagem das 10:00:08 detecta a assinatura nova, a das 10:00:23 confirma o hash estável e acorda o agente; às 10:00:27 a progressão sai do zero. Latência medida: 27 segundos — dentro do esperado para intervalo de 15 segundos com confirmação em duas passagens (entre um e dois intervalos, mais a entrega). Registro preenchido com gesto, horários e evidência.

**Etapa 7 — operação.** No despertar seguinte, o item era compra de livros: exceção permanente, virou proposta para decisão da pessoa, sem executar pelo clique.

**Resultado do exemplo:** gesto percebido sem mensagem de aviso, nenhum gesto perdido no cooldown, latência medida e registrada, exceção respeitada.

## Erros comuns neste roteiro

- **Habilitar antes de simular.** O defeito aparece no gesto real, que é justamente o que não pode falhar. Dry-run e simulação vêm antes, sempre.
- **Pasta de controle dentro da pasta de estado.** O vigia detecta a própria escrita e acorda em loop, gerando despertares vazios em rajada.
- **Confundir mudança detectada com clique visto.** O vigia vê estado gravado, não intenção. Gesto que não grava não acorda — e isso é limite do desenho, declarado em [`LIMITACOES.md`](LIMITACOES.md), não defeito de instalação.
- **Cooldown curto demais "para ser rápido".** Rajada de despertares vazios gasta token e ensina a pessoa a ignorar o canal. Ajuste é com dado medido ([`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md)), não com preferência.
- **Declarar latência sem medir.** Latência é número observado no teste real e nos registros, nunca o intervalo teórico apresentado como medição.

## Critério de pronto e evidência

A instalação está pronta quando: a superfície está mapeada com via oficial definida; o script adaptado não tem placeholder nem credencial; o dry-run provou linha de base sem despertar; a simulação provou silêncio sem mudança, despertar fora do cooldown, pendente dentro dele e silêncio sem item; a instrução de despertar traz reivindicação, progressão e exceções permanentes; o teste real mediu a latência com gesto de verdade; e as redes de segurança continuam de pé. A conferência item a item fica em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md), e a evidência é o registro de despertares acumulado — número contado do uso real, não impressão de que funciona.
