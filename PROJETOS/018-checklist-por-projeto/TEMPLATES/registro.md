# Registro de item do checklist por projeto — modelo

Este arquivo é um **modelo para copiar e preencher** a cada item do painel de checklist de um projeto grande. Ele serve para qualquer pessoa, em qualquer projeto: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Projeto grande com agente de IA gera plano longo em arquivo e conversa longa no chat. Para saber o que falta, o dono precisa reler tudo; para autorizar o próximo passo, precisa escrever o comando de novo. O estado do projeto fica espalhado, e cada retomada custa contexto dos dois lados.

A solução é um **painel único por projeto grande**, derivado do plano completo até o objetivo final, com quatro colunas: **Feito**, **Fazer agora** (o dono clica para autorizar; o clique é o comando registrado), **Rotina** (recorrente, roda sozinho, sem clique) e **Não mexer ainda** (bloqueado, sempre com a razão escrita). Este registro é a ficha de cada item desse painel: onde ele está, por que está ali, quanto custa, quem autorizou e qual é a evidência de que terminou. O painel mostra a barra de progresso até a **taxa de manutenção** — o ponto em que a rotina roda estável sem mudança nova nem validação extra.

## Como preencher, campo a campo

Copie o bloco abaixo para cada item do painel.

```markdown
# Item do checklist — <PROJETO>

- Item: <o que é, em uma frase executável>
- Coluna: <feito | fazer agora | rotina | não mexer ainda>
- Razão do bloqueio (obrigatória se "não mexer ainda"): <regra da plataforma / dependência / data / decisão pendente>
- Decisão do dono (se o item é de decisão): <campo para o dono escrever a decisão ali mesmo>
- Custo estimado: <tokens, tempo do dono ou dinheiro — rotulado como estimativa>
- Autorizado pelo dono em: <data do clique, ou "não autorizado">
- Progressão durante a execução: <percentual e nota atualizados nas etapas reais>
- Evidência de conclusão: <leitura de volta, execução real, link>
- Custo real (ao fechar): <medido, para conferir contra a estimativa>
```

- **Item**: o que é, em uma frase executável, derivado do plano completo. O plano é a fonte; o painel é a vista. Item novo entra primeiro no plano, depois no painel — item que nasce só no painel não tem lugar no objetivo final e infla o progresso.
- **Coluna**: onde o item está. **Fazer agora** só contém o que pode ser executado naquele momento; o que espera intervalo de plataforma, data ou dependência vai para **Não mexer ainda**. **Rotina** nunca pede clique: se uma rotina passa a exigir decisão toda vez, ela vira item de Fazer agora ou é redesenhada. **Feito** só marca com verificação, nunca por intenção.
- **Razão do bloqueio**: obrigatória em "não mexer ainda", resumida embaixo do item. Bloqueado sem razão escrita vira esquecimento ou retrabalho: ninguém sabe se pode mexer, e ou o item apodrece ou alguém mexe antes da hora. Quando a razão some, ela é apagada e o item migra para Fazer agora.
- **Decisão do dono**: item de decisão tem campo para o dono escrever a decisão ali mesmo, no painel — não numa conversa que depois ninguém encontra.
- **Custo estimado**: tokens, tempo do dono ou dinheiro, o que for o recurso escasso daquele projeto, **rotulado como estimativa**. Estimativa não é medição; ao fechar o item, o custo real é registrado e conferido contra ela no relatório periódico, para a próxima estimativa ser melhor.
- **Autorizado pelo dono em**: a data do clique de autorização. **Autorização é ordem de execução imediata**: item autorizado não fica parado aguardando — o agente executa com progressão dinâmica visível, e se não puder executar, avisa o motivo exato no mesmo turno, nunca deixa o item parado em 0% sem aviso. Vale para todos os itens e para futuros projetos no mesmo padrão. Exceções permanentes ficam visíveis no painel: gastar qualquer valor e comercial/proposta/sensível sempre são decisão do dono, mesmo após teste aprovado ampliar a autonomia.
- **Progressão durante a execução**: percentual e nota atualizados nas etapas reais do trabalho, não só no fim. Barra que enche sozinha e conclui antes de o comando ser recebido é pior que barra nenhuma: ela mente sobre o estado.
- **Evidência de conclusão**: leitura de volta, execução real ou link. É o que autoriza mover o item para Feito. Sem evidência, o item continua onde estava, com o estado declarado.

## O mecanismo por trás do registro (técnico)

Três mecanismos sustentam o painel. **Progresso honesto**: a barra mede fundação concluída sobre fundação total planejada; rotina não entra no denominador, senão projeto em manutenção pareceria eternamente incompleto e projeto novo pareceria avançado só por ter rotina rodando. **Taxa de manutenção com critério objetivo escrito no painel** — por exemplo, N semanas de rotina estável, aprovações dentro do orçamento de tempo, zero bloqueio ou moderação, métricas sem lacuna. Atingido o critério, o desenho congela e só muda por decisão do dono ou sinal novo relevante. **Clique que não acorda o agente**: limitação técnica comum é o clique no painel não disparar o agente sozinho. A mitigação é o agente conferir o quadro ao início de cada turno ou conversa do projeto e executar item autorizado parado antes de responder outra coisa, com uma coleta periódica apenas como rede de segurança — nunca como caminho principal. Um painel por projeto grande; projeto pequeno não ganha painel, porque o custo de manter supera o ganho.

## Limites, com caso concreto

- O painel não substitui o plano: sem plano completo discriminado, o checklist vira lista de tarefas solta e o progresso vira número inventado. Caso concreto: painel com 20 itens todos em Feito e barra em 100%, mas plano sem as etapas de manutenção — o projeto parece terminado e quebra na primeira semana sem dono olhando.
- Clique de autorização vale para **aquele item exato** e dispara a execução dele. Ampliar autonomia a partir de um clique é decisão separada, registrada, com as exceções permanentes intactas.
- Custo estimado errado em série indica estimativa mal calibrada, não azar: é para isso que o custo real é registrado ao fechar e comparado no relatório.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
# Item do checklist — projeto de divulgação

- Item: publicar o artigo de atualização na plataforma X
- Coluna: feito
- Razão do bloqueio: — (não está bloqueado)
- Decisão do dono: texto aprovado na versão final em 2026-01-14
- Custo estimado: estimativa — uma sessão curta de agente, gasto zero
- Autorizado pelo dono em: 2026-01-15 (clique no painel)
- Progressão durante a execução: 5% ao reivindicar o item; 50% após publicar; 100% após leitura de volta
- Evidência de conclusão: artigo relido na página publicada, link registrado no item
- Custo real (ao fechar): medido na sessão; dentro da estimativa
```

E um item bloqueado, para contrastar:

```markdown
# Item do checklist — projeto de divulgação

- Item: corrigir o nome de exibição da conta na plataforma Y
- Coluna: não mexer ainda
- Razão do bloqueio: a plataforma só permite trocar o nome após 30 dias da criação; libera em 2026-02-01
- Custo estimado: estimativa — minutos do dono no aplicativo
- Autorizado pelo dono em: não autorizado (aguardando a data)
- Evidência de conclusão: —
```

## Regras deste registro

- **Autorizado é execução imediata**, com progressão real visível; impossibilidade é avisada no mesmo turno, com motivo exato.
- **Bloqueado sem razão escrita não existe** neste painel: razão sempre, ou o item muda de coluna.
- **Feito só com evidência** — leitura de volta, execução real ou link.
- **Estimativa rotulada como estimativa**, conferida contra o custo real ao fechar.
