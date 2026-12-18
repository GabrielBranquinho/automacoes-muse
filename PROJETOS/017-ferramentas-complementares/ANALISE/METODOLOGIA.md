# Metodologia de análise — Ferramentas complementares

## Para que serve, em linguagem simples

Este arquivo diz **como medir se a roteadora está escolhendo bem** — e como decidir, com o registro de uso na mão, o que ajustar: fronteira entre ferramentas, regra comum, skill individual rasa ou promoção a projeto próprio. O agregador guarda as skills complementares num projeto só, cada uma em arquivo próprio baixável, e a roteadora classifica o pedido pelo tipo de saída, carrega só a skill da ferramenta escolhida e entrega com o artefato final conferido.

A regra de ouro: **número só se for estrutura contável, regra declarada ou observação registrada**, com denominador e janela ao lado, sempre a partir do registro de uso — pedido, ferramenta e porquê, skill carregada, combinação, anúncio, conferência, publicação e estado. Estimativa é rotulada como estimativa; sem registro, escreve-se "não medido", nunca se completa com o valor plausível.

## O que se mede: as quatro quantidades

### 1. Roteamentos por tipo de saída — para onde os pedidos foram

**Definição:** pedidos do período quebrados pela ferramenta escolhida — peça de design, vídeo animado, conto narrado, página testada, fluxo automatizado e as demais mantidas — somando o total de pedidos registrados. Cada pedido conta uma ferramenta principal; combinação entra na quantidade própria, não dobra a contagem.

**Armadilha:** contar pedido como acerto de roteamento. O registro guarda o porquê justamente para a escolha ser contestável: capa estática roteada para motion aparece na quebra como vídeo animado, e só o campo "por quê" mostra o erro de classificação. Quebra sem porquê é estatística de uso, não evidência de escolha certa.

### 2. Combinações e esclarecimentos — complexidade com lacuna nomeada

**Definição:** pedidos com segunda ferramenta combinada, sempre com a lacuna nomeada que a primeira não cobria, sobre o total de pedidos; e pedidos ambíguos esclarecidos antes do roteamento, sobre o total de pedidos ambíguos registrados. Combinação sem lacuna registrada conta como falha de método, não como combinação válida.

**Leitura do dado:** combinação frequente sempre no mesmo par indica fronteira mal desenhada entre aquelas ferramentas ou skill individual com lacuna permanente — o ajuste é na skill ou na fronteira, não em combinar para sempre. Esclarecimento frequente no mesmo tipo de pedido indica que a pergunta de classificação precisa entrar mais cedo.

### 3. Conferência do artefato final — entregue conferido ou só gerado

**Definição:** entregas do período separadas em artefato final conferido e registrado (frames, página renderizada, fluxo executado, peça aberta) e entregas sem conferência registrada, somando o total de entregas. Código conferido sem olhar o artefato conta como sem conferência: código certo com render errado é entrega errada.

**Armadilha:** conferir só quando algo parece errado. A métrica é sobre todas as entregas do denominador, inclusive as que "ficaram prontas" rápido — é nelas que o defeito visual, a marca de terceiro e a margem quebrada passam sem ninguém abrir o arquivo.

### 4. Publicação e estado — aprovação do item exato, pronto ou parcial declarado

**Definição:** entregas separadas em publicadas com aprovação específica do item exato e não publicadas, somando o total de entregas; e estados declarados — pronto contra parcial com o que falta dito — sobre o mesmo total. "Não publicado" é estado normal e frequente, não falha.

**Falha conta:** publicar porque ficou pronto, usar credencial sem aprovação, carregar todas as skills de uma vez, tratar ferramenta ausente como instalada e regra comum corrigida numa cópia só entram no relatório como falha do agregador, mesmo num período "bom no geral". Falha escondida vira defeito repetido — e regra comum duplicada envelhecendo em cópias diferentes é o defeito que a centralização existe para eliminar.

## Como decidir o ajuste com esses números

- **Erro de classificação repetido:** reescrever a fronteira entre as ferramentas envolvidas na roteadora, com o tipo de saída de cada uma mais nítido; o campo "por quê" mostra onde a classificação quebra.
- **Combinação sempre no mesmo par:** elevar a skill individual que tem a lacuna permanente, em vez de combinar para sempre; o agregador não aprofunda ferramenta, mas o registro torna a lacuna visível.
- **Entrega sem conferência registrada:** reforçar a regra comum de conferir o artefato final antes de declarar pronto; portão de conferência não registrado é conferência presumida.
- **Skill ganhando operação e métrica próprias:** promover a projeto próprio pelo critério registrado, em vez de inflar o agregador até virar gargalo.

Limiares de decisão ("combinações acima de X, revisar a skill") são escolha de quem opera, registrada antes de olhar o período. Limiar inventado depois de ver o número é justificativa, não critério.

## Exemplo preenchido (fictício)

Período, pedidos e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Período fictício:** 30 dias de registro de uso completo, com as ferramentas mantidas declaradas e as ausentes no ambiente registradas como ausentes.

**Roteamentos:** 20 pedidos registrados: design visual 6, vídeo animado 5, conto narrado 3, teste de página 4 e fluxo automatizado 2 (6+5+3+4+2 = 20). Cada um com o porquê escrito; 1 erro de classificação foi detectado no registro — saída estática inicialmente roteada para animação — e corrigido antes de executar.

**Combinações e esclarecimentos:** 3 dos 20 pedidos combinaram uma segunda ferramenta, os 3 com a lacuna nomeada; os outros 17 registraram combinação como nenhuma (3+17 = 20). Pedidos ambíguos: 4, os 4 esclarecidos antes do roteamento.

**Conferência:** 20 entregas, 20 com artefato final conferido e registrado (20 de 20) — frames, página renderizada, fluxo executado e peça aberta conforme a saída. Nenhuma entrega declarada pronta só pelo código.

**Publicação e estado:** 7 entregas publicadas com aprovação específica do item exato e 13 não publicadas (7+13 = 20); estados declarados: 18 prontos e 2 parciais com o que falta dito (18+2 = 20). Nenhuma credencial usada sem aprovação.

**Decisão registrada do exemplo:** manter o agregador como está; reescrever a fronteira entre design visual e animação na roteadora por causa do erro de classificação; remedir em 30 dias contra estes números.

## Registro histórico (rotulado)

A operação original deste projeto tem registro histórico próprio, com as skills agregadas da época e as regras comuns centralizadas — anunciar a ferramenta, conferir o resultado, aprovação antes de publicar — e o critério de promoção registrado: operação e métrica próprias viram projeto numerado. Números pessoais dessa operação não são copiados para cá como resultado esperado: quem instala mede os próprios roteamentos, combinações, conferências e publicações a partir do próprio registro de uso, como manda o método acima. Estrutura do método (roteamento por tipo de saída, uma skill carregada por vez, artefato final conferido) é regra declarada, apresentada como regra, não como medição.

## Limites desta metodologia

- **Roteamento medido não prova qualidade da skill individual.** Registro bem preenchido não compensa skill rasa; a metodologia torna a lacuna visível, elevar a skill é outro trabalho.
- **Amostra pequena oscila.** Poucos pedidos fazem um erro mudar a taxa brutalmente; declara-se a amostra insuficiente em vez de redesenhar fronteiras por um episódio.
- **O que não foi registrado não entra.** Uso sem registro é dado sobre a disciplina de registro, não buraco para preencher com chute. A qualidade da análise é a qualidade do registro que a alimenta.
