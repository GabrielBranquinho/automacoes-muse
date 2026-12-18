# 004 — Central de Monitoramento

Quem tem várias automações rodando — triagem, monitoramento, relatórios agendados, conexões com serviços — perde o fio rápido: qual rodou por último, qual falhou em silêncio, qual agendamento existe de verdade e qual é só lembrança. Sem um lugar único para olhar, o estado do sistema vira boato, e boato otimista.

Este projeto é um **painel único de observabilidade** para o seu sistema de agente: agentes, automações, conexões, tarefas e agendamentos numa vista só, cada item com estado, última execução, próximo disparo, resultado e divergências abertas. A regra de atualização é simples e mecânica: o painel atualiza sempre no **menor intervalo** entre as automações monitoradas, recalculado quando uma automação nasce, pausa ou morre. Serve para quem opera mais de duas ou três automações e quer responder "está tudo rodando?" com evidência, não com impressão.

- Categoria: painel / observabilidade
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta; o painel mostra o estado registrado nas fontes, e é isso que ele promete

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela traz entrevista de adaptação, passo a passo, portões e modelo de painel.
2. Responda à entrevista: quais automações e projetos o painel mostra, intervalo de cada um, quais conexões e agendamentos entram, quem pode ver o painel e o que nunca pode aparecer, o que é alerta imediato e o que é só registro.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus itens, trocando cada `<...>`.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o fluxo de atualização.
5. Na primeira geração, confira três itens contra a fonte original de cada um: última execução e resultado têm que bater.
6. Ao criar, pausar ou remover automação, atualize o inventário e recalcule o menor intervalo; painel com intervalo velho é painel atrasado por desenho.

Sem conectores, você fornece os registros e a IA monta e atualiza o painel a partir deles. O refresh só lê e exibe estado: ele nunca executa a automação monitorada.

## Exemplo de uso completo (fictício)

Automações, horários e resultados abaixo são inventados para mostrar o método.

**Entrada.** Uma pessoa fictícia monitora três automações: relatório de vendas diário às 08:00, conferência de estoque a cada 4 horas e resumo semanal às segundas. O menor intervalo entre elas é 4 horas, então o painel atualiza a cada 4 horas.

**O que acontece numa atualização.** O painel lê as fontes e monta a vista:

- Relatório de vendas: última execução hoje às 08:00, resultado registrado, próximo disparo amanhã às 08:00. Estado: verificado.
- Conferência de estoque: última execução há 4 horas, resultado registrado com 2 divergências abertas entre o sistema de estoque e a planilha. As divergências aparecem nomeadas no painel, não escondidas nem corrigidas por conta própria — auditor em modo sombra registra, não conserta.
- Resumo semanal: nenhuma execução registrada na fonte desde a criação. Estado exibido: **"não verificado"**, nunca "ok". Sem evidência recente, o painel declara a ausência em vez de presumir saúde.

Na semana seguinte, a pessoa cria uma automação nova de conferência de preços a cada 1 hora. O menor intervalo cai de 4 horas para 1 hora e o refresh do painel é recalculado para 1 hora; se ninguém recalculasse, o painel mostraria a automação nova sempre atrasada.

**Resultado entregue.** Uma vista única onde fato verificado, divergência aberta e item não verificado são três estados distintos e visíveis, com alerta imediato só para o que foi definido como crítico.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: inventário, regra do menor intervalo, fato verificado × presumido, auditores em modo sombra.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo de cada atualização do painel, na ordem.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — itens monitorados, regra de refresh, visibilidade e alertas comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de registro do painel, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada atualização, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir cobertura e divergência sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: fonte silenciosa, intervalo desatualizado.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca aparece em painel, principalmente se ele for público.

## Como funciona por dentro

O mecanismo tem três peças. **Refresh pelo menor intervalo**: o painel nunca fica mais velho que a automação mais frequente que ele mostra, e o mínimo é recalculado a cada mudança no inventário. **Separação entre verificado e presumido**: item sem evidência recente aparece como "não verificado"; o painel afirma só o que leu na fonte, com data da leitura. **Auditores por destino em modo sombra**: cada fonte (repositório, notas, arquivos, planilhas) é comparada com o que as outras dizem, e divergência é registrada sem correção automática — corrigir é decisão separada, com dono. Análise contínua e auditoria ficam em papéis separados: quem analisa não audita a própria análise. O painel é gerado sempre pelo template ou script, nunca editado à mão, porque edição manual quebra a geração automática e transforma a vista em opinião.

## Limites principais

- **O painel mostra o estado registrado nas fontes; não prova execução que a fonte não registrou.** Caso concreto: automação que rodou mas não gravou resultado aparece como não verificada — e está certo, porque sem registro não há evidência.
- **Fonte silenciosa não é fonte saudável.** Item que parou de registrar pode ter parado de rodar; o estado "não verificado" existe para esse caso não virar "ok" por omissão.
- **Intervalo desatualizado atrasa tudo.** Automação nova mais frequente sem recálculo do mínimo deixa o painel sistematicamente velho.
- **Divergência registrada não é divergência resolvida.** O modo sombra expõe o conflito entre fontes; resolver continua sendo trabalho com decisão.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Uma atualização está pronta quando: todos os itens do inventário aparecem com estado, última execução, próximo disparo e resultado lidos da fonte; item sem evidência está marcado "não verificado"; divergências abertas estão nomeadas; o intervalo de refresh é o menor intervalo vigente. A evidência é o registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) com a fonte de cada linha, conferível item a item.

## Privacidade

Painel público nunca mostra dado pessoal, credencial, documento ou valor privado — e a decisão de visibilidade é tomada na entrevista, antes da primeira geração, não depois do vazamento. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
