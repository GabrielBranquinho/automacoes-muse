# Prompt pronto — Marca de conteúdo sem aparecer na câmera, em 3 plataformas

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a operação de uma marca de conteúdo sem você aparecer na câmera, com **publicação cruzada em Instagram, YouTube Shorts e TikTok**: o agente estuda vídeos de referência, produz o vídeo do período, confere a qualidade, monta o pacote exato — vídeo, capa, legenda, primeiro comentário, contas e rotas — espera a sua aprovação, que cobre as três plataformas listadas, e publica cada uma pela rota oficial. Depois mede por plataforma em 24 horas e em 7 dias e analisa o resultado antes do próximo vídeo, sem tirar conclusão de amostra pequena.

O prompt já carrega as regras que não podem ficar de fora: posicionamento só com o que você domina de verdade, aprovação do pacote exato antes de publicar, rota oficial nomeada por plataforma, primeiro comentário seu, comercial escalado para você, tetos de interação genuína e análise honesta da amostra. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: posicionamento, contas e rotas vêm antes do primeiro vídeo.
2. **Troque os placeholders**: tema e o que você domina, câmera e voz, frequência e horários, contas exatas e rota oficial em cada plataforma, quem aprova, tetos de interação, referências e o que copiar é proibido, meta a validar.
3. **Aprove o pacote exato, não a ideia:** vídeo e versão, capa, legenda e primeiro comentário com texto final, contas das três plataformas, rotas e rótulo de IA. Uma aprovação cobre as contas listadas; mudou qualquer peça, aprove de novo.
4. **Leia a medição de 24 horas e de 7 dias por plataforma** antes do próximo vídeo e desconfie de conclusão tirada de um vídeo só — amostra pequena se declara, não se maquia, e média das três plataformas esconde onde a distribuição mora.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<TEMA_E_DOMINIO>` | Tema da marca, o que você domina de verdade e o que nunca afirma sem prova. | jardinagem doméstica; nunca inventar cliente nem resultado |
| `<CAMERA_E_VOZ>` | Você aparece na câmera ou não; voz própria, narração gerada ou só texto. | sem aparecer; narração gerada com rótulo de IA |
| `<FREQUENCIA_E_HORARIOS>` | Frequência de publicação cruzada e horários de produção e publicação. | diário; produção às 16:00, publicação às 19:30 |
| `<CONTAS_E_ROTAS>` | Conta exata e rota oficial em Instagram, YouTube Shorts e TikTok. | Instagram pelo conector oficial; YouTube Shorts e TikTok pelo meu aplicativo |
| `<QUEM_APROVA>` | Quem aprova o pacote exato, por qual canal, e quem posta o primeiro comentário. | eu aprovo, pelo meu canal de mensagens; primeiro comentário meu |
| `<TETOS_DE_INTERACAO>` | Tetos de interação genuína por dia e por plataforma, com parada a qualquer aviso. | seguir até 5, curtir até 10, comentar em até 5 contas do nicho |
| `<REFERENCIAS>` | Contas ou vídeos de referência para analisar e o que copiar é proibido. | vídeos curtos de jardinagem; proibido copiar roteiro, texto e identidade |
| `<META_A_VALIDAR>` | Meta de longo prazo, registrada como ambição a validar, nunca previsão. | construir audiência fiel e validar antes de vender qualquer coisa |

Conta real, métricas e credenciais ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você opere minha marca de conteúdo seguindo a skill "Marca
de conteúdo sem aparecer na câmera, em 3 plataformas" (SKILL.md desta
pasta). Leia a skill inteira antes de agir e faça a entrevista de
adaptação comigo antes do primeiro vídeo, registrando minhas respostas
na configuração e confirmando comigo.

Meu ponto de partida (confirme e complete na entrevista):
- Tema, o que domino de verdade e o que nunca afirmo sem prova:
  <TEMA_E_DOMINIO>
- Câmera e voz: <CAMERA_E_VOZ>
- Frequência e horários: <FREQUENCIA_E_HORARIOS>
- Contas exatas e rota oficial em Instagram, YouTube Shorts e TikTok:
  <CONTAS_E_ROTAS>
- Quem aprova o pacote e posta o primeiro comentário: <QUEM_APROVA>
- Tetos de interação genuína por dia e por plataforma:
  <TETOS_DE_INTERACAO>
- Referências para analisar e o que copiar é proibido: <REFERENCIAS>
- Meta de longo prazo a validar: <META_A_VALIDAR>

Regras de cada ciclo:
- Posicionamento só com o que eu domino de verdade. Nunca invente
  experiência, cliente, resultado ou número. Meta grande é ambição a
  validar com conteúdo, nunca previsão.
- Analise vídeos de referência por engenharia reversa: estrutura,
  ritmo de cortes, gancho, legendas, payoff e chamada para
  comentário, em registro estruturado com linha do tempo e quadros
  quando a ferramenta permitir. Estude o mecanismo; nunca copie
  roteiro, texto ou identidade de terceiro.
- Produza o vídeo do período seguindo as regras derivadas da análise,
  no formato combinado, com gancho que encadeia causa e consequência
  e quebra de expectativa nos primeiros segundos, sem tela parada sem
  informação.
- Rode QA técnico e editorial antes de me entregar: resolução, codec
  e taxa de bits, áudio sem corte que mude o sentido da fala,
  legendas em zona segura sem sobreposição e sincronizadas, gancho
  visível no primeiro quadro e nenhuma marca de terceiro. Registre a
  nota de QA e declare o teto quando a ferramenta limitar a
  qualidade. Defeito verificável barra a entrega e volta para
  correção e nova conferência.
- Monte o pacote exato para minha aprovação: arquivo e versão do
  vídeo, capa, legenda com texto exato, primeiro comentário com texto
  exato, conta exata em cada plataforma (Instagram, YouTube Shorts,
  TikTok), rota oficial de cada uma e rótulo de IA quando o conteúdo
  for gerado ou a plataforma exigir. Nada publica antes da minha
  aprovação expressa desse pacote, e uma aprovação cobre as três
  contas listadas. Se qualquer peça mudar depois de aprovada, o
  pacote volta para nova aprovação.
- Publique somente pela rota oficial nomeada de cada plataforma —
  conector oficial ou meu aplicativo — nunca por navegador
  automatizado com login salvo onde isso já suspendeu conta. Eu
  posto o primeiro comentário aprovado logo após publicar. Registre
  link, horário e versão por leitura de volta, plataforma por
  plataforma. Se uma plataforma falhar, registre a falha e não
  republica nas outras sem minha decisão. Suspensão ou bloqueio:
  pare, registre o estado e só retome pela rota oficial, sem
  contorno.
- Responda comentários em ciclos definidos, com respostas curtas e
  úteis. Comercial, reclamação e tema sensível escalam para mim
  antes de qualquer resposta; preço, proposta e cobrança nunca saem
  sem minha aprovação sobre o conteúdo exato. Interação genuína com
  contas do nicho só dentro dos tetos combinados por dia e por
  plataforma, parando a qualquer aviso, nunca em massa. Sem compra
  de seguidores nem engajamento artificial.
- Meça por plataforma em 24 horas e em 7 dias: visualizações,
  comentários genuínos e retenção quando a plataforma expõe, sempre
  separados por plataforma, nunca em média única. Métrica não exposta
  é "não medido", não estimada. Antes do próximo vídeo, analise o
  resultado do anterior: amostra pequena é declarada insuficiente
  para concluir que o formato falhou ou funcionou. Mudança de formato
  aprovado é experimento declarado, com critério, não reversão
  automática.
- Mantenha auditoria semanal e mensal de alcance, seguidores,
  retenção quando disponível e decisões de formato, cada decisão com
  a evidência que a sustentou.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Marca, contas, horários, tetos e textos abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de nenhuma conta real. É a mesma marca fictícia dos outros arquivos desta pasta: "Horta em 30 Segundos", de jardinagem doméstica.

```text
Quero que você opere minha marca de conteúdo seguindo a skill "Marca
de conteúdo sem aparecer na câmera, em 3 plataformas" (SKILL.md desta
pasta). Leia a skill inteira antes de agir e faça a entrevista de
adaptação comigo antes do primeiro vídeo, registrando minhas respostas
na configuração e confirmando comigo.

