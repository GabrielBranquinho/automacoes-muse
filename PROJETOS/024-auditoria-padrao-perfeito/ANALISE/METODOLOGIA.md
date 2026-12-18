# ANALISE/METODOLOGIA.md — O que medir e como

Este arquivo define a medição da auditoria: quais perguntas a medição responde, quais são os denominadores, quais contas precisam fechar e quais limites a própria medição tem. Ele serve para o avanço da elevação ser número conferível, não impressão de quem coordena — e para nenhum percentual circular sem denominador, sem fonte e sem data. A skill autossuficiente está em [`../SKILL.md`](../SKILL.md); o registro onde os números nascem está em [`../TEMPLATES/registro.md`](../TEMPLATES/registro.md). Valores reais vêm do registro da sua operação; todo valor numérico deste arquivo é fictício e declarado.

## Perguntas que a medição responde

1. **Quanto da coleção já está aprovado no padrão?** Arquivos aprovados pelo verificador independente sobre o denominador inteiro da coleção, contado na fonte no diagnóstico e recalculado quando candidato novo entra ou item sai por decisão do dono.
2. **Quanto falta, e em que estado está o que falta?** Arquivos aguardando verificação, arquivos em correção de reprovação e arquivos não abertos, somando com os aprovados o denominador inteiro — estado que não aparece na conta é arquivo esquecido.
3. **Os lotes estão fechando no ritmo da fila?** Lotes fechados sobre lotes da fila, com lote aberto há muito tempo nomeado: lote parado sem aviso é sinal de sobrecarga ou de exceção aguardando decisão, e a medição precisa enxergar os dois.
4. **Que tipo de defeito reprova, e ele está diminuindo?** Reprovações por tipo — placeholder em exemplo, número que não fecha, instrução para seção inexistente, categoria incoerente entre vitrines, biografia disfarçada — contadas por lote, para defeito repetido virar conferência de script e a taxa de reprovação dos lotes seguintes mostrar se a regra pegou.
5. **A rede mecânica está funcionando?** Lotes que tocaram o caminho vigiado com resultado da CI lido, CI vermelha com pausa e correção antes do próximo lote, e pendências de conferência nomeadas com a publicação exata — CI verde declarada sem evidência conta como não conferida, nunca como verde.
6. **O estado público bate com o estado real?** Contagens das vitrines contra a fonte, conferidas a cada lote fechado: divergência entre vitrine e fonte é defeito medido, não detalhe de apresentação.

## Definições e denominadores

- **Denominador da coleção:** total de arquivos dentro do escopo da auditoria, contado na fonte pelo script no diagnóstico. Item fora do escopo — pasta legada aguardando decisão, por exemplo — fica fora do denominador nomeado na fila, nunca invisível; se o dono decide incluí-lo, o denominador muda na data da decisão, com a conta refeita e registrada.
- **Arquivo aprovado:** arquivo publicado cuja versão vigente foi lida por inteiro pelo verificador independente e aprovada contra o padrão, ou corrigida após reprovação e aprovada em nova verificação. Arquivo executado aguardando veredito não é aprovado; arquivo aprovado em versão antiga e reescrito depois volta a aguardar veredito da versão nova.
- **Lote fechado:** lote em que aprovados anteriores mais corrigidos aprovados em nova verificação somam o total de arquivos do lote, com CI do caminho vigiado conferida ou pendência nomeada, e fila, contagens e vitrines atualizadas no mesmo ciclo.
- **Reprovação:** veredito de não cumprimento do padrão em um arquivo, com defeito concreto nomeado e tipo registrado. Conta-se reprovação por arquivo e por tipo; arquivo reprovado duas vezes conta duas reprovações, porque cada uma custou um ciclo de correção e verificação.
- **Candidato novo:** item aprovado durante a auditoria para entrar na coleção já no padrão perfeito. Ele entra no denominador só na criação, no mesmo ciclo em que as contagens e vitrines mudam, recalculadas da fonte; antes disso, é linha da fila, não arquivo aprovado nem arquivo faltante.
- **Medição agregada:** os números do processo somados com denominador explícito — aprovados sobre total, lotes fechados sobre lotes da fila, reprovações por tipo, CI vermelha e pausas. Medição não inclui dado pessoal nem número de operação privada em registro público; quando a coleção é pública, a contagem da coleção é pública, e o registro de vereditos segue a fronteira de [`../PRIVACIDADE.md`](../PRIVACIDADE.md).

## Contas que precisam fechar

- A soma dos arquivos dos lotes da fila é o denominador da coleção, cada arquivo em exatamente um lote; arquivo em dois lotes ou em nenhum é defeito da fila, descoberto pela conta, não pela memória.
- Em cada veredito, aprovados mais reprovados somam o total de arquivos do lote julgado; em cada nova verificação, aprovados mais reprovados somam o total de corrigidos julgados.
- No fechamento de um lote, aprovados anteriores mais corrigidos aprovados somam o total do lote.
- Em qualquer data de medição, aprovados mais aguardando verificação mais em correção mais não abertos somam o denominador inteiro. Se a conta não fecha, há arquivo em estado não registrado, e a medição para até a fila explicar onde ele está.
- No diagnóstico, arquivos abaixo e acima de qualquer corte de palavras somam o denominador; amostra lida mais não lidos somam o denominador; fortes mais rasos somam a amostra — e nenhum desses números vira percentual de qualidade do todo, porque amostragem diagnostica, não prova.
- Quando candidato novo é criado, denominador novo é denominador antigo mais arquivos do candidato, e aprovados novos são aprovados antigos mais arquivos do candidato aprovados na criação, com vitrines atualizadas no mesmo ciclo.

