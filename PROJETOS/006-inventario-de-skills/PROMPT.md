# Prompt pronto — Inventário de skills, ferramentas e plugins

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo o inventário de tudo que ele tem à disposição: skills próprias, skills do sistema, conectores e ferramentas instaladas, num catálogo pesquisável com descrição no seu idioma, origem de cada item e quem pode editar o quê, atualizado em ciclos com registro do que entrou, saiu ou mudou. Você para de depender da memória do agente sobre as próprias ferramentas.

O prompt já carrega as regras que não podem ficar de fora: descrição fiel ao que o item declara, sem capacidade inventada; permissão de edição marcada por item; total que bate com a soma das origens; item que some da fonte marcado como removido, nunca fantasma; e falha de coleta declarada, nunca silêncio. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: fontes, idioma, permissão e frequência vêm antes da coleta.
2. **Troque os placeholders**: fontes que entram, idioma e nível de detalhe, quem pode editar o quê, frequência do refresh e canal de aviso de mudança.
3. **Confira o primeiro catálogo:** total igual à soma das origens, permissão visível em cada item e nenhuma descrição prometendo mais do que o item declara.
4. **Leia o aviso de mudança de cada refresh** — o que entrou, saiu e mudou — e desconfie de ciclo sem aviso e sem registro: falha de coleta tem que aparecer como falha.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<FONTES>` | O que entra no inventário: skills próprias, skills do sistema, conectores, ferramentas instaladas. Fonte fora da lista é ponto cego declarado. | as quatro fontes |
| `<IDIOMA_E_DETALHE>` | Idioma do catálogo e nível de detalhe por item: descrição curta para buscar e detalhe completo. | português, com detalhe completo por item |
| `<PERMISSAO_DE_EDICAO>` | Quem pode editar o quê; se skill do sistema pode virar cópia própria editável. | próprias editáveis; do sistema somente leitura, com cópia própria quando eu pedir |
| `<FREQUENCIA_REFRESH>` | De quanto em quanto tempo recoletar as fontes e comparar com o catálogo. | diário |
| `<CANAL_DE_AVISO>` | Onde chega o aviso do que entrou, saiu ou mudou — e o aviso de falha de coleta. | meu canal de mensagens |

Caminhos pessoais, credenciais e conteúdo privado nunca entram no catálogo nem no prompt; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero um inventário de skills, ferramentas e plugins seguindo a skill
"Inventário de skills, ferramentas e plugins" (SKILL.md desta pasta):
um catálogo pesquisável de tudo que você tem à disposição, com
descrição no meu idioma, origem de cada item e permissão de edição,
atualizado em ciclos com registro de mudança. Leia a skill inteira
antes de agir e faça a entrevista de adaptação comigo antes da
primeira coleta, registrando minhas respostas numa ficha de
configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Fontes do inventário: <FONTES>
- Idioma e nível de detalhe: <IDIOMA_E_DETALHE>
- Permissão de edição: <PERMISSAO_DE_EDICAO>
- Frequência do refresh: <FREQUENCIA_REFRESH>
- Canal de aviso de mudança: <CANAL_DE_AVISO>

Regras do inventário:
- Colete os itens de cada fonte com nome, descrição, origem, caminho
  ou identificador e data de atualização. Fonte que falhar na coleta
  é registrada como falha, com o estado exato, e o catálogo declara a
  cobertura parcial. Falha de leitura nunca vira "nada mudou".
- Normalize tudo para um formato único e traduza ou resuma o detalhe
  no meu idioma, copiando a capacidade que o item declara. Nunca
  prometa capacidade que o item não declara nem que ninguém
  verificou: capacidade declarada e não verificada é marcada como
  declarada. Catálogo não é prova de funcionamento nem autorização de
  instalação.
- Marque a permissão de cada item: próprio editável, sistema somente
  leitura ou cópia editável quando criada. Editar skill própria grava
  no arquivo real e é relido para confirmar. Skill do sistema não se
  edita no lugar: vira cópia própria, que entra como item novo de
  origem própria, sem apagar o original.
- Publique página pesquisável com busca, filtro por origem e detalhe
  completo por item. O total exibido tem que bater com a soma das
  contagens por origem, conferido por leitura de volta após publicar.
- No refresh periódico, recolete as fontes e compare com o catálogo
  vigente, registrando o que entrou, o que saiu e o que mudou de
  descrição, permissão ou data. O aviso de mudança lista exatamente
  as alterações. Refresh sem mudança não gera aviso de novidade;
  falha de coleta no refresh é novidade e é avisada.
- Item que some da fonte sai do catálogo ou é marcado como removido,
  com data e origem. Nenhum item fantasma continua listado como
  disponível.
- Skill de terceiros não é instalada sem inspeção, e estar no
  catálogo não autoriza instalação nem concessão de permissão.
- Nunca registre caminho pessoal, credencial ou conteúdo privado na
  descrição de item nenhum. Se faltar informação essencial, pergunte
  antes de executar e nunca complete lacuna apresentando presunção
  como fato.
```

## Exemplo preenchido (fictício)

Fontes, frequência e canal abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de nenhum sistema real.

