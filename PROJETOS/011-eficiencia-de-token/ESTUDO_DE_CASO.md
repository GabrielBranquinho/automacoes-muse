# Estudo de caso — Eficiência de token e validação

## Para que serve, em linguagem simples

Este arquivo registra **como a decisão foi tomada**: o problema observado, as alternativas consideradas, por que duas foram rejeitadas e o que a adotada precisa provar na medição para continuar de pé. Estudo de caso não é propaganda do método: é o registro que permite a quem reproduz entender o raciocínio, discordar com fundamento e adaptar a decisão ao próprio contexto — em vez de copiar a conclusão sem as razões.

A regra de honestidade vale aqui também: contexto e alternativas são descritos sem dado pessoal, resultado só é declarado com medição, e antes da medição o efeito esperado é hipótese rotulada como hipótese.

## O problema, em linguagem simples e técnica

Uso diário intenso de agente — rotinas agendadas, documentos, código, conteúdo, estudo — gera um defeito recorrente: **pergunta simples às vezes recebe resposta longa**, gastando token e, pior, o tempo de leitura de quem perguntou, sem ganho nenhum. Do outro lado, tarefa média/grande entregue sem validação gera retrabalho, que custa mais que a validação custaria.

Em linguagem técnica, o problema tem duas metades com custos opostos. Na tarefa pequena, qualquer instrução extra carregada para "economizar" é custo fixo maior que a economia possível: ler uma skill inteira para responder uma pergunta de fato único é o desperdício em pessoa. Na tarefa média/grande, o custo dominante não é o tamanho da resposta, é o retrabalho: entrega sem prova, critério vago e correção em série. Um método único para os dois lados erra num deles; por isso a solução separa as camadas.

## Alternativas consideradas

### 1. Skill sempre lida, em toda tarefa

Uma skill de eficiência carregada em qualquer pedido, inclusive pergunta simples. **Rejeitada para tarefa pequena:** ler a skill custa mais que a economia que ela pode gerar numa resposta de uma frase. O remédio viraria a doença — custo fixo de leitura em toda conversa, justamente o que a estimativa por proxy de [`ANALISE/ESTIMATIVA_ECONOMIA.md`](ANALISE/ESTIMATIVA_ECONOMIA.md) tenta eliminar das rotinas. Para tarefa média/grande, a leitura se paga; o erro é torná-la incondicional.

### 2. Pedir "seja resumido" a cada vez

Funciona enquanto a pessoa lembra de pedir. **Rejeitada como mecanismo principal:** depende de memória humana, falha por esquecimento e não define o que "resumido" significa em cada tipo de tarefa — resultado primeiro? sem recontar o pedido? com validação mantida? Pedido repetido também gasta o turno que pretendia economizar. Como reforço pontual continua válido; como sistema, não se sustenta.

### 3. Regra permanente enxuta + skill condicional (adotada)

Duas camadas com custos diferentes. A **regra permanente** é curta e vale sempre, gravada nas instruções do agente: responder enxuto por padrão, resultado primeiro, profundidade só quando a tarefa exige ou é pedida. Ela não custa leitura extra por turno além do contexto fixo já existente — e por isso precisa ser enxuta de verdade, sem duplicar outros arquivos de instrução. A **skill condicional** só é lida em tarefa média/grande — múltiplas frentes, delegação, código, automação, documento longo — onde as regras de validação (código com saída mostrada, leitura de volta, relatório feito / evidência / pendência) evitam retrabalho maior que o custo de lê-la.

O que a camada condicional nunca faz: economizar cortando validação, segurança ou qualidade. Se a economia atrapalhar qualquer um dos três, qualidade vence e o trade-off é declarado em uma linha na entrega.

## A decisão e o que ela precisa provar

Adotada a alternativa 3, com a regra registrada como preferência permanente e a skill criada como arquivo próprio, curto de propósito: skill de eficiência longa demais se contradiz no ato de ser lida.

A decisão não se declara certa por ter sido tomada. Ela precisa provar, na medição de [`MEDICAO.md`](MEDICAO.md): resposta simples menor, tamanho médio de tarefas comparáveis menor ou igual, e **retrabalho sem subir**. Se o retrabalho subir, a regra falhou — afrouxa-se a regra e registra-se o afrouxamento, em vez de defender a decisão. Resultado só é declarado com medição; antes disso, o efeito é hipótese, e este arquivo a rotula como tal.

## Exemplo de leitura do caso (fictício)

Situação inventada para mostrar como usar o estudo, não um caso real: uma pessoa que cuida de um ateliê de costura fictício percebe respostas longas em perguntas simples e correções frequentes em relatórios. Aplicando o raciocínio: skill sempre lida custaria leitura em toda pergunta de preço e prazo (alternativa 1, rejeitada pelo mesmo motivo); pedir "resumido" toda vez já falhou por esquecimento (alternativa 2); adota-se a regra permanente curta mais a skill só para relatório e código de conferência (alternativa 3), com medição de 7 dias antes e depois. Se as correções nos relatórios subirem, o estudo manda afrouxar — a decisão é reversível por desenho, e o registro do afrouxamento entra neste arquivo como nova entrada datada, sem apagar a decisão original.

## Registro histórico (rotulado)

O caso original nasceu de observação no uso real do autor, com data e contexto próprios registrados no ambiente dele. Esses detalhes são registro histórico daquele ambiente e não são copiados para cá como se fossem o seu caso: quem reproduz escreve o próprio problema observado, as próprias alternativas e a própria data de decisão, mantendo a estrutura — problema, alternativas com motivo de rejeição, decisão, o que ela precisa provar. Estudo de caso sem alternativa rejeitada é só justificativa; o valor está nas razões que poderiam ter levado a outra escolha.

## Limites deste estudo

- **Um caso não prova o método.** Ele mostra que a decisão foi razoável naquele contexto; a prova, se houver, vem da medição repetida em janelas comparáveis, não da narrativa.
- **Contexto muda, decisão revisita.** Se o uso passar a ser quase só tarefa grande, a camada condicional vira quase permanente e o desenho deve ser reavaliado — registrando a revisão, não fingindo que a decisão original previa tudo.
- **Alternativa rejeitada pode voltar.** Se a plataforma passar a expor consumo exato por turno, a medição por proxy perde a razão e o estudo ganha uma entrada nova. Rejeição registrada com motivo é o que permite reabrir sem recomeçar do zero.
