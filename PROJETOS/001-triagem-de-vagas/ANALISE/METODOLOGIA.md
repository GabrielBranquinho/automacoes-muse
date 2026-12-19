# Metodologia de análise — Triagem agêntica de vagas

## Para que serve, em linguagem simples

Este arquivo diz **como medir se a triagem está funcionando** — e como decidir, com número observado, se vale ajustar portais, frequência ou portões. A triagem lê anúncios por completo, aplica portões binários e só se candidata quando todos passam; sem medição, qualquer ajuste vira impressão: "parece que não vem nada", "acho que está candidatando demais".

A regra de ouro: **número só medido, com fonte e data**. Sem registro, escreve-se "não medido" — nunca se completa com o valor plausível. E nenhuma métrica daqui promete emprego, entrevista ou resposta de recrutador: ela mede o processo, não o mercado.

## O que se mede: as quatro quantidades

### 1. Cobertura — quantos anúncios únicos foram realmente lidos

**Definição:** anúncios únicos (depois da deduplicação entre fontes) com descrição completa lida no período, separados por fonte — portal ou comunidade de talentos. Anúncio só visto na listagem, sem leitura completa, não conta como lido — conta como coletado e não analisado, que é outro número. Alerta de comunidade de talentos recebido também não conta como lido: alerta é ponteiro, e só entra na cobertura depois que o anúncio completo é aberto no site externo de carreiras e lido; alerta suspeito ignorado é contado à parte, como falha da fonte, nunca como vaga.

**Armadilha:** somar fontes sem deduplicar infla a cobertura com a mesma vaga contada duas ou três vezes — a vaga da comunidade de talentos que também está num portal é o caso típico. Todo total exibe a quebra por origem ao lado; total sem quebra não é auditável.

### 2. Decisões — quantos passaram, reprovaram e ficaram segurados

**Definição:** dos únicos lidos, quantos passaram em todos os portões e viraram candidatura, quantos reprovaram (com o motivo mais frequente nomeado) e quantos ficaram "a verificar" por descrição vazia ou dado não verificável. As três parcelas somam o total de únicos lidos; se não somam, há vazamento no registro e a análise para até fechar a conta.

**Leitura do dado:** reprovação concentrada num motivo só (por exemplo, piso salarial) pode indicar portão calibrado acima do mercado daquela função — ou mercado realmente abaixo do piso. A métrica mostra onde olhar; quem decide mexer no piso é a pessoa, com o custo declarado dos dois lados.

### 3. Retorno — o que voltou das candidaturas

**Definição:** candidaturas aguardando retorno, respostas recebidas, avanços de etapa, entrevistas e reprovações, sempre com denominador: "3 respostas em 20 candidaturas do período", nunca "taxa de resposta subiu" sem os dois números. Convite de recrutador que não nasceu de candidatura nossa é contado separado, com prazo próprio — misturar os dois infla o retorno do processo.

**Armadilha de amostra:** com poucas candidaturas, uma resposta a mais ou a menos muda a taxa brutalmente. Amostra pequena é declarada insuficiente para concluir que um portal ou currículo é melhor; declara-se o número e espera-se a janela fechar.

### 4. Custo e falhas do processo

**Definição:** tempo e token por checagem, perguntas que precisaram ir à pessoa, bloqueios por portal (login, paywall, limite de taxa) e erros encontrados na leitura de volta. Tempo economizado só é afirmado com medição própria dos dois lados — tempo medido do processo contra tempo medido do jeito manual comparável; comparar com tempo imaginado é propaganda, não medição.

**Falha conta:** candidatura enviada com currículo errado, duplicada ou fora dos portões entra no relatório com causa classificada, mesmo num período "bom no geral". Falha escondida vira defeito repetido.

## Como decidir o ajuste com esses números