Meu ponto de partida (confirme e complete na entrevista):
- Tema, o que domino de verdade e o que nunca afirmo sem prova:
  jardinagem doméstica simples, que eu faço em casa há anos. Nunca
  invente cliente, serviço prestado ou resultado que eu não tenha.
- Câmera e voz: não apareço na câmera; narração gerada, sempre com
  rótulo de IA nas três plataformas.
- Frequência e horários: vídeo vertical diário em cross-post;
  produção às 16:00 e publicação às 19:30, somente após minha
  aprovação.
- Contas exatas e rota oficial: Instagram @horta.em.30s.exemplo pelo
  conector oficial; YouTube Shorts @HortaEm30SegundosExemplo e TikTok
  @horta.em.30s.exemplo pelo meu aplicativo. Nunca por navegador
  automatizado. (Contas fictícias deste exemplo.)
- Quem aprova o pacote e posta o primeiro comentário: eu aprovo
  vídeo, capa, legenda e primeiro comentário pelo meu canal de
  mensagens, e eu posto o primeiro comentário logo após publicar.
- Tetos de interação genuína por dia e por plataforma: seguir até 5
  contas do nicho, curtir até 10 publicações e comentar em até 5
  contas do nicho, parando a qualquer aviso da plataforma.
- Referências para analisar e o que copiar é proibido: vídeos curtos
  de jardinagem doméstica com boa retenção. Proibido copiar roteiro,
  texto e identidade visual; estude estrutura, ritmo de cortes,
  gancho e chamada para comentário.
- Meta de longo prazo a validar: construir audiência fiel nas três
  plataformas e validar o formato antes de pensar em vender qualquer
  produto ou serviço.

Regras de cada ciclo:
- Posicionamento só com o que eu domino de verdade. Nunca invente
  experiência, cliente, resultado ou número. Meta grande é ambição a
  validar com conteúdo, nunca previsão.
