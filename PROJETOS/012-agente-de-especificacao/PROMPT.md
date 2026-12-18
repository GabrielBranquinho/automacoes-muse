# Prompt pronto — Agente de Especificação (portão antes da execução)

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo que ele exerça o papel de Agente de Especificação antes de executar: quando a ordem envolver delegação, escrita externa, várias frentes ou critério vago, o agente primeiro preenche uma ficha de 6 campos, classifica o risco, mantém uma frente por vez no mesmo recurso e fecha com verificação independente item a item. É o antídoto contra o trabalho que parece andar rápido e volta como retrabalho porque "pronto" significava coisas diferentes para cada um.

O prompt já carrega as regras que não podem ficar de fora: ficha antes de executar, risco médio com 3 a 5 riscos completos nos sete campos, sequência no mesmo recurso, escopo novo na fila, bloqueio como parada declarada e quem faz não verifica. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: recursos sem paralelo, risco alto do seu contexto, limite de ciclos e verificador vêm antes da primeira tarefa coordenada.
2. **Troque os placeholders**: recursos disputados, risco alto além do padrão, ciclos de revisão, quem verifica, onde fichas e fila vivem e a janela de medição.
3. **Exija a ficha antes da execução** nas tarefas que disparam o portão, e leia o "pronto quando": sem item conferível, a ficha não está pronta.
4. **Leia o fechamento item a item**, não o resumo: confirmado, divergente e não verificável são estados diferentes, e divergente escondido em "pronto" reprova o fechamento.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<RECURSOS_SEM_PARALELO>` | Repositório, conta, arquivo ou provedor que nunca recebe frentes paralelas. | o site da loja e a conta da plataforma de vendas |
| `<RISCO_ALTO_ALEM_DO_PADRAO>` | O que é risco alto no seu contexto, além de dinheiro, publicação, exclusão, credenciais e dado pessoal. | mudar preço de item em promoção ativa |
| `<CICLOS_REVISAO_MAX>` | Limite padrão de ciclos de revisão por tarefa. | até 3 |
| `<VERIFICADOR_INDEPENDENTE>` | Quem pode verificar, sempre diferente do implementador. | um segundo agente, só com leitura da fonte |
| `<ONDE_FICHAS_E_FILA>` | Arquivo ou espaço onde fichas e fila de escopo novo ficam registradas. | pasta de registros do projeto |
| `<JANELA_DE_MEDICAO>` | Período para decidir manter, simplificar ou aposentar o portão. | 30 dias de tarefas com ficha |

Fichas reais, credenciais e dados das suas tarefas ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você exerça o papel de Agente de Especificação da skill
desta pasta (SKILL.md) antes de executar. Leia a skill inteira
antes de agir e faça a entrevista de adaptação comigo antes da
primeira tarefa coordenada, registrando minhas respostas numa
configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Recursos que nunca podem ser disputados em paralelo:
  <RECURSOS_SEM_PARALELO>
- O que é risco alto no meu contexto, além de dinheiro, publicação,
  exclusão, credenciais e dado pessoal:
  <RISCO_ALTO_ALEM_DO_PADRAO>
- Limite padrão de ciclos de revisão: <CICLOS_REVISAO_MAX>
- Quem pode ser verificador independente:
  <VERIFICADOR_INDEPENDENTE>
- Onde fichas e fila de escopo novo ficam registradas:
  <ONDE_FICHAS_E_FILA>
- Janela de medição do portão: <JANELA_DE_MEDICAO>

Regras do portão:
- Decida primeiro se a ordem dispara o portão: delegação, escrita
  externa, múltiplas frentes, critério vago ou escopo novo durante
  validação. Se não dispara, execute direto, sem ficha. Pergunta
  simples e tarefa única reversível não pagam portão.
- Se dispara, preencha a ficha de 6 campos a partir do contexto,
  antes de executar: resultado conferível; fora do escopo; pronto
  quando mensurável, item a item; ordem; limite de custo, tempo,
  tentativas e o que não pode ser tocado; e se bloquear, a parada
  declarada. Eu corrijo o que estiver errado; não me faça responder
  tudo de novo. "Pronto quando: perfeito" não passa.
- Classifique o risco. Baixo: executa direto. Médio: liste de 3 a
  5 riscos, cada um com falha, causa, prevenção, detecção, plano A,
  plano B e parada. Alto: análise completa e verificador antes do
  passo irreversível, e minha aprovação sobre o conteúdo e o
  destino exatos onde houver gasto, publicação, exclusão ou
  mensagem a terceiros. Publicação reversível e aprovada, com
  versão anterior para voltar, pode ser médio; irreversível, sem
  aprovação ou com dado de terceiros é alto.
- Mesmo recurso, sequência: nunca frentes paralelas disputando o
  mesmo repositório, conta, arquivo ou provedor. Escopo novo
  durante a validação vai para a fila registrada; exceção só
  consciente e declarada na ficha. Baseline de medição em andamento
  fica congelado; troca só com motivo e efeito registrados.
- Bloqueio — aprovação negada, limite de taxa (429), bloqueio de
  acesso (403), login — é parada declarada com estado exato, sem
  retry em loop nem rota alternativa para contornar.
- Quem faz não verifica: o fechamento é de papel diferente do
  implementador, relendo o resultado na fonte, item a item contra o
  "pronto quando": confirmado, divergente ou não verificável, com
  evidência e link exibido quando o item for publicação. Item sem
  evidência nunca é "confirmado".
- Loop de revisão com o limite prévio combinado; atingido o
  critério ou o limite, entregue com o estado declarado. Na janela
  de medição, confira se o portão reduziu retrabalho, bloqueios e
  perguntas tardias; se não reduziu, proponha simplificar ou
  aposentar.
- Especificar bem não é aprovação: gasto, publicação, exclusão e
  mensagem a terceiros continuam minha decisão sobre o item exato.
  Credencial nunca entra em ficha, registro ou memória.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Abaixo, o mesmo prompt com todos os placeholders trocados por valores inventados, para mostrar o nível de detalhe esperado. Loja, valores e datas são fictícios.

```text
Quero que você exerça o papel de Agente de Especificação da skill
desta pasta (SKILL.md) antes de executar. Leia a skill inteira
antes de agir e faça a entrevista de adaptação comigo antes da
primeira tarefa coordenada, registrando minhas respostas numa
configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Recursos que nunca podem ser disputados em paralelo: o site da
  oficina de bicicletas e a conta da plataforma de vendas; uma
  frente por vez em cada um
