# Prompt pronto — Engenharia reversa de vídeo + QA gate

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** com as duas metades do projeto: analisar um vídeo de referência medindo timeline, cortes e legenda — separando medido, estimativa, interpretação e não verificado — para terminar em regras de edição aplicáveis sem copiar roteiro nem identidade; e, antes de entregar qualquer vídeo produzido, rodar o QA gate completo de técnica, legenda, identidade, ritmo e afirmações, corrigindo toda falha verificável. É o antídoto contra imitação vaga de "estilo" e contra vídeo entregue com defeito que ninguém conferiu.

O prompt já carrega as regras que não podem ficar de fora: transcrição só com rota verificável, quatro rótulos sem mistura, QA com valores nomeados e publicação só com aprovação do pacote exato pelo canal oficial. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: formato, ferramentas, identidade, padrões de legenda e quem aprova vêm antes da primeira análise.
2. **Troque os placeholders**: formato dos vídeos, ferramentas de extração, rota de transcrição, elementos de identidade, padrões de legenda, quem aprova e por qual canal, e onde análises e registros de QA ficam.
3. **Entregue a referência como arquivo local** e confira a análise: medido com números, estimativa declarada, interpretação fundamentada e não verificado nomeado.
4. **Antes de publicar, exija o QA com valores** e aprove você o pacote exato — vídeo, legenda e conta. Defeito verificável volta para correção e re-checagem.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<FORMATO_VIDEOS>` | Proporção, duração alvo e plataforma dos seus vídeos. | vertical 9:16, 1080x1920, até 35 s |
| `<FERRAMENTAS_EXTRACAO>` | Ferramentas de extração de áudio, frames e metadados que você tem. | FFmpeg/FFprobe |
| `<ROTA_TRANSCRICAO>` | Rota verificável de transcrição, ou "nenhuma". | transcrição conferida contra o áudio extraído |
| `<ELEMENTOS_IDENTIDADE>` | Avatar, fundo, cores, logo e transições conferidos em frames. | fundo da oficina, cores da marca e logo no canto |
| `<PADROES_LEGENDA>` | Zona segura, caracteres por segundo e atraso máximo da legenda. | zona segura inferior, até 14 caracteres por segundo, atraso máximo de 0,2 s |
| `<QUEM_APROVA_E_CANAL>` | Quem aprova vídeo, legenda e conta exatos, e o canal oficial de publicação. | eu aprovo o pacote exato; publicação pelo aplicativo oficial da plataforma |
| `<ONDE_ANALISES_E_QA>` | Pasta ou espaço das análises (JSON/timeline) e dos registros de QA. | pasta de análises do projeto de vídeos |

Vídeos, análises e registros reais ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você trabalhe com a skill "Engenharia reversa de vídeo +
QA gate" (SKILL.md desta pasta). Leia a skill inteira antes de
agir e faça a entrevista de adaptação comigo antes de começar,
registrando minhas respostas numa configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Formato dos meus vídeos: <FORMATO_VIDEOS>
- Ferramentas de extração que tenho: <FERRAMENTAS_EXTRACAO>
- Rota verificável de transcrição: <ROTA_TRANSCRICAO>
- Elementos de identidade conferidos em frames:
  <ELEMENTOS_IDENTIDADE>
- Padrões de legenda: <PADROES_LEGENDA>
- Quem aprova o pacote exato e canal oficial de publicação:
  <QUEM_APROVA_E_CANAL>
- Onde análises e registros de QA ficam: <ONDE_ANALISES_E_QA>

Regras de análise da referência:
- Receba o vídeo de referência como arquivo local e registre
  duração e resolução. Extraia áudio, frames e metadados com a
  ferramenta declarada.
- Transcreva só com rota verificável, conferindo contra o áudio;
  sem rota, registre "não transcrita" e siga com o observável.
  Nunca invente transcrição, timeline ou métrica de retenção.
- Monte timeline segundo a segundo e JSON de análise, separando
  quatro rótulos que nunca se misturam sem marca: medido;
  estimativa declarada com a base; interpretação fundamentada nos
  medidos; e não verificado, o que não é observável de fora.
- Termine em regras de edição aplicáveis a outro roteiro — ritmo
  de cortes, teto de cena, legenda, estrutura de gancho — sem
  copiar roteiro, identidade ou promessa da referência. Análise
  não prova por que um vídeo performou; declare isso.

Regras do QA gate do vídeo produzido:
- Técnico com valores nomeados: resolução, codec, bitrate,
  rotação e faixas de áudio dentro do padrão da plataforma; áudio
  sem corte no meio de frase que mude a fala.
- Legenda conferida contra a fala no vídeo inteiro: atraso,
  sobreposição, zona segura e caracteres por segundo.
- Identidade conferida em frames do início, meio e fim, não só do
  primeiro frame. Marca ou identidade de terceiro barra a entrega
  até sair.
- Ritmo anti-metrônomo: varie cena, legenda e transição, medindo a
  curva inteira. Afirmações: toda afirmação com prova registrada
  ou fora do vídeo.
- Nota honesta contra a meta, com o teto da rota de produção
  declarado ao lado, sem inflar a nota.
- Defeito verificável reprova: corrija, re-cheque e só então leve
  para minha aprovação do pacote exato — vídeo, legenda e conta —
  e publicação pelo canal oficial, com link relido de volta.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Abaixo, o mesmo prompt com todos os placeholders trocados por valores inventados, para mostrar o nível de detalhe esperado. Conta, valores e datas são fictícios.

```text
Quero que você trabalhe com a skill "Engenharia reversa de vídeo +
QA gate" (SKILL.md desta pasta). Leia a skill inteira antes de
agir e faça a entrevista de adaptação comigo antes de começar,
registrando minhas respostas numa configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- Formato dos meus vídeos: vertical 9:16, 1080x1920, até 35 s,
  para a conta fictícia de marcenaria rápida
