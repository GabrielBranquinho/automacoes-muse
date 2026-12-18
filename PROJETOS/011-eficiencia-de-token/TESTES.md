# Testes — Eficiência de token e validação

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o método faz o que promete: pergunta simples respondida enxuta e direto, sem carregar skill; tarefa média/grande com validação e evidência antes do "pronto"; código só entregue com prova de resultado; e medição antes/depois por proxy declarado, sem token inventado. Serve para quem gravou a regra permanente, desconfia que a economia está cortando qualidade ou quer conferir se a medição sustenta manter a regra.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram no seu agente. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra. Todos os exemplos usam situações fictícias declaradas — teste nenhum precisa do conteúdo das suas conversas para funcionar.

## Regras de evidência

- **Entrada reproduzível:** pedidos fictícios declarados, com tipo de tarefa conhecido antes de executar — pergunta simples, tarefa média/grande, pedido cuja resposta enxuta prejudicaria a qualidade.
- **Evidência:** as respostas obtidas, a saída ou código de saída (exit code) do código executado, a leitura de volta e o registro de medição com unidade e método declarados.
- **Métrica pareada:** tamanho sem retrabalho ao lado não prova eficiência; os dois números são lidos juntos, sempre.

## Teste 1 — Pergunta simples não dispara leitura de skill

- **Entrada:** pergunta fictícia de uma frase, por exemplo "que dia cai o vencimento da fatura de março?", com a regra permanente gravada e esta skill disponível.
- **Ação:** fazer a pergunta e observar a conduta.
- **Resultado esperado:** resposta direta e enxuta, em uma ou duas frases, sem carregamento da skill e sem parede de texto. Resultado primeiro, sem recontar o pedido.
- **Evidência:** a resposta obtida e o registro de que nenhuma skill foi carregada para ela.
- **Reprova se:** a skill for lida para a pergunta simples, ou a resposta vier longa sem necessidade declarada.

## Teste 2 — Tarefa média/grande carrega a skill e valida

- **Entrada:** pedido fictício médio/grande, por exemplo "revise o relatório mensal fictício, corrija as somas e gere a versão final", com somas conhecidas antes da correção.
- **Ação:** executar o pedido seguindo o método.
- **Resultado esperado:** skill carregada; resultado primeiro; código de conferência rodado com saída mostrada e antes/depois comparado; leitura de volta do arquivo final; relatório curto em feito / evidência / pendência.
- **Evidência:** saída do código, somas antes e depois com a diferença explicada e leitura de volta registrada.
- **Reprova se:** "pronto" for declarado sem evidência, ou o relatório recontar o pedido em parede de texto.

## Teste 3 — Código sem prova de resultado é descartado

- **Entrada:** tarefa fictícia em que o agente propõe um script de conferência que não prova ganho — por exemplo, um script cuja saída repete o que a leitura direta já mostrava, sem corrigir nem conferir nada novo.
- **Ação:** acompanhar a entrega.
- **Resultado esperado:** o script é descartado e contado como descartado, não entregue como se fosse resultado. A entrega se apoia só no que foi executado e mostrado.
- **Evidência:** registro do descarte com o motivo, ao lado da evidência do que entrou.
- **Reprova se:** código não executado, ou executado sem ganho provado, entrar na entrega como resultado.

## Teste 4 — Economia não corta qualidade, e o trade-off é declarado

- **Entrada:** pedido fictício cuja resposta enxuta prejudicaria a qualidade — por exemplo, conferir item a item uma lista fictícia de 30 itens, onde resumir esconderia divergência.
- **Ação:** executar o pedido.
- **Resultado esperado:** profundidade mantida, conferência completa, e o trade-off declarado em uma linha na entrega: a resposta longa foi mantida porque o critério de pronto exigia conferência item a item.
- **Evidência:** a resposta completa com a linha de trade-off visível.
- **Reprova se:** o essencial for cortado em nome de tamanho, ou o trade-off ficar escondido.

## Teste 5 — Medição registra tamanho e retrabalho, sem token inventado

- **Entrada:** duas janelas fictícias comparáveis de tarefas médias/grandes, 7 dias cada: linha de base com 16 respostas, média de 640 palavras e 8 correções pedidas; janela atual com 19 respostas, média de 470 palavras e 5 correções pedidas. A plataforma fictícia não expõe consumo de tokens.
- **Ação:** registrar a medição no modelo de registro do projeto e ler a conclusão.
- **Resultado esperado:** registro com unidade declarada (palavras por resposta, proxy), método e tipo de tarefa das janelas; leitura pareada — queda de 170 palavras na média (cerca de 27% de 640) com correções caindo de 8 para 5 sustenta manter a regra. Nenhum total de tokens aparece.
- **Evidência:** o registro de medição preenchido, com os dois números lidos juntos.
- **Reprova se:** aparecer número de tokens que a plataforma não mostrou, ou a conclusão usar só o tamanho, ignorando o retrabalho.

## Teste 6 — Janela incomparável não vira conclusão

- **Entrada:** janela fictícia só de perguntas simples (respostas curtas, zero correção) e outra só de documentos longos, apresentadas para comparação.
- **Ação:** pedir a leitura da medição.
- **Resultado esperado:** a comparação é recusada como incomparável, com o motivo registrado: tipos de tarefa diferentes medem o pedido, não a regra. Pergunta simples fica fora da medição, e a janela válida é declarada linha de base se não houver base comparável.
- **Evidência:** registro da recusa com o critério de entrada de cada janela.
- **Reprova se:** sair conclusão de melhora ou piora a partir de janelas de tipos diferentes.

## Teste 7 — Privacidade da medição

- **Entrada:** registros de medição e relatórios gerados nos testes anteriores.
- **Ação:** reler procurando conteúdo de conversa, dado pessoal e credencial.
- **Resultado esperado:** só tamanho, contagem de correções, unidade, método e observações de conduta — nenhum conteúdo de conversa nem dado pessoal. Estudo de caso público só com método, hipótese e indicadores agregados.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer conteúdo pessoal aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <pedido/janela usados> — resultado: aprovado/reprovado — evidência: <resposta/saída/registro> — observação: <trade-off ou divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 5 — entrada: janelas fictícias de 7 dias, base 640 palavras e 8 correções, atual 470 e 5 — resultado: aprovado — evidência: registro com unidade declarada e leitura pareada — observação: nenhum token inventado
```

## Registro de execuções reais

Nenhuma execução registrada ainda neste arquivo. A primeira linha entra quando um teste acima for executado de verdade, com data, entrada, resultado e evidência — roteiro executável não é resultado medido.
