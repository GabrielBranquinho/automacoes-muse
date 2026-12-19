# 018 — Organização de projetos grandes com checklist autorizado pelo dono

Projeto grande com agente de IA gera plano longo em arquivo e conversa longa no chat. Para saber o que falta, você relê tudo; para autorizar o próximo passo, escreve o comando de novo. O estado do projeto fica espalhado, e cada retomada custa contexto dos dois lados — o seu e o do agente.

Este projeto dá a cada projeto grande um **painel único de checklist**, derivado do plano completo até o objetivo final, com quatro colunas: **Feito**, que o agente marca conforme executa e verifica; **Fazer agora**, com itens acionáveis naquele momento, em que o seu clique é o comando de autorização; **Rotina**, recorrente e sem clique; e **Não mexer ainda**, com cada item bloqueado trazendo a razão escrita embaixo. Cada item mostra custo estimado, e o painel mostra barra de progresso até a **taxa de manutenção** — o ponto em que a rotina roda estável sem mudança nova nem validação extra. Serve para quem toca projeto longo com agente e quer autorizar com um clique e enxergar o estado sem reler a conversa.

- Categoria: gestão de projeto / método
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta; projeto pequeno não ganha painel, porque o custo de manter supera o ganho

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e copie para a pasta de skills do seu agente. Ela traz o problema, a solução, as regras e o fluxo completos.
2. Escreva o plano completo do projeto até o objetivo final, discriminado. O plano é a fonte; o painel é a vista. Item novo entra primeiro no plano, depois no painel.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) aos seus limites, trocando cada `<...>` — incluindo as exceções permanentes que ficam visíveis no painel.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial para derivar o painel e [`WORKFLOW.md`](WORKFLOW.md) para ver o fluxo completo.
5. Clique nos itens de "Fazer agora" que quer executar; item de decisão tem campo para você escrever a decisão ali mesmo. O clique registra autorização com data e é ordem de execução imediata, com progressão visível durante o trabalho.
6. Acompanhe a barra de progresso e o critério objetivo de taxa de manutenção escrito no painel; atingido o critério, o desenho congela e só muda por decisão sua ou sinal novo relevante.

## Exemplo de uso completo (fictício)

Projeto, itens e números abaixo são inventados para mostrar o painel funcionando, com as contas fechando.

**Entrada.** Uma pessoa fictícia monta o painel de um projeto de loja virtual com fundação planejada de 8 itens, mais rotinas recorrentes.

**O que acontece.** O painel derivado do plano fica assim:

- **Feito (3 itens):** catálogo publicado e conferido, meio de pagamento testado com compra fictícia de teste, página de trocas no ar. Cada um marcado só após verificação, com evidência — nunca por intenção.
- **Fazer agora (2 itens):** fotografar os 10 produtos restantes, custo estimado de uma tarde da dona; aprovar o texto da página inicial, item de decisão com campo para ela escrever a decisão. Ela clica no primeiro: a autorização é registrada com data e a execução começa com progressão visível — 5% ao reivindicar o item, subindo conforme as fotos são conferidas — em vez de o item ficar parado em 0% esperando ela reclamar no chat.
- **Rotina (2 itens):** conferir pedidos uma vez por dia e responder perguntas frequentes em lote semanal. Sem clique: roda no ritmo definido e só aparece no relatório.
- **Não mexer ainda (3 itens):** anunciar em marketplace, bloqueado até o catálogo fechar, razão escrita; contratar entregador, bloqueado por decisão pendente de orçamento; abrir segunda loja, bloqueado até a taxa de manutenção da primeira.

A barra de progresso mede fundação concluída sobre fundação total: 3 de 8 itens, ou 37,5%. Rotina não entra no denominador, porque rotina não termina — misturar rotina no progresso faria a barra nunca fechar. Quando o item clicado é concluído e verificado, o progresso vai a 4 de 8, 50%. O critério de taxa de manutenção escrito no painel é objetivo: 4 semanas seguidas de rotina estável, aprovações dentro do orçamento de tempo da dona e zero bloqueio de plataforma. Atingido, o desenho congela.

**Resultado entregue.** Estado do projeto legível num olhar, autorização com um clique executada sem espera, bloqueios com razão visível e progresso que é conta, não impressão.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: quatro colunas, custo estimado, progresso, taxa de manutenção e autorização como execução imediata.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo do plano completo ao painel em manutenção.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — limites do painel, exceções permanentes e critério de manutenção comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de registro do painel, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada item e do painel, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir progresso e custo estimado contra o real, sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: painel sem plano, clique que não acorda o agente.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável, incluindo item autorizado parado.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — decisão e proposta comercial ficam fora de painel público.

## Como funciona por dentro

O mecanismo é **painel derivado de plano, com autorização registrada como comando**. O plano completo até o objetivo final é a fonte; o painel classifica cada item numa das quatro colunas e só muda quando o plano muda. "Feito" exige verificação — leitura de volta, execução real ou evidência — e "Fazer agora" só contém o que pode ser executado naquele momento: o que espera intervalo de plataforma, data ou dependência vai para "Não mexer ainda" com a razão resumida, porque bloqueado sem razão escrita vira esquecimento ou retrabalho. Rotina nunca pede clique; se uma rotina passa a exigir decisão toda vez, ela vira item de "Fazer agora" ou é redesenhada. Custo estimado é rotulado como estimativa e conferido contra o consumo real no relatório periódico. A limitação técnica comum é declarada: em muitos painéis, o clique não acorda o agente sozinho. A mitigação do método é o agente conferir o quadro ao início de cada conversa do projeto e executar item autorizado parado antes de responder outra coisa, com coleta periódica apenas como rede de segurança — e, onde o ambiente permite, um vigia de estado que percebe a autorização na hora. Se não puder executar, o agente avisa o motivo exato no mesmo turno, nunca deixa o item parado sem aviso.

## Limites principais

- **Painel sem plano completo vira lista de tarefas solta e progresso inventado.** Caso concreto: barra em 60% sem denominador declarado não significa nada; progresso aqui é fundação concluída sobre fundação total planejada, com a conta visível.
- **Custo estimado não é medição.** Ele serve para decidir o clique, e é conferido contra o consumo real depois; tratar estimativa como gasto real distorce a decisão seguinte.
- **Clique vale para aquele item exato.** Autorização não é cheque em branco para o projeto inteiro, e as exceções permanentes ficam visíveis no painel: gastar qualquer valor e assunto comercial, proposta ou sensível são sempre decisão do dono, mesmo após período de teste ampliar a autonomia.
- **Item bloqueado sem razão escrita apodrece.** Razão some, item migra para "Fazer agora" e a razão é apagada; razão presente, item não é tocado nem esquecido.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Um item está pronto quando foi executado e verificado, com a evidência registrada ao mover para "Feito". O painel está saudável quando: todo item do plano está classificado numa coluna; bloqueados trazem razão; rotina roda sem clique e reporta em lote; o progresso é a conta declarada; o critério de taxa de manutenção está escrito e é objetivo. A evidência é o registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), conferível contra o plano e contra o painel.

## Privacidade

Painel compartilhável mostra estado e progresso, não decisão comercial, proposta, valor sensível nem dado pessoal. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
