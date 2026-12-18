# Metodologia de análise — Central de Monitoramento

## Para que serve, em linguagem simples

Este arquivo diz **como medir se a central está servindo** — e como decidir, com número observado, se intervalo de refresh, auditores e avisos estão certos. A central mostra o estado registrado de todas as automações num painel só, sem executar o que monitora. Sem medição, o painel vira decoração: ninguém sabe se ele detecta falha rápido, se divergência fecha ou apodrece, nem quanto custa manter o espelho aceso.

A regra de ouro: **número só medido, com fonte e data**. E o limite que atravessa tudo: o painel mostra estado registrado; automação que executou sem registrar é invisível para esta análise, e isso é declarado, não compensado com estimativa.

## O que se mede: as quatro quantidades

### 1. Frescor — idade do estado que o painel exibe

**Definição:** para cada item, tempo entre a última execução registrada na fonte e o momento da leitura, comparado ao intervalo esperado daquela automação. Item dentro do intervalo é fresco; item além do intervalo sem registro novo é silêncio, e silêncio é dado — não é "ok".

**Resumo honesto:** quantos itens frescos, quantos em silêncio e quantos não verificáveis, sempre com denominador ("5 frescos, 1 em silêncio, de 6"). Média de idade sem a quebra esconde justamente o item parado atrás dos saudáveis.

### 2. Detecção — quanto tempo a falha levou para aparecer

**Definição:** tempo entre a falha acontecer na fonte (execução que não ocorreu, resultado de erro, divergência criada) e ela aparecer no painel ou em aviso. Como o painel atualiza no menor intervalo entre as automações, a detecção esperada é da ordem desse intervalo; detecção muito maior indica gargalo no refresh, na fonte ou no aviso — e cada gargalo tem correção diferente.

**Armadilha:** falha que a fonte nunca registrou não tem horário de nascimento; ela entra como "descoberta em conferência", separada das detectadas pelo painel. Misturar as duas infla a qualidade da detecção.

### 3. Divergências — abertas, fechadas e idade

**Definição:** divergências entre fontes abertas no período, fechadas com resolução registrada e idade da mais antiga ainda aberta. Divergência fechada sem registro do que foi corrigido e onde não conta como fechada; conta como sumida, que é outra categoria e um defeito do processo.

**Leitura do dado:** divergência recorrente no mesmo destino aponta fonte mal desenhada (dois lugares gravando o mesmo fato), não falta de auditoria. Auditar mais não corrige desenho; fonte única corrige.

### 4. Custo e falhas do próprio painel

**Definição:** tempo e token por refresh e por auditoria, avisos falsos (alerta sem falha real) e falhas do painel (refresh que não rodou, fonte ilegível tratada como vazia). Falha de leitura nunca pode virar "sem novidade" por omissão: erro ao ler é novidade que avisa, não silêncio. Painel que falha em silêncio é pior que painel nenhum, porque produz confiança falsa.

## Como decidir o ajuste com esses números

- **Detecção lenta com refresh no menor intervalo:** o gargalo está na fonte que registra tarde ou no aviso que não sai; encurtar o refresh não corrige gargalo que está depois dele.
- **Silêncio frequente do mesmo item:** ou a automação está morrendo em silêncio, ou o registro dela é frágil. Corrige-se a automação ou o registro; afrouxar o limiar de silêncio só esconde o sintoma.
- **Divergência apodrecendo aberta:** falta dono ou decisão, não detecção. Fila com idade visível e responsável nomeado ataca a causa.
- **Aviso falso repetido:** limiar ou fonte ruidosa; ajustar com o número dos dois lados — menos aviso falso contra detecção mais lenta — declarado como troca, não como melhoria gratuita.

Limiares ("silêncio além de dois intervalos avisa") são escolha de quem opera, registrada antes do período. Limiar inventado depois é justificativa, não critério.

## Exemplo preenchido (fictício)

Período, automações e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Período fictício:** 30 dias, 6 automações fictícias, menor intervalo de 2 horas, painel atualizando a cada 2 horas.

**Frescor:** no fechamento, 5 itens frescos e 1 em silêncio há 3 dias (backup sem registro novo), de 6 no total. O item em silêncio apareceu como "não verificado" o período inteiro, nunca como ok.

**Detecção:** 4 falhas registradas nas fontes no período; tempos até aparecer no painel: 1h, 2h, 2h e 5h. Três dentro do esperado para refresh de 2 horas; a de 5h foi investigada e a causa era a fonte registrando tarde, não o painel. Uma quinta falha foi descoberta só em conferência manual e contada separada, fora da estatística de detecção.

**Divergências:** 7 abertas no período, 6 fechadas com resolução registrada, 1 ainda aberta há 12 dias com dono nomeado. Nenhuma "sumida" sem registro.

**Custo e falhas do painel:** refresh e auditorias somaram custo registrado por ciclo; 2 avisos falsos no período, ambos do mesmo item com registro intermitente; nenhuma falha de leitura tratada como silêncio.

**Decisão registrada do exemplo:** manter refresh de 2 horas; corrigir o registro tardio da fonte da falha de 5h e o registro intermitente dos avisos falsos; cobrar decisão da divergência de 12 dias. Remedir em 30 dias.

## Registro histórico (rotulado)

A operação original tem registro histórico próprio (painel em uso, refresh pelo menor intervalo e auditores em modo sombra no ambiente do autor). Intervalos e contagens da época são registro histórico, não configuração esperada para outro conjunto de automações — por isso não são copiados para cá como meta. Quem instala mede o próprio frescor, detecção, divergências e custo a partir das próprias fontes.

## Limites desta metodologia

- **Painel não testemunha execução.** Ele mede registro; automação sem registro é ponto cego declarado.
- **Amostra pequena não sustenta percentil fino.** Com 4 detecções, listam-se os 4 tempos; "percentil 95" com 4 pontos é precisão fingida.
- **O que não foi registrado não entra.** A qualidade da análise é a qualidade do registro das fontes que ela espelha.
