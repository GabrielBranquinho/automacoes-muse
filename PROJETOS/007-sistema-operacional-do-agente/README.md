# 007 — Coordenação do agente de IA — portão, risco, sequência e verificação

Agente de IA capaz executando ordem vaga produz retrabalho de um jeito previsível: critério de aceite difuso ("deixa perfeito"), frentes paralelas disputando o mesmo repositório ou conta, escopo crescendo durante a validação e ninguém sabendo quem verifica o trabalho de quem. O defeito não é execução — é coordenação.

> **Fronteira deste projeto (nome explícito desde 18/12/2026):** isto é **coordenação do agente** — portão, risco, sequência e verificação. Não é comportamento, estilo de escrita nem padrão de mensagem: estilo/comportamento é o [projeto 025](../025-estilo-do-dono/README.md); o portão de especificação isolado é o [projeto 012](../012-agente-de-especificacao/README.md); o protocolo de verificação e estado externo é o [projeto 022](../022-protocolo-de-verificacao/README.md); e a escada de correção de sobrecarga de coordenação é o [projeto 021](../021-sobrecarga-de-coordenacao/README.md). O 007 é a peça que amarra essas regras numa ordem de trabalho; cada vizinho continua dono do seu método.

Este projeto é o **método de coordenação** do agente, um sistema operacional de trabalho: portão de especificação antes de delegar ou escrever fora, análise de risco por níveis, sequência obrigatória no mesmo recurso, verificação independente de quem não fez, e fila de ideias com portão de validação para escopo novo não invadir o trabalho em andamento. Serve para quem usa agente em tarefa média ou grande — delegação, escrita externa, várias frentes — e quer o custo da coordenação pago antes, em minutos de ficha, em vez de depois, em retrabalho. Pergunta simples e leitura não disparam o portão: método que vira burocracia é abandonado justamente quando importa.

- Categoria: governança / método
- Dificuldade: alta (é regra sobre todas as outras tarefas)
- Estado: método documentado e reproduzível nesta pasta, com medição e revisão datada para decidir manter, simplificar ou aposentar

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela traz entrevista de adaptação, passo a passo, portões e modelo de ficha.
2. Responda à entrevista: quais ações disparam o portão, quem verifica o trabalho de quem, qual a fonte única de cada tipo de registro, o que nunca pode ser feito sem aprovação específica mesmo com autonomia ampla, como medir se o método ajuda e quando revisar.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o fluxo completo.
5. Na primeira tarefa que disparar o portão, confira a ficha de 6 campos antes da execução: resultado, fora do escopo, pronto quando, ordem, limite e se bloquear.
6. Ao final da janela de medição, revise com os números registrados: manter, simplificar ou aposentar.

## Exemplo de uso completo (fictício)

Tarefa, valores e datas abaixo são inventados para mostrar o método.

**Entrada.** Uma pessoa fictícia pede ao agente: "atualiza a página da loja e já aproveita e responde os clientes". A ordem tem escrita externa e duas frentes, então o portão dispara.

**O que acontece.** Antes de executar, o coordenador preenche a ficha: resultado é a página publicada com os preços aprovados, conferida por leitura de volta; fora do escopo fica responder clientes, que vira item separado na fila em vez de entrar de carona; pronto quando lista itens conferíveis, não "perfeito"; ordem é aprovar tabela, publicar, reler, registrar — um recurso por vez, sem frente paralela no mesmo site; limite é gasto zero e uma tentativa de publicação; se bloquear, parada declarada com estado exato, sem tentativa repetida nem rota alternativa para contornar.

