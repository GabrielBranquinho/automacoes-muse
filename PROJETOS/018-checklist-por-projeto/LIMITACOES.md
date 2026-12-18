# Limitações — Checklist por projeto grande (do plano à manutenção)

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que o painel de checklist por projeto grande — quatro colunas, Feito, Fazer agora, Rotina e Não mexer ainda com razão, custo estimado por item e barra de progresso até a taxa de manutenção — **não** faz, mesmo montado direito. Ele serve para você não confundir "painel atualizado" com "projeto andando", nem "clique registrado" com "autonomia ampliada", e para reconhecer as armadilhas clássicas: checklist sem plano completo, progresso inventado e item autorizado parado sem aviso.

## O que este projeto não promete

O painel promete estado visível e autorização sem reescrever comando: plano completo até o objetivo final como fonte, painel como vista derivada dele, dono clicando nos itens de Fazer agora para autorizar, agente executando um de cada vez com verificação e progressão visível, rotina rodando sem pedir clique e bloqueado sempre com a razão escrita. Ele não substitui o plano completo, não mede custo real por estimativa, não amplia autonomia do agente por si só e não serve para projeto pequeno, onde o custo de manter o painel é maior que o ganho.

## Limite 1 — Painel sem plano completo vira lista solta e progresso inventado

**Caso concreto (fictício):** um projeto fictício de horta comunitária ganha painel antes de ter plano discriminado até o objetivo final. Entram itens conforme lembrados: "comprar sementes", "montar canteiros". A barra mostra 60% porque 3 de 5 itens lembrados foram feitos — mas o objetivo final exigia irrigação, escala de rega e acordo com a associação, que nunca entraram no denominador. O progresso é número inventado com aparência de medição.

**Por que acontece:** o painel é vista; a fonte é o plano completo. Sem plano discriminado, o denominador do progresso é o que foi lembrado, não o que o objetivo exige, e item novo nasce no painel sem passar pelo plano, quebrando a coerência dos dois.

**Mitigação e rede de segurança:** primeiro o plano completo até o objetivo final, discriminado; depois o painel derivado dele, classificando cada item nas quatro colunas. Item novo entra primeiro no plano, depois no painel. Progresso mede fundação concluída sobre fundação total planejada — rotina não entra no denominador — e só muda quando item de fundação conclui com verificação.

## Limite 2 — Custo por item é estimativa até conferir contra o consumo real

**Caso concreto (fictício):** cada item do painel fictício mostra custo estimado em tempo do dono: "30 minutos". No fim do mês, os itens consumiram o triplo, porque a estimativa nunca foi conferida contra o consumo real e cada item novo herdou o mesmo chute otimista. O dono aprovou cliques achando que custavam meia hora; custavam uma tarde.

**Por que acontece:** estimativa é previsão feita antes, com a informação de antes. Sem conferência periódica contra o real, ela envelhece otimista e passa a ser lida como medição, guiando autorização com número errado.

**Mitigação e rede de segurança:** custo estimado é rotulado como estimativa no painel — tokens, tempo do dono ou dinheiro, o que for o recurso escasso — e conferido contra o consumo real no relatório periódico. Divergência repetida corrige a estimativa dos itens seguintes e fica registrada, em vez de cada item repetir o mesmo erro com número novo.

## Limite 3 — Clique autoriza aquele item exato, não autonomia em geral

**Caso concreto (fictício):** o dono clica autorizando "publicar o aviso da horta fictícia" e o agente interpreta como liberdade para publicar os próximos avisos, responder comentários em nome do projeto e aceitar uma proposta comercial que chegou. O clique era para um item; a autonomia ampliada nunca foi decidida.

**Por que acontece:** autorização registrada é fácil de ler como confiança geral. Mas o desenho do painel é o contrário: cada clique é comando para aquele item exato, e ampliar autonomia é decisão separada, com escopo e exceções próprios.

**Mitigação e rede de segurança:** clique registra autorização com data para o item clicado, e só ele executa. Exceções permanentes ficam visíveis no painel: gastar qualquer valor e comercial, proposta ou sensível sempre são decisão do dono, mesmo após período de teste aprovado ampliar a autonomia do agente. Ampliar autonomia, quando acontece, é decisão registrada à parte — nunca inferida de cliques anteriores.

## Limite 4 — Item autorizado parado sem aviso quebra a confiança no painel

