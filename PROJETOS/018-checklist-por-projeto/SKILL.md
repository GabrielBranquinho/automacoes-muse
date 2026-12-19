---
name: checklist-por-projeto
description: Organizar projeto grande com checklist autorizado pelo dono — painel único derivado do plano completo até o objetivo final e a taxa de manutenção, colunas Feito, Fazer agora, Rotina e Não mexer ainda com razão, custo estimado por item, progresso medido e autorização como ordem de execução imediata com progressão dinâmica, exceções permanentes de gasto e comercial/sensível sempre do dono.
---

# Organização de projetos grandes com checklist autorizado pelo dono — SKILL

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA (Muse, Claude Code ou outra) e peça para executar. A IA deve fazer a entrevista de adaptação abaixo antes de começar e nunca presumir os dados do autor original. Genérico aqui significa **adaptável por placeholders**, nunca raso: o método vem completo, com mecanismo, exemplo preenchido e limites; os valores são os seus.

## O que é, em linguagem simples

Projeto grande com agente de IA gera plano longo em arquivo e conversa longa no chat. Para saber o que falta, o dono precisa reler tudo; para autorizar o próximo passo, precisa escrever o comando de novo. O estado do projeto fica espalhado, e cada retomada custa contexto dos dois lados — e item autorizado parado sem ninguém perceber é o defeito mais caro, porque o dono acha que está andando.

Este projeto é o **painel único de checklist** de cada projeto grande: uma vista viva derivada do plano completo até o objetivo final, em quatro colunas — **Feito**, **Fazer agora**, **Rotina** e **Não mexer ainda** (com a razão escrita). O dono autoriza clicando (ou marcando) o item em Fazer agora; **autorização é ordem de execução imediata**, com progressão dinâmica visível durante a execução, nunca item parado em 0% sem aviso. Cada item mostra custo estimado do recurso escasso, e o painel mostra o progresso até a **taxa de manutenção**: o ponto em que a rotina roda estável sem mudança nova nem validação extra. Serve para quem toca projeto grande com agente e quer responder "onde estamos, o que falta e o que eu preciso decidir" olhando um painel, não a memória.

## Quando usar e quando não usar

Use quando o projeto tem plano discriminado até um objetivo final, vários itens executáveis em momentos diferentes, rotinas recorrentes e decisões que só o dono toma. Não use em projeto pequeno: painel custa manter, e projeto de uma tarde não ganha painel — custo maior que o ganho vira burocracia abandonada. Não use como substituto do plano: sem plano completo discriminado, o checklist vira lista de tarefas solta e o progresso vira número inventado. Não use para autorizar o que é exceção permanente: gastar qualquer valor e comercial/proposta/sensível são sempre decisão do dono, item a item, mesmo com o painel aprovado.

## Entrevista de adaptação (antes de começar)

1. Qual é o projeto, o objetivo final e onde mora o plano completo discriminado (a fonte da qual o painel deriva)?
2. Onde o painel vive (espaço, página ou documento vivo) e como o dono autoriza um item — clique, marcação, campo de decisão escrita?
3. Qual é o recurso escasso a estimar por item (tokens, tempo do dono, dinheiro) e como conferir a estimativa contra o consumo real?
4. Quais rotinas recorrentes existem, em que ritmo, e onde elas reportam sem pedir clique?
5. Qual é o critério objetivo de taxa de manutenção (ex.: N semanas de rotina estável, aprovações dentro do orçamento de tempo, zero bloqueio, métricas sem lacuna)?
6. Quais são as exceções permanentes visíveis no painel e o que nunca executa só pelo clique?

Registre as respostas na configuração abaixo, confirmadas pelo dono, antes de montar o painel. Campo sem resposta conhecida vira pergunta exata, nunca presunção.

## Como usar, passo a passo

