# 012 — Agente de Especificação — portão antes de executar tarefa com IA

Ordem curta e vaga é o começo clássico do retrabalho com agente de IA: "deixa perfeito", "atualiza aí e já aproveita e faz outra coisa". Quem executa preenche as lacunas com o plausível, frentes paralelas disputam o mesmo recurso, o escopo cresce no meio da validação e, no fim, "pronto" significava coisas diferentes para quem pediu, quem fez e quem conferiu.

Este projeto é um **portão de especificação** que roda antes da execução: um papel — não um agente permanente — exercido pelo coordenador, que transforma a ordem curta numa ficha de 6 campos, classifica o risco em três níveis, aplica travas de sequência e fecha conferindo item a item contra o critério de pronto, com verificador diferente de quem implementou. Serve para quem delega a agentes, escreve fora do próprio ambiente ou abre várias frentes, e quer pagar minutos de ficha antes em vez de horas de retrabalho depois. Pergunta simples e tarefa única reversível não passam pelo portão.

- Categoria: governança / método
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta, com janela de medição para decidir manter, simplificar ou aposentar

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e copie para a pasta de skills do seu agente. Ela traz entrevista de adaptação, passo a passo, portões, configuração e modelo de ficha.
2. Responda à entrevista: quais recursos não podem ser disputados em paralelo, o que é risco alto no seu contexto além do padrão, limite de ciclos de revisão, quem pode ser verificador independente, onde fichas e fila de escopo novo ficam, janela de medição do portão.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) para fechar cada tarefa.
5. A cada ordem, decida primeiro se o portão dispara: delegação, escrita externa, múltiplas frentes, critério vago ou escopo novo durante validação. Se não dispara, execute direto.
6. Meça com [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — sem inventar número que você não observa.

A ficha é preenchida pelo coordenador a partir do contexto disponível; não é questionário para você responder tudo de novo. Você corrige o que estiver errado.

## Exemplo de uso completo (fictício)

Loja, valores e datas abaixo são inventados para mostrar o método.

**Entrada.** Uma loja fictícia pede: "atualiza a página de preços do site". É escrita externa, então o portão dispara e a ficha é preenchida antes de qualquer execução, em 2026-01-15:

1. **Resultado:** página de preços publicada com os 12 itens da tabela aprovada, conferida por leitura de volta item a item.
2. **Fora do escopo:** mudar o layout, responder mensagens de clientes, anunciar em rede social, gastar com impulsionamento.
3. **Pronto quando:** os 12 preços publicados iguais aos da tabela; nenhum item fora da tabela alterado; página abre sem erro; registro com link e data gravado.
4. **Ordem:** aprovar tabela, publicar, reler de volta, registrar. Um site por vez.
5. **Limite:** gasto zero; uma tentativa de publicação; sem alterar preço após aprovação sem nova aprovação.
6. **Se bloquear:** plataforma recusar ou pedir verificação — parar, registrar o estado exato e reportar, sem rota alternativa.

**O que acontece.** O risco é médio, então são listados 3 riscos completos, cada um com falha, causa, prevenção, detecção, plano A, plano B e parada:

- **Risco 1 — falha:** publicar preço diferente do aprovado; **causa:** digitação manual divergindo da tabela; **prevenção:** publicar a partir da tabela aprovada, sem redigitar; **detecção:** leitura de volta comparando os 12 itens; **plano A:** corrigir o item divergente e reler; **plano B:** voltar à versão anterior da página e reportar; **parada:** qualquer divergência de preço.
- **Risco 2 — falha:** alterar item fora do escopo; **causa:** edição em bloco atingindo seção vizinha; **prevenção:** editar só a seção de preços; **detecção:** leitura de volta das seções vizinhas; **plano A:** restaurar a seção atingida; **plano B:** restaurar a página inteira da versão anterior; **parada:** qualquer mudança fora dos 12 itens.
- **Risco 3 — falha:** página ficar fora do ar após publicar; **causa:** erro de publicação; **prevenção:** publicar em horário de baixo acesso combinado com o dono; **detecção:** abrir a página publicada logo após; **plano A:** republicar a versão anterior; **plano B:** deixar aviso temporário aprovado pelo dono; **parada:** página inacessível por mais de 15 minutos.

A execução é sequencial, e o fechamento é feito por verificador independente: os quatro itens do "pronto quando" confirmados, 12 de 12 preços iguais, 1 ciclo de revisão usado de até 3. Se um preço tivesse divergido, o fechamento registraria "divergente" com a evidência em vez de declarar pronto.

**Resultado entregue.** Página publicada e conferida, escopo novo fora da execução, registro auditável da decisão e do fechamento.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: disparadores, ficha de 6 campos, risco por níveis, travas e fechamento independente.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo do portão, da ordem curta ao fechamento.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — recursos sem paralelo, risco alto, ciclos, verificador e medição comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de ficha e registro, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada tarefa, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir se o portão reduz retrabalho, sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: ficha não substitui aprovação, critério impossível.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra numa ficha compartilhável.

## Como funciona por dentro

Três travas mecânicas fazem a ficha funcionar além do papel. **Sequência no mesmo recurso** elimina a classe de erro em que duas frentes movem o estado uma da outra e invalidam a verificação. **Separação entre implementador e verificador** elimina a classe em que quem fez lê o próprio trabalho com os olhos da intenção, não do resultado — verificação é leitura de volta na fonte. **Linha de base congelada** protege medição em andamento: trocar o ponto de comparação no meio só com motivo e efeito registrados. A classificação de risco calibra o custo do portão ao custo do erro: baixo executa direto; médio lista de 3 a 5 riscos nos sete campos; alto — dinheiro, publicação, exclusão, credenciais, dado pessoal — exige análise completa e verificador antes do passo irreversível. Bloqueio, como acesso negado ou limite de taxa, é parada declarada com estado exato, sem tentativa repetida nem contorno silencioso.

## Limites principais

- **Especificar bem não autoriza executar.** Caso concreto: ficha perfeita de uma publicação não substitui a aprovação do dono sobre o conteúdo exato. Portão e aprovação são coisas diferentes.
- **O portão custa uma ficha por tarefa que o dispara.** Se na janela de medição ele não reduzir retrabalho, bloqueios e perguntas tardias, a decisão é simplificar ou aposentar: o método tem data de revisão, não é dogma.
- **Ficha boa não conserta critério impossível.** Se o "pronto quando" exige dado que não existe ou acesso negado, o fechamento honesto é "não verificável" ou parada declarada — não reescrever o critério no fim para caber no resultado.
- **A ficha não decide prioridade entre tarefas.** Ela especifica cada uma; qual vem primeiro continua sendo decisão do dono, registrada no campo ordem.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Uma tarefa está pronta quando: a ficha foi preenchida antes da execução, com os 6 campos e risco classificado; risco médio traz de 3 a 5 riscos completos e risco alto teve verificador antes do irreversível; a execução foi sequencial no mesmo recurso; o fechamento, por verificador diferente, relata cada item como confirmado, divergente ou não verificável, com a leitura de volta citada. A evidência é a ficha e o fechamento em [`TEMPLATES/registro.md`](TEMPLATES/registro.md); item sem evidência nunca é "confirmado".

## Privacidade

Ficha registra tarefa, critério e estado — não credencial, não dado pessoal desnecessário. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
