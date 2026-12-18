# Limitações — Sistema operacional do agente

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que o método de coordenação do agente — portão de especificação, risco por níveis, sequência no mesmo recurso, verificação independente e fila de ideias — **não** resolve, mesmo aplicado com disciplina. Ele serve para você não confundir "processo organizado" com "resultado garantido", e para reconhecer quando o método vira burocracia, quando ele é pulado na pressa e o que acontece em cada caso.

## O que este projeto não promete

Método reduz retrabalho de coordenação; não garante resultado externo nem substitui aprovação onde ela é exigida. Ficha bem preenchida não torna a tarefa certa, risco bem classificado não elimina o risco, e verificador independente não torna o trabalho perfeito — torna o erro mais difícil de passar despercebido. Autonomia ampla continua não cobrindo gasto, falar pelo dono com terceiros, excluir ou cancelar, tornar público nem reescrever histórico.

## Limite 1 — Portão em tudo vira burocracia e ensina a pular o portão

**Caso concreto (fictício):** toda pergunta simples e toda leitura passam a exigir ficha de 6 campos. Em uma semana, o dono para de ler as fichas e aprova no automático; na semana seguinte, a ficha de uma tarefa realmente arriscada é aprovada com a mesma atenção zero. O portão continuou existindo e parou de proteger.

**Por que acontece:** controle que dispara sempre perde o poder de sinalizar. O custo de atenção é finito, e gastá-lo em tarefa trivial rouba atenção da tarefa que precisava dela.

**Mitigação e rede de segurança:** o portão dispara em delegação, escrita externa, múltiplas frentes e critério vago — pergunta simples e leitura não disparam. Risco baixo dispensa lista formal; médio pede de 3 a 5 riscos; alto pede análise completa e verificador independente. O método é medido numa janela definida (retrabalho, bloqueios, perguntas tardias) e revisado na data marcada: manter, simplificar ou aposentar, com base na medição, não no hábito.

## Limite 2 — Critério "perfeito" sem itens conferíveis não verifica nada

**Caso concreto (fictício):** a ficha diz "pronto quando estiver completo e perfeito". O executor entrega, o verificador lê, os dois têm impressões diferentes de "completo" e a discussão vira opinião contra opinião. Nenhum dos dois consegue apontar o item que falhou, porque item nenhum foi escrito.

**Por que acontece:** adjetivo não é critério. Verificação precisa de itens que possam ser marcados confirmado, divergente ou não verificável, com evidência — e isso só existe se o "pronto quando" for escrito assim antes de executar.

**Mitigação e rede de segurança:** a ficha de 6 campos — resultado, fora do escopo, pronto quando, ordem, limite e se bloquear — exige o "pronto quando" em itens conferíveis. Ao final, a conferência é item a item contra essa lista, e pendência não vira "passou": item não verificável é declarado como não verificável, com o motivo.

## Limite 3 — Paralelismo no mesmo recurso move o chão da verificação

**Caso concreto (fictício):** duas frentes trabalham ao mesmo tempo no mesmo repositório. A primeira termina e entra em verificação; enquanto o verificador lê, a segunda publica mudanças no mesmo lugar. O verificador aprova um estado que já não existe, e ninguém sabe qual versão foi aprovada.

**Por que acontece:** mesmo recurso — repositório, provedor, conta ou arquivo — tem um estado só. Frentes paralelas sobre ele transformam qualquer leitura em fotografia de um alvo em movimento.

**Mitigação e rede de segurança:** mesmo recurso, sequência obrigatória: uma frente fecha, com verificação e leitura de volta na fonte, antes de a próxima abrir. Paralelismo só entre recursos independentes de verdade. Quando a pressa pedir exceção, a exceção é registrada como risco assumido, não disfarçada de eficiência.

## Limite 4 — Quem faz não verifica, mas verificador também erra

**Caso concreto (fictício):** o verificador independente confere a entrega contra a ficha e aprova. Dias depois aparece um erro que estava dentro do escopo, visível, e que os dois — executor e verificador — deixaram passar porque compartilhavam a mesma premissa errada sobre o problema.

**Por que acontece:** independência de papel reduz ponto cego, não elimina. Verificador confere contra o critério escrito; se o critério nasceu de premissa errada, a verificação confirma o erro com carimbo.

**Mitigação e rede de segurança:** implementador e verificador são papéis diferentes, em sequência, com leitura de volta na fonte — nunca na memória do executor. Número, contagem e status só se afirmam a partir da fonte conferida; sem conferência, declara-se "não conferido". E o erro que escapa vira regra registrada, para o próximo critério nascer melhor, em vez de virar culpa arquivada.

## Limite 5 — Fila de ideias protege o foco e pode virar cemitério

**Caso concreto (fictício):** toda ideia nova durante uma validação entra na fila com ficha e portão, como manda o método. Um ano depois a fila tem 80 ideias, nenhuma revisitada, e a ideia boa de verdade apodreceu junto com as fracas. O foco foi protegido; a fila virou depósito.

**Por que acontece:** capturar é barato e revisar é caro. Sem momento de revisão, o portão de validação nunca abre nem fecha — só acumula.

**Mitigação e rede de segurança:** ideia nova é capturada na hora na fonte única da fila, para não se perder nem virar implementação imediata, e só entra em construção quando o portão abre, com validação declarada. A revisão do método na data marcada inclui a fila: ideia sem dono, sem critério ou vencida é encerrada por decisão registrada, não por esquecimento.

## Limite 6 — Bloqueio declarado não é bloqueio resolvido

**Caso concreto (fictício):** uma tarefa esbarra em aprovação expirada e limite de taxa do provedor. O método manda parar aquele item e declarar o bloqueio — e para. Mas declarar não destrava: sem alguém decidir o próximo passo, o item fica parado com um relatório bonito em cima.

**Por que acontece:** o método controla comportamento diante do bloqueio — não contornar, não repetir em loop, não fingir avanço — e não controla o mundo que bloqueou.

**Mitigação e rede de segurança:** o campo "se bloquear" da ficha já nasce com o plano: o que segue independente, o que espera, quem decide e em que prazo a espera vira escalada. Bloqueio é reportado com estado exato e data, e item parado sem decisão dentro do prazo volta como pergunta, não como silêncio.

## Como usar estes limites na prática

1. **Ao abrir uma tarefa:** pergunte se ela dispara o portão de verdade. Se não dispara, execute sem ficha e guarde atenção para quem dispara.
2. **Ao escrever o "pronto quando":** troque adjetivo por item conferível. Se não dá para marcar confirmado ou divergente, reescreva.
3. **Ao medir o método:** retrabalho, bloqueios e perguntas tardias na janela definida dizem se o método ajuda ou burocratiza. Revisão sem medição é opinião.

## Resumo em uma frase

O método garante coordenação com critério conferível, sequência no mesmo recurso e verificação independente; ele não garante resultado externo, não substitui aprovação e precisa ser medido para não virar a burocracia que nasceu para evitar.