1. **Escreva o plano completo** até o objetivo final, discriminado em itens executáveis. O plano é a fonte; o painel é a vista. Item novo entra primeiro no plano, depois no painel — nunca o contrário.
2. **Derive o painel** classificando cada item: Feito (executado e verificado), Fazer agora (acionável neste momento, sem depender de intervalo externo nem de outra etapa), Rotina (recorrente, roda sozinho no ritmo definido) ou Não mexer ainda (bloqueado, com a razão resumida escrita embaixo: regra da plataforma, dependência, data, decisão pendente). Bloqueado sem razão escrita vira esquecimento ou retrabalho.
3. **Estime o custo por item** no recurso escasso, rotulado como estimativa, e defina o critério objetivo de taxa de manutenção no próprio painel.
4. **O dono autoriza** os itens de Fazer agora que quer executar; a autorização fica registrada com data. Item de decisão tem campo para o dono escrever a decisão ali mesmo.
5. **Execute um de cada vez, na hora.** Autorização registrada é execução imediata: progressão (percentual e nota da etapa real) atualizada durante o trabalho, não só no fim, e nunca barra que enche sozinha sem etapa correspondente. Se não puder executar, avise o motivo exato no mesmo turno — nunca deixe o item parado em 0% sem aviso. Vale para todos os itens e para futuros projetos no mesmo padrão, não só para o item da vez.
6. **Verifique antes de marcar Feito:** leitura de volta, execução real ou evidência conferível. Feito nunca se marca por intenção, e quem fez não é o único a conferir quando o item sai com o nome do dono.
7. **Rotina roda no ritmo próprio** e reporta em lote, sem pedir clique. Se uma rotina passa a exigir decisão toda vez, ela vira item de Fazer agora ou é redesenhada — rotina que pede clique deixou de ser rotina.
8. **Item bloqueado destrava quando a razão some:** a razão é apagada, o item migra para Fazer agora e a migração fica registrada.
9. **Progresso é medido, não sentido:** fundação concluída sobre fundação total planejada; rotina não entra no denominador. Custo estimado é conferido contra o consumo real no relatório periódico, e divergência grande corrige a estimativa dos próximos itens.
10. **Taxa de manutenção atingida** pelo critério objetivo, por N semanas seguidas: declare manutenção, congele o desenho e mantenha só rotina + lote periódico. Depois disso, mudança só por decisão do dono ou sinal novo relevante — ampliar autonomia é decisão separada e registrada, com as exceções permanentes intactas.

## O mecanismo, em linguagem técnica

O mecanismo é **estado externo único com autorização registrada e progressão da etapa real**. Três peças: (1) o plano completo como fonte de verdade — o painel nunca contém item que o plano não contém; (2) a classificação em quatro estados mutuamente exclusivos, em que Fazer agora só contém o executável agora (o que espera intervalo de plataforma, data ou dependência mora em Não mexer ainda com a razão, para o dono não autorizar o que não pode andar); (3) o registro de autorização com data como gatilho de execução, com progressão escrita a cada etapa real concluída. A limitação técnica comum é honesta: em muitos painéis, o clique não acorda o agente sozinho. A mitigação é o agente conferir o quadro ao início de cada turno/conversa do projeto e executar item autorizado parado antes de responder outra coisa, com uma coleta periódica (ex.: monitoramento diário) apenas como rede de segurança, nunca como caminho principal. Onde o ambiente permite, um vigia de estado (script local que observa o arquivo/página do painel e acorda o agente ao detectar mudança) reduz a latência — mas vigia detecta mudança de estado, não intenção: quem decide o que a mudança significa continua sendo o agente lendo o quadro.

## Portões de aprovação

- Autorização vale para aquele item exato, como está escrito; escopo novo que surge durante a execução vira item novo no plano e no painel, não entra de carona.
- Exceções permanentes ficam visíveis no painel: gastar qualquer valor e comercial/proposta/sensível sempre são decisão do dono, mesmo após período de teste aprovado ampliar a autonomia do agente. Item dessas classes nunca executa só pelo clique genérico.
- Feito só com verificação registrada; progressão só com etapa real. Barra em 100% sem evidência é defeito, não conclusão.
- Congelar na taxa de manutenção e ampliar autonomia são decisões do dono, registradas com data e critério.
- Dado desconhecido vira pergunta exata ao dono; a etapa só conclui após a resposta.

## Configuração de exemplo (placeholders)

```yaml
projeto: "<nome do projeto grande>"
objetivo_final: "<resultado final em uma frase conferível>"
plano_fonte: "<onde mora o plano completo discriminado>"
painel: "<espaço, página ou documento vivo do checklist>"
como_autorizar: "<clique, marcação ou campo de decisão escrita>"
recurso_escasso: "<tokens | tempo do dono | dinheiro>"
rotinas: "<lista com ritmo e canal de relatório em lote>"
criterio_taxa_manutencao: "<critério objetivo, ex.: N semanas estáveis sem bloqueio>"
excecoes_permanentes: ["gastar qualquer valor", "comercial/proposta/sensível"]
```

## Template embutido (placeholders)

```markdown
# Checklist — <PROJETO> — objetivo: <OBJETIVO FINAL>
Progresso da fundação: <FEITOS>/<TOTAL PLANEJADO> (<PERCENTUAL>%) · Taxa de manutenção: <CRITÉRIO E ESTADO>

## Feito
- [x] <item> — evidência: <leitura de volta/execução/registro> — <DATA>

## Fazer agora (autorizar = executar na hora)
- [ ] <item acionável agora> — custo estimado: <ESTIMATIVA ROTULADA> — autorizado em: <DATA OU VAZIO>

## Rotina (roda sozinho, reporta em lote)
- <rotina> — ritmo: <RITMO> — último relatório: <DATA>

## Não mexer ainda
- <item bloqueado> — razão: <regra/dependência/data/decisão pendente>
```

