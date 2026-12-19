# Workflow — Triagem agêntica de vagas

## Para que serve este arquivo, em linguagem simples

Este arquivo é o **roteiro de execução** da triagem de vagas: a ordem em que o agente confere as fontes de vagas — portais de emprego e, quando houver, a empresa ou comunidade de talentos onde a pessoa já é cadastrada e recebe alertas por e-mail —, lê cada anúncio por completo, decide com regras claras se a vaga serve para a pessoa, registra tudo numa lista única e só se candidata quando todos os critérios passam. Pense num porteiro bem treinado com uma prancheta: ele não deixa entrar vaga que exige o que a pessoa não tem, não se impressiona com título bonito sem ler o anúncio inteiro e anota o motivo de cada decisão.

A regra completa, com a entrevista de adaptação, está em [`SKILL.md`](SKILL.md). Aqui está a sequência operacional: o que cada etapa recebe, o que ela entrega e onde ela para. Quem pula etapa — pontuar sem ler, somar sem deduplicar, candidatar sem conferir o currículo cadastrado — produz número bonito e candidatura errada.

## Antes de começar: o que precisa existir

- **Ficha factual da pessoa**, montada na entrevista de adaptação da SKILL: funções aceitas e recusadas, formação e credenciais reais, experiências executadas separadas das apenas observadas, cidade e raio aceitáveis, disponibilidade e desqualificadores absolutos. Nada fora dessa ficha pode ser afirmado em formulário ou perfil.
- **Portões binários definidos antes da busca** (etapa 2) e **fontes em ordem fixa** — plataformas marcadas da lista indicada da SKILL (apresentada na entrevista: Brasil primeiro para busca no Brasil, internacional primeiro para busca fora ou remota; a pessoa só escolhe e pode acrescentar fonte própria) e, quando houver, comunidade de talentos cadastrada, com site externo de carreiras e domínio oficial dos alertas registrados —, com a regra de quais perfis cadastrados o agente pode alterar e quais nunca.
- **Versões de currículo por frente de vaga**, quando existirem, e o destino do registro (planilha, notas ou arquivo), no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md).
- **Canal e frequência de aviso** combinados, distinguindo aviso imediato de resumo de rotina.

Sem ficha confirmada pela pessoa, não há triagem: há chute com aparência de método. Campo sem resposta fica vazio e vira pergunta exata quando a decisão depender dele.

## Fluxo passo a passo

### Etapa 1 — Montar e confirmar a ficha factual

**Entrada:** respostas da entrevista de adaptação. **Ação:** registrar formação, credenciais, experiência executada × observada, cidade, disponibilidade, funções aceitas e desqualificadores, sem completar lacuna com o mais plausível. **Saída:** ficha confirmada pela pessoa, que é a única fonte do que pode ser afirmado. **Portão:** credencial, diploma ou disponibilidade que a pessoa não confirmou não entra na ficha — e, portanto, não entra em candidatura nenhuma.

### Etapa 2 — Definir os portões binários

**Entrada:** ficha factual. **Ação:** fixar, antes de ver qualquer anúncio, os critérios que aprovam ou reprovam sem meio-termo: função alinhada à lista aceita; requisitos obrigatórios atendidos de verdade; salário informado maior ou igual ao piso (e a decisão registrada sobre salário não informado bloquear ou não); local dentro do aceitável; escala e horário aceitáveis. Requisito apenas desejável não bloqueia. **Saída:** lista de portões escrita na configuração. **Por que antes:** portão definido depois de ver a vaga vira justificativa para a vaga que agradou.

### Etapa 3 — Coletar, uma fonte por vez

**Entrada:** fontes em ordem fixa (plataformas marcadas da lista indicada, na ordem sugerida ou reordenada pela pessoa, mais a comunidade de talentos se houver) e janela da checagem. **Ação:** em cada fonte, coletar anúncios novos e, se configurado, uma varredura de anúncios recentes ainda não analisados; fechar o registro daquela fonte com leitura de volta antes de abrir a próxima. Nunca duas fontes ao mesmo tempo: frente paralela no mesmo recurso mistura contagem e estado. **Na fonte empresa/comunidade de talentos**, coletar os alertas de vagas por e-mail desde a última checagem e conferir também a listagem do site externo de carreiras. O alerta é só ponteiro: ele diz que a vaga existe, mas o resumo do e-mail omite requisito, salário e local exatos — a coleta guarda o apontamento e a etapa 5 lê o anúncio completo no site de carreiras. Antes de qualquer clique, conferir remetente e domínio contra o domínio oficial registrado na entrevista; alerta com domínio divergente é registrado como suspeito e ignorado, sem clique e sem resposta, e a vaga, se existir, é procurada direto no site oficial. **Saída:** lista bruta por fonte, com origem identificada (na comunidade, com o alerta que apontou cada vaga). **Portão:** login expirado, verificação em duas etapas, limite de taxa ou bloqueio para só aquela fonte na rodada, sem tentativa repetida em loop; as demais seguem, e o bloqueio é registrado com o estado exato. No site de carreiras, só o perfil externo de candidato é usado — nunca sistema interno de funcionário ou ex-funcionário; se o caminho cair numa área interna, parar e perguntar à pessoa.

