# Prompt pronto — Organização dos salvos do Instagram

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a organização dos seus posts salvos do Instagram: o agente conta quantos salvos existem, define coleções temáticas com critério escrito junto com você, classifica o que a API oficial retorna, adiciona cada post à coleção certa sem remover nada dos salvos e declara exatamente o que a API não alcançou, com o caminho para concluir o restante. Você recebe a conta fechando — organizados, ambíguos aguardando sua decisão e pendentes nomeados — em vez de um "pronto" que esconde o que ficou fora.

O prompt já carrega as regras que não podem ficar de fora: total contado antes de classificar, ambíguo para "revisar" em vez de chute, nada removido dos salvos sem sua ordem expressa, login sempre seu e relatório que só afirma o que a aritmética sustenta. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: coleções, regra de remoção e rota de acesso vêm antes de mover qualquer item.
2. **Troque os placeholders**: coleções e temas, pode ou nunca remover dos salvos, conta pessoal ou de marca e quem faz login quando a API não alcança, destino do ambíguo.
3. **Confira a conta do relatório:** coleções temáticas mais "revisar" igual ao que a API retornou; retornados mais inacessíveis igual ao total de salvos contado no início.
4. **Decida os ambíguos** da coleção "revisar" e, se quiser concluir o restante inacessível, faça a coleta com acesso logado por você, em sessão sua — nunca compartilhando a senha.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<COLECOES_E_TEMAS>` | Quantas coleções temáticas e quais temas fazem sentido para você, cada uma com critério escrito. | receitas, treino em casa, fotografia e ideias de presente |
| `<REGRA_DE_REMOCAO>` | Pode remover dos salvos depois de classificar ou nunca remover. Sem decisão expressa, nunca. | nunca remover dos salvos |
| `<CONTA_E_LOGIN>` | Conta pessoal ou de marca e quem faz login quando a API não alcança o restante. | conta pessoal; login só eu faço, em sessão minha |
| `<DESTINO_DO_AMBIGUO>` | Post ambíguo vai para a coleção "revisar" com motivo ou aguarda sua decisão caso a caso. | coleção "revisar" com o motivo escrito |
| `<CANAL_DE_AVISO>` | Onde o relatório da organização chega. | meu canal de mensagens |

Sua lista de salvos, suas coleções reais e sua credencial ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você organize meus posts salvos do Instagram seguindo a
skill "Organização dos salvos do Instagram" (SKILL.md desta pasta).
Leia a skill inteira antes de agir e faça a entrevista de adaptação
comigo antes de mover qualquer item, registrando minhas respostas
numa ficha de configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Coleções e temas: <COLECOES_E_TEMAS>
- Regra de remoção: <REGRA_DE_REMOCAO>
- Conta e login: <CONTA_E_LOGIN>
- Destino do post ambíguo: <DESTINO_DO_AMBIGUO>
- Canal do relatório: <CANAL_DE_AVISO>

Regras da organização:
- Conte o total de posts salvos na fonte e registre esse número como
  linha de base antes de classificar. Defina comigo a taxonomia de
  coleções, com critério escrito de entrada para cada uma e o destino
  do ambíguo, antes de mover qualquer item. Sem total contado,
  nenhuma porcentagem de conclusão pode ser afirmada.
- Colete pela API oficial o que ela retorna e registre quantos itens
  vieram e quantos faltam em relação ao total. A API pode não
  retornar todos os salvos: esse limite é declarado no registro desde
  a coleta. Item que a API não retornou não é item inexistente nem
  item organizado.
- Classifique cada post coletado pela coleção cujo critério ele
  atende, registrando o motivo quando a decisão não for óbvia. Post
  ambíguo, que atende a dois critérios ou a nenhum com clareza, vai
  para a coleção "revisar" com o motivo escrito, para eu decidir, ou
  aguarda minha decisão caso a caso, conforme o combinado. Nunca
  classifique ambíguo no chute para a conta fechar mais bonita.
- Adicione cada post à sua coleção sem remover nada dos salvos.
  Remoção só com minha ordem expressa, registrada e sobre o conjunto
  exato, como etapa separada depois da classificação. Classificar
  adiciona à coleção, não apaga a origem.
- Confira por leitura de volta as contagens de cada coleção na conta
  e feche a aritmética no relatório: a soma das coleções temáticas é
  o total classificado; classificados mais "revisar" é o total
  retornado pela API; retornados mais inacessíveis é o total de
  salvos contado no início. Se alguma soma não fechar, registre a
  divergência com data em vez de maquiá-la.
- Declare o restante que a API não retornou, que ele continua não
  organizado, e o caminho para concluir: coleta com acesso logado
  feito por mim, em sessão minha. Nunca anuncie organização completa
  com restante inacessível escondido.
- Login é meu, pelo cofre ou digitado por mim. Nunca peça minha senha
  e nunca registre credencial em arquivo, registro ou conversa.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Temas, regra e canal abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de nenhuma conta real.

```text
Quero que você organize meus posts salvos do Instagram seguindo a
skill "Organização dos salvos do Instagram" (SKILL.md desta pasta).
Leia a skill inteira antes de agir e faça a entrevista de adaptação
comigo antes de mover qualquer item, registrando minhas respostas
numa ficha de configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Coleções e temas: 4 coleções temáticas — receitas, treino em casa,
  fotografia e ideias de presente — cada uma com critério escrito de
  entrada, mais a coleção "revisar" para ambíguos.
