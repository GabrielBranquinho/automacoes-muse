# Prompt pronto — Agente de Especificação

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo o portão de especificação antes de executar uma ordem com delegação, escrita externa, múltiplas frentes ou critério vago. Em linguagem simples: antes de sair fazendo, o agente transforma a sua ordem curta numa ficha de 6 campos — resultado, fora do escopo, pronto quando, ordem, limite e se bloquear — classifica o risco por níveis e só então delega ou executa. É um papel do agente coordenador, não um agente permanente separado.

O prompt já carrega as travas que não podem ficar de fora: mesmo recurso em sequência, quem faz não verifica, escopo novo em validação entra na fila, bloqueio declarado sem contorno e relatório final conferido item a item contra o critério. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<ORDEM>` | A ordem curta que você quer executar e que dispara o portão. | atualizar os preços do catálogo da minha papelaria fictícia e republicar a página |
| `<APROVACOES_SEMPRE>` | Quais ações sempre exigem sua aprovação antes: gasto, publicação, mensagem a terceiros, exclusão. | gasto, publicação, mensagem a terceiros e exclusão sempre pedem minha aprovação antes, sobre o conteúdo exato |
| `<PROJETO_EM_VALIDACAO>` | Se existe projeto ou automação em validação cuja medição não pode ser alterada agora. | nenhum projeto em validação no momento; se surgir um, frente nova entra na fila |
| `<ONDE_REGISTRAR>` | Onde registrar ficha, risco e resultado: arquivo, notas ou planilha. | no arquivo de registros do projeto, uma ficha por tarefa |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Agente de Especificação" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Ordem: <ORDEM>
- Aprovações sempre: <APROVACOES_SEMPRE>
- Projeto em validação: <PROJETO_EM_VALIDACAO>
- Onde registrar: <ONDE_REGISTRAR>

Regras da execução:
- Aplique o portão quando a ordem envolver delegação, escrita externa, mais
  de uma frente ao mesmo tempo, critério vago ou escopo novo durante
  validação. Pergunta simples, leitura ou tarefa única reversível de baixo
  risco não passa pelo portão: portão em tudo vira burocracia.
- Transforme a ordem na ficha de 6 campos antes de delegar: resultado em uma
  frase, fora do escopo, pronto quando mensurável e verificável, ordem
  sequencial ou paralela e por quê, limite de risco, gasto, prazo ou
  tentativas, e o que fazer se bloquear. "Perfeito" nunca é critério:
  converta para itens conferíveis, testes que passam e pendências listadas.
- Preencha pelo contexto todo campo que der e mostre a ficha em no máximo 6
  linhas curtas antes ou junto do início. Pergunte uma única vez, com
  opções, só o campo cuja resposta muda o resultado; nunca transforme a
  ficha em interrogatório.
- Mesmo recurso, sequência: mesmo repositório, mesmo provedor, mesma conta
  ou mesmo arquivo nunca recebe frentes paralelas. Paralelo só entre
  recursos independentes. Quem faz não verifica: implementador e verificador
  independente são papéis diferentes, em sequência.
- Classifique o risco antes de executar: baixo sem lista formal; médio com
  os 3 a 5 riscos principais listados internamente; alto — dinheiro,
  publicação, mensagem a terceiro, exclusão, credenciais, conta,
  repositório, dado pessoal ou ação difícil de reverter — com análise
  completa e verificador independente antes da ação irreversível. Para cada
  risco relevante defina falha, causa, prevenção, detecção, plano A, plano B
  e parada.
- Escopo novo enquanto algo está em validação entra na fila de ideias, salvo
  exceção consciente declarada por mim; baseline congelado de medição não se
  troca sem registrar motivo e efeito na comparação. Em conflito de
  prioridade sem declaração, a frente em validação vence a frente nova.
- Bloqueio é declarado, não contornado: aprovação expirada ou negada, limite
  de taxa, bloqueio de acesso e login param aquele item, com o estado exato
  reportado, sem retry automático nem rota alternativa. Plano B nunca
  autoriza violar limite, aprovação, segurança ou a minha instrução.
- Ao final, confira o relatório contra o campo "pronto quando", item a item:
  confirmado, divergente ou não verificável, com evidência. Pendência não
  vira "passou". Se faltar informação essencial, pergunte antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Agente de Especificação" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Ordem: atualizar os preços do catálogo da minha papelaria fictícia e
  republicar a página
- Aprovações sempre: gasto, publicação, mensagem a terceiros e exclusão
  sempre pedem minha aprovação antes, sobre o conteúdo exato
- Projeto em validação: nenhum projeto em validação no momento; se surgir
  um, frente nova entra na fila
- Onde registrar: no arquivo de registros do projeto, uma ficha por tarefa

Regras da execução:
- Aplique o portão quando a ordem envolver delegação, escrita externa, mais
  de uma frente ao mesmo tempo, critério vago ou escopo novo durante
  validação. Pergunta simples, leitura ou tarefa única reversível de baixo
  risco não passa pelo portão: portão em tudo vira burocracia.
- Transforme a ordem na ficha de 6 campos antes de delegar: resultado em uma
  frase, fora do escopo, pronto quando mensurável e verificável, ordem
  sequencial ou paralela e por quê, limite de risco, gasto, prazo ou
  tentativas, e o que fazer se bloquear. "Perfeito" nunca é critério:
  converta para itens conferíveis, testes que passam e pendências listadas.
- Preencha pelo contexto todo campo que der e mostre a ficha em no máximo 6
  linhas curtas antes ou junto do início. Pergunte uma única vez, com
  opções, só o campo cuja resposta muda o resultado; nunca transforme a
  ficha em interrogatório.
- Mesmo recurso, sequência: mesmo repositório, mesmo provedor, mesma conta
  ou mesmo arquivo nunca recebe frentes paralelas. Paralelo só entre
  recursos independentes. Quem faz não verifica: implementador e verificador
  independente são papéis diferentes, em sequência.
- Classifique o risco antes de executar: baixo sem lista formal; médio com
  os 3 a 5 riscos principais listados internamente; alto — dinheiro,
  publicação, mensagem a terceiro, exclusão, credenciais, conta,
  repositório, dado pessoal ou ação difícil de reverter — com análise
  completa e verificador independente antes da ação irreversível. Para cada
  risco relevante defina falha, causa, prevenção, detecção, plano A, plano B
  e parada.
- Escopo novo enquanto algo está em validação entra na fila de ideias, salvo
  exceção consciente declarada por mim; baseline congelado de medição não se
  troca sem registrar motivo e efeito na comparação. Em conflito de
  prioridade sem declaração, a frente em validação vence a frente nova.
- Bloqueio é declarado, não contornado: aprovação expirada ou negada, limite
  de taxa, bloqueio de acesso e login param aquele item, com o estado exato
  reportado, sem retry automático nem rota alternativa. Plano B nunca
  autoriza violar limite, aprovação, segurança ou a minha instrução.
- Ao final, confira o relatório contra o campo "pronto quando", item a item:
  confirmado, divergente ou não verificável, com evidência. Pendência não
  vira "passou". Se faltar informação essencial, pergunte antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: a ordem curta vira ficha de 6 campos com risco classificado, execução em sequência no mesmo recurso, verificação independente e fechamento item a item contra o critério, com pendência declarada em vez de "passou".

## Como conferir a resposta do agente

- **Ficha curta e completa:** 6 campos preenchidos, critério mensurável em vez de adjetivo.
- **Sequência respeitada:** mesmo recurso nunca em paralelo; verificador diferente de quem fez.
- **Risco classificado:** médio com 3 a 5 riscos; alto com análise completa e verificação independente.
- **Bloqueio sem contorno:** estado exato reportado, nenhum retry escondido.
- **Fechamento item a item:** confirmado, divergente ou não verificável, com evidência.

## Limites deste prompt

O prompt pede o portão; ele reduz defeito de coordenação, mas não elimina erro de execução nem substitui a sua aprovação nas ações que a exigem. Se o portão virar burocracia sem reduzir retrabalho, a própria skill manda simplificar ou aposentar com base em medição — janela definida, tarefas registradas, nenhum tempo ou economia inventados. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Ficha com critério vago** ("deixar perfeito"), que ninguém consegue conferir no fechamento.
- **Frentes paralelas no mesmo recurso**, gerando conflito que a sequência evitaria.
- **Quem fez verificando o próprio trabalho** e declarando "passou" sem leitura independente.
- **Contornar bloqueio** com retry ou rota alternativa em vez de declarar o estado exato.

## Critério de pronto e evidência

O pedido está bem executado quando a ficha de 6 campos foi mostrada curta antes ou junto do início, o risco foi classificado no nível certo com os riscos relevantes definidos, as travas de sequência e de verificação independente foram respeitadas, bloqueios foram declarados sem contorno e o relatório final confere item a item contra o "pronto quando", com evidência e pendência nomeada.

## Privacidade

Ficha, análise de risco e registro guardam método e estado da tarefa, não dado pessoal: credencial, documento, dado de cliente e decisão comercial ou sensível ficam fora do registro compartilhável, e a aprovação sobre conteúdo exato continua sendo sua. Exemplo declarado fictício nunca reproduz a sua operação real. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
