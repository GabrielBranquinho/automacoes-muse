---
name: vigia-de-estado
description: Vigia local que detecta mudança de estado numa tela ou painel (autorização, aprovação, formulário, status) e acorda o agente para executar, sem depender de a pessoa mandar mensagem — o vidro no vértice do corredor em L.
---

# Vigia de estado — o vidro no vértice do L

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA (Muse, Claude Code ou outra) e peça para executar. A IA deve fazer a entrevista de adaptação abaixo antes de começar e nunca presumir os dados do autor original. Genérico aqui significa **adaptável por placeholders**, nunca raso: o método vem completo, com mecanismo, exemplo preenchido e limites; os valores são os seus.

## O que é, em linguagem simples

Duas pessoas nas pontas de um corredor em L tentam ver o gesto uma da outra, mas a parede do vértice bloqueia a visão. A solução não é gritar mais alto nem passar pelo corredor toda hora: é instalar um vidro (espelho) no vértice, para uma enxergar o gesto da outra no momento em que ele acontece.

Com agente de IA é igual. A pessoa age numa tela — clica em autorizar, aprova um item, responde um formulário, muda um status. O agente, do outro lado, só acorda quando é chamado: uma mensagem no chat ou um agendamento que passa de tempos em tempos. O gesto aconteceu, mas ninguém viu, e o item fica parado até a pessoa reclamar. Quem disparou a execução foi a reclamação, não o clique.

O vigia é esse vidro: um **script local** pequeno e barato que observa os arquivos de estado da superfície, percebe quando algo muda e acorda o agente para executar, sem depender de a pessoa avisar. Ele guarda só a assinatura do conteúdo, nunca o conteúdo; sem mudança, silêncio e custo zero; mudou, o agente acorda, lê o estado pela via oficial, reivindica o item e executa com progressão visível.

## Quando usar / quando não usar

**Use quando:**

- A pessoa age numa superfície (checklist, fila de aprovações, formulário, quadro de status) e o gesto grava estado num arquivo ou pasta local observável.
- O agente precisa reagir ao gesto sem depender de mensagem no chat, e coleta agendada frequente gastaria token acordando sem novidade.
- Já existe decisão registrada sobre o que pode executar: o vigia encurta o caminho entre o gesto autorizado e a execução.

**Não use quando:**

- O gesto não grava nada no estado observado. O vigia enxerga estado gravado, não intenção nem clique na tela; sem gravação, não há o que perceber e o problema é anterior ao vigia.
- O estado mora só num serviço remoto, sem arquivo local nem sinal leve equivalente para observar. O script modelo assina arquivos locais; fingir que cobre estado só remoto é promessa falsa. Declare a adaptação ou não instale.
- O que falta é decisão, não percepção. O vigia não amplia autonomia nem decide o que pode executar; gastar qualquer valor e comercial/proposta/sensível continuam decisão da pessoa, mesmo com o item autorizado no painel.
- Nem ler os bytes localmente para hashear é aceitável na sua superfície e o furo da alternativa por metadados (mesmo tamanho, mesmo segundo) também não é. Nesse caso não há assinatura honesta para este desenho.

## Entrevista de adaptação

Antes de instalar, a IA pergunta e registra as respostas na configuração abaixo — nunca presume os dados do autor original, e campo sem resposta vira pergunta, não valor plausível apresentado como resposta:

1. Qual é a superfície (checklist, fila, formulário, status) e onde o estado dela mora — pasta e arquivos que mudam quando você age?
2. Qual gesto importa (autorizar, aprovar, responder, mudar status) e o que ele grava?
3. Qual é a via oficial de leitura que o agente usa ao acordar (ações, API, leitura do painel)?
4. Em qual canal o agente acorda, e qual comando local dispara esse despertar no seu ambiente?
5. Qual intervalo de observação (ponto de partida: 15 a 30 segundos) e qual cooldown entre despertares (ponto de partida: 600 segundos)?
6. Quais itens nunca executam pelo despertar automático, além das exceções permanentes do método?
7. Onde ficam os registros de despertar e quem confere a medição?

