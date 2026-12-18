# Workflow — Sistema operacional do agente

## Para que serve este arquivo, em linguagem simples

Este arquivo é o **roteiro de execução** do sistema operacional do agente: o método de coordenação que impede o trabalho de virar bagunça quando há delegação, escrita externa ou várias frentes ao mesmo tempo. Antes de executar, o coordenador preenche uma ficha curta do que é o resultado, o que está fora, quando está pronto e o que fazer se bloquear; classifica o risco; mantém uma frente por vez no mesmo recurso; separa quem faz de quem verifica; e fecha conferindo item a item contra o critério de pronto, sem transformar pendência em "passou".

A regra completa, com a entrevista de adaptação, está em [`SKILL.md`](SKILL.md). Aqui está a sequência: o que cada etapa recebe, o que ela entrega e onde ela para. O método existe para o erro de coordenação — critério afrouxando, número copiado em vez de contado na fonte, frentes demais no mesmo lugar — ser percebido e corrigido antes de virar erro publicado.

## Antes de começar: o que precisa existir

- **Gatilhos do portão definidos na entrevista:** quais ações exigem ficha antes de executar — delegação, escrita externa, múltiplas frentes, critério vago — e quais não exigem, para o portão não virar burocracia em pergunta simples e leitura.
- **Quem verifica o trabalho de quem**, com papéis separados e leitura de volta na fonte.
- **Fonte única de cada tipo de registro:** onde vivem código, arquivos, gestão e registros, para o estado não ficar só na cabeça do coordenador.
- **O que nunca se faz sem aprovação específica**, mesmo com autonomia ampla: gastar qualquer valor, falar pelo dono com terceiros, excluir ou cancelar, tornar público e reescrever histórico.
- **Como medir se o método ajuda** e quando revisar: janela de medição, indicadores e data de revisão registrados.

Sem estado externo — ficha, fila e registro legíveis — o coordenador coordena de memória, e é exatamente aí que o critério de pronto afrouxa sem ninguém perceber.

## Fluxo passo a passo

### Etapa 1 — Preencher a ficha de especificação antes de executar

**Entrada:** ordem que dispara o portão — delegação, escrita externa, várias frentes ou critério vago. **Ação:** preencher a ficha de 6 campos: **resultado** esperado; **fora do escopo**, nomeando o que não entra nem de carona; **pronto quando**, com itens conferíveis em vez de "perfeito" ou "completo"; **ordem** de execução; **limite** de gasto, tentativas e autonomia; **se bloquear**, o que fazer e onde parar. **Saída:** ficha registrada no estado externo do projeto, legível por quem executa e por quem verifica. **Portão:** ordem sem ficha não delega nem escreve fora; escopo novo que surge no meio do caminho vai para a fila de ideias (etapa 5), não entra na execução corrente.

### Etapa 2 — Classificar o risco e listar os riscos do nível

**Entrada:** ficha da etapa 1. **Ação:** classificar o risco da tarefa. **Baixo:** sem lista formal de riscos. **Médio:** de 3 a 5 riscos listados. **Alto:** análise completa e verificador independente obrigatório. Cada risco listado é identificado pela **falha** que pode acontecer e pela **causa** provável, e traz os cinco campos de controle: **prevenção**, **detecção**, **plano A**, **plano B** e **parada** — a condição em que se para em vez de insistir. **Saída:** nível de risco e, quando o nível exige, a lista de riscos completa no registro. **Distinção que evita classificação errada:** publicação reversível e aprovada, com versão anterior para voltar, pode ser risco médio com os riscos listados; publicação irreversível, sem aprovação ou que expõe dado de terceiros é risco alto, com análise completa e verificador. O que decide o nível é a reversibilidade e a aprovação, não a palavra "publicar".

### Etapa 3 — Executar em sequência no mesmo recurso

**Entrada:** ficha, riscos e ordem de execução. **Ação:** executar uma frente por vez em cada recurso — mesmo repositório, provedor, conta ou arquivo nunca recebe frentes paralelas. Paralelismo só entre recursos independentes e com estado externo comum atualizado a cada conclusão ou mudança, no mesmo ciclo, antes de declarar qualquer coisa pronta. **Saída:** execução com progresso registrado no estado externo, não só na conversa. **Reprova se:** duas frentes mexerem no mesmo recurso ao mesmo tempo, movendo o estado durante a verificação uma da outra; ou se o estado externo ficar desatualizado enquanto o trabalho avança.

