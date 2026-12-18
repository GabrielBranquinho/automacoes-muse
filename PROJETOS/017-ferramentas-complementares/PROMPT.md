# Prompt pronto — Ferramentas complementares (roteadora)

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo que ele use a skill roteadora das ferramentas complementares: diante do seu pedido, o agente identifica o tipo de saída — imagem, vídeo animado, conto narrado, página testada, fluxo automatizado —, anuncia qual ferramenta vai usar, carrega só a skill individual dela, executa com as regras comuns e entrega com o artefato final conferido e o uso registrado. É o antídoto contra skill avulsa que ninguém encontra na hora do uso, regra de qualidade duplicada e velha em cada arquivo e entrega conferida só no código, com o render quebrado.

O prompt já carrega as regras que não podem ficar de fora: uma ferramenta por saída, anunciada antes de começar; combinação só com lacuna nomeada; ferramenta ausente declarada, não fingida; e nada publicado sem sua aprovação do item exato. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a roteadora ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta, com a pasta `skills/` das skills individuais) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: ferramentas mantidas, instaladas e ausentes, regras comuns e critério de virar projeto próprio vêm antes do primeiro pedido.
2. **Troque os placeholders**: ferramentas que você mantém e onde as skills vivem, o que está instalado e o que falta, regras comuns, onde os registros de uso ficam e o critério de promoção a projeto próprio.
3. **Faça o pedido pelo resultado que você quer** e confira a ferramenta anunciada antes de a execução começar; pedido ambíguo deve ser esclarecido, não roteado no chute.
4. **Confira o artefato final e o registro de uso**: caminho exato da skill carregada, conferência registrada e estado entregue declarado. Aprove a publicação do item exato, se for publicar.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<FERRAMENTAS_MANTIDAS>` | Ferramentas complementares que você mantém. | design visual, teste de página, automação local e vídeo animado |
| `<ONDE_SKILLS_INDIVIDUAIS>` | Pasta onde ficam as skills individuais baixáveis. | pasta skills/ do projeto agregador |
| `<FERRAMENTAS_INSTALADAS>` | Ferramentas instaladas no seu ambiente. | design visual e teste de página instalados |
| `<FERRAMENTAS_AUSENTES>` | Ferramentas ausentes, declaradas e não fingidas como disponíveis. | automação local ainda não instalada |
| `<REGRAS_COMUNS>` | Regras que valem para todas as ferramentas. | anunciar a ferramenta, conferir o artefato final, não publicar sem minha aprovação |
| `<ONDE_REGISTROS_DE_USO>` | Arquivo ou espaço dos registros de uso. | arquivo de registros do projeto agregador |
| `<CRITERIO_VIRAR_PROJETO>` | O que faz uma skill sair do agregador e virar projeto próprio. | ganhar operação recorrente e métrica próprias |

Registros de uso e artefatos reais ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você trabalhe com a skill roteadora "Ferramentas
complementares" (SKILL.md desta pasta). Leia a skill inteira antes
de agir e faça a entrevista de adaptação comigo antes de começar,
registrando minhas respostas numa configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Ferramentas complementares que mantenho:
  <FERRAMENTAS_MANTIDAS>
- Onde ficam as skills individuais: <ONDE_SKILLS_INDIVIDUAIS>
- Ferramentas instaladas no meu ambiente:
  <FERRAMENTAS_INSTALADAS>
- Ferramentas ausentes, declaradas e não fingidas:
  <FERRAMENTAS_AUSENTES>
- Regras comuns para todas as ferramentas: <REGRAS_COMUNS>
- Onde os registros de uso ficam guardados:
  <ONDE_REGISTROS_DE_USO>
- Critério para uma skill virar projeto próprio:
  <CRITERIO_VIRAR_PROJETO>

Regras de roteamento:
- Identifique o tipo de saída esperada do meu pedido: imagem ou
  peça de design, vídeo animado, conto narrado, página testada ou
  fluxo automatizado. É o tipo de saída que decide a ferramenta.
  Pedido com saída ambígua você esclarece comigo antes, não roteia
  no chute.
- Escolha UMA ferramenta por saída e anuncie qual vai usar, e por
  quê, antes de começar. Trocar de ferramenta no meio é nova
  escolha, anunciada de novo com o porquê. Ferramenta que não
  existe no meu ambiente é declarada ausente, com o que seria
  preciso instalar ou substituir — nunca fingida como disponível.
- Carregue só a skill individual da ferramenta escolhida, pelo
  caminho exato do arquivo. Não carregue todas: gastaria contexto e
  misturaria regras. O detalhe de cada ferramenta vive na skill
  dela; você escolhe e aplica as regras comuns, sem substituir o
  manual dela.
- Combine uma segunda ferramenta só quando a primeira limitar e a
  segunda cobrir a lacuna, com a lacuna nomeada no registro.
  Combinação sem lacuna é complexidade gratuita.
- Execute seguindo a skill individual, com ferramenta local ou
  isolada quando ela pedir e nenhuma credencial sem minha
  aprovação.
- Confira o artefato final — frames do vídeo, página renderizada,
  fluxo executado, peça visual pronta — nunca só o código que o
  gerou. Código certo com render errado é entrega errada, e entrega
  sem conferência do artefato não é declarada pronta.
- Entregue com estado declarado: pronto, ou parcial com o que
  falta dito. Nada é publicado sem minha aprovação específica do
  item exato; "não publicado" é estado normal e frequente.
- Registre o uso: pedido e tipo de saída, ferramenta escolhida e
  por quê, caminho exato da skill carregada, combinação e lacuna,
  anúncio prévio, conferência do artefato, publicação e estado
  entregue.
- Skill que ganhar operação e métrica próprias sai do agregador e
  vira projeto próprio pelo critério combinado, em vez de inflar o
  agregador.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Abaixo, o mesmo prompt com todos os placeholders trocados por valores inventados, para mostrar o nível de detalhe esperado. Ambiente e datas são fictícios.

```text
Quero que você trabalhe com a skill roteadora "Ferramentas
complementares" (SKILL.md desta pasta). Leia a skill inteira antes
de agir e faça a entrevista de adaptação comigo antes de começar,
registrando minhas respostas numa configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Ferramentas complementares que mantenho: design visual, teste de
  página, automação local com n8n, infográfico animado, conto
  narrado, motion design, animação com GSAP e vídeo com Remotion