## Configuração de exemplo (placeholders)

```yaml
vigia:
  superficie: "<NOME_DA_SUPERFICIE>"          # pergunta 1: um vigia por superfície
  pasta_de_estado: "<PASTA_DE_ESTADO>"        # pergunta 1: onde o gesto grava
  pasta_de_controle: "<PASTA_DE_CONTROLE>"    # fora da pasta de estado, sempre
  gesto_que_importa: "<autorizar/aprovar/responder/mudar status>"
  via_oficial_de_leitura: "<ações/API/painel da superfície>"
  canal_de_entrega: "<CANAL_DE_ENTREGA>"      # pergunta 4
  comando_que_acorda_o_agente: "<COMANDO>"    # referência ao mecanismo, nunca credencial
  intervalo_observacao_segundos: 15           # ponto de partida; meça e ajuste
  cooldown_despertar_segundos: 600            # 10 min; ponto de partida
  excecoes_permanentes:                       # nunca executam pelo despertar
    - gastar_qualquer_valor
    - comercial_proposta_sensivel
  onde_registros_de_despertar: "<pasta privada de registros>"
```

O arquivo [`CONFIG.example.yaml`](CONFIG.example.yaml) desta pasta traz cada chave comentada: o que é, valores aceitos, padrão seguro e o que acontece se errar, com caso concreto.

## A solução, passo a passo

1. **Assina o conteúdo por hash** (sha256) dos arquivos de estado da superfície: caminho + hash de cada arquivo, ordenado. Só o hash é guardado; o conteúdo é lido localmente para hashear, não sai do script nem é registrado. Ler e interpretar o conteúdo continua sendo trabalho do agente, pelas vias oficiais da superfície. A primeira versão deste vigia observava só metadados (data de modificação + tamanho) e tinha um furo concreto: duas gravações no mesmo segundo com o mesmo tamanho passam batido — trocar "fazer" por "feito" num campo, por exemplo. Hash resolve sem expor conteúdo.
2. **Confirma com debounce de estabilidade:** mudança só vale quando o hash fica igual em duas passagens seguidas, para gravação em duas etapas (arquivo temporário, depois renomeação) não acordar o agente no meio.
3. **Compara com a linha de base** registrada anteriormente. Sem mudança: silêncio, custo zero, nenhum modelo chamado.
4. **Mudou e o cooldown venceu: acorda o agente** no canal do projeto, com instrução curta e fixa: ler o estado pela via oficial, procurar o que foi autorizado ou alterado e agir.
5. **Mudança dentro do cooldown fica pendente:** grava a marca de mudança pendente e dispara na primeira passagem após o cooldown vencer, mesmo sem mudança nova. Nada se perde, nada acorda em rajada.
6. **Reivindicação anti-duplicação:** antes de executar, o agente marca que pegou o item (por exemplo, progressão inicial com nota "executando") e relê o estado. Se outro despertar já pegou, encerra em silêncio.
7. **Progressão visível durante a execução**, não só no fim — a pessoa vê no painel que o gesto dela foi visto.
8. **Sem item pendente, encerra em silêncio.** Despertar vazio é esperado (a própria progressão do agente muda o estado) e precisa ser barato e mudo; o custo dele é declarado, não fingido como zero.

## Como funciona tecnicamente (o script)

O vigia **é um script** — modelo comentado em [`TEMPLATES/vigia-modelo.sh`](TEMPLATES/vigia-modelo.sh) — não é um agente, não chama modelo nenhum e não expõe o conteúdo do estado. A cada passagem:

