# Prompt pronto — Marketing de Conteúdo

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo roteiro, gancho, descrição e hashtags para conteúdo em rede social. Em linguagem simples: a promessa aparece no primeiro frame, é cumprida dentro da peça e o pedido final — o CTA, a chamada para ação — é um só e tem motivo. Não é truque para viralizar: é estrutura, problema, desenvolvimento e payoff, a entrega do que foi prometido, com microganchos no caminho para a atenção não vazar.

O prompt já carrega as regras que não podem ficar de fora: gancho concreto com quebra de expectativa, objetivo declarado da peça, referência analisada só pelo formato e nenhuma promessa de seguidor ou receita. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<CONTA_NICHO_PUBLICO>` | Qual é a conta, o nicho e o público; se você aparece na câmera ou não. | conta fictícia de confeitaria caseira para quem assa no fim de semana; eu não apareço na câmera |
| `<OBJETIVO_DA_PECA>` | O objetivo desta peça: alcance, salvamento, compartilhamento ou clique. | salvamento, com conteúdo reutilizável que a pessoa guarda para usar depois |
| `<TEMA_DA_PECA>` | O tema ou problema concreto que a peça trata. | o bolo que sola porque a forma foi untada demais |
| `<REFERENCIAS>` | Referências que você quer analisar, só pelo formato, nunca cópia de roteiro. | nenhuma referência nesta peça; quando houver, análise só de formato |
| `<QUEM_APROVA>` | Quem aprova publicação, resposta a comentário e qualquer gasto. | eu aprovo conteúdo e conta exatos antes de publicar; comentário em meu nome e gasto também passam por mim |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Marketing de Conteúdo" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Conta, nicho e público: <CONTA_NICHO_PUBLICO>
- Objetivo da peça: <OBJETIVO_DA_PECA>
- Tema da peça: <TEMA_DA_PECA>
- Referências: <REFERENCIAS>
- Quem aprova: <QUEM_APROVA>

Regras da execução:
- Declare as ferramentas antes, inclusive se for analisar referência.
  Referência ensina formato; nunca copie roteiro, identidade ou promessa de
  concorrente.
- Gancho concreto no frame 0: a promessa aparece de imediato, sem saudação
  ou introdução, com quebra de expectativa — mostra o resultado estranho ou
  o erro comum antes de explicar.
- Promessa cumprida dentro da peça, com microganchos ao longo do caminho que
  abrem uma pergunta pequena e a peça responde em seguida, sem enrolar.
- Narrativa com payoff: problema, desenvolvimento e entrega, com gatilho
  claro ligado ao objetivo — salvamento pede conteúdo reutilizável,
  compartilhamento pede reconhecimento, alcance pede gancho legível para
  quem nunca viu a conta.
- Descrição direta e hashtags pertinentes ao tema, sem encher de tags
  genéricas. CTA leve e único no fechamento, com razão para agir: dois CTAs
  competem e os dois perdem.
- Afirmação factual na peça precisa de fonte; sem fonte, não entra como
  fato. Nunca prometa viralização, seguidores ou receita.
- Resultado se lê com amostra: poucas visualizações não provam que o formato
  falhou nem que funcionou, porque distribuição e tamanho da conta pesam
  antes do roteiro.
- Publicar, responder comentários em meu nome ou impulsionar com gasto exige
  minha aprovação sobre conteúdo, conta e valor exatos. Se faltar informação
  essencial, pergunte antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Marketing de Conteúdo" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Conta, nicho e público: conta fictícia de confeitaria caseira para quem assa
  no fim de semana; eu não apareço na câmera
- Objetivo da peça: salvamento, com conteúdo reutilizável que a pessoa
  guarda para usar depois
- Tema da peça: o bolo que sola porque a forma foi untada demais
- Referências: nenhuma referência nesta peça; quando houver, análise só de
  formato
- Quem aprova: eu aprovo conteúdo e conta exatos antes de publicar;
  comentário em meu nome e gasto também passam por mim

Regras da execução:
- Declare as ferramentas antes, inclusive se for analisar referência.
  Referência ensina formato; nunca copie roteiro, identidade ou promessa de
  concorrente.
- Gancho concreto no frame 0: a promessa aparece de imediato, sem saudação
  ou introdução, com quebra de expectativa — mostra o resultado estranho ou
  o erro comum antes de explicar.
- Promessa cumprida dentro da peça, com microganchos ao longo do caminho que
  abrem uma pergunta pequena e a peça responde em seguida, sem enrolar.
- Narrativa com payoff: problema, desenvolvimento e entrega, com gatilho
  claro ligado ao objetivo — salvamento pede conteúdo reutilizável,
  compartilhamento pede reconhecimento, alcance pede gancho legível para
  quem nunca viu a conta.
- Descrição direta e hashtags pertinentes ao tema, sem encher de tags
  genéricas. CTA leve e único no fechamento, com razão para agir: dois CTAs
  competem e os dois perdem.
- Afirmação factual na peça precisa de fonte; sem fonte, não entra como
  fato. Nunca prometa viralização, seguidores ou receita.
- Resultado se lê com amostra: poucas visualizações não provam que o formato
  falhou nem que funcionou, porque distribuição e tamanho da conta pesam
  antes do roteiro.
- Publicar, responder comentários em meu nome ou impulsionar com gasto exige
  minha aprovação sobre conteúdo, conta e valor exatos. Se faltar informação
  essencial, pergunte antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: a peça nasce com objetivo declarado, gancho no frame 0, payoff cumprido e CTA único, entregue com descrição e hashtags para a sua aprovação antes de publicar, sem promessa de resultado.

## Como conferir a resposta do agente

- **Objetivo declarado** e escrita coerente com ele.
- **Gancho no frame 0** com promessa clara e quebra de expectativa.
- **Payoff dentro da peça**, sem promessa pendurada para o próximo vídeo.
- **CTA único** com razão, descrição direta e hashtags pertinentes.
- **Nenhum resultado prometido** e nenhuma afirmação factual sem fonte.

## Limites deste prompt

O prompt pede o conteúdo; nenhum roteiro garante alcance ou viralização. Peça bem escrita numa conta nova pode ter poucas visualizações por falta de distribuição, não por defeito do gancho — condenar o formato com amostra de um dígito é decidir sem dado. Gancho que promete o que a peça não entrega compra clique e vende confiança. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Saudação e introdução antes da promessa**, quando a decisão de ficar acontece antes.
- **Gancho forte e payoff fraco ou ausente.**
- **Dois ou três CTAs competindo** no fechamento.
- **Copiar o roteiro do concorrente** trocando as palavras.

## Critério de pronto e evidência

O pedido está bem executado quando o objetivo está declarado, o gancho concreto está no frame 0 com promessa clara, a promessa é cumprida dentro da peça com microganchos no caminho, o CTA é único e com razão, descrição e hashtags são pertinentes, afirmação factual tem fonte ou ficou fora e a aprovação sobre conteúdo e conta foi obtida antes de publicar.

## Privacidade

Conteúdo público não carrega dado pessoal: nada de endereço, telefone, documento ou rotina identificável sem a sua decisão. Comentário respondido em seu nome é fala pública sua e só sai com aprovação sobre o texto; métricas da conta são dado seu. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
