# Registro de despertar do vigia — modelo

Este arquivo é um **modelo para copiar e preencher** a cada vez que o vigia acordar o agente. Ele serve para qualquer pessoa, em qualquer projeto: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

O vigia é um script local que percebe quando você faz um gesto numa tela — clica em autorizar, aprova um item, responde um formulário, muda um status — e acorda o agente para executar, sem você precisar mandar mensagem avisando. É o vidro no vértice do corredor em L: duas pessoas nas pontas não enxergam o gesto uma da outra; o vidro faz uma ver o gesto da outra no momento em que ele acontece.

Este registro é a **prova escrita de cada despertar**: quando o vigia percebeu a mudança, o que o agente encontrou ao ler o estado, o que ele executou e como foi conferido que deu certo. Sem registro, "funcionou" vira impressão. Com registro, vira dado: dá para medir quanto tempo o gesto esperou, quantos despertares foram vazios e onde o caminho falhou.

Preencha um registro por despertar. Se o despertar foi vazio (o agente acordou e não havia nada pendente), registre mesmo assim: despertar vazio frequente é sinal de ajuste, não de vergonha — ele indica cooldown curto demais ou assinatura larga demais.

## Como preencher, campo a campo

Copie o bloco abaixo e preencha. Cada campo tem a explicação em linguagem simples e, onde importa, o detalhe técnico que sustenta o campo.

```markdown
# Registro de despertar — <NOME_DA_SUPERFICIE> — <DATA> <HORA>

## O gesto e a percepção
- Superfície vigiada: <painel/checklist/formulário/status onde a pessoa age>
- Gesto da pessoa (o que ela fez): <autorizou/aprovou/respondeu/alterou — lido pelo agente pela via oficial, nunca pelo script>
- Horário do gesto: <AAAA-MM-DD HH:MM:SS, fuso>
- Horário do despertar: <AAAA-MM-DD HH:MM:SS, fuso>
- Latência observada (despertar − gesto): <segundos, número medido, não estimado>

## Como o vigia percebeu (técnico)
- Pasta de estado observada: <PASTA_DE_ESTADO>
- Assinatura: caminho + hash sha256 do conteúdo de cada arquivo de estado.
  Só o hash é guardado; o conteúdo é lido localmente para hashear, não sai
  do script nem é registrado aqui.
- Debounce de estabilidade: mudança confirmada só quando o hash ficou igual
  em duas passagens seguidas (protege contra gravação em duas etapas:
  arquivo temporário, depois rename).
- Polling (intervalo de conferência): <SEGUNDOS>s — define a latência típica.
- Cooldown entre despertares: <SEGUNDOS>s — mudança dentro da janela fica
  pendente e dispara na janela seguinte; nada se perde, nada acorda em rajada.
- Evento do sistema (inotify/FSEvents): <usado / não usado, e por quê>.
  Inotify literal exige um serviço residente escutando o evento; onde quem
  acorda o agente é um hook/agendador que confere em intervalo, ele não
  encurta o caminho sozinho, e hash + debounce no polling é a solução
  eficiente dentro da arquitetura. Com serviço residente disponível,
  evento do sistema é preferível — declare qual caso é o seu.
- Mudança caiu dentro do cooldown? <não / sim, ficou pendente até HH:MM:SS>

## O que o agente fez ao acordar
- Leitura pela via oficial: <ação/API/painel usado para ler o estado>
- Item encontrado: <item autorizado/alterado, ou "nenhum item pendente">
- Reivindicação anti-duplicação: <marca registrada antes de executar, ex.:
  progressão 5% + nota "executando", e releitura do estado após a marca>.
  A reivindicação não é atômica: dois despertares simultâneos podem ler o
  estado antes da marca um do outro; cooldown + releitura tornam a janela
  mínima, não inexistente. Declare se houve sinal de duplicidade.
- Exceções permanentes conferidas: gastar qualquer valor e
  comercial/proposta/sensível nunca executam pelo despertar automático;
  se o item era um desses, virou proposta para decisão da pessoa.
- Progressão visível durante a execução: <como a pessoa viu o andamento>

## Resultado e evidência
- Resultado: <executado | sem item pendente (silêncio) |
  aguardando decisão do dono | falhou, motivo exato>
- Evidência de conclusão: <leitura de volta, saída de execução, link —
  prova conferida, não impressão de que deu certo>
- Custo do despertar: <tokens/tempo medidos, rotulados como medidos;
  vigia parado custa zero, token só existe no despertar>
- Ajuste sugerido pelo dado: <intervalo/cooldown/assinatura, ou "nenhum">
```

