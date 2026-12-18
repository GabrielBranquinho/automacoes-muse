# Metodologia de análise — Sistema operacional do agente

## Para que serve, em linguagem simples

Este arquivo diz **como medir se o método está pagando o próprio custo** — e como decidir, com número observado, manter, simplificar ou aposentar cada parte dele. O sistema operacional do agente coloca ficha antes de delegar, risco por nível, sequência no mesmo recurso e verificador independente. Sem medição, método vira religião: regra sobre regra, ninguém sabe se o retrabalho caiu ou se só aumentou o papel.

A regra de ouro: **número só medido, com fonte e data, numa janela definida antes de começar**. E a regra irmã: método que não se mede não tem direito de crescer. Nenhuma métrica daqui garante resultado externo; ela mede coordenação — retrabalho, bloqueio, pergunta tardia e correção.

## O que se mede: as quatro quantidades

### 1. Retrabalho — trabalho refeito por defeito de coordenação

**Definição:** tarefas ou itens refeitos porque o critério de pronto estava vago, o escopo cresceu no meio, frentes paralelas divergiram no mesmo recurso ou a verificação aprovou sem ler a fonte. Cada ocorrência com causa classificada nessas classes — retrabalho sem causa vira número decorativo.

**Comparação honesta:** janela com método contra janela comparável sem método, ou contra a janela anterior do próprio método, declarando o que mudou junto (tipo de tarefa, volume). Comparar semana leve com semana pesada e creditar o método é propaganda.

### 2. Bloqueios e perguntas tardias — onde o portão falhou ou faltou

**Definição:** bloqueios declarados por tarefa, perguntas que precisaram ir ao dono depois de a execução começar e que a ficha deveria ter capturado, e bloqueios contornados (meta: zero, cada um é defeito grave). Pergunta tardia repetida do mesmo tipo indica campo faltando na ficha ou entrevista fraca — corrige-se o portão, não se culpa quem executa.

### 3. Correções do dono — o termômetro externo

**Definição:** correções que o dono precisou fazer sobre resultado entregue, separadas por tipo: número afirmado sem conferir a fonte, inferência apresentada como fato, item parado sem aviso, escopo executado além do autorizado. Correção do dono é a métrica mais honesta do método, porque vem de fora dele.

**Leitura do dado:** correção concentrada num tipo pede regra ou conferência automática daquele tipo; correção espalhada e rara pode ser custo normal de operação. O que não pode é correção repetida do mesmo tipo sem regra nova registrada.

### 4. Custo do método — o papel também custa

**Definição:** tempo e token gastos em ficha, lista de riscos, verificação independente e fechamento, por tarefa e por nível de risco. Método que custa mais que o retrabalho que evita, naquele nível, deve ser simplificado naquele nível — ficha completa para tarefa trivial é o exemplo clássico.

## Como decidir o ajuste com esses números

- **Retrabalho caiu e custo é proporcional:** manter, e registrar a janela como linha de base da próxima comparação.
- **Custo alto em risco baixo:** simplificar o nível baixo (menos campos, sem lista formal) mantendo o rigor onde o risco mora.
- **Pergunta tardia repetida:** acrescentar o campo que faltava à ficha ou à entrevista, uma vez, como regra sistêmica — não como remendo da tarefa da vez.
- **Correção do dono repetida do mesmo tipo:** transformar a conferência em regra fixa executável por script quando for contagem ou comparação; julgamento continua com o agente, mas número copiado sem conferir vira conferência automática.
- **Nenhuma melhora mensurável na janela:** simplificar ou aposentar a parte sem efeito, com a decisão registrada. Método aposentado por medição é sucesso do método de medir, não derrota.

Limiares ("retrabalho acima de X% das tarefas pede revisão") são escolha de quem opera, registrada antes da janela. Limiar inventado depois é justificativa, não critério.

## Exemplo preenchido (fictício)

Janela e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Janela fictícia:** 14 dias, 26 tarefas com ficha (18 de risco baixo, 6 médio, 2 alto; 18+6+2=26).

**Retrabalho:** 3 itens refeitos em 26 tarefas: 2 por critério de pronto vago e 1 por escopo que cresceu no meio (2+1=3). Nenhum por paralelismo no mesmo recurso — a regra de sequência segurou. Na janela anterior fictícia, comparável em volume, foram 7 itens refeitos; a queda é registrada com a ressalva de que o tipo de tarefa foi parecido, não idêntico.

**Bloqueios e perguntas tardias:** 4 bloqueios declarados e parados sem contorno; 5 perguntas tardias, 4 delas do mesmo tipo (destino de registro não definido na ficha). Leitura: falta campo na ficha, não atenção de quem executa.

**Correções do dono:** 2 no período, ambas número afirmado a partir do contexto em vez de conferido na fonte. Mesmo tipo, duas vezes: vira regra de conferência automática de contagens antes de declarar pronto.

**Custo do método:** ficha e fechamento custaram em média poucos minutos nas tarefas baixas e bem mais nas altas, proporcional ao risco; nenhum nível custou mais que o retrabalho que evitou na janela, exceto a lista de riscos formal em 3 tarefas baixas onde ela foi aplicada por engano de classificação.

**Decisão registrada do exemplo:** manter o método; acrescentar campo "onde o registro mora" à ficha; conferência automática de contagens; reforçar que risco baixo não leva lista formal. Nova janela de 14 dias para comparar.

## Registro histórico (rotulado)

O método nasceu de defeitos observados em operação real (critério de aceite vago, paralelismo onde devia ser sequência, escopo crescendo durante validação) e tem janela de medição e revisão próprias no ambiente do autor. Números da época são registro histórico, não efeito esperado em outro ambiente — por isso não são copiados para cá como promessa. Quem instala mede o próprio retrabalho, bloqueios, correções e custo na própria janela.

## Limites desta metodologia

- **Medição não prova causa sozinha.** Retrabalho caiu na janela do método pode ser o método ou pode ser tarefas mais fáceis; a comparação declara o que mudou junto.
- **Amostra pequena não sustenta taxa fina.** Com 26 tarefas, contam-se ocorrências e causas; percentual com duas casas é precisão fingida.
- **O que não foi registrado não entra.** Correção feita em conversa e não registrada é invisível para a análise — e é justamente a mais importante de registrar.
