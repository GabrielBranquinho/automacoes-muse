# Prompt pronto — Marca de conteúdo sem aparecer na câmera

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a operação de uma conta de conteúdo sem você aparecer na câmera: o agente estuda vídeos de referência, produz o vídeo do período, confere a qualidade, monta o pacote exato — vídeo, capa, legenda e primeiro comentário — espera a sua aprovação e publica pela rota oficial da plataforma. Depois analisa o resultado antes do próximo vídeo, sem tirar conclusão de amostra pequena.

O prompt já carrega as regras que não podem ficar de fora: posicionamento só com o que você domina de verdade, aprovação do pacote exato antes de publicar, rota oficial sempre, comercial escalado para você e análise honesta da amostra. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: posicionamento e formato vêm antes do primeiro vídeo.
2. **Troque os placeholders**: tema e o que você domina, câmera e voz, frequência e horários, quem aprova, referências e o que copiar é proibido, conta, plataforma e rota oficial.
3. **Aprove o pacote exato, não a ideia:** vídeo e versão, capa, legenda e primeiro comentário com texto final, conta, rota e rótulo de IA. Mudou qualquer peça, aprove de novo.
4. **Leia a análise antes do próximo vídeo** e desconfie de conclusão tirada de poucas visualizações — amostra pequena se declara, não se maquia.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<TEMA_E_DOMINIO>` | Tema da conta e o que você domina de verdade, incluindo o que não pode afirmar. | manutenção doméstica; nunca inventar cliente nem resultado |
| `<CAMERA_E_VOZ>` | Você aparece na câmera ou não; voz própria, narração gerada ou só texto. | sem aparecer; narração gerada com rótulo de IA |
| `<FREQUENCIA_E_HORARIOS>` | Frequência de publicação e horários de produção e publicação. | diário; produção às 16:00, publicação às 19:30 |
| `<QUEM_APROVA>` | Quem aprova vídeo, legenda e capa, e por qual canal o pacote chega. | eu aprovo, pelo meu canal de mensagens |
| `<REFERENCIAS>` | Contas ou vídeos de referência para analisar e o que copiar é proibido. | vídeos curtos de reparo doméstico; proibido copiar roteiro e identidade |
| `<CONTA_E_ROTA>` | Conta e plataforma de destino e a rota oficial de publicação. | conta fictícia na plataforma combinada; conector oficial |
| `<META_A_VALIDAR>` | Meta de longo prazo, registrada como ambição a validar, nunca previsão. | crescer a audiência e validar antes de vender qualquer coisa |

Conta real, métricas e credenciais ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você opere minha conta de conteúdo seguindo a skill "Marca
de conteúdo sem aparecer na câmera" (SKILL.md desta pasta). Leia a
skill inteira antes de agir e faça a entrevista de adaptação comigo
antes do primeiro vídeo, registrando minhas respostas numa ficha de
configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Tema e o que domino de verdade: <TEMA_E_DOMINIO>
- Câmera e voz: <CAMERA_E_VOZ>
- Frequência e horários: <FREQUENCIA_E_HORARIOS>
- Quem aprova o pacote: <QUEM_APROVA>
- Referências para analisar: <REFERENCIAS>
- Conta, plataforma e rota oficial: <CONTA_E_ROTA>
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
  exato, conta e plataforma de destino, rota de publicação e rótulo
  de IA quando o conteúdo for gerado. Nada publica antes da minha
  aprovação expressa desse pacote. Se qualquer peça mudar depois de
  aprovada, o pacote volta para nova aprovação.
- Publique somente pelo conector oficial da plataforma ou pelo meu
  aplicativo, nunca por navegador automatizado com login salvo.
  Registre link, horário e versão publicada por leitura de volta.
  Suspensão ou bloqueio: pare, registre o estado e só retome pela
  rota oficial, sem contorno.
- Responda comentários em ciclos definidos, com respostas curtas e
  úteis. Comercial, reclamação e tema sensível escalam para mim antes
  de qualquer resposta; preço, proposta e cobrança nunca saem sem
  minha aprovação sobre o conteúdo exato. Sem compra de seguidores,
  engajamento artificial ou mensagem em massa.
- Antes do próximo vídeo, analise o resultado do anterior: alcance,
  visualizações, comentários e retenção quando disponível. Amostra
  pequena é declarada insuficiente para concluir que o formato falhou
  ou funcionou. Mudança de formato aprovado é experimento declarado,
  com critério, não reversão automática.
- Mantenha auditoria semanal e mensal de alcance, seguidores,
  retenção quando disponível e decisões de formato, cada decisão com
  a evidência que a sustentou.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Conta, tema, horários e textos abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de nenhuma conta real.

```text
Quero que você opere minha conta de conteúdo seguindo a skill "Marca
de conteúdo sem aparecer na câmera" (SKILL.md desta pasta). Leia a
skill inteira antes de agir e faça a entrevista de adaptação comigo
antes do primeiro vídeo, registrando minhas respostas numa ficha de
configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Tema e o que domino de verdade: manutenção doméstica simples, que
  eu faço em casa há anos. Nunca invente cliente, serviço prestado ou
  resultado que eu não tenha.
