# Registro de triagem de vagas — modelo

Este arquivo é um **modelo para copiar e preencher** a cada vaga analisada na triagem. Ele serve para qualquer pessoa, em qualquer área: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Triagem de vagas é o trabalho de olhar anúncios em vários portais, ler cada um por completo e decidir, com critério fixo, onde vale se candidatar. Sem registro, esse trabalho some: a mesma vaga aparece em dois portais e é contada duas vezes, uma candidatura é feita sem lembrar qual currículo foi usado, e ninguém sabe por que uma vaga foi descartada.

Este registro é o **livro-caixa da triagem** (o ledger): uma linha por vaga analisada, com o que o anúncio dizia, como cada requisito foi conferido, qual foi a decisão e o motivo. Com ele, dá para responder a qualquer momento "quantas candidaturas estão aguardando retorno?", "por que não me candidatei àquela vaga?" e "o que mudou desde a última checagem?" — com dado, não com impressão.

Preencha uma linha por vaga, inclusive as descartadas e as bloqueadas. Vaga descartada sem motivo registrado volta a ser analisada na checagem seguinte, gastando o mesmo tempo de novo.

## Como preencher, campo a campo

Copie a tabela abaixo e acrescente uma linha por vaga. Abaixo dela, a explicação de cada coluna.

```markdown
| data | fonte | id do anúncio | empresa | função | local | salário informado | requisitos conferidos | nota (prioridade) | decisão | motivo | currículo | etapa | evidência |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| <AAAA-MM-DD> | <portal ou empresa/comunidade de talentos> | <id ou link> | <empresa> | <função> | <cidade/bairro> | <valor ou "não informado"> | <requisito: atende/não/não informado, um a um> | <0–100 ou "—"> | <candidatado / descartado / segurado / bloqueado> | <motivo curto e verificável> | <versão usada ou "—"> | <etapa atual> | <leitura de volta, confirmação, link> |
```

- **data**: o dia em que a vaga foi analisada (não o dia em que o anúncio foi publicado). É o que permite separar "novo nesta checagem" de "já visto".
- **fonte** e **id do anúncio**: onde a vaga foi encontrada — portal ou empresa/comunidade de talentos onde a pessoa é cadastrada — e o identificador dela naquela fonte. Na comunidade de talentos, anote também que a vaga chegou por alerta e que a decisão saiu do anúncio completo no site externo de carreiras, nunca do resumo do e-mail. Junto com empresa + função + local, o id é a chave de deduplicação: a mesma vaga em duas fontes é uma vaga só, com todas as origens anotadas, e o registro mostra em qual fonte a candidatura foi feita.
- **empresa, função, local**: copiados do anúncio, sem embelezar. Empresa confidencial sem detalhe verificável não é inventada: fica "confidencial" e a vaga fica segurada como "a verificar".
- **salário informado**: o valor exatamente como o anúncio declara, ou "não informado". Nunca estime salário a partir de vagas parecidas: o portão salarial só pode decidir sobre dado que existe. Se a sua regra é "não informado não bloqueia", isso fica visível aqui.
- **requisitos conferidos**: cada requisito obrigatório do anúncio, um a um, com **atende / não atende / não informado**, conferido contra a sua ficha factual (formação, credenciais e experiência reais — separando o que você executou do que só observou). Requisito apenas desejável é anotado como desejável e não bloqueia.
- **nota (prioridade)**: se você usa nota de 0 a 100, ela é só ordem de leitura. Nota alta com requisito obrigatório não atendido continua descartada: quem manda é o portão, não a nota. A nota só é calculada depois da leitura completa do anúncio; nota sem leitura completa induz a erro.
- **decisão**: candidatado, descartado, segurado (falta dado ou resposta sua) ou bloqueado (paywall, teste pago, login expirado, limite de taxa). Bloqueado não é descartado: é vaga que não pôde ser concluída, com o motivo exato.
- **motivo**: a razão curta e verificável da decisão — o portão que reprovou, o campo de formulário que virou pergunta, o bloqueio encontrado. "Não gostei" não é motivo registrável; "exige diploma que não tenho" é.
- **currículo**: a versão enviada naquela candidatura. Antes de candidatar por portal que usa currículo cadastrado, o cadastro é verificado; se foi atualizado, isso também se anota aqui ou no histórico de versões.
- **etapa**: onde o processo está agora (aguardando retorno, etapa liberada com prazo, entrevista marcada com data/hora, reprovado, encerrado). Mudança de etapa atualiza esta coluna na mesma linha — não cria linha nova, para a contagem de candidaturas não inflar. O mesmo evento visto no portal e no e-mail é um evento só.
- **evidência**: como a conclusão foi conferida — leitura de volta da candidatura no portal, confirmação exibida, link. "Enviei" sem leitura de volta é impressão, não evidência.