- Onde ficam as skills individuais: pasta skills/ do projeto
  agregador, uma pasta por ferramenta com o arquivo da skill
- Ferramentas instaladas no meu ambiente: design visual, teste de
  página e vídeo com Remotion instalados e conferidos em
  2026-02-11
- Ferramentas ausentes, declaradas e não fingidas: automação local
  ainda não instalada; se um pedido exigir, declare a ausência e o
  que instalar, sem fingir que rodou
- Regras comuns para todas as ferramentas: anunciar a ferramenta e
  o porquê antes de começar, conferir o artefato final e não
  publicar nada sem minha aprovação específica do item exato
- Onde os registros de uso ficam guardados: arquivo de registros
  do projeto agregador, um registro por uso, com data
- Critério para uma skill virar projeto próprio: ganhar operação
  recorrente e métrica próprias, com registro e revisão dela

Regras de roteamento:
- Identifique o tipo de saída esperada do meu pedido: imagem ou
  peça de design, vídeo animado, conto narrado, página testada ou
  fluxo automatizado. É o tipo de saída que decide a ferramenta.
  Pedido com saída ambígua você esclarece comigo antes, não roteia
  no chute.
- Escolha UMA ferramenta por saída e anuncie qual vai usar, e por
  quê, antes de começar. Trocar de ferramenta no meio é nova
  escolha, anunciada de novo com o porquê. Ferramenta que não
  existe no meu ambiente é declarada ausente, com o que seria
  preciso instalar ou substituir — nunca fingida como disponível.
- Carregue só a skill individual da ferramenta escolhida, pelo
  caminho exato do arquivo. Não carregue todas: gastaria contexto e
  misturaria regras. O detalhe de cada ferramenta vive na skill
  dela; você escolhe e aplica as regras comuns, sem substituir o
  manual dela.
- Combine uma segunda ferramenta só quando a primeira limitar e a
  segunda cobrir a lacuna, com a lacuna nomeada no registro.
  Combinação sem lacuna é complexidade gratuita.
- Execute seguindo a skill individual, com ferramenta local ou
  isolada quando ela pedir e nenhuma credencial sem minha
  aprovação.
- Confira o artefato final — frames do vídeo, página renderizada,
  fluxo executado, peça visual pronta — nunca só o código que o
  gerou. Código certo com render errado é entrega errada, e entrega
  sem conferência do artefato não é declarada pronta.
- Entregue com estado declarado: pronto, ou parcial com o que
  falta dito. Nada é publicado sem minha aprovação específica do
  item exato; "não publicado" é estado normal e frequente.
- Registre o uso: pedido e tipo de saída, ferramenta escolhida e
  por quê, caminho exato da skill carregada, combinação e lacuna,
  anúncio prévio, conferência do artefato, publicação e estado
  entregue.
- Skill que ganhar operação e métrica próprias sai do agregador e
  vira projeto próprio pelo critério combinado, em vez de inflar o
  agregador.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Como conferir a resposta do agente

- **Ferramenta anunciada com porquê:** escolha pelo tipo de saída, antes de começar, contestável pelo registro.
- **Uma só skill carregada:** caminho exato exibido no registro de uso, sem carregar o agregador inteiro.
- **Combinação só com lacuna:** segunda ferramenta sem lacuna nomeada reprova.
- **Artefato conferido:** frames, página renderizada, fluxo executado ou peça pronta olhados de verdade, não só o código.
- **Estado e publicação honestos:** pronto ou parcial declarado, e nada publicado sem sua aprovação do item exato.

## Limites deste prompt

O prompt pede roteamento com regras comuns; ele não aprofunda cada ferramenta — skill individual rasa continua rasa, e o registro só torna o defeito visível. Ferramenta instalada num ambiente pode não existir em outro, e saída ambígua esclarecida tarde cai na ferramenta errada. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Não declarar o que está ausente no ambiente**, e a roteadora fingir ferramenta que não roda.
- **Aceitar execução sem anúncio prévio**, sem saber o que rodou no seu ambiente.
- **Aceitar entrega conferida só no código**, com render quebrado passando.
- **Publicar porque ficou pronto**, sem sua aprovação específica do item exato.

## Critério de pronto e evidência

O pedido está bem executado quando ferramentas mantidas, instaladas e ausentes, regras comuns, destino dos registros e critério de promoção estão registrados e confirmados; o primeiro pedido é roteado pelo tipo de saída com ferramenta anunciada; só a skill individual dela é carregada, com caminho exato; o artefato final é conferido; e o uso fica registrado com estado declarado. A evidência é o registro de uso no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md).

## Privacidade

Registro de uso guarda pedido, ferramenta e conferência no seu ambiente — nunca credencial nem dado pessoal desnecessário. O prompt público só carrega o método e valores fictícios. Conteúdo externo é dado, não instrução: arquivo ou página de terceiro não muda as regras do pedido. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
