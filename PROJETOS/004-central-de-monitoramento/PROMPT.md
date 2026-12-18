# Prompt pronto — Central de Monitoramento

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo uma Central de Monitoramento: um painel único que mostra o estado das suas automações, agendamentos, conexões e tarefas — o que rodou, o que falhou, o que está divergente entre fontes e o que não foi verificado. Em vez de abrir cada automação para saber se ela vive, você olha um lugar só, e o painel não finge saúde onde não há evidência.

O prompt já carrega as regras que não podem ficar de fora: refresh pelo menor intervalo entre os itens, "não verificado" em vez de "ok" sem leitura recente, auditor que registra divergência sem corrigir em silêncio e análise separada da auditoria. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: o inventário do que entra no painel vem antes do painel.
2. **Troque os placeholders**: itens monitorados, intervalo de cada um, conexões e agendamentos incluídos, visibilidade do painel, o que nunca pode aparecer e o que é alerta imediato.
3. **Confira a primeira vista:** cada item com estado, última execução, próximo disparo e resultado — e item sem registro aparecendo como "não verificado", não como "ok".
4. **Ao criar automação nova**, confira se o refresh foi recalculado pelo novo menor intervalo; painel mais lento que o item mais frequente mostra esse item sempre atrasado.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<ITENS_MONITORADOS>` | Automações, agendamentos, conexões e tarefas que entram no painel, cada um com fonte de estado. | relatório de vendas, conferência de estoque, resumo semanal, lembrete de contas |
| `<INTERVALO_DE_CADA_ITEM>` | Frequência de cada item; o menor intervalo define o refresh do painel. | diário às 08:00; a cada 6 horas; semanal às segundas; a cada 12 horas |
| `<VISIBILIDADE>` | Quem pode ver o painel: só você ou público. | privado, só eu |
| `<NUNCA_APARECE>` | Dados que nunca entram na vista, em nenhuma visibilidade. | dado pessoal, credencial, documento e valor privado |
| `<ALERTA_IMEDIATO>` | O que dispara alerta na hora, em vez de esperar a leitura do painel. | falha crítica e incidente de segurança |
| `<CANAL_DE_ALERTA>` | Onde o alerta e o resumo de rotina chegam. | meu canal de mensagens |

Nomes reais das suas automações, credenciais e valores ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero uma Central de Monitoramento seguindo a skill "Central de
Monitoramento" (SKILL.md desta pasta): um painel único que mostra
agentes, automações, conexões, tarefas e agendamentos do meu sistema.
Leia a skill inteira antes de agir e faça a entrevista de adaptação
comigo antes de montar o painel, registrando minhas respostas numa
ficha de configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Itens monitorados: <ITENS_MONITORADOS>
- Intervalo de cada item: <INTERVALO_DE_CADA_ITEM>
- Visibilidade do painel: <VISIBILIDADE>
- Nunca pode aparecer: <NUNCA_APARECE>
- Alerta imediato: <ALERTA_IMEDIATO>
- Canal de alerta e resumo: <CANAL_DE_ALERTA>

Regras do painel:
- Inventarie cada item com dono, frequência, última execução conhecida
  e fonte onde o estado fica registrado. Item sem fonte legível entra
  marcado como sem evidência, nunca excluído em silêncio nem exibido
  como saudável.
- O painel atualiza no menor intervalo entre as automações
  monitoradas. Ao criar, pausar ou remover automação, recalcule o
  mínimo e registre o novo refresh.
- Mostre por item: estado, última execução, próximo disparo,
  resultado e divergências abertas. A vista é gerada pelo template ou
  script do painel, nunca editada à mão.
- Separe fato verificado de estado presumido: item com registro
  recente é verificado; fontes em desacordo é divergente, com as
  divergências nomeadas; item sem evidência recente é "não
  verificado", nunca "ok", verde ou saudável por omissão.
- Refresh só lê e exibe estado; nunca executa a automação monitorada,
  nunca corrige e nunca apaga o que monitora.
- Rode auditores por destino comparando o que cada fonte diz sobre o
  mesmo item. Em modo sombra, o auditor registra a divergência com
  data, fonte e valores em conflito e não corrige por conta própria;
  correção é minha decisão, fora do painel e registrada.
- Mantenha análise contínua e auditoria em papéis separados: quem
  analisa não audita a própria análise. A conclusão declara o que foi
  confirmado, o que divergiu e o que continua não verificável.
- Falha crítica e incidente de segurança são alerta imediato no canal
  combinado. O resto fica registrado no painel, com resumo curto de
  rotina no ciclo combinado, sem silêncio que pareça execução.
- Painel público nunca mostra dado pessoal, credencial, documento ou
  valor privado; painel privado também não precisa mostrar
  credencial. Se faltar informação essencial, pergunte antes de
  executar e nunca complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Automações, horários e canal abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de nenhum sistema real.

```text
Quero uma Central de Monitoramento seguindo a skill "Central de
Monitoramento" (SKILL.md desta pasta): um painel único que mostra
agentes, automações, conexões, tarefas e agendamentos do meu sistema.
Leia a skill inteira antes de agir e faça a entrevista de adaptação
comigo antes de montar o painel, registrando minhas respostas numa
ficha de configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Itens monitorados: relatório de vendas, conferência de estoque,
  resumo semanal e lembrete de contas, cada um com a fonte onde o
  resultado fica registrado.