## Por que hash, e não só data e tamanho

A primeira versão deste vigia observava só os metadados dos arquivos de estado: data de modificação e tamanho. O furo é concreto: duas gravações no mesmo segundo, com o mesmo tamanho, passam batido para quem só observa metadados, em especial em sistema de arquivos com resolução baixa de data. Trocar um campo de "fazer" para "feito", por exemplo, não muda o tamanho — e o gesto some.

A assinatura por hash sha256 resolve: qualquer byte alterado muda o hash, mesmo com mesmo tamanho e mesmo segundo. O trade-off é declarado: hashear lê os bytes localmente. Só o hash é guardado; o conteúdo não sai do script nem entra neste registro. Se nem ler os bytes for aceitável na sua superfície, metadados são a alternativa — com o furo de mesmo tamanho/mesmo segundo declarado, não escondido.

E a espera de estabilidade (debounce) existe porque muita gravação acontece em duas etapas: primeiro um arquivo temporário, depois a troca pelo definitivo. Sem debounce, o vigia pode acordar o agente no meio, com o estado incompleto. Confirmar o hash igual em duas passagens seguidas custa um intervalo de espera e elimina essa classe de erro.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
# Registro de despertar — checklist do projeto X — 2026-01-15 09:42:10

## O gesto e a percepção
- Superfície vigiada: checklist do projeto X (painel com botão Autorizar)
- Gesto da pessoa: autorizou o item 7, "publicar artigo de atualização"
- Horário do gesto: 2026-01-15 09:41:52 -03
- Horário do despertar: 2026-01-15 09:42:10 -03
- Latência observada: 18s

## Como o vigia percebeu (técnico)
- Pasta de estado observada: pasta local de estado do checklist fictício,
  fora de repositório público (caminho inventado para o exemplo)
- Assinatura: caminho + sha256 de cada arquivo; só o hash guardado
- Debounce de estabilidade: hash igual em duas passagens confirmado
- Polling: 15s. Cooldown: 600s.
- Evento do sistema: não usado — quem acorda o agente é um hook em
  intervalo, sem serviço residente; hash + debounce dentro da arquitetura.
- Mudança caiu dentro do cooldown? Não.

## O que o agente fez ao acordar
- Leitura pela via oficial: ação de leitura do quadro do checklist
- Item encontrado: item 7 autorizado, progressão 0%
- Reivindicação anti-duplicação: progressão 5% + nota "executando"
  registrada e quadro relido; nenhum outro despertar tinha pegado o item.
- Exceções permanentes conferidas: item não envolve gasto nem comercial.
- Progressão visível: barra do item atualizada a cada etapa concluída.

## Resultado e evidência
- Resultado: executado
- Evidência de conclusão: artigo conferido por leitura de volta na página
  publicada fictícia https://exemplo.invalid/artigo-de-atualizacao, com o
  mesmo link registrado no item do checklist.
- Custo do despertar: 1.240 tokens medidos na sessão fictícia do agente;
  vigia parado, zero. Número ilustrativo do exemplo, não medição real.
- Ajuste sugerido pelo dado: nenhum; latência de 18s dentro do esperado
  para observação de 15s com confirmação em duas passagens.
```

## Regras deste registro

- **Número só medido.** Latência, custo e contagem vêm de observação registrada. Sem medição, escreva "não medido" — nunca complete com o valor plausível.
- **Conteúdo não entra.** O registro guarda o fato do despertar e a evidência, não o conteúdo dos arquivos de estado nem dado pessoal de ninguém.
- **Falha também registra.** Gesto que não acordou ninguém, despertar duplicado e execução que falhou entram com o motivo exato. É esse dado que ajusta intervalo, cooldown e assinatura.
- **Um registro por despertar**, guardado junto da pasta de controle do vigia, para a medição de `ANALISE/METODOLOGIA.md` sair de dado acumulado, não de memória.
