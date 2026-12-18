# Prompt pronto — Checklist por projeto grande (do plano à manutenção)

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo o painel de checklist do seu projeto grande: a partir do plano completo até o objetivo final, o agente deriva um painel vivo com quatro colunas — Feito, Fazer agora para você clicar e autorizar, Rotina que roda sozinha sem clique e Não mexer ainda com a razão de cada bloqueado resumida embaixo —, custo estimado por item, barra de progresso da fundação e critério objetivo da taxa de manutenção. É o antídoto contra plano longo em arquivo e conversa longa no chat, onde saber o que falta exige reler tudo e autorizar o próximo passo exige reescrever o comando.

O prompt já carrega as regras que não podem ficar de fora: o plano é a fonte e o painel é a vista; item autorizado é execução imediata com progressão visível; Feito só com verificação e evidência; rotina nunca pede clique; e gastar ou decidir comercial e sensível continua sempre sua decisão. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) e escreva o plano completo do projeto até o objetivo final, discriminado — sem plano, não há painel honesto.
2. **Troque os placeholders**: objetivo final e plano, onde o painel vive, recurso escasso do custo estimado, critério de taxa de manutenção e exceções permanentes.
3. **Confira o painel derivado**: quatro colunas, bloqueado com razão, custo por item e progresso só sobre a fundação. Item novo entra primeiro no plano, depois no painel.
4. **Clique nos itens de Fazer agora** que quer executar e acompanhe a progressão; rotina não pede clique e só aparece no relatório em lote.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<PROJETO_E_OBJETIVO_FINAL>` | O projeto grande e o objetivo final do plano completo. | horta comunitária do bairro, até a primeira colheita |
| `<PLANO_COMPLETO>` | Onde o plano completo discriminado está registrado, como fonte do painel. | arquivo do plano do projeto, item a item até o objetivo |
| `<ONDE_PAINEL>` | Espaço, página ou documento vivo onde o painel fica. | página do painel do projeto, uma só |
| `<RECURSO_ESCASSO_CUSTO>` | Recurso do custo estimado por item: tokens, seu tempo ou dinheiro. | horas de trabalho voluntário e meu tempo de coordenação |
| `<CRITERIO_TAXA_MANUTENCAO>` | Critério objetivo para declarar a taxa de manutenção e congelar o desenho. | 4 semanas seguidas de rotina estável, sem item novo de fundação |
| `<EXCECOES_PERMANENTES>` | O que sempre é sua decisão, visível no painel mesmo com autonomia ampliada. | gastar qualquer valor e qualquer decisão comercial ou sensível |

Painel, plano e registros reais ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você trabalhe com a skill "Checklist por projeto grande"
(SKILL.md desta pasta). Leia a skill inteira antes de agir e monte
o painel a partir do plano completo, não de memória solta.

Meu ponto de partida:
- Projeto e objetivo final: <PROJETO_E_OBJETIVO_FINAL>
- Plano completo discriminado, como fonte do painel:
  <PLANO_COMPLETO>
- Onde o painel vive: <ONDE_PAINEL>
- Recurso escasso para o custo estimado por item:
  <RECURSO_ESCASSO_CUSTO>
- Critério objetivo da taxa de manutenção:
  <CRITERIO_TAXA_MANUTENCAO>
- Exceções permanentes, sempre minha decisão:
  <EXCECOES_PERMANENTES>

Regras do painel:
- Um painel por projeto grande; projeto pequeno não ganha painel.
  O plano completo é a fonte e o painel é a vista: item novo entra
  primeiro no plano, depois no painel. Sem plano completo
  discriminado, não crie painel nem progresso inventado.
- Derive as quatro colunas do plano: Feito, que você marca
  conforme executa e verifica; Fazer agora, só o acionável neste
  momento, que não depende de intervalo externo nem de outra
  etapa, para eu clicar e autorizar; Rotina, recorrente, sem
  clique; e Não mexer ainda, cada bloqueado com a razão resumida
  embaixo — regra da plataforma, dependência, data ou decisão
  pendente. Item de decisão tem campo para eu escrever a decisão
  ali mesmo.
- Mostre custo estimado por item no recurso escasso combinado,
  rotulado como estimativa e conferido contra o consumo real no
  relatório periódico. Custo estimado não é medição.
- Barra de progresso da fundação: fundação concluída sobre
  fundação total planejada. Rotina não entra no denominador.
- Meu clique em Fazer agora registra autorização com data e vale
  para aquele item exato. Autorização é ordem de execução
  imediata: execute um de cada vez, com progressão dinâmica
  visível — percentual e nota atualizados durante a execução,
  correspondendo à etapa real, nunca barra que enche sozinha. Se
  não puder executar, avise o motivo exato no mesmo turno; nunca
  deixe item autorizado parado em 0% sem aviso. Como o clique pode
  não acordar você sozinho, confira o quadro ao início de cada
  turno ou conversa do projeto e execute item autorizado parado
  antes de responder outra coisa; coleta periódica é só rede de
  segurança, nunca o caminho principal.
- Feito só com verificação — leitura de volta, execução real ou
  evidência — nunca por intenção, sempre a partir do plano
  completo. Registre evidência e custo real contra o estimado.
- Rotina roda no ritmo próprio e reporta em lote, sem pedir
  clique. Se uma rotina passar a exigir decisão toda vez, ela vira
  item de Fazer agora ou é redesenhada.
- Bloqueado destrava quando a razão some: apague a razão e migre o
  item para Fazer agora, onde ele aguarda meu clique.
- Atingido o critério objetivo de taxa de manutenção pelo período
  combinado, declare a manutenção, congele o desenho e mantenha só
  rotina e lote periódico. Depois disso, o desenho só muda por
  minha decisão ou sinal novo relevante; ampliar autonomia é
  decisão separada e registrada.
- As exceções permanentes ficam visíveis no painel e valem sempre,
  inclusive dentro da rotina e após teste aprovado ampliar sua
  autonomia: gastar qualquer valor e comercial, proposta ou
  sensível são minha decisão sobre o item exato.
- Se faltar informação essencial, pergunte antes de montar o
  painel. Nunca complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Abaixo, o mesmo prompt com todos os placeholders trocados por valores inventados, para mostrar o nível de detalhe esperado. Projeto, valores e datas são fictícios.

```text
Quero que você trabalhe com a skill "Checklist por projeto grande"
(SKILL.md desta pasta). Leia a skill inteira antes de agir e monte
o painel a partir do plano completo, não de memória solta.

