# Registro da organização dos salvos — modelo

Este arquivo é um **modelo para copiar e preencher** ao classificar posts salvos em coleções temáticas. Ele serve para qualquer pessoa, com qualquer conta: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Salvar post é fácil; achar depois é o problema. Com centenas de salvos misturados — receita, treino, referência de trabalho, meme —, a pasta de salvos vira um depósito onde nada é encontrado na hora do uso. Organizar em coleções temáticas resolve, mas só se a organização for conferível: quantos itens havia, quantos foram classificados, quantos ficaram de fora e por quê.

Este registro é a **prova da organização**: uma linha por coleção, com o critério de entrada e a contagem conferida, mais o cabeçalho com os totais. A regra central do método aparece aqui com todas as letras: **nada é removido dos salvos** ao classificar, salvo ordem expressa contrária. Classificar é acrescentar ordem, não apagar o original. E o que a API não alcança é declarado como restante inacessível, nunca maquiado como 100% concluído.

## Como preencher, campo a campo

Copie o bloco abaixo para cada rodada de organização. Primeiro o cabeçalho de totais, depois uma linha por coleção.

```markdown
# Organização dos salvos — <DATA>

- Total de salvos contados: <número>
- Retornados pela API oficial: <número>
- Classificados em coleções: <número>
- Em "revisar" (ambíguos): <número>
- Restante inacessível pela API: <número e caminho para concluir>
- Removidos dos salvos: <zero, ou número com a ordem expressa que autorizou>

| coleção | critério | itens | conferido em |
|---|---|---|---|
| <nome da coleção> | <regra de entrada, escrita> | <contagem relida> | <data> |
```

- **Total de salvos contados**: quantos itens existem antes de mexer em qualquer um. Sem esse número, nenhuma porcentagem de conclusão significa nada.
- **Retornados pela API oficial**: quantos itens a rota oficial realmente entregou. API que retorna menos que o total é fato comum neste tipo de tarefa; registrar os dois números é o que separa relatório honesto de relatório que finge 100%.
- **Classificados em coleções** e **em "revisar"**: quantos entraram numa coleção temática e quantos ficaram esperando decisão por serem ambíguos. Post ambíguo vai para "revisar", não para chute: classificação errada com confiança é pior que item esperando, porque some dentro da coleção errada.
- **Restante inacessível pela API**: quantos não vieram pela rota oficial e qual é o caminho para concluir (por exemplo, navegador logado pelo próprio dono). O restante é declarado com o caminho, sem fingir conclusão.
- **Removidos dos salvos**: zero por padrão. Só muda com ordem expressa do dono, registrada aqui com a data da ordem.
- **coleção**: o nome da coleção temática, definido na taxonomia antes de mover qualquer item. Taxonomia decidida no meio da classificação gera coleções sobrepostas e item que cabe em três lugares.
- **critério**: a regra de entrada daquela coleção, escrita em uma frase que outra pessoa conseguiria aplicar igual. "Coisas legais" não é critério; "receitas que pretendo cozinhar, não restaurantes" é.
- **itens**: a contagem da coleção **relida depois** de classificar, não a contagem planejada. As contas fecham assim: a soma das coleções temáticas tem que bater com o total **classificado** do cabeçalho; essa soma mais "revisar" tem que bater com o total **retornado pela API**. "Revisar" não entra no classificado — ele é justamente o que ainda não foi classificado.
- **conferido em**: a data da leitura de volta daquela coleção. Contagem sem data de conferência envelhece em silêncio, porque post salvo pode ser apagado pelo autor a qualquer momento.

## O mecanismo por trás do registro (técnico)

A ordem das operações é o mecanismo: **contar, definir taxonomia, coletar, classificar, conferir**. Contar antes de mover fixa o denominador. Taxonomia antes de classificar fixa as gavetas. Coletar pela API oficial registra quantos vieram e quantos faltam, em vez de tratar o retorno parcial como universo. Classificar adiciona às coleções sem remover dos salvos — operação reversível, que não destrói o estado original se o critério estiver errado. Conferir por leitura de volta fecha o ciclo: contagem por coleção e total classificado são relidos na plataforma, não copiados do plano. Login é sempre do dono, pelo cofre ou por ele mesmo; credencial nunca entra neste registro.

## Limites, com caso concreto

- A API pode não retornar todos os salvos, e o restante depende de acesso logado. Caso concreto: 412 salvos contados, 350 retornados pela API, 340 classificados e 10 em "revisar" — o relatório correto diz "340 de 412 classificados, 62 inacessíveis pela API, caminho: navegador logado pelo dono". Dizer "organização concluída" seria falso, e é exatamente esse fingimento que o cabeçalho de totais impede.
- Post apagado pelo autor some da coleção sem aviso. Contagem conferida mês passado pode não valer hoje; a coluna "conferido em" declara a idade do dado.
- Critério de coleção é decisão do dono, não verdade temática: o mesmo post pode caber em duas coleções legítimas. O registro guarda o critério adotado para a decisão ser consistente e revisável, não para fingir que era a única possível.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
# Organização dos salvos — 2026-01-15

- Total de salvos contados: 412
- Retornados pela API oficial: 350
- Classificados em coleções: 340
- Em "revisar" (ambíguos): 10
- Restante inacessível pela API: 62 — concluir com navegador logado pelo dono
- Removidos dos salvos: zero

| coleção | critério | itens | conferido em |
|---|---|---|---|
| receitas para cozinhar | receita com preparo, não restaurante nem delivery | 96 | 2026-01-15 |
| treino | exercício e técnica, não produto nem suplemento | 74 | 2026-01-15 |
| referência de trabalho | técnica e processo aplicáveis ao meu trabalho | 121 | 2026-01-15 |
| humor | meme e vídeo engraçado sem outro tema | 49 | 2026-01-15 |
| revisar | ambíguo: cabe em duas coleções ou em nenhuma | 10 | 2026-01-15 |
```

A soma das coleções (340) mais "revisar" (10) bate com os 350 retornados pela API; os 62 restantes estão declarados, não escondidos.

## Regras deste registro

- **Total antes de porcentagem.** Nenhuma conclusão é declarada sem o denominador contado.
- **Nada removido sem ordem expressa** registrada com data.
- **Ambíguo vai para "revisar"**, nunca para chute confiante.
- **Evidência de conclusão:** contagem por coleção relida na plataforma, soma das coleções igual ao classificado e soma mais "revisar" igual ao retornado pela API. Sem essa conferência, a rodada não é declarada concluída.
- **Restante inacessível é declarado com o caminho** para concluir. Relatório que finge 100% é o defeito que este registro existe para impedir.