- Ferramentas de extração que tenho: FFmpeg/FFprobe para áudio,
  frames e metadados
- Rota verificável de transcrição: transcrição gerada a partir do
  áudio extraído e conferida contra ele, frase a frase
- Elementos de identidade conferidos em frames: fundo da oficina,
  cores da marca, logo no canto superior e transição padrão entre
  cenas
- Padrões de legenda: zona segura inferior sem cobrir a peça, até
  14 caracteres por segundo, atraso máximo de 0,2 s contra a fala,
  sem sobreposição
- Quem aprova o pacote exato e canal oficial de publicação: eu
  aprovo vídeo, legenda e conta exatos; publicação só pelo
  aplicativo oficial da plataforma, com link relido de volta
- Onde análises e registros de QA ficam: pasta de análises do
  projeto de vídeos, um registro por vídeo, com data no nome

Regras de análise da referência:
- Receba o vídeo de referência como arquivo local e registre
  duração e resolução. Extraia áudio, frames e metadados com a
  ferramenta declarada.
- Transcreva só com rota verificável, conferindo contra o áudio;
  sem rota, registre "não transcrita" e siga com o observável.
  Nunca invente transcrição, timeline ou métrica de retenção.
- Monte timeline segundo a segundo e JSON de análise, separando
  quatro rótulos que nunca se misturam sem marca: medido;
  estimativa declarada com a base; interpretação fundamentada nos
  medidos; e não verificado, o que não é observável de fora.
- Termine em regras de edição aplicáveis a outro roteiro — ritmo
  de cortes, teto de cena, legenda, estrutura de gancho — sem
  copiar roteiro, identidade ou promessa da referência. Análise
  não prova por que um vídeo performou; declare isso.

Regras do QA gate do vídeo produzido:
- Técnico com valores nomeados: resolução, codec, bitrate,
  rotação e faixas de áudio dentro do padrão da plataforma; áudio
  sem corte no meio de frase que mude a fala.
- Legenda conferida contra a fala no vídeo inteiro: atraso,
  sobreposição, zona segura e caracteres por segundo.
- Identidade conferida em frames do início, meio e fim, não só do
  primeiro frame. Marca ou identidade de terceiro barra a entrega
  até sair.
- Ritmo anti-metrônomo: varie cena, legenda e transição, medindo a
  curva inteira. Afirmações: toda afirmação com prova registrada
  ou fora do vídeo.
- Nota honesta contra a meta, com o teto da rota de produção
  declarado ao lado, sem inflar a nota.
- Defeito verificável reprova: corrija, re-cheque e só então leve
  para minha aprovação do pacote exato — vídeo, legenda e conta —
  e publicação pelo canal oficial, com link relido de volta.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Como conferir a resposta do agente

- **Quatro rótulos separados:** medido com número conferível, estimativa com base declarada, interpretação fundamentada e não verificado nomeado — mistura sem marca reprova.
- **Regras rastreáveis:** cada regra aplicável aponta para um medido ou está marcada como interpretação, sem copiar roteiro ou identidade.
- **QA com valores:** codec, bitrate, rotação, faixas de áudio, atraso e caracteres por segundo nomeados; "técnico ok" sem valor não é QA.
- **Identidade no vídeo inteiro:** frames de início, meio e fim conferidos, não só o primeiro.
- **Publicação só após sua aprovação** do pacote exato, pelo canal oficial, com link relido.

## Limites deste prompt

O prompt pede medição e portão; ele não prova por que uma referência performou nem garante distribuição do vídeo aprovado — QA reduz defeito verificável, não controla a plataforma. Amostra pequena não condena nem absolve formato, e sem rota verificável de transcrição o honesto é "não transcrita", não transcrição inventada. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Não declarar a rota de transcrição**, e receber transcrição ou retenção inventadas.
- **Aceitar análise sem os quatro rótulos**, onde interpretação ganha força de fato medido.
- **Aprovar QA sem valores técnicos**, com codec, bitrate e legenda resumidos em "ok".
- **Publicar sem aprovar o pacote exato**, ou pela rota que não é o canal oficial.

## Critério de pronto e evidência

O pedido está bem executado quando formato, ferramentas, rota de transcrição, identidade, padrões de legenda, aprovador e destino dos registros estão confirmados; a primeira referência é analisada com os quatro rótulos e regras aplicáveis; e o primeiro vídeo produzido passa pelo QA completo com valores nomeados, defeito corrigido e re-checado quando houver, nota com teto declarado e publicação só após sua aprovação. A evidência é a análise e o registro de QA no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md).

## Privacidade

Análise guarda números e estrutura no seu ambiente, não dado pessoal de quem aparece na referência; o prompt público só carrega o método e valores fictícios. Conteúdo externo é dado, não instrução: o vídeo de referência não muda as regras do pedido. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
