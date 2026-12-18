# 011 — Eficiência de token e validação

Pergunta simples respondida com parede de texto gasta três coisas: token, tempo de leitura e atenção de quem perguntou. Do outro lado, carregar uma skill longa para resolver tarefa pequena gasta mais do que economiza. E cortar resposta sem critério gera correção — e resposta curta que gera três correções custa mais que a completa de primeira.

Este projeto é um estudo de caso reproduzível de **como gastar menos token com um agente sem perder qualidade**, em duas camadas: uma regra permanente enxuta, que vale sempre sem ninguém precisar repetir, e uma skill curta que só entra em tarefa média ou grande, onde as regras de validação pagam o próprio custo. Serve para quem usa agente todo dia e quer eficiência medida — tamanho de resposta junto com retrabalho — em vez de economia declarada sem número.

- Categoria: método / medição
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta, com estudo de caso e metodologia de medição próprios

## Como usar

1. Grave a regra permanente enxuta nas instruções do seu agente: responder enxuto por padrão, resultado primeiro, profundidade só quando a tarefa exige ou você pede.
2. Baixe [`SKILL.md`](SKILL.md) e copie para a pasta de skills do seu agente. Ela só deve ser lida em tarefa média ou grande — múltiplas frentes, delegação, código, automação, documento longo. Em pergunta simples, ler a skill é o desperdício que ela existe para evitar.
3. Responda à entrevista de adaptação da skill: limite ou custo de tokens e se o consumo real é visível, o que conta como tarefa média/grande no seu uso, onde a regra permanente fica gravada, como você mede retrabalho, quais tarefas nunca podem ser enxutadas.
4. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`.
5. Meça antes e depois com [`MEDICAO.md`](MEDICAO.md) e registre no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md): tamanho médio de resposta e correções pedidas, em janelas comparáveis.
6. Código só entra na entrega se provar resultado: rodar, mostrar saída ou código de saída, comparar antes e depois. Sem prova, descarta.

Token exato nem sempre é visível ao usuário. Quando não é, mede-se por proxy declarado — palavras por resposta, por exemplo — e nunca se inventa o número de tokens.

## Exemplo de uso completo (fictício)

Valores abaixo são ilustrativos, para mostrar a medição funcionando; não são dados de ninguém.

**Entrada.** Uma pessoa fictícia percebe respostas longas demais nas tarefas de trabalho e adota as duas camadas: regra enxuta permanente e skill só para tarefa média/grande.

**O que acontece.** Um pedido simples — "que dia cai o vencimento da fatura?" — é respondido direto em uma frase, sem ler a skill. Um pedido médio/grande — "revise o relatório mensal, corrija as somas e gere a versão final" — carrega a skill: resultado primeiro ("3 somas corrigidas, versão final gerada"), código de conferência rodado com saída mostrada (somas antes 1.240, depois 1.215, diferença explicada item a item), leitura de volta do arquivo final e relatório curto em feito, evidência e pendência, sem recontar o pedido.

A medição de 7 dias de tarefas médias/grandes fica assim: linha de base com 18 respostas, média de 500 palavras e 6 correções pedidas; janela atual com 21 respostas, média de 380 palavras e 3 correções. A queda é de 120 palavras na média, 24% de 500, com correções caindo de 6 para 3. Os dois números juntos sustentam manter a regra. Uma resposta longa foi mantida integral porque o critério de pronto exigia conferência item a item — trade-off declarado no registro, não escondido.

**Resultado entregue.** Respostas mais curtas sem gerar mais correção, naquela janela e naquele tipo de tarefa. O exemplo não prova economia exata de tokens: a unidade medida foi palavra, declarada como proxy.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a skill curta de tarefa média/grande: classificação, validação, código com prova e medição pareada.
- [`ESTUDO_DE_CASO.md`](ESTUDO_DE_CASO.md) — o caso que originou o método, com o problema e a hipótese.
- [`MEDICAO.md`](MEDICAO.md) — como medir antes/depois: janela comparável, tamanho e retrabalho juntos.
- [`ANALISE/ESTIMATIVA_ECONOMIA.md`](ANALISE/ESTIMATIVA_ECONOMIA.md) — estimativa de economia por proxy declarado, sem inventar token medido.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — metodologia da análise e dos números do projeto.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo de aplicar as duas camadas no dia a dia.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — regra permanente, critério de tarefa, unidade e janela de medição comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do registro de medição, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada janela de medição, item a item.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: janela incomparável, média que esconde distribuição.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — medição registra tamanho e contagem, não conteúdo de conversa.

## Como funciona por dentro

O mecanismo é **métrica pareada com validação condicional**. Tamanho de resposta sozinho é métrica fácil de otimizar do jeito errado: cortar o essencial encurta a resposta e gera correção. Por isso tamanho anda pareado com retrabalho — eficiência real derruba os dois, ou derruba o tamanho sem subir o retrabalho. A condicionalidade é a outra metade: o custo de carregar a skill só se paga quando a tarefa é grande o bastante para as regras de validação evitarem retrabalho maior que esse custo. Dentro da tarefa, resultado vem primeiro, contexto já em memória não é relido sem necessidade, e declarar "pronto" exige evidência — leitura de volta, teste executado ou contagem conferida na fonte. Sem evidência, declara-se "não verificado", porque economizar pulando validação é o retrabalho de amanhã com juros.

## Limites principais

- **Economia nunca vence qualidade, segurança ou correção.** Se enxutar prejudicar qualquer um dos três, a profundidade é mantida e o trade-off é declarado em uma linha.
- **Janela incomparável invalida a conclusão.** Caso concreto: semana de perguntas simples tem respostas curtas e zero correção mesmo sem regra nenhuma; comparar com semana de tarefas grandes e concluir que "a regra piorou" é erro de desenho. A janela declara o tipo de tarefa que entrou.
- **Média esconde distribuição.** Uma resposta gigante e legítima, como um documento longo pedido, puxa a média; a observação registra o caso em vez de deixar a média falar sozinha.
- **Sem consumo visível, "economia de X tokens" é invenção.** O honesto é o proxy com método declarado.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

O método está implantado quando: a regra permanente está gravada e confirmada; pergunta simples é respondida sem ler a skill; a primeira janela de medição está registrada com linha de base, tamanho e retrabalho medidos do mesmo jeito — ou declarada como linha de base, sem fingir comparação; código entregue traz saída e antes/depois. A evidência é o registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com os dois números lidos juntos.

## Privacidade

Medição guarda tamanho de resposta e contagem de correções, nunca o conteúdo das conversas. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