### Etapa 4 — Deduplicar entre fontes

**Entrada:** listas brutas de todas as fontes da rodada. **Ação:** reconhecer a mesma vaga anunciada em mais de um lugar, pelo identificador do anúncio e pela combinação título + empresa + local — inclusive a vaga que chegou por alerta da comunidade de talentos e também estava num portal. **Saída:** total único de vagas da rodada, com as repetições marcadas, todas as origens anotadas e fora das contagens duplicadas. **Reprova se:** o total anunciado for a soma bruta das fontes — vaga repetida contada duas vezes infla o relatório e pode gerar candidatura duplicada.

### Etapa 5 — Ler a descrição completa e conferir requisito a requisito

**Entrada:** vagas únicas da rodada. **Ação:** ler a descrição inteira de cada anúncio antes de pontuar ou decidir — na comunidade de talentos, abrir o anúncio completo no site externo de carreiras, nunca decidir pelo resumo do alerta; conferir cada requisito como **atende / não atende / não informado**, contra a ficha factual. Descrição vazia ou empresa confidencial sem detalhe verificável fica segurada como "a verificar", sem candidatura. **Saída:** conferência registrada por vaga. **Portão:** nota preliminar sem leitura completa é proibida neste método — é ela que faz vaga com requisito obrigatório escondido no fim do texto parecer perfeita.

### Etapa 6 — Aplicar os portões (a nota só prioriza)

**Entrada:** conferência requisito a requisito. **Ação:** aplicar os portões binários da etapa 2. A nota de 0 a 100, se usada, é só prioridade interna de leitura: não bloqueia nem autoriza candidatura sozinha. **Saída:** cada vaga classificada como aprovada nos portões, descartada com motivo, "a verificar" ou bloqueada (por exemplo, atrás de paywall). **Reprova se:** nota alta atropelar portão reprovado — requisito obrigatório não atendido manda, a nota não.

### Etapa 7 — Conferir o currículo cadastrado antes de candidatar

**Entrada:** vagas aprovadas nos portões. **Ação:** em fonte que usa currículo/perfil cadastrado — portal ou perfil externo de candidato no site de carreiras —, verificar esse cadastro e confirmar com a pessoa se pode atualizar; realinhar título, resumo e pretensão à vaga quando o portal exigir, sem reutilizar valor da candidatura anterior. **Saída:** currículo certo para a frente da vaga, conferido por leitura de volta. **Portão:** perfil que a pessoa declarou intocável só muda com permissão expressa, no escopo exato autorizado.

### Etapa 8 — Candidatar e preencher formulário só com fato conhecido

**Entrada:** vaga aprovada e currículo conferido. **Ação:** enviar a candidatura e preencher formulários só com dados factuais da ficha. Campo sem resposta conhecida, pergunta subjetiva ou comportamental, teste, pretensão não definida ou dado sensível vira **pergunta exata à pessoa**; a candidatura só conclui após a resposta, reescrita no formato que o recrutador vai ler e aprovada por ela. **Saída:** candidatura enviada e registrada, ou candidatura segurada com a pergunta pendente nomeada. **Portões:** vaga atrás de paywall, assinatura ou teste pago é registrada como bloqueada, sem gasto e sem fingir envio; teste de candidatura é da pessoa, nunca do agente.

### Etapa 9 — Registrar no ledger e avisar

**Entrada:** decisões da rodada. **Ação:** registrar cada vaga no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md): fonte de origem, empresa, função, local, salário informado, requisitos conferidos, decisão e motivo, currículo usado e etapa do processo. Avisar em cada checagem, separado por fonte, com quebra por origem em todo total. **Saída:** registro atualizado e aviso entregue no canal combinado. Mudança de etapa, aprovação e entrevista são avisos imediatos, com data e hora quando informadas; rotina sem novidade é resumo curto no ciclo combinado, sem silêncio que pareça execução.

### Etapa 10 — Consolidar e reconciliar

**Entrada:** registro acumulado. **Ação:** na consolidação periódica combinada, reconciliar totais, listar candidaturas aguardando retorno, respostas e entrevistas. **Saída:** totais que batem com a soma das partes, por origem. Divergência entre fontes é registrada com data e fonte, nunca maquiada nem resolvida escolhendo o valor mais conveniente.