## Exemplo preenchido (fictício)

Projeto, itens e números abaixo são inventados para mostrar o método.

**Entrada.** Uma pessoa fictícia monta, com o agente, uma loja online de cerâmica: plano completo com 20 itens de fundação (catálogo, pagamentos, frete, páginas, testes) e 3 rotinas (conferir pedidos, responder avaliações, relatório semanal).

**O que acontece.** O painel nasce derivado do plano: 6 itens em Feito com evidência, 5 em Fazer agora, 3 rotinas e 6 em Não mexer ainda — um deles, "ativar pagamento por boleto", bloqueado com a razão "aguardando aprovação da conta no provedor, prevista para a semana que vem". Ela autoriza dois itens de Fazer agora; o primeiro executa na hora com progressão 10% → 45% → 80% → 100% acompanhando etapas reais e fecha com leitura de volta da página publicada. O segundo não pode executar porque depende de uma foto que só ela tem: no mesmo turno, o agente avisa o motivo exato e o item volta para Não mexer ainda com a razão escrita, em vez de ficar parado em 0% fingindo andamento. Uma ideia nova surgida no meio ("clube de assinatura") entra no plano e no painel como item futuro, sem invadir a execução corrente.

**Resultado entregue.** Progresso de 7/20 itens de fundação (35%), rotinas fora do denominador, nenhum item autorizado parado sem aviso e a decisão pendente visível com razão — a retomada seguinte começa pelo painel, não pela releitura da conversa.

## Limites, com caso concreto

- **Painel sem plano completo é lista solta.** Caso concreto: itens entram direto no painel, o denominador do progresso muda a cada semana e o percentual vira número inventado que sobe e desce sem trabalho correspondente.
- **Clique pode não acordar o agente.** Em painel sem vigia, autorização registrada só é vista na próxima conferência do quadro; declarar "execução imediata" sem a mitigação de conferir ao início de cada turno é promessa que o mecanismo não cumpre.
- **Custo estimado não é medição.** Estimativa rotulada e conferida contra o real orienta prioridade; tratada como fatura, ela pune item bom e premia item subestimado.
- **Progressão falsa é pior que nenhuma.** Barra que enche por tempo decorrido, e não por etapa real, faz o dono confiar num andamento que não existe.
- **Taxa de manutenção sem critério objetivo nunca chega** — ou chega por cansaço. O critério escrito antes é o que separa manutenção de abandono.

## Critério de pronto e evidência

O painel está pronto quando: deriva do plano completo sem item órfão; cada item está numa única coluna, com razão escrita nos bloqueados; custo estimado rotulado por item; critério de taxa de manutenção escrito; exceções permanentes visíveis; e o caminho de autorização até a execução está testado com um item real, incluindo o aviso no mesmo turno quando algo impede. A evidência é o próprio painel com datas, autorizações e verificações registradas, conferível contra o plano.

## Testes de aceitação

1. Autorizar um item executável e confirmar execução imediata com progressão por etapa real e Feito só após verificação.
2. Autorizar um item que depende de dado do dono e confirmar aviso do motivo exato no mesmo turno, sem item parado em 0% sem aviso.
3. Tentar marcar Feito sem evidência e confirmar a recusa do método.
4. Item bloqueado cuja razão some migra para Fazer agora com a razão apagada e registro da migração.
5. Rotina que passa a pedir decisão é reclassificada, não continua pedindo clique como rotina.
6. Conferir o progresso: feitos sobre total planejado, rotina fora do denominador, percentual recalculado bate.

## Erros comuns e bloqueios

- Item autorizado parado porque ninguém conferiu o quadro: mitigação é conferência ao início de cada turno e coleta periódica como rede de segurança.
- Fazer agora cheio de item que depende de data ou de terceiro: reclassificar para Não mexer ainda com a razão.
- Escopo novo entrando de carona na execução autorizada: vira item novo, com autorização própria.
- Decisão do dono registrada no item errado disparando efeito no item certo: registrar e conferir o item antes de qualquer efeito, principalmente comercial.
- Painel virando arquivo morto: se o dono parou de olhar, o problema é o desenho (colunas, ritmo de relatório), não a disciplina dele — redesenhar ou aposentar declarando.

## Privacidade

O painel guarda estado de projeto, não dado pessoal: nada de documento, telefone, endereço completo, credencial ou valor privado em item, razão de bloqueio ou evidência. Exemplo dentro do painel é fictício e declarado. Credencial fica no cofre do ambiente; no painel, no máximo a referência a onde ela mora.
