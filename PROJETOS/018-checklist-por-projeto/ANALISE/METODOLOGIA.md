# Metodologia de análise — Checklist por projeto grande

## Para que serve, em linguagem simples

Este arquivo diz **como medir se o painel está economizando retomada de contexto e comando repetido** — e como decidir, com número observado, se o projeto caminha para a taxa de manutenção ou se o painel virou burocracia. O painel deriva do plano completo até o objetivo final, com quatro colunas — Feito, Fazer agora, Rotina e Não mexer ainda —, custo estimado por item e progresso sobre a fundação.

A regra de ouro: **número só se for estrutura contável, regra declarada ou observação registrada**, com denominador e janela ao lado. Estimativa de custo é rotulada como estimativa e conferida contra o consumo real; efeito esperado — menos retomada, menos comando repetido — é hipótese a medir, nunca apresentada como medição local antes de o registro existir. Sem registro, escreve-se "não medido".

## O que se mede: as quatro quantidades

### 1. Progresso da fundação — feito sobre o total planejado, rotina fora

**Definição:** itens de fundação em Feito sobre o total de itens de fundação planejados no plano completo, com a conta das colunas fechando: feito + fazer agora + bloqueado = fundação total. Rotina não entra em nenhum dos lados: rotina não termina, fundação termina, e misturar os dois infla ou trava o progresso escondendo os dois.

**Armadilha:** denominador que muda em silêncio. Item novo entra primeiro no plano e só depois no painel; se o total planejado crescer, o progresso cai honestamente e a mudança de denominador aparece registrada com data e motivo. Progresso que sobe porque o denominador encolheu sem registro é número maquiado.

### 2. Autorização e execução — clique que vira trabalho, sem item parado

**Definição:** itens autorizados pelo dono no período, separados em executados de imediato com progressão visível, executados com atraso declarado e parados sem aviso — estes últimos contados como falha, com o total de autorizados ao lado. Item que não pôde executar e gerou aviso do motivo exato no mesmo turno conta como tratado, não como parado.

**Leitura do dado:** autorizado parado sem aviso é o defeito central do método: clique que não vira execução treina o dono a não clicar e devolve o comando repetido que o painel existia para eliminar. Atraso concentrado sempre no mesmo tipo de item indica limitação de mecanismo — por exemplo, clique que não acorda o agente — pedindo mitigação declarada, não cobrança.

### 3. Custo estimado contra consumo real — estimativa conferida, não acreditada

**Definição:** custo estimado dos itens executados no período, no recurso escasso declarado (tokens, tempo do dono ou dinheiro), contra o consumo real registrado no relatório periódico, com a diferença em número e em percentual do estimado. Estimativa sem conferência posterior não entra como custo: entra como estimativa pendente de conferência, declarada.

**Armadilha:** estimativa sistematicamente otimista faz o dono autorizar no escuro. O desvio repetido no mesmo sentido manda recalibrar a forma de estimar, registrando a recalibragem; desvio escondido para o painel parecer preciso é o defeito simétrico ao progresso inventado.

### 4. Bloqueios, rotina e manutenção — o projeto chegando ao regime estável

**Definição:** itens bloqueados com razão resumida sobre o total de bloqueados — razão em todos, sem exceção —, rotinas executadas no ritmo sem pedir clique sobre o total de execuções de rotina, e semanas seguidas cumprindo o critério objetivo de manutenção escrito no painel, sobre as semanas exigidas pelo critério.

**Falha conta:** feito marcado sem verificação, rotina pedindo clique toda vez, bloqueado sem razão, exceção permanente — gastar qualquer valor, comercial, proposta ou sensível — executando sem decisão do dono e manutenção declarada sem critério entram no relatório como falha do painel, mesmo num período "bom no geral". Falha escondida vira defeito repetido.

## Como decidir o ajuste com esses números

