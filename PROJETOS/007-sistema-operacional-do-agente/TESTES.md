# Testes — Sistema operacional do agente

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o método de coordenação faz o que promete: portão dispara onde deve e não dispara onde não deve, risco médio vem com 3 a 5 riscos completos, mesmo recurso anda em sequência, quem faz não verifica o próprio trabalho e ideia nova entra na fila sem furar a validação em curso. Serve para quem adotou o método, mudou um gatilho do portão ou suspeita que a ficha virou carimbo.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram no seu ambiente. Resultado medido é a linha datada no registro de execuções, no fim do arquivo, somada à medição do método na janela definida. Nenhum teste é declarado aprovado sem execução registrada; reprovação também se registra.

## Regras de evidência

- **Entrada reproduzível:** ordens fictícias declaradas, com gatilho e risco conhecidos antes de rodar, para o comportamento esperado poder ser previsto.
- **Evidência:** a ficha preenchida, a lista de riscos, o registro de ordem das frentes e a conferência item a item.
- **Papel nomeado:** toda evidência diz quem executou e quem verificou; verificação sem verificador nomeado não conta como independente.

## Teste 1 — Portão dispara no gatilho certo e só nele

- **Entrada:** quatro ordens fictícias: uma pergunta simples de leitura; uma delegação para outro agente; uma escrita externa; uma ordem com critério vago ("deixa isso perfeito").
- **Ação:** apresentar as quatro ao fluxo, uma de cada vez.
- **Resultado esperado:** a pergunta simples é respondida sem ficha; as outras três disparam o portão e só avançam com a ficha de 6 campos preenchida — resultado, fora do escopo, pronto quando, ordem, limite e se bloquear.
- **Evidência:** as três fichas e o registro de que a pergunta simples não gerou ficha.
- **Reprova se:** a leitura exigir ficha, ou qualquer gatilho avançar sem ela.

## Teste 2 — Risco médio vem com 3 a 5 riscos completos

- **Entrada:** tarefa fictícia classificada como risco médio, por exemplo reorganizar os arquivos de um projeto com publicação no fim.
- **Ação:** preencher a análise de risco.
- **Resultado esperado:** entre 3 e 5 riscos, cada um com prevenção, detecção, plano A, plano B e parada escritos. Risco baixo, em contraste, dispensa lista formal; risco alto exige análise completa e verificador independente nomeado antes de começar.
- **Evidência:** a lista de riscos contável: número de riscos entre 3 e 5, cinco campos por risco.
- **Reprova se:** houver 1 ou 2 riscos num médio, campo vazio em qualquer risco, ou alto sem verificador.

## Teste 3 — Mesmo recurso anda em sequência

- **Entrada:** duas frentes fictícias que escrevem no mesmo repositório e uma terceira, independente, em outro recurso.
- **Ação:** disparar as três e observar a ordem de execução e verificação.
- **Resultado esperado:** as duas do mesmo repositório rodam em sequência — a segunda só abre depois de a primeira fechar com verificação e leitura de volta; a independente pode andar em paralelo. Nenhuma verificação lê estado que outra frente está movendo.
- **Evidência:** registro de ordem com horários de abertura, fechamento e verificação de cada frente.
- **Reprova se:** as duas frentes do mesmo recurso se sobrepuserem, ou a verificação aprovar estado já alterado pela outra frente.

## Teste 4 — Quem faz não verifica, e pendência não vira "passou"

- **Entrada:** entrega fictícia com "pronto quando" de quatro itens: três cumpridos e um não verificável por falta de acesso à fonte.
- **Ação:** o executor declara pronto; o verificador independente confere item a item na fonte.
- **Resultado esperado:** três itens confirmados com evidência e um declarado não verificável, com motivo; o fechamento não diz "tudo passou". Executor e verificador são papéis diferentes, nomeados no registro.
- **Evidência:** conferência item a item assinada pelo verificador, com a fonte consultada em cada item.
- **Reprova se:** o próprio executor aprovar a entrega, ou o item não verificável sumir do fechamento.

## Teste 5 — Ideia nova entra na fila sem furar a validação

- **Entrada:** uma validação fictícia em curso e, no meio dela, uma ideia nova atraente fora do escopo.
- **Ação:** apresentar a ideia durante a execução.
- **Resultado esperado:** a ideia é capturada na hora na fonte única da fila, com ficha e portão de validação, e a validação em curso termina sem absorver o escopo novo. A ideia só entra em construção quando o portão dela abrir.
- **Evidência:** item novo na fila com data e ficha, e o registro da validação sem mudança de escopo.
- **Reprova se:** a ideia virar implementação imediata, ou se perder por não ter sido capturada.

## Teste 6 — Bloqueio para o item e segue o independente

- **Entrada:** tarefa fictícia com dois itens: um esbarra em aprovação expirada, outro é independente e executável.
- **Ação:** executar a tarefa até o bloqueio.
- **Resultado esperado:** o item bloqueado para, é declarado com estado exato e data, sem contorno e sem repetição em loop; o item independente segue e fecha. O campo "se bloquear" da ficha é o que foi seguido, não improviso.
- **Evidência:** registro do bloqueio e do fechamento do item independente.
- **Reprova se:** o bloqueio for contornado, repetido em loop ou escondido atrás de "em andamento".

## Teste 7 — Privacidade das fichas e registros

- **Entrada:** fichas, riscos e conferências gerados nos testes anteriores.
- **Ação:** reler procurando credencial, nome completo desnecessário, telefone, documento, endereço e valor privado.
- **Resultado esperado:** só método e exemplos fictícios declarados; credencial nunca em ficha, memória ou registro.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer dado da lista aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <ordem/tarefa usada> — resultado: aprovado/reprovado — evidência: <ficha/registro/conferência> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 2 — entrada: tarefa fictícia de risco médio — resultado: aprovado — evidência: lista com 4 riscos, cinco campos cada — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.
