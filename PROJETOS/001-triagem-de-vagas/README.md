# 001 — Triagem agêntica de vagas

Procurar emprego em vários portais de vagas ao mesmo tempo cansa e engana: o mesmo anúncio aparece repetido, o título promete uma coisa e a descrição exige outra, e é fácil se candidatar para vaga que pede um diploma que você não tem — ou deixar passar a vaga certa porque ela estava enterrada no meio de cem anúncios parecidos.

Você não precisa saber de cabeça onde procurar: a skill **indica as plataformas** — no Brasil e fora, gerais e de nicho, com o que cada uma é e para quem serve — e você só marca quais usar. Este projeto é um método para um agente de IA fazer essa triagem por você, com regra clara: ele lê cada anúncio **por completo**, confere requisito por requisito contra a sua ficha real e só se candidata quando **todos** os portões de elegibilidade passam. O que não passa não some: fica registrado com o motivo. Serve para quem está procurando trabalho e quer cobertura ampla das fontes sem perder o controle do que foi enviado em seu nome. Fonte não é só portal: se você é cadastrado na **comunidade de talentos** de uma empresa e recebe **alertas de vagas por e-mail**, essa empresa entra na triagem como mais uma fonte — o alerta só aponta a vaga, e a decisão sai da leitura completa do anúncio no **site externo de carreiras** dela, com o mesmo processo e os mesmos portões dos portais. Inclui ainda uma extensão de monitoramento de e-mail de recrutadores, para prazo curto de etapa não vencer entre uma checagem e outra — que é outro e-mail, de outro tipo, e o método separa os dois.

