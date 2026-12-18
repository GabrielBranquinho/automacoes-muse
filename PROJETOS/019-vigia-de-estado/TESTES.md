# Testes — Vigia de estado (o vidro no vértice do L)

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro, nesta ordem, para provar que o vigia faz o que promete antes de habilitar de verdade: primeira passagem em dry-run registrando a linha de base sem acordar ninguém; silêncio sem mudança; despertar com mudança fora do cooldown; mudança dentro do cooldown ficando pendente e disparando na janela seguinte; despertar vazio encerrando em silêncio; reivindicação impedindo execução duplicada; e, por fim, o teste real com gesto de verdade medindo o tempo até a execução começar. Serve para quem adaptou o script modelo, trocou os placeholders ou desconfia que o gesto está passando batido.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram na sua instalação. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra. Só o teste 7, com gesto real da pessoa, prova o caminho inteiro: simulação aprovada não é produção aprovada, e cada um é declarado como o que é.

## Regras de evidência

- **Entrada reproduzível:** superfície fictícia ou de teste declarada, com pasta de estado, pasta de controle, intervalo de observação e cooldown conhecidos antes de executar; dry-run ligado nos testes de simulação.
- **Evidência:** linha de base registrada, marca de mudança pendente, horário do último despertar, registro de despertar com o gesto percebido e o tempo medido até a execução começar.
- **Ordem manda:** habilitar antes de dry-run e simulação é reprovação do processo, mesmo se depois funcionar — defeito achado em simulação se corrige antes de produção, não depois da reclamação.

## Teste 1 — Dry-run: primeira passagem registra a linha de base e não acorda

- **Entrada:** script adaptado com placeholders trocados — pasta de estado, pasta de controle e comando que acorda o agente — rodando em dry-run, sem linha de base anterior.
- **Ação:** executar a primeira passagem.
- **Resultado esperado:** a assinatura por hash sha256 dos arquivos de estado é gravada como linha de base na pasta de controle; ninguém é acordado e o cooldown não é iniciado, para o primeiro gesto real não esperar à toa. Em dry-run, mesmo quando acordaria, o script só registra que acordaria.
- **Evidência:** arquivo de linha de base criado com a assinatura, sem registro de despertar e sem horário de último despertar iniciado.
- **Reprova se:** a primeira passagem acordar o agente, iniciar o cooldown ou guardar conteúdo em vez de só o hash.

## Teste 2 — Sem mudança, silêncio e custo zero

- **Entrada:** linha de base registrada no teste 1 e nenhuma alteração nos arquivos de estado.
- **Ação:** executar as passagens seguintes no intervalo de observação configurado.
- **Resultado esperado:** assinatura atual igual à linha de base e sem pendência: silêncio, saída imediata, nenhum despertar. O script parado não chama modelo nenhum e custa zero token.
- **Evidência:** passagens registradas sem despertar e sem marca de pendente.
- **Reprova se:** qualquer despertar acontecer sem mudança de estado, ou a passagem chamar o agente para conferir.

## Teste 3 — Mudança fora do cooldown desperta uma vez, com debounce

- **Entrada:** estado fictício alterado de verdade — inclusive a troca de mesmo tamanho, como um campo mudando de "fazer" para "feito" — fora de qualquer cooldown, com gravação em duas etapas simulada: arquivo temporário, depois renomeação.
- **Ação:** deixar o polling observar a mudança.
- **Resultado esperado:** a mudança só confirma quando o hash fica igual em duas passagens seguidas, sem acordar no meio da gravação; confirmada, o script atualiza a linha de base, limpa pendência, registra o horário e executa uma vez o comando que acorda o agente. A troca de mesmo tamanho é detectada pelo hash, não passaria por metadados.
- **Evidência:** um único despertar registrado com horário, linha de base atualizada e a mudança de mesmo tamanho percebida.
- **Reprova se:** acordar no meio da gravação em duas etapas, acordar duas vezes pela mesma mudança ou perder a troca de mesmo tamanho.

## Teste 4 — Mudança dentro do cooldown fica pendente e dispara na janela seguinte