O risco é classificado como médio, então são listados 4 riscos completos, cada um com prevenção, detecção, plano A, plano B e parada: preço publicado diferente do aprovado (prevenção: publicar a partir da tabela sem redigitar; detecção: leitura de volta dos 12 itens; plano A: corrigir o item e reler; plano B: voltar à versão anterior; parada: qualquer divergência de preço); item fora do escopo alterado (prevenção: editar só a seção de preços; detecção: reler seções vizinhas; plano A: restaurar a seção; plano B: restaurar a página; parada: mudança fora dos 12 itens); página fora do ar após publicar (prevenção: publicar em horário de baixo acesso combinado; detecção: abrir a página logo após; plano A: republicar a versão anterior; plano B: aviso temporário aprovado; parada: inacessível por mais de 15 minutos); e aprovação vencida no meio do caminho (prevenção: confirmar a aprovação na ficha antes de publicar; detecção: conferir data e hora da aprovação; plano A: pedir nova aprovação; plano B: adiar a publicação; parada: sem aprovação vigente, nada publica). Quem implementa não verifica: um verificador independente relê a página publicada contra a tabela e fecha item a item — confirmado, divergente ou não verificável. No exemplo, 11 de 12 preços conferem e 1 diverge; o fechamento registra o divergente com evidência e a correção acontece antes de declarar pronto, em vez de o "pronto" esconder o erro.

**Resultado entregue.** Tarefa executada em sequência, escopo novo na fila com ficha própria, fechamento item a item com evidência e registro para a medição do método.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: disparadores do portão, ficha de 6 campos, risco por níveis, sequência, verificação e fila de ideias.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo do portão à medição, na ordem.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — disparadores, fontes únicas, janela de medição e data de revisão comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de ficha e registro do método, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada tarefa com portão, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir retrabalho, bloqueios e perguntas tardias sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: portão em tudo vira burocracia.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em ficha ou registro compartilhável.

## Como funciona por dentro

Três travas mecânicas fazem o método funcionar além do papel. **Sequência no mesmo recurso**: mesmo repositório, conta, arquivo ou provedor nunca recebe frentes paralelas, porque duas frentes movendo o estado uma da outra invalidam a verificação das duas. **Quem faz não verifica**: implementador e verificador são papéis diferentes, em sequência, e verificação é leitura de volta na fonte, não releitura do relatório de quem fez. **Risco calibra o custo**: baixo executa direto sem lista formal; médio lista de 3 a 5 riscos com prevenção, detecção, plano A, plano B e parada; alto exige análise completa e verificador independente antes do passo irreversível. Ao redor disso, escopo novo durante validação entra na fila de ideias com ficha e portão, ideia nova é capturada na hora na fonte única da fila sem virar implementação imediata, e o método é medido por uma janela definida — retrabalho, bloqueios, perguntas tardias — com revisão datada para manter, simplificar ou aposentar.

## Limites principais

- **Método reduz retrabalho de coordenação; não garante resultado externo** nem substitui aprovação onde ela é exigida. Autonomia ampla não cobre gasto, falar pelo dono com terceiros, excluir ou cancelar, tornar público nem reescrever histórico.
- **Portão em tudo vira burocracia.** Caso concreto: aplicar ficha de 6 campos a "que horas são?" treina todo mundo a ignorar o portão quando a tarefa é séria. Pergunta simples e leitura executam direto.
- **Critério vago atravessando o próprio portão é o defeito que ele existe para barrar.** "Pronto quando: perfeito" não é resposta aceitável; pronto é lista de itens conferíveis.
- **Bloqueio é parada declarada, não contorno.** Aprovação negada ou vencida, limite de taxa e login param aquele item com estado exato registrado.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Uma tarefa com portão está pronta quando: a ficha foi preenchida antes da execução; o risco foi classificado e, sendo médio, traz de 3 a 5 riscos completos; a execução foi sequencial no mesmo recurso; o fechamento conferiu item a item contra o "pronto quando" com verificador diferente de quem fez. A evidência é a ficha e o fechamento em [`TEMPLATES/registro.md`](TEMPLATES/registro.md); pendência aparece como pendência, nunca como "passou".

## Privacidade

Ficha registra tarefa, critério e estado — não credencial, não dado pessoal desnecessário. Credencial nunca em arquivo, memória ou registro. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