### Etapa 4 — Verificação independente, com leitura de volta na fonte

**Entrada:** trabalho executado e critério "pronto quando" da ficha. **Ação:** quem verifica é papel diferente de quem fez, em sequência, relendo o resultado na fonte — o arquivo publicado, a página no ar, o registro gravado — e não no relato de quem executou. **Saída:** veredito por item: confirmado, divergente ou não verificável, com evidência. **Portão:** número, contagem e status só se afirmam a partir da fonte conferida por leitura real; sem conferência, declara-se "não conferido". Pendência e item não verificável nunca viram "passou".

### Etapa 5 — Capturar ideia e escopo novo na fila, com portão de validação

**Entrada:** ideia nova ou escopo surgido durante a execução. **Ação:** capturar na hora na fonte única da fila de ideias, com ficha própria, para não se perder — sem virar implementação imediata. **Saída:** ideia registrada e aguardando o portão de validação. **Portão:** só entra em construção quando o portão abre, com validação registrada; ideia boa no meio da tarefa não sequestra a tarefa. Uma validação por vez mantém a fila honesta sobre o que está sendo provado.

### Etapa 6 — Fechar item a item contra o "pronto quando"

**Entrada:** veredito da verificação e ficha original. **Ação:** conferir cada item do critério de pronto e registrar confirmado, divergente ou não verificável, com evidência e destino de cada divergência — correção, fila ou decisão do dono. **Saída:** fechamento registrado, no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md). **Reprova se:** o fechamento declarar o todo pronto com item divergente escondido, ou arredondar contagem que o dono publica com o próprio nome.

### Etapa 7 — Medir o método e revisar na data marcada

**Entrada:** registros acumulados da janela de medição combinada. **Ação:** medir retrabalho, bloqueios e perguntas tardias — pergunta que só apareceu depois de executar é sinal de ficha fraca — e, na data de revisão, decidir manter, simplificar ou aposentar cada parte do método. **Saída:** decisão de revisão registrada, com os números da janela. **Limite declarado:** o método reduz retrabalho de coordenação; não garante resultado externo nem substitui aprovação onde ela é exigida. Portão em tudo vira burocracia e também é defeito: pergunta simples e leitura não disparam ficha.

## Portões de aprovação (resumo)

- Autonomia ampla não cobre gastar qualquer valor, falar pelo dono com terceiros, excluir ou cancelar, tornar público nem reescrever histórico — sempre decisão do dono sobre o conteúdo exato.
- Bloqueio é declarado, não contornado: aprovação negada ou expirada, limite de taxa e login param aquele item, com o estado exato reportado.
- Credencial nunca entra em arquivo, memória ou registro.
- Quem faz não verifica o próprio trabalho; verificação é leitura de volta na fonte, por papel separado.

## Exemplo preenchido (fictício)

Tarefa, valores e datas abaixo são inventados para mostrar o roteiro inteiro; não são dados de nenhum projeto real.

**Etapa 1 — ficha.** Uma pessoa fictícia pede ao agente: "atualiza a página da loja e já aproveita e responde os clientes". A ordem tem escrita externa e duas frentes, então o portão dispara. A ficha registra: resultado é a página publicada com os 12 preços aprovados, conferida por leitura de volta; fora do escopo fica responder clientes, que vira item separado na fila em vez de entrar de carona; pronto quando lista itens conferíveis — 12 preços iguais à tabela aprovada, seções vizinhas intactas, página no ar; ordem é aprovar tabela, publicar, reler e registrar, um recurso por vez; limite é gasto zero e uma tentativa de publicação; se bloquear, parada declarada com estado exato, sem tentativa repetida nem rota alternativa para contornar.

**Etapa 2 — risco médio, 4 riscos completos.** A publicação é reversível, aprovada e com versão anterior guardada, então o risco é médio e são listados 4 riscos, cada um identificado por falha e causa, com prevenção, detecção, plano A, plano B e parada. Primeiro: preço publicado diferente do aprovado, por redigitação manual — prevenção, publicar a partir da tabela sem redigitar; detecção, leitura de volta dos 12 itens; plano A, corrigir o item e reler; plano B, voltar à versão anterior; parada, qualquer divergência de preço. Segundo: item fora do escopo alterado, por edição ampla da página — prevenção, editar só a seção de preços; detecção, reler as seções vizinhas; plano A, restaurar a seção; plano B, restaurar a página inteira; parada, mudança fora dos 12 itens. Terceiro: página fora do ar após publicar, por erro na publicação — prevenção, publicar em horário de baixo acesso combinado; detecção, abrir a página logo após; plano A, republicar a versão anterior; plano B, aviso temporário aprovado pelo dono; parada, página inacessível por mais de 15 minutos. Quarto: aprovação vencida no meio do caminho, por demora entre aprovar e publicar — prevenção, confirmar a aprovação na ficha antes de publicar; detecção, conferir data e hora da aprovação; plano A, pedir nova aprovação; plano B, adiar a publicação; parada, sem aprovação vigente, nada publica.

