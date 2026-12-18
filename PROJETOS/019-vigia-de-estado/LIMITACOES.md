# Limitações — Vigia de estado (o vidro no vértice do L)

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que o vigia de estado — um script local que observa os arquivos de estado de uma tela ou painel por assinatura hash e acorda o agente quando algo muda — **não** faz, mesmo instalado e testado. Ele serve para você não confundir "mudança detectada" com "clique visto", nem "despertar rápido" com "latência zero", e para reconhecer as armadilhas clássicas: gesto que não grava no estado observado, despertar vazio em rajada e autonomia ampliada por inferência.

## O que este projeto não promete

O vigia promete encurtar o caminho entre o gesto já autorizado e a execução: polling em intervalo fixo, assinatura por hash sha256 do conteúdo dos arquivos de estado, debounce de estabilidade, comparação com a linha de base, cooldown com marca de mudança pendente e comando que acorda o agente, que lê o estado pela via oficial, reivindica o item e executa com progressão visível. Parado, o script custa zero token; token só quando acorda, limitado pelo cooldown. Ele não amplia autonomia, não decide o que pode executar e não substitui as redes de segurança anteriores — conferência ao início de cada turno e coleta periódica continuam.

## Limite 1 — Detecta mudança de estado, não o clique em si

**Caso concreto (fictício):** num painel fictício de aprovações, a pessoa clica em autorizar, mas a tela só grava a autorização quando ela confirma numa segunda etapa que ela não conclui. O estado observado não muda, o vigia fica em silêncio — corretamente, porque nada foi registrado — e a pessoa espera uma execução que o gesto incompleto nunca disparou.

**Por que acontece:** o vigia enxerga o estado gravado, não a intenção nem o gesto na tela. Gesto que não grava nada no estado observado é invisível para qualquer assinatura, por melhor que ela seja.

**Mitigação e rede de segurança:** mapear a superfície antes de instalar: onde o estado mora, qual gesto importa e qual é a via oficial de leitura. As redes de segurança continuam — conferência ao início de cada turno e coleta periódica — porque o vigia encurta a espera, mas não é a única linha de defesa. Superfície nova com gesto da pessoa ganha vigia equivalente no mesmo ciclo em que é criada, para o gesto novo não nascer sem vidro.

## Limite 2 — Metadados perdem gravação de mesmo tamanho no mesmo segundo; hash resolve

**Caso concreto (fictício):** num arquivo de estado fictício, um campo troca "fazer" por "feito" — mesmo número de letras, gravado dentro do mesmo segundo da gravação anterior. Uma vigia antiga, que observava só data de modificação e tamanho do arquivo, compararia os metadados, veria tudo igual e ficaria em silêncio: a autorização gravada passaria batido, e o item ficaria parado até alguém reclamar.

**Por que acontece:** data e tamanho descrevem o arquivo por fora, não o conteúdo. Duas gravações no mesmo segundo com o mesmo tamanho são invisíveis para metadados, mesmo quando o significado do estado mudou por completo.

**Mitigação e rede de segurança:** o mecanismo vigente assina o conteúdo por hash sha256 de cada arquivo de estado: qualquer byte alterado muda a assinatura, inclusive mesmo tamanho e mesmo segundo. Só o hash é guardado; o conteúdo é lido localmente para hashear, não sai do script nem é registrado. O trade-off é declarado: hashear lê os bytes localmente; se nem isso for aceitável na sua superfície, metadados são a alternativa, com esse furo declarado — nunca escondido. A linguagem de data e tamanho só aparece como esse furo histórico explicado, não como mecanismo atual.

## Limite 3 — Evento do sistema exige serviço residente; sem ele, hash com debounce é a solução

**Caso concreto (fictício):** quem reproduz o vigia num ambiente onde o agente acorda por hook ou agendador em intervalo tenta usar o evento literal do sistema operacional — inotify no Linux, FSEvents no macOS — esperando percepção instantânea. Mas não há serviço residente vivo para escutar o evento: ninguém está acordado para ouvir a campainha, e o caminho não encurta sozinho. A tentativa troca um polling que funciona por um evento que ninguém escuta.

**Por que acontece:** evento do sistema é a campainha ideal onde existe um serviço residente para escutá-la. Onde quem acorda o agente é um hook ou agendador que confere em intervalo, inotify literal exige manter esse serviço vivo, com custo e manutenção próprios, e não encurta o caminho por si só.

**Mitigação e rede de segurança:** declare qual caso é o seu. Com serviço residente disponível, evento do sistema é preferível. Na arquitetura de hook ou agendador em intervalo, a solução eficiente é polling com assinatura por hash e debounce de estabilidade: mudança só confirma quando o hash fica igual em duas passagens seguidas, para gravação em duas etapas — arquivo temporário, depois renomeação — não acordar o agente no meio. Intervalo de observação de 15 a 30 segundos e cooldown de 10 minutos são ponto de partida; meça e ajuste com dado, não com impressão.

