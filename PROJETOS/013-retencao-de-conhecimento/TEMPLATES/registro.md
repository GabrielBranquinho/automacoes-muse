# Registro de item de retenção de conhecimento — modelo

Este arquivo é um **modelo para copiar e preencher** a cada conteúdo valioso que você quer realmente lembrar. Ele serve para qualquer pessoa, com qualquer fonte: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Salvar link não é aprender. O conteúdo salvo acumula, nunca volta, e a ideia central se perde no meio de centenas de itens. Sem recuperação ativa, a pasta de salvos vira cemitério de boas intenções: tudo guardado, nada lembrado.

Este registro transforma cada item valioso num **cartão de memória mínimo**: uma ideia central, uma pergunta cuja resposta é essa ideia, o tema e a fonte. A revisão espaçada traz o cartão de volta no momento certo, e você responde de memória antes de reler — porque recuperar é o mecanismo que fixa; reler é só conferência. A síntese semanal conecta as ideias do mesmo tema, em vez de repetir cartões isolados para sempre.

Nem tudo entra aqui. Lista e referência — livros para ler, filmes, passo a passo guardado para consultar quando precisar — vão para uma coleção clicável separada, sem vencimento. São consulta, não memorização; misturar os dois enche a fila de revisão de item que não precisa ser lembrado e mata o sistema pelo peso.

## Como preencher, campo a campo

Copie o bloco abaixo para cada item que deve ser lembrado.

```markdown
# Item de retenção — <TEMA>

- Ideia central: <uma ideia, em uma ou duas frases>
- Pergunta de recuperação: <pergunta cuja resposta é a ideia central>
- Tema: <tema para agrupar na síntese semanal>
- Fonte: <link/origem exata do conteúdo>
- Lembrar quando (opcional): <contexto de uso em que o item deve ressurgir>
- Revisões: <data — respondeu de memória? sim / parcial / não>
```

- **Ideia central**: uma ideia só, nas suas palavras. Se o conteúdo tem duas ideias que valem lembrar, são dois itens — cartão com duas ideias não tem pergunta de recuperação limpa, e a revisão vira releitura disfarçada. Não é resumo do conteúdo inteiro: é o ponto que, se você lembrar dele, o resto se reconstrói.
- **Pergunta de recuperação**: a pergunta cuja resposta é a ideia central, formulada para ser respondida de memória, sem olhar. Pergunta boa aponta para a ideia sem entregá-la: "por que X acontece?" em vez de "X acontece por causa de Y, certo?". Na revisão, a pergunta vem antes da resposta, sempre.
- **Tema**: o agrupamento que alimenta a síntese semanal. Tema bem escolhido conecta o item a outros do mesmo assunto; tema genérico demais ("geral", "interessante") isola o cartão e a síntese não acontece.
- **Fonte**: o link ou a origem exata do conteúdo. Ideia sem fonte não entra como fato: se a ideia for contestada depois, é a fonte que permite conferir o que o conteúdo realmente dizia. Transcrição de vídeo só entra com rota verificável — nunca inventar conteúdo da fonte para preencher o cartão.
- **Lembrar quando (opcional)**: o gatilho prático — o contexto de uso em que este item deve ressurgir, além da revisão espaçada. Exemplo: um passo a passo guardado para o dia em que um problema específico aparecer. Item com gatilho é referência com hora marcada; ele pode viver na coleção de referências e ressurgir pelo contexto, sem ocupar a fila de memorização.
- **Revisões**: o registro de cada revisão, com data e resultado honesto — respondeu de memória, parcial ou não respondeu. É esse histórico que mostra se o espaçamento está funcionando para você, em vez de presumir que revisar é o mesmo que reter.

## O mecanismo por trás do registro (técnico)

O mecanismo é **recuperação ativa com espaçamento**. Tentar lembrar antes de reler fortalece a memória muito mais que reler com a resposta visível, porque o esforço de recuperação é o sinal que o cérebro usa para consolidar. Espaçar as revisões — intervalos crescentes conforme você acerta — coloca cada recuperação perto do ponto de esquecimento, onde ela rende mais. A separação entre retenção ativa e referência é a trava de desenho que mantém a fila leve: só o que deve ser lembrado de cabeça entra na fila espaçada; o resto é consulta clicável sem vencimento. A síntese semanal fecha o ciclo conectando temas, porque ideia conectada a outras é lembrada por vários caminhos, e cartão isolado só tem um.

## Limites, com caso concreto

- O sistema garante **oportunidade de recuperação**, não aprendizado. Caso concreto: cartão revisado dez vezes sempre com a resposta visível (releitura) pode continuar não lembrado na hora do uso — o registro de revisões mostra "respondeu de memória: não" repetido, e é esse dado que manda reformular a pergunta ou quebrar a ideia em duas, em vez de só revisar mais.
- Não transformar em obrigação diária pesada: fila vencida aparece, não pune. Sistema de retenção que vira dívida gera abandono, e sistema abandonado retém zero.
- Ideia extraída errada da fonte é fixada errada com eficiência. Por isso a fonte fica registrada e a ideia é escrita nas suas palavras a partir dela — conferir a fonte antes de o cartão entrar na fila é mais barato que desaprender depois.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
# Item de retenção — coordenação de agentes

- Ideia central: conferência de regra fixa (contar, comparar, conferir número contra a fonte) deve ser feita por script; o agente entra só quando há novidade, divergência ou falha — porque script parado custa zero e não "acha" que conferiu.
- Pergunta de recuperação: numa automação de monitoramento, o que fica com o script e o que fica com o agente, e por quê?
- Tema: automações e agentes
- Fonte: <link do conteúdo de onde a ideia foi extraída>
- Lembrar quando: ao desenhar qualquer monitoramento novo
- Revisões: 2026-01-16 — parcial (lembrou a divisão, esqueceu o porquê do custo zero)
```

E um exemplo do que **não** entra aqui: uma lista de livros recomendados vai para a coleção de referências, sem pergunta de recuperação e sem vencimento — consultar a lista quando quiser ler é o uso certo dela.

## Regras deste registro

- **Uma ideia por item.** Duas ideias, dois itens.
- **Pergunta antes da resposta**, em toda revisão. Reler primeiro anula o mecanismo.
- **Fonte sempre registrada.** Sem fonte, a ideia não entra como fato.
- **Evidência de retenção:** o histórico de revisões com resposta de memória registrada. Cartão sem revisão respondida é oportunidade criada, não aprendizado comprovado.
- **Referência fora da fila.** Lista e passo a passo são consulta; só o que deve ser lembrado entra na revisão espaçada.