```text
Quero um inventário de skills, ferramentas e plugins seguindo a skill
"Inventário de skills, ferramentas e plugins" (SKILL.md desta pasta):
um catálogo pesquisável de tudo que você tem à disposição, com
descrição no meu idioma, origem de cada item e permissão de edição,
atualizado em ciclos com registro de mudança. Leia a skill inteira
antes de agir e faça a entrevista de adaptação comigo antes da
primeira coleta, registrando minhas respostas numa ficha de
configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Fontes do inventário: skills próprias, skills do sistema,
  conectores e ferramentas instaladas. Qualquer outra fonte fica fora
  e é declarada como fora do inventário.
- Idioma e nível de detalhe: português, com descrição curta para
  buscar e detalhe completo por item.
- Permissão de edição: skill própria é editável; skill do sistema é
  somente leitura e só vira cópia própria editável quando eu pedir,
  entrando como item novo sem apagar o original.
- Frequência do refresh: diário, com a data do último refresh visível
  na página do catálogo.
- Canal de aviso de mudança: meu canal de mensagens, só com o que
  entrou, saiu ou mudou, e com aviso imediato se uma fonte falhar na
  coleta.

Regras do inventário:
- Colete os itens de cada fonte com nome, descrição, origem, caminho
  ou identificador e data de atualização. Fonte que falhar na coleta
  é registrada como falha, com o estado exato, e o catálogo declara a
  cobertura parcial. Falha de leitura nunca vira "nada mudou".
- Normalize tudo para um formato único e traduza ou resuma o detalhe
  em português, copiando a capacidade que o item declara. Nunca
  prometa capacidade que o item não declara nem que ninguém
  verificou: capacidade declarada e não verificada é marcada como
  declarada. Catálogo não é prova de funcionamento nem autorização de
  instalação.
- Marque a permissão de cada item: próprio editável, sistema somente
  leitura ou cópia editável quando criada. Editar skill própria grava
  no arquivo real e é relido para confirmar. Skill do sistema não se
  edita no lugar: vira cópia própria, que entra como item novo de
  origem própria, sem apagar o original.
- Publique página pesquisável com busca, filtro por origem e detalhe
  completo por item. O total exibido tem que bater com a soma das
  contagens por origem, conferido por leitura de volta após publicar.
- No refresh diário, recolete as fontes e compare com o catálogo
  vigente, registrando o que entrou, o que saiu e o que mudou de
  descrição, permissão ou data. O aviso de mudança lista exatamente
  as alterações. Refresh sem mudança não gera aviso de novidade;
  falha de coleta no refresh é novidade e é avisada no meu canal.
- Item que some da fonte sai do catálogo ou é marcado como removido,
  com data e origem. Nenhum item fantasma continua listado como
  disponível.
- Skill de terceiros não é instalada sem inspeção, e estar no
  catálogo não autoriza instalação nem concessão de permissão.
- Nunca registre caminho pessoal, credencial ou conteúdo privado na
  descrição de item nenhum. Se faltar informação essencial, pergunte
  antes de executar e nunca complete lacuna apresentando presunção
  como fato.
```

Resultado esperado desse pedido, em linguagem simples: o primeiro catálogo chega pesquisável e com a conta fechando — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), 25 itens somando 7 skills próprias, 9 do sistema, 4 conectores e 5 ferramentas — e cada refresh avisa só o que entrou, saiu ou mudou, incluindo falha de coleta quando ela acontece.

## Como conferir a resposta do agente

- **Conta que fecha:** total da página igual à soma das origens, conferido por leitura de volta.
- **Permissão visível:** cada item diz se é editável, somente leitura ou cópia editável.
- **Descrição fiel:** capacidade prometida é a que o item declara, com marca do que não foi verificado.
- **Mudança listada, não republicada:** o aviso do refresh nomeia entradas, saídas e alterações, sem despejar o catálogo inteiro.
- **Falha declarada:** fonte que não coletou aparece como falha com cobertura parcial, nunca como silêncio.

## Limites deste prompt

O prompt pede o inventário; ele não garante que ferramenta externa continue disponível nem que item listado funcione como declara — descrição não é teste. Prova de execução é o catálogo publicado com contagens conferidas e o registro de mudança de cada refresh. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Não listar as fontes**, e o inventário misturar o que existe com o que alguém lembra.
- **Pedir descrição "caprichada"** e receber capacidade inventada com boa redação.
- **Autorizar edição de tudo**, incluindo skill do sistema no lugar.
- **Não combinar aviso de falha de coleta**, e o catálogo envelhecer em silêncio.

## Critério de pronto e evidência

O pedido está bem executado quando as fontes estão declaradas com a cobertura de cada coleta, cada item tem origem, descrição fiel, permissão marcada e data de atualização, o total bate com a soma das origens, a página foi relida com busca e filtro funcionando, o refresh registra entradas, saídas e mudanças e nenhum item removido continua listado como vigente.

## Privacidade

O catálogo lista ferramentas, não dados pessoais: caminho pessoal, credencial e conteúdo privado nunca entram na descrição nem no prompt. Neste arquivo público só entram o método e exemplos fictícios. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