1. **Polling:** um agendador local (hook, cron ou equivalente) chama o script em intervalo fixo — 15, 30, 60 segundos, ajuste seu. O intervalo é do agendador, não do script.
2. **Assinatura por hash:** o script lista os arquivos da pasta de estado e monta a assinatura com caminho + sha256 do conteúdo de cada um, ordenado. Metadados (data de modificação + tamanho) não bastam: duas gravações no mesmo segundo com o mesmo tamanho são invisíveis para eles e visíveis para o hash. **Debounce de estabilidade:** a primeira assinatura nova vira candidata e só confirma se a passagem seguinte trouxer o hash igual. **Evento do sistema (inotify no Linux, FSEvents no macOS):** é a campainha ideal onde existe um serviço residente para escutá-la; onde quem acorda o agente é um hook ou agendador que confere em intervalo, evento literal exige manter esse serviço vivo e não encurta o caminho sozinho — nesse caso, hash com debounce no polling é a solução eficiente dentro da arquitetura. Declare qual caso é o seu.
3. **Linha de base:** na primeira passagem, a assinatura é gravada num arquivo de controle e o script sai **sem acordar ninguém e sem iniciar o cooldown** — o primeiro gesto real não espera à toa.
4. **Comparação:** assinatura igual à linha de base e sem pendência: silêncio, saída imediata, custo zero.
5. **Cooldown e pendente:** se mudou mas o último despertar foi há menos que o cooldown, o script grava a marca de mudança pendente, atualiza a linha de base e sai. Na primeira passagem após o cooldown vencer, o despertar dispara mesmo sem mudança nova.
6. **Despertar:** fora do cooldown, o script atualiza a linha de base, limpa as marcas, registra o horário do despertar e executa o comando que acorda o agente (placeholder do seu ambiente: hook, CLI ou webhook local), com a instrução fixa de ler pela via oficial e agir.
7. **Reivindicação (lado do agente, não do script):** ao acordar, o agente lê pela via oficial, marca que pegou o item e relê antes de executar. Sem item pendente, encerra em silêncio.
8. **Dry-run:** com `DRY_RUN=1`, o script faz o mesmo caminho, mas em vez de executar o comando de despertar só imprime que acordaria. É assim que se testa linha de base, silêncio, pendente e despertar antes de habilitar de verdade — com pastas de teste descartáveis, porque o dry-run já atualiza linha de base e horário do último despertar ao simular.

Resumo técnico numa frase: polling com assinatura por hash sha256 → debounce de estabilidade (hash igual em duas passagens) → comparação com a linha de base → cooldown com marca de pendente → comando de despertar → agente reivindica e executa.

## Custo e latência

- **Vigia parado: zero token.** É um script local rápido por passagem; não chama modelo nenhum. Token só quando acorda, limitado pelo cooldown. Comparado a coleta agendada com agente — que acorda a cada passagem, mudando algo ou não — o vigia gasta só quando há gesto para ver. Despertar vazio também gasta o token de acordar e conferir; esse custo entra na medição.
- **Latência nunca é zero.** Fora do cooldown, o despertar vem entre um e dois intervalos de observação depois do gesto — a primeira passagem detecta, o debounce confirma na segunda — mais o tempo de o comando entregar a instrução e o agente começar. Com observação a cada 15 segundos, espere algo entre 15 e 30 segundos mais a entrega; a cada 60, entre 60 e 120 mais a entrega. Gesto dentro do cooldown espera ainda o restante da janela. Encurtar a observação quase não custa, porque o script é local, mas não zera a espera.
- **Ajuste com dado, não com impressão:** comece com observação de 15 a 30 segundos e cooldown de 10 minutos; meça latência, despertares úteis e vazios, custo e falhas pelo método de [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) e ajuste. Cooldown curto demais gera despertares vazios em rajada; longo demais atrasa gesto legítimo que caiu dentro da janela. Não há ajuste que melhore os dois lados ao mesmo tempo.

## Portões de aprovação