## Extensão opcional: monitoramento de e-mail de recrutadores — e o alerta que não é isso

Antes da extensão, a distinção que evita o erro: **alerta de vaga da comunidade de talentos** é mensagem automática anunciando vaga nova para a comunidade inteira; ele não trata de candidatura nenhuma e entra na triagem como fonte (etapas 3 a 6), sem urgência de prazo e sem resposta. **E-mail de recrutador** trata de uma candidatura já registrada da pessoa, com etapa e prazo. Tratar alerta como e-mail de recrutador gera urgência falsa; tratar e-mail de recrutador como alerta esconde prazo real na fila comum.

Quando há muitas candidaturas aguardando, checar e-mail só na triagem periódica pode atrasar prazo curto: uma etapa com janela de 24 horas pode vencer entre duas checagens. A extensão — dentro deste projeto, não um projeto separado — é uma checagem de e-mail **mais frequente e estreita**, só para respostas, convites, avanços, reprovações e prazos ligados às candidaturas já registradas. A cadência é configurável na entrevista (por exemplo, a cada 2 horas, se a triagem principal for a cada 6); os números são da sua configuração, não regra do método.

Regras da extensão:

- **Aviso só com novidade; sem novidade, silêncio.** Monitoramento que avisa sempre vira ruído e passa a ser ignorado — diferente do resumo de rotina da triagem, que existe justamente para provar que o ciclo rodou.
- **Deduplicação contra o registro:** o mesmo evento visto no portal e no e-mail é um evento só.
- **Etapa nova registrada** com data e hora exatas, empresa, vaga e prazo.
- **Nunca responder recrutador automaticamente e nunca iniciar teste:** resposta segue aprovação da pessoa sobre o texto exato; teste é dela.
- **Escopo estreito:** análise geral da caixa de e-mail continua fora; o monitoramento só enxerga o que está ligado a candidatura registrada. Alerta de comunidade de talentos não entra aqui: ele é fonte da triagem, na cadência da triagem.

```mermaid
graph TD
 A[E-mail novo] --> B{Ligado a candidatura registrada?}
 B -- não --> C[Ignora]
 B -- sim --> D{Evento já registrado?}
 D -- sim --> C
 D -- não --> E[Registra etapa e prazo]
 E --> F[Avisa com destaque e prazo]
```

## Portões de aprovação (resumo)

- Candidatura só com todos os portões aprovados, após leitura completa e deduplicação.
- Gasto, assinatura, teste pago e mensagem a recrutador: só com decisão expressa da pessoa sobre conteúdo e destino exatos.
- Nunca inventar experiência, diploma, registro profissional, idioma ou disponibilidade em perfil ou formulário.
- Bloqueio de fonte para aquela fonte, sem contorno e sem tentativa em loop; o estado exato é reportado.
- Comunidade de talentos só pelo perfil externo de candidato e pelo site externo de carreiras; alerta sem domínio oficial conferido não é clicado nem respondido.

## Exemplo preenchido (fictício)

Pessoa, empresas, valores e portais abaixo são inventados para mostrar o roteiro inteiro; não são dados de ninguém.

**Etapas 1 e 2 — ficha e portões.** Uma pessoa fictícia que trabalha com atendimento ao público define: funções aceitas "atendente de loja" e "auxiliar administrativo"; piso salarial de R$ 2.100, com salário não informado sem bloquear; cidade única, sem mudar de cidade e sem viajar; desqualificador absoluto: exigir curso superior concluído, que ela não tem; três fontes fictícias em ordem fixa: Portal Alfa primeiro, Portal Beta depois e, por último, a comunidade de talentos da Empresa Exemplo Ômega, onde ela é cadastrada e recebe alertas por e-mail do domínio oficial registrado.

**Etapas 3 e 4 — coleta e deduplicação.** Numa checagem, o Portal Alfa traz 17 anúncios novos, o Portal Beta, 13, e os alertas da Ômega apontam 5 vagas. A deduplicação por título + empresa + local reconhece 9 repetições entre as fontes — uma delas é vaga da Ômega que também estava no Portal Alfa: o total real da rodada é 26 vagas únicas (17 + 13 + 5 − 9 = 26), não 35. Um sexto alerta, com domínio divergente do oficial registrado, foi registrado como suspeito e ignorado sem clique; ele não entra na conta.