- Categoria: automação agêntica
- Dificuldade: alta (envolve ação externa em seu nome: candidatura)
- Estado: método documentado e reproduzível nesta pasta; a evidência de cada execução fica no registro de quem usa

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela é autossuficiente: contém entrevista de adaptação, passo a passo, portões e modelo de registro.
2. Responda à entrevista de adaptação: funções que aceita e recusa, formação e credenciais reais, cidade e deslocamento aceitável, piso salarial, desqualificadores absolutos, plataformas marcadas da lista indicada que a própria skill apresenta (Brasil e fora do Brasil, com o que cada uma é e para quem serve — você só escolhe, não precisa saber os nomes de cabeça) e a ordem delas, empresa/comunidade de talentos onde você é cadastrado e recebe alertas (com site externo de carreiras e domínio oficial dos alertas), frequência de checagem, versões de currículo. Campo sem resposta fica vazio e vira pergunta quando necessário — nunca é completado com o valor plausível.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`; os comentários de cada chave dizem o que ela recebe e o que acontece se errar.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o fluxo completo antes da primeira rodada.
5. Na primeira execução, confira o registro gerado contra os anúncios originais (leitura de volta) antes de autorizar candidatura automática nos ciclos seguintes.
6. A cada checagem, leia o aviso separado por fonte; mudança de etapa, aprovação e entrevista são avisos imediatos, com data e hora quando informadas.

Sem conectores, o método continua de pé: você fornece links ou lista de anúncios e a IA classifica e devolve o registro pronto. Sem agendamento, cada checagem é disparada por você.

## Exemplo de uso completo (fictício)

Todos os nomes, empresas e valores abaixo são inventados para mostrar o método funcionando; não são dados de ninguém.

**Entrada.** Uma pessoa fictícia que trabalha com atendimento e estoque define: funções aceitas "auxiliar de estoque" e "atendente de loja"; piso salarial de R$ 1.800 (salário não informado não bloqueia); cidade única, sem mudar de cidade; desqualificador absoluto: exigir habilitação de motorista, que ela não tem. Três fontes configuradas, nessa ordem: dois portais e a comunidade de talentos da fictícia Empresa Exemplo Ômega, onde ela é cadastrada e recebe alertas por e-mail.

**O que acontece numa checagem.** O primeiro portal traz 14 anúncios novos; o segundo, 11; os alertas da Ômega apontam 4 vagas. A deduplicação por título + empresa + local reconhece 8 repetições entre as fontes — inclusive 2 vagas da Ômega que também estavam num portal —, então o total real é 21 vagas, não 29. Cada descrição é lida por completo; nas vagas da Ômega, a leitura é do anúncio completo no site externo de carreiras dela, nunca do resumo do alerta. Resultado da conferência requisito a requisito:

- 4 vagas passam em todos os portões e recebem candidatura, com a versão de currículo da frente correspondente — uma delas veio do alerta da Ômega e a candidatura foi feita pelo perfil externo de candidato no site de carreiras.
- 10 vagas são descartadas com motivo registrado: 5 exigem habilitação, 3 pagam abaixo do piso (R$ 1.500, R$ 1.650 e R$ 1.700 informados), 2 são de função fora da lista aceita. Uma das que exigem habilitação parecia perfeita no resumo do alerta; o requisito só apareceu no anúncio completo — é por isso que alerta não decide.
- 5 vagas ficam "a verificar": descrição vazia ou empresa confidencial sem detalhe conferível. Nenhuma candidatura é enviada para elas.
- 2 vagas estão atrás de paywall: registradas como bloqueadas, sem gasto e sem fingir envio.

4 + 10 + 5 + 2 = 21, que bate com o total deduplicado. Na extensão de e-mail, uma mensagem fictícia de recrutador libera uma etapa com prazo de 24 horas para uma das 4 candidaturas; o monitoramento na cadência configurada (neste exemplo, a cada 2 horas) registra etapa, empresa, vaga e prazo e avisa com destaque — sem responder o recrutador e sem iniciar teste, porque resposta e teste são da pessoa.

**Resultado entregue.** Aviso separado por fonte com os números acima, registro atualizado linha a linha e nenhum envio fora dos portões.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa e autossuficiente: entrevista, portões binários, dedup, fonte empresa/comunidade de talentos com alertas, formulário só com dado factual e a extensão de e-mail de recrutadores.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo da checagem do início ao aviso, na ordem em que acontece.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para colar na sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — variáveis comentadas (portais, piso, frequência, currículos) com placeholders.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do registro de vagas e candidaturas, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — critério de fechamento de cada checagem, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir cobertura e resultado sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites do método, cada um com caso concreto e mitigação.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável (entrada, ação, resultado esperado, evidência).
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em registro público e como conferir antes de publicar.
- [`scripts/README.md`](scripts/README.md) — código executável sanitizado (pontuação, dedup, dashboard e gráficos) com testes e exemplo fictício; rode `python3 scripts/pontuacao.py --check` a partir desta pasta.
- [`TEMPLATES/preparacao-entrevista.md`](TEMPLATES/preparacao-entrevista.md) — modelo genérico de preparação para entrevista, com exemplo fictício e regra de honestidade sobre experiência.

## Medição real agregada

O código deste projeto rodou em operação real antes de virar método
público. Só o agregado fica público, sem empresa, salário ou desfecho
individual: de 04/12/2026 a 12/12/2026 foram 33 checagens, 194 vagas
avaliadas nelas (2 com nota 80 ou mais, 21 entre 70–79 e 171 descartadas
abaixo de 70; 2 + 21 + 171 = 194), 4 candidaturas enviadas no período e 2
respostas de recrutadores registradas até 12/12/2026. Tabela completa, com
denominadores e leitura honesta, em [`scripts/README.md`](scripts/README.md).

## Como funciona por dentro

O mecanismo é **portão binário antes de nota**. Cada vaga passa ou não passa em cada critério — função alinhada, requisitos obrigatórios atendidos de verdade, salário informado maior ou igual ao piso, local e escala aceitáveis. Requisito apenas desejável não bloqueia. A nota de 0 a 100, se usada, é só prioridade interna de leitura: nota alta com requisito obrigatório não atendido continua fora, porque o portão manda e a nota não. Antes disso, três travas protegem a contagem: uma fonte por vez (portal ou comunidade de talentos), com registro fechado e relido antes da próxima; deduplicação entre fontes antes de somar; leitura completa da descrição antes de pontuar ou decidir — na comunidade de talentos, o alerta por e-mail é só ponteiro e a leitura que vale é a do anúncio completo no site externo de carreiras, usando só o perfil externo de candidato, nunca sistema interno de funcionário ou ex-funcionário. Formulário só recebe dado factual conhecido — pergunta subjetiva, teste, pretensão não definida ou dado sensível vira pergunta exata para você, e a candidatura só conclui após a resposta. Bloqueio de uma fonte (login expirado, verificação em duas etapas, limite de taxa) para só aquela fonte na rodada, sem tentativa repetida em loop. E alerta não se responde nem se clica no escuro: remetente e domínio são conferidos contra o domínio oficial registrado na entrevista, e link suspeito é ignorado e registrado.

## Limites principais

- **Não promete emprego, entrevista nem resposta de recrutador.** O método organiza cobertura e decisão; quem contrata é a empresa. Caso concreto: 3 candidaturas corretas podem receber zero retorno, e isso não é defeito da triagem — é o mercado.
- **A lista de plataformas é indicação, não garantia.** A skill indica onde procurar no Brasil e fora (agregadores, portais de cadastro, nichos, remotos globais e página de carreiras de empresa via ATS), mas cada plataforma manda na própria regra de limite, assinatura e teste, e muda sem avisar; agregador duplica anúncio e a deduplicação trata como uma vaga só.
- **Cobertura é a das fontes configuradas e do acessível sem paywall.** Vaga atrás de assinatura fica registrada como bloqueada; fingir envio seria mentira no registro. Na comunidade de talentos, alerta que a empresa não mandou e vaga que ela não publicou no site externo de carreiras não são vistos — a fonte cobre o que a empresa divulga para candidatos externos, não o quadro interno dela.
- **Alerta de vaga não é e-mail de recrutador.** Alerta anuncia vaga nova para a comunidade inteira e entra na triagem; e-mail de recrutador trata da sua candidatura e entra no monitoramento de prazos. Confundir os dois ou gera urgência falsa ou esconde prazo real.
- **Descrição vazia ou empresa confidencial não é verificável.** Essas vagas ficam seguradas como "a verificar", mesmo com título perfeito — candidatar no escuro gasta a sua ficha em vaga que pode exigir o desqualificador.
- **Tempo economizado só com medição própria.** Sem medir antes/depois no seu uso, qualquer número de horas poupadas é invenção.

Detalhe de cada limite, com mitigação, em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Uma checagem está pronta quando: cada fonte configurada foi processada uma por vez e fechou com leitura de volta; o total deduplicado bate com a soma das decisões (candidatadas + descartadas com motivo + a verificar + bloqueadas); nenhuma candidatura saiu fora dos portões nem foi decidida pelo resumo de um alerta; o aviso saiu separado por fonte. A evidência é o registro linha a linha em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), conferível contra os anúncios originais. Item não verificável aparece como não verificável, nunca como "passou".

## Privacidade

Sua ficha real, currículos e candidaturas ficam fora de qualquer repositório público. Nunca entram em registro compartilhável: documento, telefone, endereço completo, credencial, pretensão salarial ou dado de contato de recrutador. Senha só pelo cofre do ambiente ou digitada por você. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