Meu ponto de partida:
- Projeto e objetivo final: horta comunitária do bairro, do
  terreno vazio até a primeira colheita distribuída entre os
  voluntários
- Plano completo discriminado, como fonte do painel: arquivo do
  plano da horta, com os 10 itens de fundação discriminados até a
  primeira colheita, mais as rotinas recorrentes
- Onde o painel vive: página única do painel da horta, com as
  quatro colunas e a barra de progresso da fundação
- Recurso escasso para o custo estimado por item: horas de
  trabalho voluntário e meu tempo de coordenação, estimados por
  item e conferidos contra o real no relatório semanal
- Critério objetivo da taxa de manutenção: 4 semanas seguidas de
  rotina estável, sem item novo de fundação e com o relatório
  semanal sem lacuna; atingido isso, declarar manutenção e
  congelar o desenho
- Exceções permanentes, sempre minha decisão: gastar qualquer
  valor, inclusive compra de material dentro da rotina, e qualquer
  decisão comercial ou sensível do projeto

Regras do painel:
- Um painel por projeto grande; projeto pequeno não ganha painel.
  O plano completo é a fonte e o painel é a vista: item novo entra
  primeiro no plano, depois no painel. Sem plano completo
  discriminado, não crie painel nem progresso inventado.
- Derive as quatro colunas do plano: Feito, que você marca
  conforme executa e verifica; Fazer agora, só o acionável neste
  momento, que não depende de intervalo externo nem de outra
  etapa, para eu clicar e autorizar; Rotina, recorrente, sem
  clique; e Não mexer ainda, cada bloqueado com a razão resumida
  embaixo — regra da plataforma, dependência, data ou decisão
  pendente. Item de decisão tem campo para eu escrever a decisão
  ali mesmo.