**Etapas 3 e 4 — execução em sequência e verificação independente.** A publicação acontece sozinha no recurso página da loja, sem frente paralela respondendo clientes no mesmo sistema. Quem implementa não verifica: um verificador independente relê a página publicada contra a tabela aprovada e fecha item a item — 11 preços confirmados e 1 divergente, registrado com evidência, sem virar "passou".

**Etapas 5 e 6 — fila e fechamento.** A resposta aos clientes, capturada na fila com ficha própria, aguarda o portão de validação em vez de ter entrado de carona. O fechamento contra o "pronto quando" registra o preço divergente, a correção feita a partir da tabela, a nova leitura de volta confirmando 12 de 12 e as seções vizinhas intactas.

**Etapa 7 — medição.** Na janela de medição combinada de 14 dias, o registro mostra retrabalho, bloqueios e perguntas tardias das tarefas com ficha; a revisão marcada decide manter o portão para escrita externa e simplificar o registro das tarefas de risco baixo, com os números da janela como evidência.

**Resultado do exemplo:** página publicada e conferida item a item, divergência encontrada pela verificação independente e corrigida antes de declarar pronto, escopo novo na fila com portão e nenhum número afirmado sem leitura na fonte.

## Limites, com caso concreto

- **Método não garante resultado externo.** Caso concreto: ficha perfeita, risco listado e verificação independente aprovando a página não fazem o cliente comprar; coordenação boa reduz retrabalho, não controla o mercado.
- **Portão demais vira burocracia.** Ficha para pergunta simples e leitura atrasa o trabalho e ensina todo mundo a contornar o portão; gatilho bem definido é parte do método, não detalhe.
- **Verificação independente depende de fonte legível.** Item cujo resultado não pode ser relido na fonte fica "não verificável" — declarado, nunca promovido a confirmado por confiança em quem fez.
- **Fila sem portão vira cemitério ou enxurrada.** Ideia capturada e nunca validada apodrece; ideia que entra direto em construção sequestra a execução corrente. O portão existe para os dois lados.

Limites completos, com mitigação de cada um, em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns neste roteiro

- **Executar ordem com delegação e escrita externa sem ficha**, e descobrir o critério de pronto no fim, quando já divergiu.
- **"Pronto quando" vago** — "perfeito", "completo" — sem item conferível para a verificação fechar.
- **Frentes paralelas no mesmo repositório, conta ou arquivo**, movendo o estado durante a verificação.
- **Quem faz declarando o próprio trabalho conferido**, sem leitura de volta na fonte.
- **Número copiado da conversa em vez de contado na fonte**, e contagem publicada errada com o nome do dono.
- **Escopo novo entrando de carona** na execução corrente, sem fila nem portão.
- **Bloqueio contornado em silêncio** — aprovação expirada, limite de taxa ou login tratado como obstáculo a driblar, em vez de parada declarada.

## Critério de pronto e evidência

Uma tarefa coordenada está pronta quando: a ficha de 6 campos foi registrada antes de executar; o risco foi classificado e, no nível médio, de 3 a 5 riscos completos foram listados — no alto, análise completa com verificador independente; a execução respeitou sequência no mesmo recurso e estado externo atualizado; a verificação independente releu o resultado na fonte e fechou item a item como confirmado, divergente ou não verificável; escopo novo foi para a fila com portão; e o fechamento contra o "pronto quando" está registrado com evidência. A evidência é a ficha, a lista de riscos, o veredito da verificação e o fechamento — estado externo legível, nunca a memória do coordenador.

## Privacidade

Ficha, fila e registros de coordenação ficam no ambiente do dono; neste projeto público só entra o método, com tarefa e valores fictícios declarados. Credencial nunca entra em ficha, registro ou memória, e dado pessoal não aparece em exemplo nem em fechamento compartilhado. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