## O mecanismo por trás do registro (técnico)

O registro funciona porque três regras mecânicas o sustentam. **Deduplicação antes de somar**: toda contagem (vagas novas, candidaturas aguardando) sai das linhas já deduplicadas por id e por título+empresa+local; somar antes de deduplicar é o erro clássico que infla total. **Portões binários antes da nota**: função alinhada, requisitos obrigatórios, salário contra o piso, local e escala são sim/não; a nota só ordena o que passou. **Uma fonte por vez, com leitura de volta**: cada fonte fecha seu registro antes da próxima abrir, para o estado de uma não contaminar a outra. Bloqueio (login, 2FA, limite de taxa) para só aquela fonte na rodada, sem retry em loop, e fica registrado como bloqueado — as demais fontes seguem.

## Limites, com caso concreto

- O registro prova o que foi analisado e decidido; **não prova que o recrutador viu** a candidatura, nem promete entrevista ou resposta. Etapa "aguardando retorno" pode ficar assim para sempre, e isso é dado do mercado, não falha do registro.
- Anúncio pode mudar ou sair do ar depois da análise. Caso concreto: salário registrado como "não informado" na segunda-feira pode aparecer no anúncio na quarta; o registro vale para a data da análise, e a reconferência é uma nova leitura, não uma edição silenciosa da linha antiga.
- Formulário com pergunta subjetiva, teste ou dado que você não conhece **segura** a candidatura até você responder. O registro mostra a vaga como segurada com a pergunta exata — nunca como candidatada com resposta inventada.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
| data | fonte | id do anúncio | empresa | função | local | salário informado | requisitos conferidos | nota (prioridade) | decisão | motivo | currículo | etapa | evidência |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2026-01-15 | portal_a | 8841207 | Empresa Exemplo | Técnico de manutenção | Cidade Exemplo | R$ 2.400 | diploma técnico: atende; registro profissional: atende; CNH: não atende (obrigatório) | — | descartado | exige CNH, que não tenho | — | encerrado | leitura completa do anúncio em 2026-01-15 |
| 2026-01-15 | portal_b | 55231 | Indústria Exemplo | Operador de produção | Cidade Exemplo | não informado | ensino médio: atende; experiência em produção: atende; escala 12x36: atende | 78 | candidatado | todos os portões passaram; salário não informado não bloqueia pela regra definida | versão produção | aguardando retorno | candidatura relida no portal após o envio |
| 2026-01-15 | portal_c | 9918 | confidencial | Auxiliar técnico | Cidade Exemplo | R$ 1.900 | descrição vazia: não informado | — | segurado | anúncio sem descrição verificável; a verificar na próxima checagem | — | a verificar | anúncio aberto e relido; sem detalhe para conferir requisito |
| 2026-01-15 | comunidade de talentos (alerta) | CAR-4471 | Empresa Exemplo Ômega | Auxiliar de estoque | Cidade Exemplo | não informado | ensino médio: atende; experiência em estoque: atende; habilitação: não atende (obrigatório, só no anúncio completo) | — | descartado | exige habilitação, que não tenho; resumo do alerta não mostrava o requisito | — | encerrado | anúncio completo lido no site externo de carreiras em 2026-01-15; alerta só apontou a vaga |
```

## Regras deste registro

- **Número só contado na fonte.** Total de vagas, candidaturas e aguardando retorno sai das linhas deduplicadas, com quebra por fonte. Sem contagem, escreva "não contado" — nunca complete com o valor plausível.
- **Dado pessoal não entra.** O registro guarda a vaga e a decisão, não documento, telefone, endereço completo nem credencial. Campo de formulário com dado sensível é digitado pelo dono, fora deste arquivo.
- **Falha também registra.** Portal bloqueado, vaga segurada por pergunta sem resposta e candidatura que não concluiu entram com o motivo exato. É esse dado que mostra onde a triagem está travando.
- **Consolidação diária a partir das linhas**: totais reconciliados, aguardando retorno, respostas e entrevistas. Divergência entre fontes — portal, alerta e e-mail de recrutador — é registrada como divergência, nunca maquiada escolhendo o valor mais conveniente.