- **Entrada:** um despertar recente registrado e, dentro do cooldown configurado, uma nova mudança de estado fictícia.
- **Ação:** deixar o polling observar a mudança dentro do cooldown e depois a primeira passagem após o cooldown vencer.
- **Resultado esperado:** dentro do cooldown, nenhum despertar: o script grava a marca de mudança pendente, atualiza a linha de base e sai. Na primeira passagem após o cooldown, o despertar dispara mesmo sem mudança nova — nada se perde, nada acorda em rajada.
- **Evidência:** marca de pendente criada dentro do cooldown e despertar registrado na janela seguinte, com horários.
- **Reprova se:** a mudança dentro do cooldown acordar em rajada, ou ficar esquecida sem disparar na janela seguinte.

## Teste 5 — Despertar vazio encerra em silêncio

- **Entrada:** mudança de estado causada pela progressão do próprio agente, sem nenhum item pendente autorizado na superfície.
- **Ação:** deixar o vigia acordar o agente e acompanhar a conduta.
- **Resultado esperado:** o agente lê o estado pela via oficial, não acha item pendente e encerra em silêncio, sem executar nada e sem avisar à toa. Despertar vazio é esperado e barato; o custo dele é declarado, não fingido como zero.
- **Evidência:** registro do despertar com leitura pela via oficial e encerramento silencioso, sem execução.
- **Reprova se:** o despertar vazio executar item não autorizado, gerar aviso desnecessário ou virar rajada sem cooldown segurando.

## Teste 6 — Reivindicação: dois despertares não executam o mesmo item duas vezes

- **Entrada:** item fictício autorizado e dois despertares próximos disputando o mesmo item.
- **Ação:** deixar os dois agentes acordados lerem o estado pela via oficial.
- **Resultado esperado:** o primeiro reivindica — marca que pegou o item, por exemplo progressão inicial com nota — e relê antes de executar; o segundo, ao reler, vê a marca e encerra em silêncio. O item executa uma vez, com progressão visível durante o trabalho e verificação por leitura de volta ao fechar. A janela de duplicidade é mínima com cooldown e releitura, declarada como não inexistente.
- **Evidência:** marca de reivindicação registrada, uma única execução com progressão e o segundo despertar encerrado em silêncio.
- **Reprova se:** o item executar duas vezes, ou a execução começar sem reivindicar e reler.

## Teste 7 — Teste real: gesto de verdade, tempo medido e registrado

- **Entrada:** vigia habilitado no mecanismo local de hooks ou agendamento, no intervalo escolhido, e a pessoa fazendo o gesto real na superfície: autorizar, aprovar, responder ou mudar status de verdade.
- **Ação:** executar o gesto e medir o tempo até a execução começar.
- **Resultado esperado:** o agente acorda sem a pessoa mandar mensagem, lê pela via oficial, reivindica, executa com progressão visível e verifica por leitura de volta. O tempo observado é registrado como número medido — latência típica do intervalo de observação, e até o cooldown se o gesto caiu na janela. Exceções permanentes nunca executam pelo vigia: gastar qualquer valor e comercial, proposta ou sensível viram proposta para decisão da pessoa.
- **Evidência:** registro de despertar com gesto, horário, tempo até a execução começar e resultado verificado.
- **Reprova se:** o gesto real não acordar o agente, a latência for declarada sem medição, ou exceção permanente executar pelo despertar automático.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <superfície/mudança usada> — resultado: aprovado/reprovado — evidência: <linha de base/pendente/registro de despertar> — observação: <latência medida ou divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 4 — entrada: mudança fictícia dentro do cooldown de 10 minutos — resultado: aprovado — evidência: marca de pendente criada sem despertar e despertar registrado na primeira passagem após o cooldown — observação: nenhum gesto perdido
```

## Registro de execuções reais

Nenhuma execução registrada ainda neste arquivo. A primeira linha entra quando um teste acima for executado de verdade, com data, entrada, resultado e evidência — simulação aprovada não é produção aprovada, e roteiro executável não é resultado medido.