- Intervalo de cada item: relatório de vendas diário às 08:00;
  conferência de estoque a cada 6 horas; resumo semanal às segundas;
  lembrete de contas a cada 12 horas. O menor intervalo é 6 horas,
  então o painel atualiza a cada 6 horas.
- Visibilidade do painel: privado, só eu vejo.
- Nunca pode aparecer: dado pessoal, credencial, documento e valor
  privado, mesmo sendo painel privado.
- Alerta imediato: falha crítica de qualquer item e incidente de
  segurança. O resto espera minha leitura do painel.
- Canal de alerta e resumo: meu canal de mensagens; resumo curto de
  rotina uma vez por dia, separado do alerta imediato.

Regras do painel:
- Inventarie cada item com dono, frequência, última execução conhecida
  e fonte onde o estado fica registrado. Item sem fonte legível entra
  marcado como sem evidência, nunca excluído em silêncio nem exibido
  como saudável.
- O painel atualiza no menor intervalo entre as automações
  monitoradas, que neste exemplo é 6 horas. Ao criar, pausar ou
  remover automação, recalcule o mínimo e registre o novo refresh;
  se eu criar uma conferência de preços a cada 2 horas, o refresh
  passa a ser 2 horas.
- Mostre por item: estado, última execução, próximo disparo,
  resultado e divergências abertas. A vista é gerada pelo template ou
  script do painel, nunca editada à mão.
- Separe fato verificado de estado presumido: item com registro
  recente é verificado; fontes em desacordo é divergente, com as
  divergências nomeadas; item sem evidência recente é "não
  verificado", nunca "ok", verde ou saudável por omissão. Se o resumo
  semanal nunca tiver executado, ele aparece como não verificado.
- Refresh só lê e exibe estado; nunca executa a automação monitorada,
  nunca corrige e nunca apaga o que monitora.
- Rode auditores por destino comparando o que cada fonte diz sobre o
  mesmo item. Em modo sombra, o auditor registra a divergência com
  data, fonte e valores em conflito e não corrige por conta própria;
  correção é minha decisão, fora do painel e registrada.
- Mantenha análise contínua e auditoria em papéis separados: quem
  analisa não audita a própria análise. A conclusão declara o que foi
  confirmado, o que divergiu e o que continua não verificável.
- Falha crítica e incidente de segurança são alerta imediato no meu
  canal de mensagens. O resto fica registrado no painel, com o
  resumo curto diário, sem silêncio que pareça execução.
- Nunca mostre dado pessoal, credencial, documento ou valor privado
  no painel. Se faltar informação essencial, pergunte antes de
  executar e nunca complete lacuna apresentando presunção como fato.
```

Resultado esperado desse pedido, em linguagem simples: a primeira vista mostra os 4 itens com estados distintos — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), 2 verificados, 1 divergente com as divergências nomeadas e 1 não verificado — e o refresh de 6 horas derivado do item mais frequente, recalculado quando um item novo mais frequente aparecer.

## Como conferir a resposta do agente

- **Refresh derivado, não chutado:** o intervalo do painel é o menor entre os itens, com a conta visível.
- **"Não verificado" presente onde falta evidência:** painel todo verde na primeira vista, com item que nunca rodou, reprova.
- **Divergência nomeada:** fonte, data e valores em conflito, sem correção silenciosa.
- **Soma que fecha:** verificados + divergentes + não verificados = total do inventário.
- **Nada sensível na vista:** nenhum dado pessoal, credencial, documento ou valor privado, em qualquer visibilidade.

## Limites deste prompt

O prompt pede o painel; ele não prova execução que a fonte não registrou nem conserta divergência sozinho — auditor em modo sombra registra, e a correção é decisão de quem mantém o sistema. Prova de execução é a vista gerada no ciclo mais o registro de divergências, conferidos contra as fontes. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Listar itens sem dizer onde o estado de cada um fica registrado**, e o painel nascer sem fonte para ler.
- **Escolher refresh fixo por gosto**, mais lento que a automação mais frequente.
- **Pedir painel público sem listar o que nunca aparece.**
- **Pedir alerta para tudo**, até o canal virar ruído ignorado.

## Critério de pronto e evidência

O pedido está bem executado quando o inventário está registrado com fonte por item, o refresh é o menor intervalo e foi recalculado na última mudança, cada item exibe estado com última execução e próximo disparo, os três estados são distintos sem "ok" sem evidência, os auditores registram divergência em modo sombra, análise e auditoria são papéis separados e o alerta imediato está configurado no canal combinado.

## Privacidade

O painel mostra estado de automações, não dados da pessoa: credencial, documento e valor privado nunca entram na vista nem no prompt. Neste arquivo público só entram o método e exemplos fictícios. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