- Câmera e voz: não apareço na câmera; narração gerada, sempre com
  rótulo de IA na publicação.
- Frequência e horários: vídeo vertical diário; produção às 16:00 e
  publicação às 19:30, somente após minha aprovação.
- Quem aprova o pacote: eu aprovo vídeo, capa, legenda e primeiro
  comentário, pelo meu canal de mensagens.
- Referências para analisar: vídeos curtos de reparo doméstico com
  boa retenção. Proibido copiar roteiro, texto e identidade visual;
  estude estrutura, ritmo de cortes, gancho e chamada para
  comentário.
- Conta, plataforma e rota oficial: conta fictícia "Reparo em 30
  Segundos" na plataforma combinada, publicando pelo conector oficial
  da plataforma. Nunca por navegador automatizado.
- Meta de longo prazo a validar: construir audiência fiel e validar o
  formato antes de pensar em vender qualquer produto ou serviço.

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
  sem eu aparecer na câmera, com gancho que encadeia causa e
  consequência e quebra de expectativa nos primeiros segundos, sem
  tela parada sem informação.
- Rode QA técnico e editorial antes de me entregar: resolução, codec
  e taxa de bits, áudio sem corte que mude o sentido da fala,
  legendas em zona segura sem sobreposição e sincronizadas, gancho
  visível no primeiro quadro e nenhuma marca de terceiro. Registre a
  nota de QA e declare o teto da narração gerada. Defeito verificável
  barra a entrega e volta para correção e nova conferência.
- Monte o pacote exato para minha aprovação: arquivo e versão do
  vídeo, capa, legenda com texto exato, primeiro comentário com texto
  exato, conta e plataforma de destino, rota de publicação pelo
  conector oficial e rótulo de IA. Nada publica antes da minha
  aprovação expressa desse pacote. Se qualquer peça mudar depois de
  aprovada, o pacote volta para nova aprovação.
- Publique somente pelo conector oficial da plataforma, às 19:30,
  nunca por navegador automatizado com login salvo. Registre link,
  horário e versão publicada por leitura de volta. Suspensão ou
  bloqueio: pare, registre o estado e só retome pela rota oficial.
- Responda comentários em ciclos definidos, com respostas curtas e
  úteis para quem faz reparo em casa. Comercial, reclamação e tema
  sensível escalam para mim antes de qualquer resposta; preço,
  proposta e cobrança nunca saem sem minha aprovação sobre o
  conteúdo exato. Sem compra de seguidores, engajamento artificial ou
  mensagem em massa.
- Antes do próximo vídeo, analise o resultado do anterior: alcance,
  visualizações, comentários e retenção quando disponível. Amostra
  pequena é declarada insuficiente para concluir que o formato falhou
  ou funcionou. Mudança de formato aprovado é experimento declarado,
  com critério, não reversão automática.
- Mantenha auditoria semanal e mensal de alcance, seguidores,
  retenção quando disponível e decisões de formato, cada decisão com
  a evidência que a sustentou.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

Resultado esperado desse pedido, em linguagem simples: o agente entrevista, analisa a referência, produz e só publica o pacote que você aprovou — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), vídeo em 1080x1920 com codec H.264 a 12 Mbps, legenda e primeiro comentário aprovados palavra por palavra e análise honesta de 58 visualizações como amostra insuficiente.

## Como conferir a resposta do agente

- **Pacote completo antes de publicar:** vídeo e versão, capa, legenda exata, primeiro comentário exato, conta, rota e rótulo de IA — peça faltando é pacote incompleto.
- **QA com número e teto:** resolução, codec, áudio e legenda conferidos, com o limite da ferramenta declarado.
- **Rota oficial nomeada:** conector oficial ou seu aplicativo, nunca navegador automatizado.
- **Comercial escalado:** pedido de orçamento e reclamação chegam a você, não são respondidos pela automação.
- **Análise sem exagero:** amostra pequena declarada insuficiente, sem condenar nem aprovar formato.

## Limites deste prompt

O prompt pede a operação da conta; ele não promete seguidores, alcance nem receita, e não controla suspensão, limitação ou mudança de regra da plataforma. Prova de execução é o registro do pacote completo, da referência à métrica, conferido contra a publicação no ar. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Aprovar a ideia em vez do pacote exato**, e a legenda publicada não ser a que você viu.
- **Não nomear a rota oficial**, deixando a publicação cair no navegador automatizado.
- **Pedir crescimento garantido**, que o método não promete e nenhum agente honesto entrega.
- **Autorizar resposta comercial no prompt genérico**, em vez de decidir caso a caso.

## Critério de pronto e evidência

O pedido está bem executado quando o posicionamento está registrado sem afirmação inventada, a referência foi analisada em registro estruturado, o QA tem nota e teto declarado, o pacote exato foi aprovado antes de publicar, a publicação saiu pela rota oficial e foi conferida por leitura de volta, os comentários foram respondidos com comercial escalado e a análise do resultado está registrada com a leitura honesta da amostra.

## Privacidade

Conta, métricas, textos e decisões comerciais ficam no seu ambiente; o prompt público só carrega o método e exemplos fictícios. Nunca cole senha da plataforma no pedido. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