- **Antes de habilitar:** dry-run e simulação dos casos (sem mudança, mudança fora do cooldown incluindo troca de mesmo tamanho, mudança dentro do cooldown ficando pendente, despertar vazio) com pastas de teste. Defeito achado em simulação se corrige antes de produção, não depois da reclamação.
- **Antes de declarar pronto:** teste real com gesto de verdade da pessoa, latência medida e registrada. Simulação aprovada não é produção aprovada.
- **Durante a operação:** autorização registrada é ordem de execução imediata, com progressão visível; se não puder executar, o agente avisa o motivo exato no mesmo turno, nunca deixa item parado sem aviso.
- **Exceções permanentes:** gastar qualquer valor e comercial/proposta/sensível nunca executam pelo despertar automático, mesmo autorizados no painel — viram proposta para decisão da pessoa. A exceção mora no texto da instrução de despertar, não na memória do agente.
- **Superfície nova:** toda superfície que nasce com gesto da pessoa ganha vigia equivalente no mesmo ciclo em que é criada, com a regra registrada no projeto.

## Fluxo de instalação e adaptação

1. Faça a entrevista acima e registre as respostas na configuração. Se o estado é só remoto e sem arquivo local, declare a adaptação (observar um sinal leve equivalente) em vez de fingir o mesmo desenho.
2. Copie `TEMPLATES/vigia-modelo.sh`, troque os placeholders de pasta de estado, pasta de controle e comando que acorda o agente, e ajuste o cooldown no script. A pasta de controle fica fora da pasta de estado, para o vigia não detectar a própria escrita.
3. Ajuste `CONFIG.example.yaml` aos seus limites: intervalo, cooldown, canal de entrega, exceções.
4. Rode em dry-run com pastas de teste: primeira passagem registra a linha de base sem acordar ninguém; passagem sem mudança fica em silêncio.
5. Simule mudança fora do cooldown e confirme um despertar só; simule dentro do cooldown e confirme que fica pendente e dispara na janela seguinte; simule despertar vazio encerrando em silêncio.
6. Habilite no seu mecanismo de hooks ou agendamento local, no intervalo escolhido, com a instrução fixa de despertar completa.
7. Faça o teste real: a pessoa clica ou autoriza de verdade e mede-se o tempo até a execução começar. Registre o despertar.
8. Mantenha as redes de segurança — conferência ao início de cada turno e coleta periódica — e registre a regra de superfície nova no projeto.

O roteiro detalhado, com entrega e critério de reprovação por etapa, está em [`WORKFLOW.md`](WORKFLOW.md); a conferência final, em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md).

## Exemplo preenchido (fictício)

Painel, pastas, comando, item e tempos abaixo são inventados para mostrar o caminho inteiro; não são dados de ninguém.

**Instalação.** Superfície fictícia: painel de aprovações de uma biblioteca comunitária, um arquivo de estado por solicitação numa pasta local. Gesto: aprovar grava o status no arquivo. Via oficial: ação de leitura do próprio painel. Canal: conversa fictícia do projeto da biblioteca. Observação a cada 15 segundos, cooldown de 600 segundos. Exceção nomeada além das do método: compra de livros é gasto e nunca executa pelo despertar.

**Dry-run e simulação.** Primeira passagem: linha de base registrada, nenhum despertar, cooldown não iniciado. Três passagens sem mudança: silêncio. Troca de "fazer" para "feito" num arquivo de teste: detectada numa passagem, confirmada na seguinte com o hash igual, um despertar simulado só — a troca de mesmo tamanho foi percebida pelo hash. Segunda mudança 2 minutos depois, dentro do cooldown: marca de pendente gravada, nenhum despertar; na primeira passagem após os 10 minutos, o despertar dispara sem mudança nova.

**Teste real.** Às 10:00:00 a pessoa aprova uma solicitação de verdade. A passagem das 10:00:08 detecta a assinatura nova; a das 10:00:23 confirma o hash estável e acorda o agente; às 10:00:27 a progressão sai do zero. Latência medida: 27 segundos, dentro do esperado para intervalo de 15 segundos com confirmação em duas passagens. O agente lê o painel pela via oficial, marca que pegou o item com progressão inicial e nota, relê o estado, executa com progressão visível e verifica por leitura de volta. Registro de despertar preenchido com gesto, horários, latência e evidência.

