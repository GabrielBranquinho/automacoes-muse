# Workflow — Central de Monitoramento

## Para que serve este arquivo, em linguagem simples

Este arquivo é o **roteiro de execução** da Central de Monitoramento: um painel único que mostra, num lugar só, o estado dos agentes, automações, conexões, tarefas e agendamentos do sistema — o que rodou, o que falhou, o que está divergente entre fontes e o que simplesmente não foi verificado. Em vez de abrir cada automação para saber se ela vive, a pessoa olha o painel e enxerga o conjunto, com a honestidade de quem separa fato conferido de estado presumido.

A regra completa, com a entrevista de adaptação, está em [`SKILL.md`](SKILL.md). Aqui está a sequência: o que cada etapa recebe, o que ela entrega e onde ela para. Painel que mostra "ok" sem leitura recente é pior que painel nenhum: ele transforma ausência de evidência em falsa tranquilidade.

## Antes de começar: o que precisa existir

- **Inventário inicial do que entra no painel:** automações, agendamentos, conexões e tarefas, cada um com dono, frequência e fonte onde o estado fica registrado.
- **Intervalo de cada item**, para a regra de refresh poder ser calculada (etapa 2).
- **Decisão de visibilidade:** painel só para a pessoa ou público — e, nos dois casos, a lista do que nunca pode aparecer: dado pessoal, credencial, documento e valor privado.
- **O que é alerta imediato e o que é só registro**, combinado na entrevista: falha crítica e incidente de segurança alertam na hora; o resto espera a leitura do painel.

Sem fonte de estado registrada por item, o painel não tem o que ler — e item sem fonte entra como "não verificado", nunca como saudável por omissão.

## Fluxo passo a passo

### Etapa 1 — Inventariar o que será monitorado

**Entrada:** respostas da entrevista de adaptação. **Ação:** listar automações, agendamentos, conexões e tarefas com dono, frequência, última execução conhecida e fonte de estado de cada um. **Saída:** inventário registrado, que é a lista oficial do painel. **Portão:** item sem fonte legível não é excluído em silêncio nem exibido como ok: entra marcado como sem evidência, para a lacuna ficar visível até ganhar fonte.

### Etapa 2 — Definir a regra de refresh pelo menor intervalo

**Entrada:** intervalos de todos os itens do inventário. **Ação:** o painel atualiza no **menor intervalo entre as automações monitoradas**. Ao criar, pausar ou remover automação, recalcular o mínimo e registrar o novo refresh. **Saída:** intervalo de atualização do painel, derivado dos itens e não escolhido por gosto. **Por que assim:** se a automação mais frequente roda a cada hora e o painel atualiza uma vez por dia, o painel mostra essa automação sempre atrasada — o defeito aparece justamente no item que mais importa acompanhar. **Reprova se:** surgir automação mais frequente e ninguém recalcular o mínimo.

### Etapa 3 — Montar a vista por item

**Entrada:** leitura das fontes de estado no ciclo de refresh. **Ação:** mostrar, por item, estado, última execução, próximo disparo, resultado e divergências abertas. **Saída:** vista única e atualizada do conjunto, gerada pelo template ou script do painel. **Portão:** refresh só lê e exibe estado; nunca executa a automação monitorada. Painel que dispara o que deveria só observar mistura os papéis e pode causar o efeito que ele deveria apenas relatar. Editar o painel à mão, fora da geração automática, também reprova: a próxima geração sobrescreve a edição ou, pior, a edição quebra a geração.

### Etapa 4 — Separar fato verificado de estado presumido

**Entrada:** o que cada fonte realmente registrou, com data e hora. **Ação:** classificar cada item pelo que há de evidência: **verificado**, quando há registro recente de execução e resultado; **divergente**, quando fontes discordam entre si; **não verificado**, quando não há evidência recente — item criado e nunca executado, fonte silenciosa, leitura que falhou. **Saída:** três estados distintos e visíveis, sem maquiagem. **Reprova se:** item sem evidência aparecer como "ok", verde ou saudável. Ausência de registro é um fato sobre a fonte, e o painel declara esse fato em vez de presumir saúde.

### Etapa 5 — Rodar auditores por destino, em modo sombra

**Entrada:** destinos onde o sistema grava estado — repositório, notas, arquivos, planilhas, conforme a configuração. **Ação:** auditores comparam o que cada fonte diz sobre o mesmo item e registram divergência com data, fonte e valores em conflito. Em **modo sombra**, o auditor registra e não corrige por conta própria: correção é decisão de quem mantém o sistema, com o registro da divergência como evidência. **Saída:** divergências abertas nomeadas no painel e no registro, no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md). **Portão:** divergência resolvida em silêncio, escolhendo o valor mais conveniente, apaga a evidência do problema que a causou.

### Etapa 6 — Manter análise e auditoria em papéis separados

**Entrada:** vista do painel e divergências registradas. **Ação:** a análise contínua interpreta o estado e propõe ação; a auditoria confere a análise contra as fontes. Quem analisa não é quem audita a própria análise — o mesmo princípio de quem faz não verifica o próprio trabalho. **Saída:** conclusões auditadas, com o que foi confirmado, o que divergiu e o que continua não verificável. **Reprova se:** o mesmo papel produzir a conclusão e declará-la conferida.

### Etapa 7 — Alertar o crítico e registrar o resto

