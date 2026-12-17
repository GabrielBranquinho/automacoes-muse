---
name: checklist-por-projeto
description: Painel de checklist por projeto grande com objetivo final e taxa de manutenção — colunas Feito, Fazer agora (dono clica para autorizar), Rotina e Não mexer ainda com razão resumida; custo estimado por item e barra de progresso.
---

# Checklist por projeto grande — do plano à manutenção

## Problema
Projeto grande com agente de IA gera plano longo em arquivo e conversa longa no chat. Para saber o que falta, o dono precisa reler tudo; para autorizar o próximo passo, precisa escrever o comando de novo. O estado do projeto fica espalhado, e cada retomada custa contexto dos dois lados.

## Solução
Cada projeto grande ganha um painel único (espaço, página ou documento vivo) derivado do plano completo até o objetivo final, com quatro colunas:

- **Feito** — o agente marca o check conforme executa e verifica, sempre a partir do plano completo, nunca de memória solta.
- **Fazer agora** — itens acionáveis naquele momento, que não dependem de intervalo externo nem de outra etapa. O dono clica para autorizar; o clique é o comando registrado. Item de decisão tem campo para o dono escrever a decisão ali mesmo.
- **Rotina** — recorrentes (monitoramento, comentários, seguir pessoas, lote semanal). Não entra clique: roda sozinho no ritmo definido e só aparece para o dono no relatório.
- **Não mexer ainda** — bloqueados, cada um com a razão resumida embaixo (regra da plataforma, dependência, data, decisão pendente). Bloqueado sem razão escrita vira esquecimento ou retrabalho.

Cada item mostra custo estimado (tokens, tempo do dono ou dinheiro — o que for o recurso escasso) e o painel mostra barra de progresso até a **taxa de manutenção**: o ponto em que a rotina roda estável sem mudança nova nem validação extra.

## Regras
- Um painel por projeto grande; projeto pequeno não ganha painel (custo de manter maior que o ganho).
- O plano completo é a fonte; o painel é a vista. Item novo entra primeiro no plano, depois no painel.
- Feito só marca com verificação (leitura de volta, execução real ou evidência), nunca por intenção.
- Fazer agora só contém o que pode ser executado naquele momento; o que espera intervalo de plataforma, data ou dependência vai para Não mexer ainda com a razão.
- Rotina nunca pede clique; se uma rotina passa a exigir decisão toda vez, ela vira item de Fazer agora ou é redesenhada.
- Custo estimado é rotulado como estimativa e conferido contra o consumo real no relatório periódico.
- Progresso mede fundação concluída sobre fundação total planejada; rotina não entra no denominador.
- Taxa de manutenção tem critério objetivo escrito no painel (ex.: N semanas de rotina estável, aprovações dentro do orçamento de tempo, zero bloqueio/moderação, métricas sem lacuna). Atingido o critério, o desenho congela e só muda por decisão do dono ou sinal novo relevante.
- **Autorização é ordem de execução imediata:** item autorizado pelo dono não fica parado aguardando — o agente executa com progressão dinâmica visível (percentual e nota atualizados durante a execução, não só no fim). Vale para todos os itens e para futuros projetos no mesmo padrão, não só para o item da vez.
- Exceções permanentes ficam visíveis no painel: gastar qualquer valor e comercial/proposta/sensível sempre são decisão do dono, mesmo após período de teste aprovado ampliar a autonomia do agente.

## Fluxo
1. Escrever o plano completo do projeto até o objetivo final, discriminado.
2. Derivar o painel: classificar cada item em Feito, Fazer agora, Rotina ou Não mexer ainda (com razão).
3. Estimar custo por item e definir o critério objetivo de taxa de manutenção.
4. Dono clica nos itens de Fazer agora que quer executar; clique registra autorização com data.
5. Agente executa um de cada vez, verifica e move para Feito com evidência. Autorização registrada é execução imediata: progressão atualizada durante o trabalho; se não puder executar, o agente avisa o motivo exato no mesmo turno, nunca deixa o item parado em 0% sem aviso.
6. Rotina roda no ritmo próprio e reporta em lote, sem pedir clique.
7. Item bloqueado destrava quando a razão some; a razão é apagada e o item migra para Fazer agora.
8. Critério de manutenção atingido por N semanas seguidas: declarar manutenção, congelar o desenho e manter só rotina + lote periódico.

## Limites
O painel não substitui o plano: sem plano completo discriminado, o checklist vira lista de tarefas solta e o progresso vira número inventado. Custo estimado não é medição. Clique de autorização vale para aquele item exato e dispara a execução dele. Limitação técnica comum: em muitos painéis o clique não acorda o agente sozinho — a mitigação é o agente conferir o quadro ao início de cada turno/conversa do projeto e executar item autorizado parado antes de responder outra coisa, com uma coleta periódica (ex.: monitoramento diário) apenas como rede de segurança, nunca como caminho principal. ampliar autonomia é decisão separada, registrada, com exceções permanentes.