**Etapas 5 e 6 — leitura completa e portões.** Cada descrição é lida por inteiro e conferida requisito a requisito; nas vagas da Ômega, a leitura é do anúncio completo no site externo de carreiras, não do resumo do alerta. Resultado: 5 vagas passam em todos os portões; 13 são descartadas com motivo registrado (6 exigem curso superior concluído, 5 pagam abaixo do piso — R$ 1.800, R$ 1.900, R$ 1.950, R$ 2.000 e R$ 2.050 informados — e 2 são de função fora da lista aceita); 5 ficam "a verificar" por descrição vazia ou empresa confidencial sem detalhe; 3 estão atrás de paywall e são registradas como bloqueadas, sem gasto. A conta fecha: 5 + 13 + 5 + 3 = 26.

**Etapas 7 e 8 — currículo e candidatura.** Das 5 aprovadas, 4 recebem candidatura com a versão de currículo da frente correspondente, após conferência do cadastro em cada fonte — uma delas é a vaga vinda do alerta da Ômega, candidatada pelo perfil externo de candidato no site de carreiras. A quinta pede, no formulário, uma pergunta comportamental sobre situação de conflito: vira pergunta exata à pessoa e fica segurada, sem envio, até ela responder e aprovar o texto reescrito.

**Etapas 9 e 10 — registro, aviso e extensão.** O aviso da checagem sai separado por fonte, com a quebra 17 + 13 + 5 − 9 = 26 e o destino de cada vaga. Na extensão de e-mail, configurada neste exemplo a cada 2 horas, uma mensagem fictícia de recrutador libera uma etapa com prazo de 24 horas para uma das candidaturas enviadas: o monitoramento registra empresa, vaga, etapa e prazo e avisa com destaque — sem responder o recrutador e sem iniciar teste.

**Resultado do exemplo:** 4 candidaturas enviadas dentro dos portões, 1 segurada por pergunta pendente, nenhum envio para vaga reprovada, bloqueada ou não verificável, um alerta suspeito ignorado sem clique e um prazo curto detectado a tempo.

## Limites, com caso concreto

- **Não promete emprego, entrevista nem resposta.** Caso concreto: rodada perfeita, com 4 candidaturas dentro dos portões, pode terminar com zero retorno dos recrutadores; o método controla a qualidade da candidatura, não a decisão de quem contrata.
- **Cobertura é a das fontes configuradas e acessíveis.** Vaga que só existe atrás de assinatura não é "perdida por erro": é registrada como bloqueada, e só entra se a pessoa decidir pagar. Na comunidade de talentos, só entra o que a empresa divulga para candidatos externos: alerta não mandado e vaga só interna não são vistos.
- **Anúncio mente ou omite.** Salário "a combinar" que na entrevista vira abaixo do piso não reprova a triagem: o portão julgou o que estava informado, e a divergência entra no registro quando aparece.
- **Descrição vazia não vira decisão.** Sem detalhe verificável, a vaga fica "a verificar" — o limite é declarado em vez de disfarçado de análise.

Limites completos, com mitigação de cada um, em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns neste roteiro

- **Pontuar pelo título e candidatar sem ler o fim do anúncio**, onde mora o requisito obrigatório que reprova.
- **Somar os portais sem deduplicar** e anunciar um total que não existe.
- **Candidatar com o currículo cadastrado velho**, de outra frente, porque ninguém conferiu o cadastro antes.
- **Presumir campo de perfil** — viajar e mudar de cidade marcados "sim" sem a pessoa dizer — e transformar presunção em afirmação para o recrutador.
- **Responder recrutador ou iniciar teste pelo agente**, quando os dois são da pessoa.
- **Decidir pelo resumo do alerta** sem abrir o anúncio completo no site de carreiras, ou clicar alerta sem conferir o domínio oficial.
- **Confundir alerta de vaga com e-mail de recrutador** e gerar urgência falsa — ou esconder prazo real na fila da triagem.
- **Silêncio na rotina que parece execução**: sem o resumo curto do ciclo, a pessoa não sabe se rodou e não achou nada, ou se nem rodou.

## Critério de pronto e evidência

Uma rodada está pronta quando: a ficha e os portões estavam confirmados antes da busca; cada fonte foi processada em sequência e fechada com leitura de volta; o total anunciado é o total deduplicado, com a conta exibida; cada vaga tem conferência requisito a requisito e decisão com motivo no registro; candidatura só saiu para vaga aprovada em todos os portões, com currículo conferido; bloqueios, "a verificar" e perguntas pendentes estão nomeados, sem virar "passou"; e o aviso saiu separado por fonte. A evidência é o registro linha a linha mais o aviso da rodada — número contado da fonte, nunca impressão de que rodou.

## Privacidade

Ficha factual, currículos, pretensão e respostas de formulário são dados da pessoa e ficam no ambiente dela, fora de repositório público. Neste projeto público só entra o método, com exemplos fictícios declarados. Credencial de portal nunca entra em registro, arquivo ou conversa: login é pelo cofre do ambiente ou digitado pela pessoa. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