## Limite 4 — Despertares vazios existem e custam token

**Caso concreto (fictício):** o agente acorda, executa o item fictício autorizado e atualiza a progressão no painel. Essa atualização muda o estado, o vigia detecta e acorda o agente de novo. Ele lê pela via oficial, não acha item pendente e encerra em silêncio. O segundo despertar era vazio — esperado, mas gastou o token de acordar e conferir.

**Por que acontece:** a progressão do próprio agente muda o estado observado, e o vigia não distingue, sozinho, mudança que é gesto da pessoa de mudança que é eco da execução. Sem item pendente, o despertar não tem trabalho; com cooldown curto demais, os ecos viram rajada.

**Mitigação e rede de segurança:** cooldown entre despertares limita a rajada — várias mudanças juntas geram um despertar só — e despertar sem item pendente encerra em silêncio, barato e mudo. Isso limita o custo, não o zera: custo zero parado vale para o script local; o despertar gasta o token do agente que acorda. Cooldown longo demais, por outro lado, atrasa gesto legítimo que caiu dentro da janela; o ajuste é medido, não chutado.

## Limite 5 — Latência nunca é zero, e mudança no cooldown espera a janela

**Caso concreto (fictício):** com observação a cada 30 segundos, a pessoa autoriza um item fictício um instante depois de uma passagem do script: a passagem seguinte, até 30 segundos depois, detecta a assinatura nova, e o debounce de estabilidade confirma o hash igual na passagem posterior — a execução começa entre cerca de 30 e 60 segundos depois do gesto, mais o tempo de o comando entregar a instrução e o agente começar. Se o gesto cai dentro do cooldown de um despertar anterior, ele fica marcado como pendente e só dispara na primeira passagem após o cooldown vencer — espera maior, declarada, em vez de gesto perdido.

**Por que acontece:** polling percebe na próxima olhada, não no instante do gesto, e o debounce soma uma segunda passagem de confirmação — é o preço de não acordar no meio de gravação em duas etapas. O cooldown, que existe para não acordar em rajada, necessariamente segura o que chega dentro da janela. Encurtar a observação quase não custa, porque o script é local, mas não zera a espera.

**Mitigação e rede de segurança:** mudança dentro do cooldown grava marca de mudança pendente e atualiza a linha de base: nada se perde, e o despertar dispara na janela seguinte mesmo sem mudança nova. A latência típica fora do cooldown fica entre um e dois intervalos de observação, mais a entrega do comando, e soma o restante do cooldown quando o gesto cai dentro da janela — números declarados na configuração e medidos no teste real, com o tempo até a execução começar registrado, em vez de promessa de instantâneo.

## Limite 6 — Reivindicação anti-duplicação não é atômica, e estado só remoto exige adaptação

**Caso concreto (fictício):** dois despertares próximos leem o estado fictício antes de um deles marcar que pegou o item. Os dois enxergam o mesmo item pendente. Sem reivindicação com releitura, o item executaria duas vezes; com ela, o segundo lê a marca do primeiro e encerra em silêncio. Num segundo cenário, a superfície guarda o estado só num serviço remoto, sem arquivo local: o script modelo, que assina arquivos locais, não tem o que observar.

**Por que acontece:** marcar e reler são dois passos, não uma operação atômica; entre a leitura de um despertar e a marca do outro existe uma janela. E assinatura por hash pressupõe arquivo local para hashear; estado só remoto não oferece esse sinal.

**Mitigação e rede de segurança:** ao acordar, o agente reivindica antes de executar — marca que pegou o item, por exemplo progressão inicial com nota, e relê o estado; se outro despertar já pegou, encerra em silêncio. Cooldown e releitura tornam a janela de duplicidade mínima, não inexistente, e isso é declarado. Estado só remoto exige adaptação declarada, como observar um sinal leve equivalente; o script modelo cobre estado em arquivos locais, e fingir que cobre o resto seria promessa falsa.

## Como usar estes limites na prática

1. **Ao mapear a superfície:** onde o estado mora, qual gesto importa e qual a via oficial de leitura. Gesto que não grava não acorda — limite 1.
2. **Ao adaptar o script:** placeholders de pasta de estado, pasta de controle e comando de despertar; assinatura por hash com debounce, nunca só metadados sem declarar o furo — limites 2 e 3.
3. **Antes de habilitar:** dry-run, simulação dos casos e só depois ligar; teste real com gesto de verdade mede a latência — limite 5.
4. **Na operação:** reivindicar e reler antes de executar, encerrar em silêncio sem item pendente e manter exceções permanentes fora do despertar automático — limites 4 e 6.

## Resumo em uma frase

O vigia garante percepção de mudança de estado por hash com debounce, despertar limitado por cooldown sem perder gesto pendente e execução reivindicada com progressão; ele não vê clique que não grava, não tem latência zero, não zera despertar vazio e não amplia autonomia — gastar e comercial ou sensível seguem decisão da pessoa.