**Entrada:** estados e divergências do ciclo. **Ação:** falha crítica e incidente de segurança geram alerta imediato no canal combinado; os demais estados ficam registrados no painel para leitura no ciclo da pessoa. Rotina sem novidade segue o resumo curto combinado, sem silêncio que pareça execução. **Saída:** alerta entregue quando o critério dispara, e registro do ciclo sempre. **Portão:** alerta para tudo vira ruído ignorado; alerta para nada transforma o painel em arquivo morto. O critério é o combinado na entrevista, não o humor do ciclo.

## Portões de aprovação (resumo)

- Painel público nunca mostra dado pessoal, credencial, documento ou valor privado; painel privado também não precisa mostrar credencial.
- Refresh lê e exibe; nunca executa, corrige ou apaga o que monitora.
- Correção de divergência é decisão de quem mantém o sistema, fora do modo sombra e registrada.
- Item sem evidência recente é "não verificado", sem exceção por conveniência.

## Exemplo preenchido (fictício)

Automações, horários e resultados abaixo são inventados para mostrar o roteiro inteiro; não são dados de nenhum sistema real.

**Etapa 1 — inventário.** Uma pessoa fictícia monitora quatro itens: relatório de vendas diário às 08:00, conferência de estoque a cada 6 horas, resumo semanal às segundas e lembrete de contas a cada 12 horas. Cada um tem dono, frequência e fonte de estado registrada; o painel é privado.

**Etapa 2 — regra de refresh.** O menor intervalo entre os itens é o da conferência de estoque, 6 horas; o painel atualiza a cada 6 horas. Duas semanas depois, a pessoa cria uma automação nova de conferência de preços a cada 2 horas: o menor intervalo cai de 6 para 2 horas e o refresh é recalculado para 2 horas, com o registro da mudança. Sem o recálculo, o item novo apareceria sempre atrasado.

**Etapas 3 e 4 — vista e estados.** Num ciclo de atualização, o painel lê as fontes e monta a vista. Relatório de vendas: última execução hoje às 08:00, resultado registrado, próximo disparo amanhã às 08:00 — estado verificado. Conferência de estoque: última execução há 6 horas, com 2 divergências abertas entre o sistema de estoque e a planilha — estado divergente, divergências nomeadas. Resumo semanal: nenhuma execução registrada na fonte desde a criação — estado **"não verificado"**, nunca "ok". Lembrete de contas: executado há 12 horas, resultado registrado — verificado. A conta do ciclo fecha: 2 verificados, 1 divergente e 1 não verificado somam os 4 itens do inventário; quando a automação de preços entrar, o total passa a 5 e a soma precisa acompanhar.

**Etapa 5 — auditor em modo sombra.** O auditor do destino planilha compara estoque do sistema e da planilha, registra as 2 divergências com data, fonte e valores em conflito, e não corrige nenhuma das duas. A correção é decisão da pessoa, tomada com o registro na frente.

**Etapas 6 e 7 — papéis e alerta.** A análise do ciclo conclui que o resumo semanal nunca executou; a auditoria, em papel separado, confere a fonte e confirma a ausência de registro — conclusão auditada, não autoaprovada. Como nenhum critério de alerta imediato disparou, o ciclo fica registrado e entra no resumo curto combinado; se a conferência de estoque tivesse falhado por completo, o alerta sairia na hora.

**Resultado do exemplo:** uma vista única onde fato verificado, divergência aberta e item não verificado são três estados distintos, refresh coerente com o item mais frequente e nenhuma correção silenciosa.

## Limites, com caso concreto

- **O painel mostra o estado registrado nas fontes; não prova execução que a fonte não registrou.** Caso concreto: automação externa que roda mas não grava resultado aparece como "não verificado" — o painel está certo sobre a evidência e não pode inventar a execução.
- **Fonte silenciosa não é fonte saudável.** Item que parou de registrar pode ter parado de rodar ou só de registrar; o painel declara a ausência e a investigação é humana ou de outro processo.
- **Refresh tem latência por desenho.** Entre um ciclo e outro, o painel mostra o passado recente; o menor intervalo reduz esse atraso, não o elimina.
- **Auditor em modo sombra não conserta.** Divergência registrada continua aberta até alguém decidir e corrigir fora do painel.

Limites completos, com mitigação de cada um, em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns neste roteiro

- **Mostrar "ok" sem leitura recente**, transformando ausência de evidência em tranquilidade.
- **Esquecer de recalcular o refresh** quando surge automação mais frequente que o painel.
- **Editar o painel à mão** e quebrar a geração automática, ou ver a edição sumir no próximo ciclo.
- **Refresh que executa o monitorado**, misturando observação com ação.
- **Auditor corrigindo em silêncio** e apagando a evidência da divergência.
- **Mesmo papel analisando e auditando**, com a conclusão se autoaprovando.

## Critério de pronto e evidência

O painel está pronto quando: o inventário está registrado com fonte por item; o refresh é o menor intervalo entre os itens e foi recalculado na última mudança do inventário; cada item exibe estado, última execução, próximo disparo, resultado e divergências; verificado, divergente e não verificado são estados distintos, sem "ok" sem evidência; os auditores rodam em modo sombra com divergências registradas; análise e auditoria são papéis separados; e o critério de alerta imediato está configurado. A evidência é a vista gerada no ciclo mais o registro de divergências — estado lido da fonte, nunca impressão de que está tudo bem.

## Privacidade

O painel mostra estado de automações, não a vida da pessoa: dado pessoal, credencial, documento e valor privado nunca entram na vista, pública ou privada. Neste projeto público só entra o método, com automações e horários fictícios declarados. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