- Regra de remoção: nunca remover nada dos salvos. Classificar só
  adiciona à coleção; se um dia eu quiser remover, eu ordeno
  separadamente, sobre o conjunto exato.
- Conta e login: conta pessoal. A coleta começa pela API oficial; o
  que ela não alcançar só é coletado com acesso logado feito por mim,
  em sessão minha, sem compartilhar senha com você.
- Destino do post ambíguo: coleção "revisar", com o motivo da
  ambiguidade escrito, para eu decidir depois.
- Canal do relatório: meu canal de mensagens, com as contagens por
  coleção e a conta fechando.

Regras da organização:
- Conte o total de posts salvos na fonte e registre esse número como
  linha de base antes de classificar. Defina comigo o critério
  escrito de cada coleção antes de mover qualquer item. Sem total
  contado, nenhuma porcentagem de conclusão pode ser afirmada.
- Colete pela API oficial o que ela retorna e registre quantos itens
  vieram e quantos faltam em relação ao total. A API pode não
  retornar todos os salvos: declare esse limite no registro desde a
  coleta. Item que a API não retornou não é item inexistente nem item
  organizado.
- Classifique cada post coletado pela coleção cujo critério ele
  atende, registrando o motivo quando a decisão não for óbvia. Post
  ambíguo vai para "revisar" com o motivo escrito. Nunca classifique
  ambíguo no chute para a conta fechar mais bonita.
- Adicione cada post à sua coleção sem remover nada dos salvos, como
  combinamos. Remoção só com minha ordem expressa separada.
- Confira por leitura de volta as contagens de cada coleção na conta
  e feche a aritmética no relatório: coleções temáticas somam o total
  classificado; classificados mais "revisar" é o total retornado pela
  API; retornados mais inacessíveis é o total de salvos contado no
  início. Divergência de contagem é registrada com data, nunca
  maquiada para a conta fechar.
- Declare o restante que a API não retornou, que ele continua não
  organizado, e o caminho para concluir com meu acesso logado. Nunca
  anuncie organização completa com restante inacessível escondido.
- Login é meu, pelo cofre ou digitado por mim. Nunca peça minha senha
  e nunca registre credencial em arquivo, registro ou conversa.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

Resultado esperado desse pedido, em linguagem simples: o relatório chega com a conta fechando — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), 286 salvos contados, 231 retornados pela API, 212 classificados nas coleções temáticas, 19 em "revisar" aguardando decisão e 55 inacessíveis declarados com o caminho para concluir, sem nenhum item removido.

## Como conferir a resposta do agente

- **Total antes de tudo:** o relatório começa pelo total de salvos contado na fonte, não pela porcentagem.
- **Conta que fecha:** temáticas + revisar = retornados pela API; retornados + inacessíveis = total contado.
- **Ambíguo com motivo:** cada item em "revisar" diz por que não entrou numa coleção temática.
- **Zero remoção silenciosa:** salvos continuam salvos, salvo ordem expressa sua registrada.
- **Restante declarado:** o que a API não alcançou aparece com número e caminho de conclusão, nunca escondido num "pronto".

## Limites deste prompt

O prompt pede a organização; ele não faz a API retornar o que ela não retorna, não impede autor de apagar post salvo e não transforma coleção em resumo do conteúdo. Prova de execução é o registro com contagens por coleção conferidas por leitura de volta e a aritmética exibida. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Não definir as coleções antes**, e a classificação virar gosto do momento, item a item.
- **Autorizar remoção no prompt genérico**, em vez de decidir depois, sobre o conjunto exato.
- **Aceitar "organizei tudo" sem a conta**, escondendo o restante que a API não retornou.
- **Compartilhar a senha para agilizar**, quando o caminho certo é acesso logado por você.

## Critério de pronto e evidência

O pedido está bem executado quando o total foi contado na fonte antes de classificar, a taxonomia tem critério escrito e destino para ambíguo, a coleta declara retornados e faltantes, cada item coletado está numa coleção temática ou em "revisar" com motivo, nada foi removido sem ordem expressa, a leitura de volta confere as contagens com a conta fechando e o relatório declara o restante inacessível com o caminho para concluir.

## Privacidade

Seus salvos e coleções revelam seus interesses e ficam no seu ambiente; o prompt público só carrega o método e exemplos fictícios. Nunca cole sua senha no pedido. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