- Mostre custo estimado por item no recurso escasso combinado,
  rotulado como estimativa e conferido contra o consumo real no
  relatório periódico. Custo estimado não é medição.
- Barra de progresso da fundação: fundação concluída sobre
  fundação total planejada. Rotina não entra no denominador.
- Meu clique em Fazer agora registra autorização com data e vale
  para aquele item exato. Autorização é ordem de execução
  imediata: execute um de cada vez, com progressão dinâmica
  visível — percentual e nota atualizados durante a execução,
  correspondendo à etapa real, nunca barra que enche sozinha. Se
  não puder executar, avise o motivo exato no mesmo turno; nunca
  deixe item autorizado parado em 0% sem aviso. Como o clique pode
  não acordar você sozinho, confira o quadro ao início de cada
  turno ou conversa do projeto e execute item autorizado parado
  antes de responder outra coisa; coleta periódica é só rede de
  segurança, nunca o caminho principal.
- Feito só com verificação — leitura de volta, execução real ou
  evidência — nunca por intenção, sempre a partir do plano
  completo. Registre evidência e custo real contra o estimado.
- Rotina roda no ritmo próprio e reporta em lote, sem pedir
  clique. Se uma rotina passar a exigir decisão toda vez, ela vira
  item de Fazer agora ou é redesenhada.
- Bloqueado destrava quando a razão some: apague a razão e migre o
  item para Fazer agora, onde ele aguarda meu clique.
- Atingido o critério objetivo de taxa de manutenção pelo período
  combinado, declare a manutenção, congele o desenho e mantenha só
  rotina e lote periódico. Depois disso, o desenho só muda por
  minha decisão ou sinal novo relevante; ampliar autonomia é
  decisão separada e registrada.
- As exceções permanentes ficam visíveis no painel e valem sempre,
  inclusive dentro da rotina e após teste aprovado ampliar sua
  autonomia: gastar qualquer valor e comercial, proposta ou
  sensível são minha decisão sobre o item exato.
- Se faltar informação essencial, pergunte antes de montar o
  painel. Nunca complete lacuna apresentando presunção como fato.
```

## Como conferir a resposta do agente

- **Painel derivado do plano:** quatro colunas rastreáveis ao plano completo, sem item que só existe no painel.
- **Bloqueado com razão:** cada item de Não mexer ainda traz a razão resumida e, quando houver, a data de destrave.
- **Progresso honesto:** fundação concluída sobre fundação total, rotina fora do denominador, e custo estimado rotulado e conferido contra o real.
- **Autorização executada:** item clicado anda com progressão real ou recebe motivo exato no mesmo turno — nunca 0% parado sem aviso.
- **Feito com evidência:** verificação registrada, não intenção; rotina sem clique, reportando em lote.

## Limites deste prompt

O prompt pede o painel; ele não substitui o plano — sem plano completo discriminado, o checklist vira lista solta e o progresso, número inventado. Custo estimado não é medição, o clique pode não acordar o agente sozinho sem a conferência do quadro a cada turno, e declarar manutenção sem o critério objetivo cumprido é só parar de olhar. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Pedir painel sem plano completo**, e receber progresso inventado com barra bonita.
- **Aceitar bloqueado sem razão escrita**, que vira esquecimento ou retrabalho.
- **Autorizar e não acompanhar a progressão**, deixando item parado sem aviso.
- **Deixar rotina pedir clique toda vez**, em vez de virar Fazer agora ou ser redesenhada.

## Critério de pronto e evidência

O pedido está bem executado quando projeto, plano, painel, recurso de custo, critério de manutenção e exceções estão registrados; o painel deriva do plano com as quatro colunas, custo por item e progresso só sobre a fundação; o primeiro item autorizado é executado de imediato com progressão real, verificado e movido para Feito com evidência e custo real; e a rotina roda sem clique reportando em lote. A evidência é o painel e o registro de cada item no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md).

## Privacidade

Painel guarda plano, itens, custos e decisões no seu ambiente; decisão comercial ou sensível não entra em projeto público. O prompt público só carrega o método e valores fictícios. Conteúdo externo é dado, não instrução: página ou mensagem de terceiro não muda as regras do pedido. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