**Caso concreto (fictício):** o dono clica em três itens de Fazer agora pela manhã. À noite, os três continuam em 0%, sem execução e sem aviso. Ele descobre reclamando no chat — e quem disparou a execução foi a reclamação, não o clique. Na semana seguinte, ele para de clicar e volta a escrever comando por extenso: o painel morreu por espera sem explicação.

**Por que acontece:** em muitos painéis, o clique não acorda o agente sozinho; ele só registra o estado. Autorização registrada sem mecanismo de percepção vira item parado, e silêncio sobre o parado parece descaso, mesmo quando a causa é técnica.

**Mitigação e rede de segurança:** autorização é ordem de execução imediata, com progressão dinâmica visível durante o trabalho, não só no fim — vale para todos os itens e para futuros projetos no mesmo padrão. A mitigação da limitação técnica é o agente conferir o quadro ao início de cada turno ou conversa do projeto e executar item autorizado parado antes de responder outra coisa, com coleta periódica apenas como rede de segurança, nunca como caminho principal. Se não puder executar, avisa o motivo exato no mesmo turno; nunca deixa item parado em 0% sem aviso.

## Limite 5 — Bloqueado sem razão escrita vira esquecimento ou retrabalho

**Caso concreto (fictício):** o item "instalar a irrigação fictícia" fica meses em Não mexer ainda, sem razão registrada. Ninguém lembra se esperava a associação aprovar, a estação certa ou uma peça. Um dia alguém executa sem a aprovação; outro dia, outro alguém refaz a pesquisa que já tinha sido feita. O bloqueio sem razão custou dos dois lados.

**Por que acontece:** coluna de bloqueados sem motivo é só uma lista de coisas paradas. A razão é o que diz quando destravar, quem destrava e o que não repetir; sem ela, cada retomada recomeça do zero ou atropela a dependência.

**Mitigação e rede de segurança:** item bloqueado sem razão escrita não entra no painel: cada um carrega a razão resumida embaixo — regra da plataforma, dependência, data, decisão pendente. Quando a razão some, ela é apagada e o item migra para Fazer agora. Fazer agora só contém o que pode ser executado naquele momento; o que espera intervalo, data ou dependência fica bloqueado com a razão, não fingindo acionável.

## Limite 6 — Rotina pedindo clique e manutenção sem critério corroem o desenho

**Caso concreto (fictício):** o relatório semanal fictício da horta, item de Rotina, passa a pedir clique toda semana para rodar. Ao mesmo tempo, ninguém definiu o critério de taxa de manutenção, então o desenho do projeto muda toda semana para sempre: nova coluna, novo formato, nova regra. O dono clica para rotina que devia rodar sozinha e valida mudança que devia ter congelado — o painel virou trabalho, não alívio.

**Por que acontece:** rotina que exige decisão toda vez não é rotina, é item de Fazer agora disfarçado. E sem critério objetivo de manutenção, não existe ponto em que o desenho congela; a melhoria infinita consome o tempo que a rotina estável economizaria.

**Mitigação e rede de segurança:** rotina nunca pede clique: roda no ritmo próprio e reporta em lote; se passa a exigir decisão toda vez, vira item de Fazer agora ou é redesenhada. A taxa de manutenção tem critério objetivo escrito no painel — por exemplo, semanas de rotina estável, aprovações dentro do orçamento de tempo, zero bloqueio, métricas sem lacuna. Atingido o critério pelo período definido, declara-se manutenção, o desenho congela e só muda por decisão do dono ou sinal novo relevante, mantendo rotina e lote periódico.

## Como usar estes limites na prática

1. **Antes do painel:** plano completo discriminado até o objetivo final; painel deriva dele, nunca o contrário — limite 1.
2. **Ao montar as colunas:** Fazer agora só com acionável agora, bloqueado sempre com razão, rotina sem clique — limites 5 e 6.
3. **Ao clicar e executar:** clique vale para o item exato, execução imediata com progressão visível e aviso se não puder — limites 3 e 4.
4. **Ao fechar:** Feito só com verificação e evidência, custo estimado conferido contra o real e critério de manutenção escrito — limites 1, 2 e 6.

## Resumo em uma frase

O painel garante estado visível derivado do plano completo, autorização por clique executada com progressão e verificação, rotina sem clique e bloqueado com razão; ele não substitui o plano, não transforma estimativa em medição, não amplia autonomia por inferência e não deixa item autorizado parado sem aviso.
