# Plano de medição — Automação 001
## Triagem agêntica de vagas industriais (Indeed)

- Automação: AUTOMACAO_001
- Versão do plano: 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
- Estado: EXECUTADO (criado) e VERIFICADO (números conferidos no ledger, na planilha, no GitHub, no Gmail, no Notion e no Drive em 2026-12-07, 20h04; análise contínua às 21h01)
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

## Estado atual de cada pergunta (2026-12-07, 20h04)

- P1: VERIFICADO com 13 checagens. 62 linhas avaliadas nas checagens (9 + 5 + 12 + 17 + 1 + 2 + 3 + 3 + 0 + 0 + 1 + 0 + 9), 65 pontuadas com as 3 pré-monitoramento (+1 manual Infojobs sem nota = 66 linhas no ledger do GitHub). 1 com 80+ enviada. 0 respostas até 7/12 às 21h02. Após a data de corte, a checagem de 07/12, 20h32 soma +5 descartadas (GitHub pendente — D18).
- P2: VERIFICADO. Três casos com as duas notas: Savixx 82 → cerca de 55; Flexpoli 74 → 75; Cladtek 68 → 51. Um falso 80+ (Savixx). Releituras concluídas em 05/12 às 14h35; registro no TESTES.md pendente (D8).
- P3: NÃO VERIFICÁVEL. A inclusão dos termos de nível de entrada aconteceu antes da primeira checagem; não existe período "antes" medido para comparar. Registrar a data de cada mudança futura.
- P4: NÃO VERIFICÁVEL como taxa. Com 1 vaga enviada, apresentar contagens, não taxas por CV, região, salário ou cargo.
- P5: VERIFICADO. Lacuna de 5/12, 08h32 resolvida em 14h32 (84 cartões); checagens seguintes com limitação registrada (cabeçalhos maiores que os cartões principais); 5 erros classificados (E1–E5, ver LIMITACOES_ANALITICAS.md); 3 Issues abertas (#1, #4, #5), conferidas em 07/12.
- P6: PARCIALMENTE MEDIDO. Tempos por checagem existem só como aproximações nas 3 primeiras checagens (≈11, ≈3 e ≈5 min); 14h32, 18h37 e 20h32 sem duração registrada. A candidatura SILIMED levou 32 min no navegador (09h05–09h37), um único caso. Tempo economizado: NÃO ESTIMADO, sem referência manual medida.
- P7: PENDENTE. Automação criada em 04/12/2026 (sem hora registrada nas fontes); candidatura enviada 05/12, 09h37; nenhuma resposta até 07/12, 21h02 (cerca de 59h25 desde o envio). Entrevista e contratação pendentes. Na contratação, fechar a análise com o tempo total desde a criação até a contratação e pausar a automação.

## O que este plano não cobre

- Análise econômica (tipo E do Perplexity): proposta, sem dados. Só entra quando P6 tiver medição.
- Análise preditiva (tipo H): proposta futura. Não usar com 65 linhas pontuadas.
- Comparação entre automações: a 002 existe desde 5/12, mas mede outra coisa (imóveis, semanal); comparar só método, nunca os números.
