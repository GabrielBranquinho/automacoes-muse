# Pronto quando — Eficiência de token e validação

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** do método que economiza token sem cortar qualidade: uma regra permanente enxuta (responder direto, resultado primeiro) e uma skill condicional, lida só em tarefa média/grande, onde as regras de validação pagam o próprio custo de leitura. Cada item só pode ser marcado com evidência observada — regra gravada e relida, pergunta simples respondida sem carregar a skill, código entregue com saída mostrada, medição registrada. Item marcado por impressão ("acho que ficou mais enxuto") não fecha a instalação: economia sem medição pareada com retrabalho é só resposta mais curta, e resposta curta que gera correção custa mais que a completa de primeira.

Use assim: copie a lista para o registro da sua instalação, marque item a item conforme a evidência aparece e anote ao lado onde ela está (arquivo de instruções, registro de medição, saída de código). Item que não puder ser marcado não é pulado: o motivo exato fica registrado e vira a próxima tarefa. O fluxo completo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes detalhados em [`../TESTES.md`](../TESTES.md).

## A lista

### Regra e classificação (antes de medir qualquer coisa)

- [ ] **Regra permanente enxuta gravada nas instruções do agente e confirmada pelo dono.**
  Evidência: a regra ("responder enxuto por padrão; resultado primeiro; profundidade só quando a tarefa exige ou é pedida") lida de volta no arquivo ou campo onde foi gravada. Reprova se: a regra existir só na conversa atual — conversa nova não a carrega, e o método inteiro depende de ela valer sempre sem ninguém repetir.
- [ ] **Critério de tarefa média/grande escrito, com exemplos do seu uso.**
  Evidência: critério registrado (por exemplo: múltiplas frentes, delegação, código, automação, documento longo) e pelo menos um exemplo de cada lado da fronteira. Reprova se: a classificação for decidida no sentimento a cada pedido, porque aí a skill é lida em tarefa pequena — o desperdício que ela existe para evitar.
- [ ] **Tarefas que nunca podem ser enxutadas listadas.**
  Evidência: lista explícita do que mantém profundidade mesmo custando mais (por exemplo: conferência item a item, decisão com dinheiro, texto que o dono assina). Reprova se: a economia puder cortar validação, segurança ou qualidade sem declaração — qualidade vence, e o trade-off é declarado em uma linha na entrega.
- [ ] **Unidade de medição declarada: token observável ou proxy nomeado.**
  Evidência: registro dizendo se o consumo real é visível na plataforma ou se a medição usa proxy (palavras por resposta, acordadas de rotina, bytes de contexto fixo). Reprova se: qualquer número de "tokens economizados" aparecer sem consumo observável — token que a plataforma não expõe não se inventa.

### Conduta na prática

- [ ] **Pergunta simples respondida direto e enxuta, sem ler a skill.**
  Evidência: pelo menos uma pergunta simples real respondida em poucas linhas, sem carregamento da skill nem parede de texto. Reprova se: pergunta simples disparar leitura de skill, relatório ou contexto repetido — é o defeito original que o método corrige.
- [ ] **Tarefa média/grande executada com a skill, resultado primeiro.**
  Evidência: entrega que abre pelo resultado, sem recontar o pedido nem repetir o que o dono já sabe, com relatório curto em feito / evidência / pendência. Reprova se: o relatório for parede de texto que gasta a leitura que o método economizou na execução.
- [ ] **Contexto já em memória não relido sem necessidade.**
  Evidência: execução em que só o trecho que faltava foi buscado, em vez do arquivo ou histórico inteiro. Reprova se: cada turno reler tudo — releitura integral é custo fixo disfarçado de cuidado.
- [ ] **Código entregue só com prova de resultado: saída ou exit code e antes/depois.**
  Evidência: comando rodado, saída mostrada e comparação antes/depois na entrega; código que não provou ganho, descartado e contado como descartado. Reprova se: código for entregue "porque parece certo", sem execução — validação cortada em nome de economia é o erro que o método proíbe.

### Medição e fechamento

- [ ] **Linha de base registrada antes da comparação, com tipo de tarefa declarado.**
  Evidência: janela de base com número de respostas, tamanho médio e correções pedidas, declarando que tipo de tarefa entrou (pergunta simples fica fora da medição de tarefas médias/grandes). Reprova se: a base for reconstruída de memória depois de ver o resultado — base escolhida depois maquia qualquer conclusão.
- [ ] **Tamanho e retrabalho medidos juntos, na mesma janela comparável.**
  Evidência: janela atual com os dois números lado a lado — tamanho médio e correções pedidas — em tarefas do mesmo tipo da base. Reprova se: só o tamanho cair no relatório; tamanho menor com correção subindo é economia falsa.
- [ ] **Divergências e não verificáveis declarados, sem virar "economizou".**
  Evidência: janela incomparável, resposta gigante legítima que puxou a média e trade-off mantido aparecem registrados com o caso nomeado. Reprova se: média falar sozinha escondendo a distribuição, ou janela de perguntas simples ser comparada com janela de tarefas grandes.
- [ ] **Nenhum conteúdo de conversa guardado na medição; só tamanho e contagem.**
  Evidência: registro de medição com números e datas, sem texto das conversas nem dado pessoal desnecessário. Reprova se: medir economia virar desculpa para arquivar conteúdo que ninguém pediu para guardar.

## Exemplo preenchido (fictício)

Pessoa, tarefas e números inventados para mostrar a lista fechada com evidência; não são dados de ninguém.

- [x] Regra permanente gravada no arquivo de instruções e relida de volta; dono confirmou o texto exato.
- [x] Critério escrito: média/grande é relatório, código, documento longo ou mais de uma frente; pergunta de fato único é pequena.
- [x] Nunca enxutar: conferência de somas do relatório mensal e texto que sai com assinatura da pessoa fictícia.
- [x] Unidade declarada: palavras por resposta (proxy), porque o consumo de token não é visível na plataforma do exemplo.
- [x] Pergunta simples ("que dia cai o vencimento?") respondida em uma frase, sem ler a skill.
- [x] Relatório mensal revisado com a skill: resultado primeiro ("3 somas corrigidas"), relatório em feito / evidência / pendência.
- [x] Só o trecho das somas foi relido; o relatório inteiro não voltou ao contexto.
- [x] Código de conferência rodado com saída mostrada: somas antes 1.240, depois 1.215, diferença explicada item a item; 1 código sem prova foi descartado e contado.
- [x] Linha de base: 20 respostas de tarefas médias/grandes, média de 460 palavras, 5 correções pedidas.
- [x] Janela atual comparável: 22 respostas do mesmo tipo, média de 350 palavras, 3 correções. Queda de 110 palavras na média (110 de 460, cerca de 24%) com correções caindo de 5 para 3 — os dois números juntos sustentam manter a regra.
- [x] Uma resposta longa mantida integral por conferência item a item, registrada como trade-off declarado, não escondida na média.
- [x] Registro só com tamanhos, contagens e datas; nenhum texto de conversa arquivado.

## O que esta lista não prova

Lista fechada prova que a instalação passou pelos portões na data da conferência; não prova economia de tokens exata quando a unidade é proxy — palavra menor não é token contado, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Também não prova que a regra continuará valendo: janela nova com correções subindo manda afrouxar a regra e registrar, não apertar mais para o número de tamanho melhorar. Mudança de critério (o que conta como tarefa média/grande, o que nunca enxuta) reabre os itens afetados: confira de novo antes de confiar de novo.