- **Muito "a verificar":** o problema é qualidade da fonte (descrição vazia, empresa confidencial), não o portão. Trocar ou complementar plataforma — a lista indicada da SKILL tem as opções por área e lugar — ataca a causa; afrouxar portão só transforma incerteza em candidatura cega.
- **Cobertura bruta alta e únicos baixos:** agregador demais marcado (Indeed, Jooble e afins repetem o mesmo anúncio); a quebra por origem mostra qual fonte só traz duplicata e pode sair da ordem sem perder vaga.
- **Reprovação concentrada num portão:** apresentar à pessoa o número e as duas leituras (portão alto × mercado baixo). Ajuste de piso, raio ou função é decisão dela, registrada com data — nunca ajuste silencioso para "melhorar a taxa".
- **Retorno zero com cobertura e decisões saudáveis:** amostra ou mercado, não necessariamente defeito. Antes de concluir, conferir se o currículo anexado era o certo e se as candidaturas constam como enviadas na leitura de volta.
- **Bloqueio recorrente num portal:** parar aquele portal na rodada é o desenho; se bloqueia toda rodada, ele sai da ordem ou muda a rota de acesso — insistir em loop arrisca a conta.

Limiares de decisão ("abaixo de X respostas, revisar currículo") são escolha de quem opera, registrada antes de olhar o período. Limiar inventado depois de ver o número é justificativa, não critério.

## Exemplo preenchido (fictício)

Período, portais e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Período fictício:** 14 dias, dois portais fictícios em ordem fixa, checagens a cada 6 horas.

**Cobertura:** 96 anúncios coletados; 18 duplicados entre portais removidos; 78 únicos, todos com leitura completa. Quebra: 47 do portal A e 31 do portal B (47+31=78).

**Decisões:** 22 passaram em todos os portões e viraram candidatura; 49 reprovaram; 7 ficaram "a verificar". Conta: 22+49+7=78. Motivo de reprovação mais frequente: piso salarial, 19 dos 49; depois desqualificador de diploma, 12; local fora do raio, 10; escala incompatível, 8 (19+12+10+8=49).

**Retorno:** das 22 candidaturas, 4 respostas (4 de 22), 1 avanço para entrevista, 3 reprovações comunicadas, 18 aguardando. Um convite de recrutador fora das candidaturas foi contado separado, com prazo próprio. Leitura honesta: 22 candidaturas é amostra pequena para comparar portal A contra B; declara-se insuficiente e mantém-se a ordem.

**Custo e falhas:** 56 checagens no período; 3 perguntas exatas precisaram ir à pessoa; portal B bloqueou por login expirado em 2 rodadas e foi parado só nele; nenhuma candidatura fora dos portões; 1 duplicada detectada na leitura de volta antes do envio e removida — registrada como falha de dedup corrigida, não escondida.

**Decisão registrada do exemplo:** manter portões e ordem; apresentar à pessoa o dado do piso (19 reprovações) sem ajustar por conta própria; remedir em 14 dias e comparar cobertura, decisões e retorno com estes números.

## Registro histórico (rotulado)

A operação original deste projeto tem registro histórico próprio (ledger e painéis da pasta legada do repositório), com contagens datadas da época. Esses números são registro histórico do ambiente do autor, não medição reproduzível por quem baixa a skill, e por isso não são copiados para cá como se fossem resultado esperado: quem instala mede a própria cobertura, decisões, retorno e custo a partir do próprio ledger, como manda o método acima. Número histórico sem fonte e data ao lado não entra em análise nenhuma.

## Limites desta metodologia

- **Métrica de processo não prova causa.** Retorno subiu depois de trocar o currículo pode ser o currículo ou pode ser semana com mais vagas; a comparação declara o que mudou junto.
- **Cobertura é a das fontes configuradas** e do acessível sem paywall; vaga fora delas é invisível para esta análise, e isso é declarado, não compensado com estimativa. Na comunidade de talentos, só o divulgado para candidatos externos entra: alerta não mandado não vira estimativa de vaga perdida.
- **O que não foi registrado não entra.** Ledger incompleto é dado sobre a disciplina de registro, não buraco para preencher com chute. A qualidade da análise é a qualidade do registro que a alimenta.