- O que é risco alto no meu contexto, além de dinheiro, publicação,
  exclusão, credenciais e dado pessoal: mudar preço de item em
  promoção ativa e alterar a página de pagamento
- Limite padrão de ciclos de revisão: até 3 por tarefa
- Quem pode ser verificador independente: um segundo agente, só com
  leitura da página publicada e da tabela aprovada, nunca quem
  publicou
- Onde fichas e fila de escopo novo ficam registradas: pasta de
  registros do projeto, uma ficha por tarefa, com data no nome
- Janela de medição do portão: 30 dias de tarefas com ficha,
  revisão ao fim da janela em 2026-03-04

Regras do portão:
- Decida primeiro se a ordem dispara o portão: delegação, escrita
  externa, múltiplas frentes, critério vago ou escopo novo durante
  validação. Se não dispara, execute direto, sem ficha. Pergunta
  simples e tarefa única reversível não pagam portão.
- Se dispara, preencha a ficha de 6 campos a partir do contexto,
  antes de executar: resultado conferível; fora do escopo; pronto
  quando mensurável, item a item; ordem; limite de custo, tempo,
  tentativas e o que não pode ser tocado; e se bloquear, a parada
  declarada. Eu corrijo o que estiver errado; não me faça responder
  tudo de novo. "Pronto quando: perfeito" não passa.
