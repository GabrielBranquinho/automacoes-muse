# Registro de uso de ferramenta complementar — modelo

Este arquivo é um **modelo para copiar e preencher** a cada pedido atendido por uma das ferramentas complementares. Ele serve para qualquer pessoa que mantenha um conjunto de skills avulsas: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Skill avulsa espalhada não é encontrada na hora do uso, duplica regra de qualidade em cada arquivo e ninguém sabe qual ferramenta resolve o quê. Criar um projeto para cada skill pequena infla o repositório sem ganho; deixar tudo solto perde o fio.

A solução deste projeto é um **agregador com skill roteadora**: um lugar só que descreve quando usar cada ferramenta, mantém as regras comuns num lugar só e guarda cada skill individual em arquivo próprio baixável. Este registro é a prova de cada uso: qual foi o pedido, qual ferramenta a roteadora escolheu e por quê, e como o resultado foi conferido. Sem ele, "usei a ferramenta certa" é impressão; com ele, a escolha fica auditável e a próxima escolha parecida fica mais fácil.

## Como preencher, campo a campo

Copie o bloco abaixo para cada pedido atendido.

```markdown
# Registro de uso — <DATA>

- Pedido: <o que foi pedido, em uma frase, e o tipo de saída esperada>
- Ferramenta escolhida e por quê: <ferramenta; por que ela, e não outra>
- Skill carregada: <arquivo da skill individual usado>
- Combinação (se houve): <segunda ferramenta e a lacuna que ela cobriu, ou "nenhuma">
- Anunciada antes de começar: <sim/não>
- Conferência do resultado: <o que foi conferido no artefato final e como>
- Publicação: <não publicado / publicado com aprovação específica do item exato>
- Estado entregue: <pronto / parcial, com o que falta declarado>
```

- **Pedido**: o que foi pedido e, principalmente, o **tipo de saída** esperada — imagem, vídeo animado, conto narrado, página testada, fluxo automatizado. É o tipo de saída que a roteadora usa para escolher; pedido sem tipo de saída claro é o que gera ferramenta errada.
- **Ferramenta escolhida e por quê**: a ferramenta e a razão da escolha, incluindo por que não a alternativa óbvia. Uma ferramenta por saída é a regra; o porquê registrado é o que permite discordar da escolha depois e melhorar a roteadora.
- **Skill carregada**: o arquivo da skill individual daquela ferramenta. A roteadora carrega só a skill da ferramenta escolhida — carregar todas gastaria contexto e misturaria regras. O detalhe de cada ferramenta vive na skill dela; o agregador não aprofunda cada uma.
- **Combinação (se houve)**: combinar ferramentas só quando uma limita e a outra cobre a lacuna — por exemplo, motion para a animação e outra ferramenta para a legenda que a primeira não faz bem. Combinação sem lacuna nomeada é complexidade gratuita.
- **Anunciada antes de começar**: a ferramenta é anunciada ao usuário antes de rodar, para ele saber o que está executando no ambiente dele. Ferramenta local ou isolada quando a skill pede; nenhuma credencial sem aprovação.
- **Conferência do resultado**: o artefato final conferido — frames do vídeo, página renderizada, fluxo executado — nunca só o código que o gerou. Código certo com render errado é entrega errada, e só a conferência do artefato separa os dois.
- **Publicação**: nada é publicado sem aprovação específica do item exato. O registro guarda se publicou e com qual aprovação; "não publicado" é estado normal e frequente.
- **Estado entregue**: pronto, ou parcial com o que falta declarado. Entrega parcial declarada vale mais que entrega "pronta" com lacuna escondida.

## O mecanismo por trás do registro (técnico)

O mecanismo é **roteamento por tipo de saída com regras comuns centralizadas**. A roteadora identifica a ferramenta pelo tipo de saída do pedido, carrega só a skill daquela ferramenta e aplica as regras comuns a todas: anunciar a ferramenta, conferir o artefato final, não publicar sem aprovação. Regra comum num lugar só significa que corrigir a regra corrige todas as ferramentas de uma vez — duplicada em cada skill, a correção precisaria ser repetida e alguma cópia ficaria velha. O critério de fronteira do agregador também é mecânico: skill nova entra aqui se for complementar; vira projeto próprio se ganhar operação e métrica próprias, porque aí ela deixou de ser avulsa.

## Limites, com caso concreto

- O agregador não aprofunda cada ferramenta: a skill individual continua sendo a fonte do detalhe. Caso concreto: registro de uso bem preenchido não compensa skill individual rasa — se a ferramenta de vídeo não declara resolução, ritmo e QA próprios, o defeito é da skill dela, e este registro só o torna visível.
- Ferramenta instalada localmente pode não existir no ambiente de quem reproduz. Cada skill declara o que precisa, e o registro de uso declara o que foi usado — quem reproduzir em outro ambiente sabe o que instalar ou substituir.
- Roteadora escolhe por tipo de saída; pedido com saída ambígua ("faz um negócio bonito aí") pode cair na ferramenta errada. O campo "por quê" existe para essa escolha ser revisável, e pedido ambíguo deve ser esclarecido antes, não roteado no chute.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
# Registro de uso — 2026-01-15

- Pedido: infográfico animado vertical explicando um processo em 4 etapas; saída: vídeo 9:16
- Ferramenta escolhida e por quê: infográfico animado — a saída é diagrama em movimento; design visual faria peça estática, e o pedido exige as etapas aparecendo em sequência
- Skill carregada: arquivo da skill de infográfico animado
- Combinação (se houve): nenhuma
- Anunciada antes de começar: sim
- Conferência do resultado: frames conferidos no início, meio e fim; texto legível em tela de celular; última etapa visível por tempo suficiente para ler
- Publicação: não publicado; aguardando aprovação do item exato
- Estado entregue: pronto para aprovação
```

## Regras deste registro

- **Uma ferramenta por saída**; combinação só com lacuna nomeada.
- **Ferramenta anunciada antes de começar**, sempre.
- **Conferir o artefato final**, nunca só o código.
- **Evidência de conclusão:** artefato final conferido (frames, página, fluxo) e conferência registrada neste arquivo. Entrega sem essa conferência não é declarada pronta.
- **Nada publicado sem aprovação específica** do item exato, registrada aqui.