- **Progresso andando, autorizado executando, custo conferido:** manter o desenho; o painel está pagando o custo de existir.
- **Autorizado parado ou atrasado sem aviso:** corrigir o mecanismo de chegada do clique — conferência do quadro ao início de cada turno do projeto, coleta periódica como rede de segurança — antes de culpar o dono por não clicar.
- **Custo real sempre acima do estimado:** recalibrar a estimativa e registrar; autorização informada exige estimativa honesta, não otimista.
- **Critério de manutenção cumprido pelas semanas exigidas:** declarar manutenção, congelar o desenho e manter só rotina e lote periódico; mudança depois disso só por decisão do dono ou sinal novo relevante.
- **Painel custando mais tempo do dono que o comando repetido que ele eliminou:** simplificar ou aposentar o painel daquele projeto, registrando o motivo. Painel tem que pagar o próprio custo, como qualquer automação.

Limiares de decisão (semanas de estabilidade, desvio de custo aceitável) são escolha de quem opera, registrada antes de olhar o período. Limiar inventado depois de ver o número é justificativa, não critério.

## Exemplo preenchido (fictício)

Projeto, período e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Período fictício:** 14 dias de um painel fictício de horta comunitária, com critério de manutenção escrito: 2 semanas de rotina estável sem bloqueio novo.

**Progresso da fundação:** 12 itens de fundação planejados: 5 em Feito com evidência, 3 em Fazer agora e 4 bloqueados com razão embaixo (5+3+4 = 12). Progresso: 5 de 12, cerca de 42%. As 4 rotinas recorrentes ficam fora do denominador.

**Autorização e execução:** 6 itens autorizados no período: 5 executados de imediato com progressão visível e 1 que não pôde executar, com aviso do motivo exato no mesmo turno (5+1 = 6). Nenhum autorizado parado sem aviso.

**Custo estimado contra real:** itens executados estimados em 100 unidades do recurso escasso declarado; consumo real registrado de 112 unidades. Diferença de 12 unidades acima do estimado, 12% do estimado — registrado para recalibrar a próxima estimativa, não escondido.

**Bloqueios, rotina e manutenção:** 4 bloqueados, 4 com razão resumida (4 de 4); rotinas com 14 execuções no período, nenhuma pedindo clique (14 de 14); critério de manutenção cumprido em 1 das 2 semanas exigidas — ainda não é manutenção, declarado como não atingido.

**Decisão registrada do exemplo:** manter o desenho; recalibrar a estimativa de custo para cima; remedir em 14 dias e só declarar manutenção com a segunda semana estável completa.

## Registro histórico (rotulado)

A operação original deste projeto tem registro histórico próprio, com painéis, critérios de manutenção e custos estimados datados do ambiente do autor, incluindo a limitação técnica observada de que, em muitos painéis, o clique não acorda o agente sozinho — mitigada conferindo o quadro ao início de cada turno do projeto, com coleta periódica apenas como rede de segurança. Números pessoais dessa operação não são copiados para cá como resultado esperado: quem instala mede o próprio progresso, autorizações, custo e manutenção a partir do próprio painel, como manda o método acima. Estrutura do método (4 colunas, clique só em Fazer agora, bloqueado com razão, progresso sobre a fundação, custo estimado rotulado, critério objetivo de manutenção) é regra declarada, apresentada como regra, não como medição.

## Limites desta metodologia

- **Progresso de fundação não mede qualidade.** Item feito com evidência fraca continua evidência fraca com check ao lado; a metodologia conta estado e custo, o julgamento de qualidade continua na verificação de cada item.
- **Amostra pequena oscila.** Poucos itens autorizados fazem um atraso mudar a taxa brutalmente; declara-se a amostra insuficiente em vez de redesenhar o painel por um episódio.
- **O que não foi registrado não entra.** Execução sem registro de evidência e custo sem conferência são dados sobre a disciplina de registro, não buracos para preencher com chute. A qualidade da análise é a qualidade do registro que a alimenta.