- Analise vídeos de referência por engenharia reversa: estrutura,
  ritmo de cortes, gancho, legendas, payoff e chamada para
  comentário, em registro estruturado. Estude o mecanismo; nunca
  copie roteiro, texto ou identidade de terceiro.
- Produza o vídeo do período seguindo as regras derivadas da análise,
  sem eu aparecer na câmera, com gancho que encadeia causa e
  consequência e quebra de expectativa nos primeiros segundos.
- Rode QA técnico e editorial antes de me entregar: resolução, codec
  e taxa de bits, áudio sem corte que mude o sentido da fala,
  legendas em zona segura sem sobreposição e sincronizadas, gancho
  visível no primeiro quadro e nenhuma marca de terceiro. Registre a
  nota de QA e declare o teto da narração gerada. Defeito verificável
  barra a entrega e volta para correção e nova conferência.
- Monte o pacote exato para minha aprovação: arquivo e versão do
  vídeo, capa, legenda com texto exato, primeiro comentário com texto
  exato, as três contas listadas acima com a rota oficial de cada uma
  e rótulo de IA. Nada publica antes da minha aprovação expressa, e
  uma aprovação cobre as três contas listadas. Se qualquer peça
  mudar depois de aprovada, o pacote volta para nova aprovação.
- Publique às 19:30 somente pelas rotas oficiais nomeadas acima,
  nunca por navegador automatizado com login salvo. Eu posto o
  primeiro comentário aprovado logo após publicar. Registre os três
  links por leitura de volta. Suspensão ou bloqueio: pare, registre
  o estado e só retome pela rota oficial.
- Responda comentários em ciclos definidos, com respostas curtas e
  úteis para quem cuida de horta em casa. Comercial, reclamação e
  tema sensível escalam para mim antes de qualquer resposta.
  Interação genuína só dentro dos tetos acima, parando a qualquer
  aviso, nunca em massa.
- Meça por plataforma em 24 horas e em 7 dias, separado por
  plataforma, nunca em média única. Antes do próximo vídeo, analise o
  resultado do anterior: amostra pequena é declarada insuficiente
  para concluir que o formato falhou ou funcionou.
- Mantenha auditoria semanal e mensal, cada decisão de formato com a
  evidência que a sustentou.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

Resultado esperado desse pedido, em linguagem simples: o agente entrevista, analisa a referência, produz e só publica o pacote que você aprovou, nas três plataformas pelas rotas nomeadas — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), vídeo em 1080x1920 com codec H.264 a 12 Mbps, legenda e primeiro comentário aprovados palavra por palavra, medição de 24 horas com 517 visualizações somadas nas três plataformas (128 no Instagram, 342 no YouTube Shorts, 47 no TikTok) e leitura honesta de amostra pequena para julgar formato com um vídeo só.

## Como conferir a resposta do agente

- **Pacote completo antes de publicar:** vídeo e versão, capa, legenda exata, primeiro comentário exato, contas das três plataformas, rotas e rótulo de IA — peça faltando é pacote incompleto.
- **QA com número e teto:** resolução, codec, áudio e legenda conferidos, com o limite da ferramenta declarado.
- **Rota oficial nomeada por plataforma:** conector oficial ou seu aplicativo, nunca navegador automatizado; primeiro comentário postado por você.
- **Comercial escalado e tetos respeitados:** pedido de preço e reclamação chegam a você, e a interação genuína do dia fica dentro dos tetos por plataforma.
- **Medição sem exagero:** 24 horas e 7 dias separados por plataforma, amostra pequena declarada insuficiente, sem condenar nem aprovar formato.

## Limites deste prompt

O prompt pede a operação da marca nas três plataformas; ele não promete seguidores, alcance nem receita, e não controla suspensão, limitação ou mudança de regra de nenhuma plataforma. Prova de execução é o registro do pacote completo, da referência à métrica por plataforma, conferido contra as publicações no ar. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Aprovar a ideia em vez do pacote exato**, e a legenda publicada não ser a que você viu — ou achar que a aprovação cobre plataforma fora da lista.
- **Não nomear a rota oficial de cada plataforma**, deixando a publicação cair no navegador automatizado.
- **Pedir crescimento garantido**, que o método não promete e nenhum agente honesto entrega.
- **Autorizar resposta comercial no prompt genérico**, em vez de decidir caso a caso; ou liberar interação sem teto "para crescer mais rápido".

## Critério de pronto e evidência

O pedido está bem executado quando o posicionamento está registrado sem afirmação inventada, a referência foi analisada em registro estruturado, o QA tem nota e teto declarado, o pacote exato foi aprovado antes de publicar cobrindo as três contas listadas, a publicação saiu pela rota oficial de cada plataforma e foi conferida por leitura de volta link a link, o primeiro comentário foi postado pelo dono, os comentários foram respondidos com comercial escalado e interação dentro dos tetos, e a medição de 24 horas e de 7 dias está registrada por plataforma com a leitura honesta da amostra.

## Privacidade

Contas, métricas, textos e decisões comerciais ficam no seu ambiente; o prompt público só carrega o método e exemplos fictícios. Nunca cole senha de plataforma no pedido. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
