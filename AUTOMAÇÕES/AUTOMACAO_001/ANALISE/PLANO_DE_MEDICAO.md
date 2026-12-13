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

- P1: VERIFICADO com 25 checagens. 152 linhas avaliadas nas checagens (9 + 5 + 12 + 17 + 1 + 2 + 3 + 3 + 0 + 0 + 1 + 0 + 9 + 5 + 7 + 5 + 1 + 30 + 3 + 3 + 6 + 9 + 10 + 3 + 8), 155 pontuadas com as 3 pré-monitoramento (+1 manual Infojobs sem nota = 156 linhas no ledger local e na planilha no corte; pós-corte de 10/12, 20h32: 167 pontuadas, 168 linhas na planilha). 2 com 80+ enviadas (SILIMED 83; AGR RH 81). 1 candidatura com resposta até 10/12, 21h03 (AGR RH, 09/12, 15h03:55 e 10/12, 09h01:11; conteúdo não verificável pelo e-mail).
- P2: VERIFICADO. Três casos com as duas notas: Savixx 82 → cerca de 55; Flexpoli 74 → 75; Cladtek 68 → 51. Um falso 80+ (Savixx). Releituras concluídas em 05/12 às 14h35; registro no TESTES.md pendente (D8).
- P3: NÃO VERIFICÁVEL. A inclusão dos termos de nível de entrada aconteceu antes da primeira checagem; não existe período "antes" medido para comparar. Registrar a data de cada mudança futura.
- P4: NÃO VERIFICÁVEL como taxa. Com 2 vagas enviadas, apresentar contagens, não taxas por CV, região, salário ou cargo.
- P5: VERIFICADO. Lacuna de 5/12, 08h32 resolvida em 14h32 (84 cartões); checagens seguintes com limitação registrada (cabeçalhos maiores que os cartões principais); 5 erros classificados (E1–E5, ver LIMITACOES_ANALITICAS.md); 3 Issues abertas (#1, #4, #5), conferidas em 08/12.
- P6: PARCIALMENTE MEDIDO. Tempos por checagem registrados como aproximações na aba EXECUÇÕES, inclusive nas checagens de 10/12 (≈6 min às 02h32, ≈8 min de coleta às 08h32, ≈6 min às 14h32, ≈6 min às 20h32 pós-corte) e de 09/12 (≈5, ≈7, ≈7, ≈8 min). Candidaturas: SILIMED 32 min; AGR RH ≈118 min de navegador (coleta + candidatura). Tempo economizado NÃO ESTIMADO (sem referência manual comparável).
- P7: PARCIALMENTE MEDIDO. Automação criada em 04/12/2026 (sem hora registrada nas fontes); candidaturas enviadas em 05/12, 09h37 (SILIMED) e 08/12, 16h34:50 (AGR RH). Respostas da AGR RH em 09/12, 15h03:55 (≈22h29 após a confirmação) e 10/12, 09h01:11 (≈40h26 após a confirmação) — conteúdo NÃO VERIFICÁVEL pelo e-mail. SILIMED sem resposta até 10/12, 21h03 (cerca de 131h26 desde o envio, pendente — não zero). Entrevista informada pelo responsável em 10/12, 09:00 (sem convite verificado no Gmail; resultado pendente). Contratação pendente. Na contratação, fechar a análise com o tempo total desde a criação até a contratação e pausar a automação.

## O que este plano não cobre

- Análise econômica (tipo E do Perplexity): proposta, sem dados. Só entra quando P6 tiver medição.
- Análise preditiva (tipo H): proposta futura. Não usar com 125 linhas pontuadas.
- Comparação entre automações: a 002 existe desde 5/12, mas mede outra coisa (imóveis, semanal); comparar só método, nunca os números.

## Atualização 2026-12-11, 21h01

Mudanças de regra registradas para comparabilidade: (1) local sem
bairro apenas "Rio de Janeiro" não penaliza a nota (decisão de
11/12); (2) candidatura abaixo de 80 só com autorização expressa
do responsável, registrada como grupo separado das automáticas
80+. Pergunta, decisão apoiada e frequências da 001 inalteradas;
revisão de validação em 12/12, 9h.

## Atualização 2026-12-12, 21h01

Mudanças de decisão do responsável em 12/12 incorporadas ao plano:
(1) seis portais com validação conjunta, sequência um por vez
Indeed → LinkedIn → Gupy → Vagas.com → InfoJobs → Catho, dedup entre
portais pelo ledger; (2) todo total com quebra por origem e seção por
portal no aviso; (3) desqualificadores explícitos antes da nota;
(4) nota final só com descrição completa; 70–79 só registradas com
conferência requisito a requisito; (5) formulário só com dado factual
conhecido — dúvida vira pergunta exata, sem inventar; (6) login
expirado/2FA/limite/bloqueio para só aquele portal, sem retry em loop;
(7) disponibilidade a partir de 15/12/2026. Frequências inalteradas:
execução/coleta 6h, consolidação diária 20h04, análise 21h01,
publicação no GitHub a cada mudança técnica; Notion só com mudança de
tarefa/decisão/incidente; Drive só evidência privada/backup.
Indicadores novos por portal: pontuadas, faixas, duplicatas entre
portais, bloqueadas por paywall/login, tempo de coleta por portal —
fórmulas = contagens do ledger por Fonte/ID, denominador = pontuadas
do portal na janela; sem meta arbitrária.
