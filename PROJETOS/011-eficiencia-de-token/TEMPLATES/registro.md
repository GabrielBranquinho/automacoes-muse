# Registro de medição de eficiência de token — modelo

Este arquivo é um **modelo para copiar e preencher** a cada janela de medição da regra de eficiência. Ele serve para qualquer pessoa que use um agente de IA com limite ou custo de tokens: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Responder enxuto economiza token, mas economia sem medição é impressão: a resposta ficou curta porque foi eficiente ou porque ficou rasa e o usuário teve que pedir correção? Resposta curta que gera três correções custa mais que resposta completa de primeira.

Este registro é a **medição antes/depois da regra de eficiência**: numa janela definida, quanto as respostas ocuparam e quantas correções o usuário precisou pedir. Os dois números juntos dizem se a economia é real. Tamanho caindo com retrabalho estável ou caindo é eficiência; tamanho caindo com retrabalho subindo é só resposta pior mais barata — e a regra manda qualidade vencer, com o trade-off declarado.

A regra que está sendo medida, em uma frase: responder enxuto por padrão, resultado primeiro, profundidade só quando a tarefa exige ou o usuário pede — e nunca aplicar a skill de eficiência em pergunta simples, onde vale só responder direto, sem ler skill nenhuma.

## Como preencher, campo a campo

Copie o bloco abaixo para cada janela de medição (por exemplo, uma semana, ou um conjunto fechado de tarefas comparáveis).

```markdown
# Medição de eficiência — <JANELA>

- Janela: <período ou conjunto de tarefas, e quantas respostas entraram>
- Linha de base (antes da regra): <tamanho médio e correções, medidos do mesmo jeito>
- Tamanho médio de resposta: <número medido e como foi medido>
- Correções pedidas (retrabalho): <número de vezes que o usuário corrigiu ou pediu refazer>
- Código entregue que provou resultado: <quantos, com saída/exit code mostrado>
- Código descartado por não provar ganho: <quantos>
- Trade-off declarado: <onde a economia foi sacrificada pela qualidade, ou "nenhum">
- Observação: <o que a janela ensinou; manter, ajustar ou aposentar a regra>
```

- **Janela**: o período ou conjunto de tarefas medido, e quantas respostas entraram. Janela sem tamanho de amostra não permite comparar com a próxima: média de 3 respostas e média de 80 não têm o mesmo peso.
- **Linha de base**: o antes, medido do mesmo jeito que o depois. Comparar medição nova com lembrança antiga é o erro que este campo impede. Sem linha de base, a primeira janela vira a linha de base — declarada como tal, sem fingir comparação.
- **Tamanho médio de resposta**: número medido (tokens, palavras ou caracteres — declare a unidade e o método) e nunca estimado de olho. O que se compara é a tendência entre janelas medidas igual, não o valor absoluto isolado.
- **Correções pedidas (retrabalho)**: quantas vezes o usuário corrigiu, pediu para refazer ou apontou que faltou algo. É o contrapeso do tamanho: eficiência de verdade derruba os dois ou derruba o tamanho sem subir o retrabalho.
- **Código que provou resultado** versus **código descartado**: código só entra na entrega se trouxer resultado real — rodar, mostrar saída ou exit code, comparar antes/depois. Código que não prova ganho é descartado, não entregue; registrar os descartes mostra que a regra está filtrando, não só encurtando texto.
- **Trade-off declarado**: onde a economia foi sacrificada porque atrapalharia qualidade, segurança ou os sistemas do usuário. Qualidade vence sempre; a declaração em uma linha é o que separa decisão consciente de descuido.
- **Observação**: a leitura da janela e a decisão — manter, ajustar ou aposentar a regra. Medição sem decisão é só arquivo.

## O mecanismo por trás do registro (técnico)

O desenho é **métrica pareada com validação**. Tamanho sozinho é métrica fácil de otimizar do jeito errado (cortar o essencial); pareado com retrabalho, o corte errado aparece como correção pedida. A validação antes de declarar pronto — leitura de volta, teste executado, contagem conferida — é parte da eficiência, não custo extra: declarar pronto sem validar gera o retrabalho que a medição conta. Não reler arquivo ou contexto já em memória sem necessidade, buscando só o trecho que falta, é a outra metade da economia: token gasto relendo o que já se sabe não aparece no tamanho da resposta, mas aparece no custo da tarefa. Relatório curto no formato feito/evidência/pendência fecha o ciclo sem parede de texto.

## Limites, com caso concreto

- A medição compara janelas do mesmo tipo de tarefa. Caso concreto: semana de perguntas simples terá respostas curtas e zero correção mesmo sem regra nenhuma; comparar com semana de tarefas grandes e concluir que "a regra piorou" é erro de desenho, não dado. Janela declara o tipo de tarefa que entrou.
- Tamanho médio esconde distribuição: uma resposta gigante e legítima (documento longo pedido) puxa a média. Quando isso acontecer, a observação registra o caso em vez de deixar a média falar sozinha.
- Economia nunca vence qualidade, segurança ou os sistemas do usuário. Se a janela mostrar retrabalho subindo, a decisão correta é afrouxar a regra e registrar — não apertar mais para o número de tamanho melhorar.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
# Medição de eficiência — semana de 2026-01-12 a 2026-01-18, tarefas médias/grandes

- Janela: 7 dias, 23 respostas em tarefas médias/grandes (perguntas simples fora da medição)
- Linha de base (antes da regra): janela anterior equivalente, 20 respostas em tarefas médias/grandes, tamanho médio de 420 palavras por resposta e 5 correções pedidas, medidos do mesmo jeito
- Tamanho médio de resposta: 310 palavras por resposta nesta janela, contra 420 na linha de base (contagem de palavras por resposta, método idêntico nas duas janelas; números ilustrativos)
- Correções pedidas (retrabalho): 2 nesta janela, contra 5 na linha de base (números ilustrativos)
- Código entregue que provou resultado: 4, todos com saída mostrada e antes/depois comparado
- Código descartado por não provar ganho: 1, descartado sem entregar
- Trade-off declarado: uma resposta longa mantida integral porque o critério de pronto exigia item a item
- Observação: o tamanho médio caiu de 420 para 310 palavras (queda de 110 palavras, cerca de 26%) e as correções caíram de 5 para 2 no mesmo período; os dois números juntos sustentam manter a regra e repetir a medição na próxima janela
```

## Regras deste registro

- **Número só medido, método declarado.** Sem medição, escreva "não medido" — nunca complete com o valor plausível.
- **Tamanho e retrabalho andam juntos.** Nenhuma janela é lida por um número só.
- **Pergunta simples não entra na medição** nem dispara a skill: responder enxuto direto é o comportamento, não um experimento.
- **Qualidade vence a economia**, e o trade-off é declarado em uma linha quando acontece.