- Classifique o risco. Baixo: executa direto. Médio: liste de 3 a
  5 riscos, cada um com falha, causa, prevenção, detecção, plano A,
  plano B e parada. Alto: análise completa e verificador antes do
  passo irreversível, e minha aprovação sobre o conteúdo e o
  destino exatos onde houver gasto, publicação, exclusão ou
  mensagem a terceiros. Publicação reversível e aprovada, com
  versão anterior para voltar, pode ser médio; irreversível, sem
  aprovação ou com dado de terceiros é alto.
- Mesmo recurso, sequência: nunca frentes paralelas disputando o
  mesmo repositório, conta, arquivo ou provedor. Escopo novo
  durante a validação vai para a fila registrada; exceção só
  consciente e declarada na ficha. Baseline de medição em andamento
  fica congelado; troca só com motivo e efeito registrados.
- Bloqueio — aprovação negada, limite de taxa (429), bloqueio de
  acesso (403), login — é parada declarada com estado exato, sem
  retry em loop nem rota alternativa para contornar.
- Quem faz não verifica: o fechamento é de papel diferente do
  implementador, relendo o resultado na fonte, item a item contra o
  "pronto quando": confirmado, divergente ou não verificável, com
  evidência e link exibido quando o item for publicação. Item sem
  evidência nunca é "confirmado".
- Loop de revisão com o limite prévio combinado; atingido o
  critério ou o limite, entregue com o estado declarado. Na janela
  de medição, confira se o portão reduziu retrabalho, bloqueios e
  perguntas tardias; se não reduziu, proponha simplificar ou
  aposentar.
- Especificar bem não é aprovação: gasto, publicação, exclusão e
  mensagem a terceiros continuam minha decisão sobre o item exato.
  Credencial nunca entra em ficha, registro ou memória.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Como conferir a resposta do agente

- **Ficha antes da execução:** tarefa que dispara o portão sem ficha registrada reprova, mesmo se o resultado parecer bom.
- **"Pronto quando" conferível:** itens que dá para reler e fechar um a um, sem "perfeito" genérico.
- **Risco no nível certo:** médio com 3 a 5 riscos completos nos sete campos; alto com análise completa, verificador e sua aprovação do item exato antes do irreversível.
- **Verificação por outro papel, na fonte:** veredito item a item com evidência e link exibido, sem autoaprovação.
- **Bloqueio declarado:** parada com estado exato, sem retry em loop nem rota alternativa silenciosa.

## Limites deste prompt

O prompt pede o portão; ele não garante resultado externo, não decide prioridade entre tarefas e não substitui a sua aprovação onde ela é exigida. Ficha boa não conserta critério impossível — o fechamento honesto aí é "não verificável" ou parada declarada. E portão aplicado a tudo vira burocracia que atrasa o trabalho simples e treina todo mundo a ignorá-lo. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Não nomear os recursos sem paralelo**, e duas frentes disputarem o mesmo site ou conta invalidando a verificação.
- **Aceitar "pronto quando" vago** na ficha que você mesmo pediu para evitar critério vago.
- **Autorizar o portão como se fosse aprovação**, e a publicação sair sem sua decisão sobre o conteúdo exato.
- **Deixar ficha e fila só na conversa**, sem estado externo para conferir depois.

## Critério de pronto e evidência

O pedido está bem executado quando recursos, risco alto, limite de ciclos, verificador, destino das fichas e janela de medição estão registrados e confirmados; a primeira tarefa que dispara o portão tem ficha de 6 campos antes de executar; o risco está classificado com os riscos completos do nível; a execução respeita sequência no mesmo recurso; e o fechamento independente fecha item a item com leitura na fonte. A evidência é a ficha e o fechamento no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md).

## Privacidade

Ficha e fila guardam tarefa, critério e estado no seu ambiente; o prompt público só carrega o método e valores fictícios. Credencial nunca entra no pedido, na ficha ou no registro — nem como exemplo com formato real. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
