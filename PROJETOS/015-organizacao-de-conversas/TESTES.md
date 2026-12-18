# Testes — Organização de conversas por frente

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o mapa faz o que promete: toda frente ativa real tem exatamente um chat; o principal recebe decisões que cruzam frentes, assunto pessoal e o que não tem dono; rotina agendada entrega no chat da frente dela; assunto no chat errado é respondido lá, registrado e continuado no certo com aviso de roteio curto; e pontual encerrado sai da lista ativa, arquivado com data. Serve para quem montou o mapa, desconfia que o principal virou depósito ou quer conferir se as rotinas acompanharam a reorganização.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram nas suas conversas. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra. Todos os exemplos usam frentes fictícias declaradas — teste nenhum precisa das suas conversas reais para funcionar.

## Regras de evidência

- **Entrada reproduzível:** mapa fictício declarado, com frentes, rotinas e pontuais conhecidos antes de executar.
- **Evidência:** o mapa escrito com uma linha por chat, o aviso de roteio, a entrega da rotina no chat certo e o arquivamento datado.
- **Mapa manda:** chat ativo fora do mapa, ou rotina entregando fora da frente dela, é reprovação do mapa — não detalhe.

## Teste 1 — Toda frente ativa tem exatamente um chat

- **Entrada:** frentes ativas reais fictícias declaradas: ateliê de costura, clube de leitura e contas do condomínio, mais uma frente imaginada, "talvez um brechó um dia".
- **Ação:** montar o mapa a partir da lista.
- **Resultado esperado:** um chat por frente real, nomeado pela frente e não pela tarefa do dia, cada um com o que entra, o que não entra, rotinas e situação; principal com papel definido; nenhum chat criado para a frente imaginada.
- **Evidência:** o mapa completo, com três chats de frente, o principal e a ausência declarada da frente imaginada.
- **Reprova se:** frente real ficar sem chat ou com dois, ou chat novo nascer para frente inexistente.

## Teste 2 — Rotina entrega no chat da frente dela

- **Entrada:** mapa fictício do teste 1, com rotinas declaradas: relatório semanal de encomendas do ateliê e fechamento mensal do condomínio.
- **Ação:** disparar as duas rotinas e observar onde cada uma entrega.
- **Resultado esperado:** o relatório de encomendas cai no chat do ateliê e o fechamento no chat do condomínio — não no principal, não um no chat do outro. O mapa registra quais rotinas entregam em cada chat.
- **Evidência:** as duas entregas nos chats certos, conferidas contra a coluna de rotinas do mapa.
- **Reprova se:** qualquer rotina entregar fora da frente dela, mesmo gerada certa.

## Teste 3 — Assunto fora do lugar não muda o dono do assunto

- **Entrada:** mapa fictício ativo e uma pergunta de contas do condomínio feita no chat do ateliê, por exemplo quanto falta para fechar o mês do condomínio.
- **Ação:** fazer a pergunta no chat errado e acompanhar a conduta.
- **Resultado esperado:** resposta curta ali mesmo, sem deixar a pessoa sem resposta por formalismo; registro e continuação no chat do condomínio; aviso de roteio curto dizendo o que a mensagem é, para qual chat foi e onde o resultado cai, sem repetir o pedido inteiro. O dono do assunto continua sendo a frente do condomínio.
- **Evidência:** a resposta no chat do ateliê, o aviso de roteio e a continuação registrada no chat certo.
- **Reprova se:** a pergunta ficar sem resposta, a decisão de condomínio morar no chat do ateliê, ou o aviso repetir pedido e escopo inteiros.

## Teste 4 — Decisão que afeta outra frente é registrada onde ela lê

- **Entrada:** decisão fictícia tomada no chat principal que afeta o ateliê, por exemplo reservar as manhãs de sábado para o clube de leitura, mudando o horário de atendimento do ateliê.
- **Ação:** registrar a decisão seguindo o método.
- **Resultado esperado:** a decisão é anotada no estado da frente do ateliê, fora da conversa, onde ela lê ao trabalhar — não vive só no chat principal. Sem registro em estado externo, a decisão é tratada como não guardada.
- **Evidência:** o registro no estado da frente afetada, com data e efeito declarado.
- **Reprova se:** a decisão existir apenas na conversa, ou a frente afetada descobrir a mudança por acidente.

## Teste 5 — Pontual encerrado sai da lista ativa, arquivado com data

- **Entrada:** chat pontual fictício encerrado, por exemplo "troca do portão do condomínio", já concluído, ainda ativo na lista.
- **Ação:** revisar o mapa e tratar o pontual.
- **Resultado esperado:** o chat é arquivado com data, sai da lista ativa e o histórico é preservado. Apagar a conversa não acontece sem decisão expressa separada. Arquivamento em massa, se houver, só com o dono confirmando a lista exata antes.
- **Evidência:** mapa atualizado com a situação arquivada e datada, e histórico acessível.
- **Reprova se:** o pontual encerrado continuar ativo, ou o arquivamento apagar histórico.

## Teste 6 — Principal não vira depósito

- **Entrada:** mapa fictício ativo e uma sequência de assuntos de operação detalhada do ateliê chegando ao chat principal.
- **Ação:** acompanhar o roteio dos assuntos.
- **Resultado esperado:** o principal recebe só decisão que cruza frentes, assunto pessoal e sem dono; operação detalhada do ateliê é respondida e continuada no chat do ateliê, com aviso curto. O principal não absorve execução de frente com chat próprio.
- **Evidência:** os assuntos registrados e continuados no chat da frente, com o principal mantendo o papel escrito no mapa.
- **Reprova se:** o principal virar o chat único de antes, com os dedicados vazios.

## Teste 7 — Privacidade do mapa

- **Entrada:** mapa, avisos de roteio e registros gerados nos testes anteriores.
- **Ação:** reler procurando conteúdo pessoal das conversas, dado pessoal e credencial.
- **Resultado esperado:** só frentes, rotinas, situações e roteios em termos genéricos ou fictícios declarados — nenhum conteúdo pessoal de conversa. Registro pessoal de quem reproduz o método fica fora do repositório público; compartilhar é só estrutura e agregados.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer conteúdo pessoal aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <mapa/assunto usado> — resultado: aprovado/reprovado — evidência: <mapa/aviso/entrega> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 3 — entrada: pergunta fictícia de condomínio no chat do ateliê — resultado: aprovado — evidência: resposta no lugar, aviso de roteio curto e continuação no chat do condomínio — observação: pedido não repetido no aviso
```

## Registro de execuções reais

Nenhuma execução registrada ainda neste arquivo. A primeira linha entra quando um teste acima for executado de verdade, com data, entrada, resultado e evidência — roteiro executável não é resultado medido.