## Exemplo de medição preenchido (fictício)

Medição fictícia da auditoria da biblioteca de 8 guias de cozinha comunitária de uma associação inventada, 8 arquivos por guia, em 2026-03-10. Associação, guias, datas e valores são fictícios; copia-se o formato, não os números:

- **Denominador:** 64 arquivos nas pastas dos 8 guias, contados na fonte em 2026-02-02, mais 4 vitrines exibindo contagens. Fora do denominador, nomeada na fila: pasta legada de receitas antigas com 14 arquivos, aguardando decisão da coordenadora fictícia com proposta exata registrada.
- **Diagnóstico:** 18.240 palavras no total, média de 285 por arquivo; 41 arquivos abaixo de 400 palavras e 23 com 400 ou mais (41 + 23 = 64); 27 placeholders em 19 arquivos; 6 links internos quebrados; 1 falha de leitura do script registrada e lida manualmente (63 + 1 = 64). Amostra representativa de 16 arquivos lidos por inteiro: 5 fortes e 11 rasos (5 + 11 = 16), com 48 não lidos declarados não provados (16 + 48 = 64).
- **Fila:** 4 lotes por tipo — A com 8 registros, B com 24 arquivos de limites, testes e privacidade, C com 16 de guia principal e README, D com 16 de configuração e checklist; 8 + 24 + 16 + 16 = 64.
- **Avanço em 2026-03-10:** arquivos aprovados 32 de 64, metade da coleção (8 do lote A mais 24 do lote B); aguardando verificação independente e conferência da CI, 16 (lote C, publicado em 2026-03-09); em correção, 0; não abertos, 16 (lote D). Conta de estado: 32 + 16 + 0 + 16 = 64. Lotes fechados: 2 de 4.
- **Reprovações por tipo:** 3 no total, todas no lote A em 2026-02-11 — 1 placeholder em exemplo, 1 número que não fecha, 1 instrução para seção inexistente — corrigidas só nos 3 arquivos reprovados e aprovadas em nova verificação em 2026-02-16, fechando o lote A com 5 aprovados anteriores mais 3 corrigidos, 8 de 8. Os três tipos viraram conferência de script; o lote B, julgado depois, teve 0 reprovações em 24 arquivos.
- **Rede mecânica:** 3 lotes publicados tocaram o caminho vigiado (A, correção do A e B, mais o C aguardando conferência); CI vermelha 1 vez, em 2026-02-09, por link interno quebrado, com pausa e correção e CI verde conferida em 2026-02-10 antes de seguir; CI verde com evidência lida nas publicações da correção do lote A e do lote B; pendência nomeada: resultado da CI da publicação do lote C, de 2026-03-09.
- **Candidato novo:** 1 guia de caldos e fundos aprovado em 2026-02-20, na fila depois do lote D para já nascer no padrão perfeito com 8 arquivos; na criação, o denominador passa de 64 para 72 e os guias de 8 para 9, com contagens recalculadas da fonte e vitrines atualizadas no mesmo ciclo. Até lá, ele não entra em nenhuma conta de avanço.

Leitura honesta dessa medição: metade da coleção aprovada com veredito, um lote inteiro aguardando julgamento e um lote não aberto — o avanço é real e o restante é nomeado, não estimado. A queda de reprovações de 3 em 8 arquivos no lote A para 0 em 24 no lote B é compatível com a conferência de script nova e com aprendizado do executor, mas dois lotes são amostra pequena para declarar tendência; a medição registra os números e a cautela, não uma promessa sobre os lotes C e D.

## Auditoria com critério

Medir não substitui julgar. A medição diz quantos arquivos foram aprovados, em que estado está o restante e que defeito se repete; quem diz se um arquivo cumpre o padrão é o verificador independente lendo o publicado por inteiro, e quem diz se o padrão escolhido é o certo para a coleção é o dono, com o diagnóstico como evidência. Número de avanço sem veredito por trás — arquivo contado como aprovado porque foi reescrito, publicado ou relido por quem executou — é o defeito central que esta metodologia existe para impedir: aprovado é estado com veredito registrado, não etapa cumprida. Do mesmo modo, script verde e CI verde são conferência de regra fixa; eles entram na medição como rede mecânica funcionando, nunca como qualidade de texto provada.

## Limites da medição

A medição enxerga o processo, não o valor final da coleção: 64 de 64 arquivos aprovados prova cumprimento do padrão definido, não prova que o padrão era o certo nem que leitores reais entendem melhor — isso é outra medição, com outra fonte. Amostra pequena de lotes não sustenta tendência: taxa de reprovação de dois lotes descreve dois lotes. Denominador muda quando candidato entra ou exceção é decidida, e comparar percentuais de antes e depois sem declarar a mudança de denominador produz avanço ou retrocesso fictício. E medição mantida à mão a partir da memória, sem registro datado por lote, degrada para narrativa em poucos ciclos: o número só vale enquanto cada linha dele aponta para uma ocorrência registrada com evidência. Detalhe em [`../LIMITACOES.md`](../LIMITACOES.md).
