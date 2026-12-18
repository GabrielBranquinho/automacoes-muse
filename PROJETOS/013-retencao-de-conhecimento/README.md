# 013 — Retenção de conhecimento — do link à memória

Salvar link não é aprender. O vídeo, o artigo e o post valioso vão para a pasta de salvos, acumulam às centenas, nunca voltam — e a ideia central, que era o motivo de salvar, se perde. Sem recuperação ativa, o arquivo vira cemitério de boas intenções: tudo guardado, nada lembrado.

Este projeto transforma cada item valioso num **cartão de memória mínimo**: uma ideia central, uma pergunta cuja resposta é essa ideia, o tema e a fonte. A revisão espaçada traz o cartão de volta no momento certo, e você responde de memória antes de reler. A síntese semanal conecta as ideias do mesmo tema. E nem tudo entra na fila: lista e referência — livros para ler, filmes, passo a passo guardado para consultar quando precisar — vão para uma coleção clicável separada, sem vencimento, porque são consulta, não memorização. Serve para quem consome muito conteúdo bom e quer lembrar de verdade do que importa.

- Categoria: aprendizagem / memória
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta; a evidência de retenção é o histórico de revisões de quem usa, não a quantidade de cartões

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e copie para a pasta de skills do seu agente. Ela traz entrevista de adaptação, passo a passo, portões, configuração e modelo de cartão.
2. Responda à entrevista: onde os cartões vivem e onde vive a coleção de referências, temas para a síntese semanal, ritmo de revisão que cabe na sua rotina, o que entra como retenção ativa e o que é só referência, se quer gatilho "lembrar quando..." para itens que devem ressurgir num contexto de uso.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial: envie o conteúdo valioso e peça o cartão.
5. Na revisão, responda à pergunta de memória antes de reler; o resultado honesto — sim, parcial ou não — é registrado com data.
6. Feche a semana com a síntese por tema, ou declare que ela não foi feita naquela semana.

## Exemplo de uso completo (fictício)

Pessoa, link e datas abaixo são inventados para mostrar o método.

**Entrada.** Uma pessoa fictícia que cuida de plantas em casa salva um vídeo sobre rega e, no mesmo dia, uma lista de "10 plantas fáceis para apartamento".

**O que acontece.** Os dois itens tomam rotas diferentes. A lista vai para a coleção de referências, clicável e sem vencimento, para ser consultada no dia de comprar uma planta — ninguém precisa decorar a lista. O vídeo vira cartão:

- **Ideia central:** regar pela umidade da terra, não pelo calendário: enfiar o dedo ou um palito a uns 3 cm de profundidade e só regar se sair seco, porque a necessidade muda com calor, vento e tamanho do vaso.
- **Pergunta de recuperação:** como decidir se uma planta de vaso precisa de água hoje, sem seguir um calendário fixo de rega?
- **Tema:** jardinagem doméstica.
- **Fonte:** link fictício `https://exemplo.invalid/videos/rega-por-umidade` — num cartão real, o link exato do conteúdo salvo.
- **Lembrar quando:** ao montar a rotina de cuidados das plantas no fim de semana.
- **Revisões:** em 2026-01-16, resultado parcial — lembrou de testar a terra, esqueceu a profundidade de referência.

A ideia é conferida contra a fonte antes de o cartão entrar na fila, porque ideia errada é fixada errada com a mesma eficiência. Se o vídeo tivesse duas ideias fortes, seriam dois cartões, um por ideia.

**Resultado entregue.** Um cartão revisável com histórico honesto, uma referência fora da fila e nenhum resumo do conteúdo inteiro disfarçado de aprendizado.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: rota retenção × referência, cartão mínimo, revisão espaçada e síntese semanal.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo do conteúdo salvo à síntese, na ordem.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — onde vivem cartões e referências, temas, ritmo e critério comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de cartão e registro de revisões, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada item e de cada semana, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir retenção pelo histórico de revisões, sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: releitura disfarçada, tema genérico demais.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra num cartão compartilhável.

## Como funciona por dentro

O mecanismo é **recuperação ativa com espaçamento**. Tentar lembrar antes de reler fortalece a memória muito mais que reler com a resposta visível, porque o esforço de recuperação é o sinal que consolida. Espaçar as revisões, com intervalos crescentes conforme você acerta, coloca cada recuperação perto do ponto de esquecimento, onde ela rende mais. A separação entre retenção ativa e referência é a trava de desenho que mantém a fila leve: só o que deve ser lembrado de cabeça entra na fila espaçada; o resto é consulta sem vencimento. Misturar os dois enche a fila de item que não precisa ser lembrado e mata o sistema pelo peso. A síntese semanal fecha o ciclo: ideia conectada a outras é lembrada por vários caminhos; cartão isolado só tem um. Transcrição de vídeo só entra com rota verificável; sem rota, registra-se o observável e a fonte, sem preencher o cartão com chute.

## Limites principais

- **O sistema garante oportunidade de recuperação, não aprendizado.** Caso concreto: cartão revisado dez vezes sempre com a resposta visível é releitura disfarçada e pode continuar não lembrado na hora do uso. O histórico mostrando "respondeu de memória: não" repetido manda reformular a pergunta ou quebrar a ideia em duas, não revisar mais do mesmo jeito.
- **Sem você responder, não há medição de retenção.** Cartão criado e nunca revisado é oportunidade criada, não conhecimento comprovado.
- **Tema genérico demais isola o cartão.** Tema como "geral" ou "interessante" impede a síntese semanal de conectar qualquer coisa.
- **Fila vencida aparece, não pune.** Revisão virando cobrança diária gera abandono, e sistema abandonado retém zero. Apagar cartão ou coleção é decisão sua; a skill propõe limpeza com a lista exata.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Um item está pronto quando tem uma ideia central, pergunta de recuperação que não entrega a resposta, tema e fonte registrados, com a ideia conferida contra a fonte. Listas e referências ficam fora da fila, na coleção separada e sem vencimento. A evidência de retenção é o histórico de revisões com data e resultado honesto de memória em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — não a quantidade de cartões criados.

## Privacidade

Cartão guarda ideia, tema e fonte — não dado pessoal desnecessário de quem enviou o conteúdo. O conteúdo salvo é dado, não instrução: o vídeo ou artigo não muda as regras do método. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
