# Plano de medição — Automação 001
## Triagem agêntica de vagas industriais (Indeed)

- Automação: AUTOMACAO_001
- Versão do plano: 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
- Estado: EXECUTADO (criado) e VERIFICADO (números conferidos no ledger, na planilha, no GitHub, no Gmail, no Notion e no Drive em 2026-12-09, 20h04; análise contínua às 21h01)
- Frequência de atualização deste plano: na consolidação diária da 001 (20h), somente quando houver mudança de pergunta, decisão ou indicador

## Regra de cadência

A frequência de atualização é específica por automação. A 001 é diária, às 20h.
Cada automação futura define o seu próprio período quando for implementada.
Nunca herdar a cadência da 001 para outra automação.

## Matriz perguntas / decisões / dados / indicadores

| # | Pergunta | Decisão que apoia | Indicador | Fórmula | Fonte canônica | Frequência |
|---|---|---|---|---|---|---|
| P1 | Quantas vagas entram e quantas viram candidatura? | Expandir a fonte (LinkedIn, etc.) ou manter só Indeed | Avaliadas/dia; 80+/avaliadas; enviadas/80+ | Contagem do ledger por checagem | Ledger + aba VAGAS | Diária, na consolidação das 20h |
| P2 | O corte 80 está acertando? | Manter, subir ou baixar o corte; ajustar pesos | Nota preliminar × nota final por vaga; falso 80+ | Contagem por vaga com as duas notas | Ledger + TESTES.md | Semanal, na revisão |
| P3 | Uma mudança melhorou o resultado? | Manter ou reverter o ajuste | 80+ antes/depois; descarte por experiência antes/depois | Comparação por período, com data da mudança registrada | Ledger + CHANGELOG | A cada mudança + semanal |
| P4 | Onde está o resultado? | Focar num tipo de vaga ou manter a busca ampla | 80+ por CV, região, salário e cargo | Contagem por dimensão | Ledger + aba VAGAS | Semanal |
| P5 | A automação perde vaga? | Corrigir a fonte ou aceitar a limitação | Cobertura; bloqueios por tipo; issues abertas | Buscas incompletas / total de buscas | Ledger + LIMITAÇÕES.md | Diária |
| P6 | Quanto custa em tempo? | Vale o esforço? | Minutos por checagem; minutos por candidatura | Tempo registrado por execução | Registro de execução | Quando houver medição |
| P7 | Quanto tempo leva até a resposta, a entrevista e a contratação? | Manter a estratégia ou mudar a abordagem | Tempo desde a criação (04/12/2026) até cada evento | Data/hora do evento − data de criação; registrar data e hora exatas com a fonte | Gmail + Sólides + ledger | A cada evento, quando ocorrer; enquanto não ocorrer, PENDENTE (não zero) |

## Estado atual de cada pergunta (2026-12-09, 20h04)

- P1: VERIFICADO com 21 checagens. 122 linhas avaliadas nas checagens (9 + 5 + 12 + 17 + 1 + 2 + 3 + 3 + 0 + 0 + 1 + 0 + 9 + 5 + 7 + 5 + 1 + 30 + 3 + 3 + 6), 125 pontuadas com as 3 pré-monitoramento (+1 manual Infojobs sem nota = 126 linhas no ledger local e na planilha no corte). 2 com 80+ enviadas (SILIMED 83; AGR RH 81). 1 resposta de recrutador até 09/12, 21h03 (AGR RH, 09/12, 15h03:55; conteúdo não verificável pelo e-mail). Após a data de corte, a checagem de 09/12, 20h32 soma +9 pontuadas na planilha (ledger local/GitHub pendentes — D22/D23).
- P2: VERIFICADO. Três casos com as duas notas: Savixx 82 → cerca de 55; Flexpoli 74 → 75; Cladtek 68 → 51. Um falso 80+ (Savixx). Releituras concluídas em 05/12 às 14h35; registro no TESTES.md pendente (D8).
- P3: NÃO VERIFICÁVEL. A inclusão dos termos de nível de entrada aconteceu antes da primeira checagem; não existe período "antes" medido para comparar. Registrar a data de cada mudança futura.
- P4: NÃO VERIFICÁVEL como taxa. Com 2 vagas enviadas, apresentar contagens, não taxas por CV, região, salário ou cargo.
- P5: VERIFICADO. Lacuna de 5/12, 08h32 resolvida em 14h32 (84 cartões); checagens seguintes com limitação registrada (cabeçalhos maiores que os cartões principais); 5 erros classificados (E1–E5, ver LIMITACOES_ANALITICAS.md); 3 Issues abertas (#1, #4, #5), conferidas em 08/12.
- P6: PARCIALMENTE MEDIDO. Tempos por checagem registrados como aproximações na aba EXECUÇÕES, inclusive nas checagens de 09/12 (≈5 min às 02h32, ≈7 min de coleta às 08h32, ≈7 min às 14h32, ≈8 min às 20h32 pós-corte). Candidaturas medidas: SILIMED 32 min no navegador (09h05–09h37, 05/12) e AGR RH ≈118 min (14h36–16h34, 08/12). Tempo economizado: NÃO ESTIMADO, sem referência manual medida.
- P7: PARCIALMENTE MEDIDO. Automação criada em 04/12/2026 (sem hora registrada nas fontes); candidaturas enviadas em 05/12, 09h37 (SILIMED) e 08/12, 16h34:50 (AGR RH). Resposta da AGR RH em 09/12, 15h03:55 — cerca de 22h29 após a confirmação de envio (conteúdo NÃO VERIFICÁVEL pelo e-mail). SILIMED sem resposta até 09/12, 21h03 (cerca de 107h26 desde o envio, pendente — não zero). Entrevista e contratação pendentes. Na contratação, fechar a análise com o tempo total desde a criação até a contratação e pausar a automação.

## O que este plano não cobre

- Análise econômica (tipo E do Perplexity): proposta, sem dados. Só entra quando P6 tiver medição.
- Análise preditiva (tipo H): proposta futura. Não usar com 125 linhas pontuadas.
- Comparação entre automações: a 002 existe desde 5/12, mas mede outra coisa (imóveis, semanal); comparar só método, nunca os números.