**Exceção na operação.** No despertar seguinte, o item autorizado era compra de livros: exceção permanente, virou proposta para decisão da pessoa responsável, sem executar pelo clique. E quando a progressão do próprio agente mudou o estado sem item pendente, o despertar vazio encerrou em silêncio, com o custo registrado.

**Resultado do exemplo:** gesto percebido sem mensagem de aviso, nenhum gesto perdido no cooldown, latência medida em vez de prometida e exceção respeitada.

## Erros comuns

- **Observar só data e tamanho.** Perde a gravação de mesmo tamanho no mesmo segundo, e a autorização some sem erro visível. Assinatura é por hash do conteúdo; metadados só como alternativa com o furo declarado.
- **Pasta de controle dentro da pasta de estado.** O vigia detecta a própria escrita e acorda em loop, gerando despertares vazios em rajada.
- **Habilitar antes de simular.** O defeito aparece no gesto real, justamente o que não pode falhar. Dry-run, simulação e teste real vêm antes de declarar pronto.
- **Confundir mudança detectada com clique visto.** O vigia vê estado gravado, não intenção. Gesto que não grava não acorda — limite do desenho, declarado, com rede de segurança mantida.
- **Cooldown curto demais "para ser rápido"** ou latência declarada a partir do intervalo teórico. Ajuste e latência se declaram com dado medido, nunca com preferência ou conta de papel.
- **Credencial no script ou no comando de despertar.** Senha e token ficam no cofre ou variável do ambiente; no arquivo, no máximo a referência a onde o segredo mora.

## Limites honestos

- O vigia detecta **mudança de estado, não o clique em si**. Com hash, gravação que muda qualquer byte é detectada, mesmo com mesmo tamanho e mesmo segundo; o que ainda pode passar é gesto que não grava nada no estado observado — por isso as redes de segurança continuam.
- **Evento do sistema exige serviço residente.** Sem ele, prometer percepção instantânea é promessa falsa; hash com debounce no polling é a solução eficiente nessa arquitetura, com latência de um a dois intervalos fora do cooldown.
- Despertares vazios acontecem: a progressão do próprio agente muda o estado e pode acordá-lo de novo. Cooldown e encerrar em silêncio sem item pendente mantêm o custo pequeno, não zero.
- A reivindicação anti-duplicação **não é atômica**: dois despertares simultâneos podem ler o estado antes da marca um do outro. Cooldown e reler após reivindicar tornam a janela mínima, não inexistente.
- O vigia não amplia autonomia: ele só encurta o caminho entre o gesto já autorizado e a execução. O que pode executar continua sendo decisão registrada da pessoa, com exceções permanentes.

Detalhe de cada limite, com caso concreto e mitigação, em [`LIMITACOES.md`](LIMITACOES.md); roteiro de testes em [`TESTES.md`](TESTES.md).

## Privacidade

O vigia guarda só o hash do conteúdo, nunca o conteúdo — ler e interpretar o estado é trabalho do agente, pela via oficial da superfície, com as permissões dela. Script e configuração preenchidos com os seus valores, caminho pessoal, canal real, comando real de despertar, linha de base e registros reais de despertar nunca entram em arquivo público; o modelo público traz só placeholders e exemplo fictício declarado. Credencial nunca entra em script, configuração, prompt ou registro. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

## Critério de pronto e evidência

A instalação está pronta quando: a superfície está mapeada com via oficial definida; o script adaptado não tem placeholder nem credencial e a pasta de controle está fora da de estado; o dry-run provou linha de base sem despertar; a simulação provou silêncio sem mudança, um despertar fora do cooldown, pendente dentro dele e silêncio sem item; a instrução de despertar traz reivindicação, progressão visível e exceções permanentes; o teste real com gesto de verdade mediu a latência; e as redes de segurança continuam de pé. A evidência é o registro de despertares acumulado em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com latência, despertares vazios, custo e falhas contados do uso real — número medido, não impressão de que funciona.
