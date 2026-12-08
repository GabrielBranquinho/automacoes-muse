# Resultados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Data de corte: 2026-12-07, 20h04. Fontes: ledger, aba VAGAS, aba EXECUÇÕES, TESTES.md, Gmail, Notion, Drive
## Atualização: análise contínua de 2026-12-07, 21h01 (subagente de análise)

## Funil por checagem

| Checagem | Avaliadas | 80+ | 70–79 | Descartadas | Enviadas | Respostas |
|---|---|---|---|---|---|---|
| 2026-12-04 20:32 | 9 | 1 (SILIMED, 83) | 0 | 8 | 0 | 0 |
| 2026-12-05 02:32 | 5 | 0 | 3 | 2 | 0 | 0 |
| 2026-12-05 08:32 | 12 | 0 | 2 | 10 | 0 | 0 |
| 2026-12-05 14:32 | 17 | 0 | 3 | 14 | 0 | 0 |
| 2026-12-05 18:37 | 1 | 0 | 0 | 1 | 0 | 0 |
| 2026-12-05 20:32 | 2 | 0 | 0 | 2 | 0 | 0 |
| 2026-12-06 02:32 | 3 | 0 | 0 | 3 | 0 | 0 |
| 2026-12-06 08:32 | 3 | 0 | 0 | 3 | 0 | 0 |
| 2026-12-06 14:32 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-06 20:32 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-07 02:32 | 1 | 0 | 0 | 1 | 0 | 0 |
| 2026-12-07 08:32 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-07 14:32 | 9 | 0 | 0 | 9 | 0 | 0 |
| **Total (13 checagens)** | **62** | **1** | **8** | **53** | **0 nas checagens** | **0** |

Candidatura enviada fora das checagens: SILIMED, 2026-12-05, 09h05–09h37, pelo
navegador (Sólides 962940), Etapa 1/3. Total de envios até a data de corte: 1.

Pré-monitoramento (3 linhas, com leitura completa, fora das checagens):
Savixx Eletromecânico ~55 (descartada), Flexpoli Mecânico 75 (70–79),
Cladtek Analista de Desenho 51 (descartada). Total do ledger na data de
corte: 65 linhas pontuadas (62 nas checagens + 3 pré-monitoramento), mais 1 registro manual Infojobs sem nota (Pro Master, 06/12 08h40, fora do escopo Indeed) = 66 linhas no ledger do GitHub. No ledger local e na planilha, a checagem pós-corte de 07/12, 20h32 soma +5 pontuadas: 70 pontuadas + 1 manual = 71 linhas (ver seção de sincronização).

## Distribuição das notas finais (65 linhas pontuadas)

| Faixa | Quantidade |
|---|---|
| 80–89 | 1 |
| 70–79 | 9 |
| 60–69 | 20 |
| 50–59 | 20 |
| 40–49 | 11 |
| 30–39 | 3 |
| 20–29 | 1 |

Soma: 1 + 9 + 20 + 20 + 11 + 3 + 1 = 65. Contagem conferida pelo script
`scripts/pontuacao.py --check` no ledger do GitHub (exit 0, 07/12) e nota
por nota na aba VAGAS em 07/12, 21h03 (70 pontuadas locais, incluindo a
checagem pós-corte de 20h32). Só nas 13 checagens (62 linhas), a
distribuição é 1/8/20/18/11/3/1 — a diferença são as 3 linhas
pré-monitoramento (1 em 70–79, 2 em 50–59). O funil do `DASHBOARD.md`
gerado cobre só as 62 linhas das checagens e declara essa população; as
3 pré ficam fora do funil (ver QUALIDADE_DOS_DADOS.md, D9).

## Vagas 70–79 (9, só registrar, sem candidatura)

| Vaga | Empresa | Local | Nota | CV indicado |
|---|---|---|---|---|
| SOLDADOR | IB NDT | Santa Cruz, RJ | 70 | C |
| MECÂNICO | IB NDT | Santa Cruz, RJ | 72 | B |
| CALDEIREIRO | IB NDT | Santa Cruz, RJ | 70 | D |
| Mecânico de Manutenção | Atento Brasil | Madureira, RJ | 71 | B |
| Ajudante Geral (Temporário) - Metalúrgica | Consultoria de RH | Cordovil, RJ | 79 | — |
| Estagiário Técnico | 3corações | Rio de Janeiro, RJ | 71 | — |
| Auxiliar de Manutenção | Revitalis | Barra da Tijuca, RJ | 72 | — |
| Ajudante Geral | Barros Filho | Rio de Janeiro, RJ | 72 | — |
| Mecânico de Manutenção Industrial | FLEXPOLI | Rio de Janeiro, RJ | 75 | B |

A Flexpoli é linha pré-monitoramento; a nota final 75 foi verificada após
leitura completa em 05/12 às 14h35 (preliminar 74).

## Qualidade da pontuação

| Vaga | Nota preliminar | Nota final | Variação |
|---|---|---|---|
| Savixx — Eletromecânico Industrial | 82 | cerca de 55 | −27 |
| Flexpoli — Mecânico de Manutenção Industrial | 74 | 75 | +1 |
| Cladtek — Analista de Desenho Industrial | 68 | 51 | −17 |

As três releituras estão concluídas (ledger e planilha). A Savixx prova que
a nota preliminar não decide candidatura: sem a descrição completa, ela
teria sido enviada com 82. O registro no `TESTES.md` ainda está pendente —
ver QUALIDADE_DOS_DADOS.md, D8; por isso a Issue #5 segue aberta.

## Motivos de descarte (55 descartadas, de 65 linhas pontuadas)

Motivo mais citado: exigência de experiência comprovada acima da experiência
atual (CAPEANS 2 anos, MVM 5 anos, Ternium Soldador 6G/NR13, Savixx CCM e
inversores). Contagem exata por motivo: ainda não tabulada — ver backlog,
item B2.

## Tempo até a resposta do recrutador (medição desde a criação)

- Automação criada: 2026-12-04. Primeira checagem: 2026-12-04, 20h32.
- Candidatura SILIMED enviada: 2026-12-05, 09h37.
- Resposta do recrutador: PENDENTE (não zero). Gmail verificado em
  2026-12-07, 21h02: nenhuma resposta de recrutador; último e-mail
  relevante é a confirmação da Sólides de 05/12, 09h36; SILIMED segue
  em Etapa 1/3 (ledger e planilha até a checagem de 07/12, 20h32).
- Tempo desde o envio (05/12, 09h37) até 07/12, 21h02: cerca de 59h25
  sem resposta. Tempo desde a criação (04/12/2026, sem hora registrada
  nas fontes): PENDENTE, sem cálculo em horas — não inventar a hora.
- Entrevista: PENDENTE. Contratação: PENDENTE.
- Na contratação, fechar a análise com o tempo total desde a criação
  (04/12/2026) até a contratação; só então a automação é pausada.

## Sincronização de 07/12 e checagem pós-corte de 20h32

- Consolidação de 07/12, 20h04 (VERIFICADO): sync no GitHub (commit
  02d766b) com ledger, ESPERADO e dashboard — 62 avaliadas em 13
  checagens + 3 pré = 65 pontuadas; dashboard da 001 regenerado com
  corte 07/12, 20h04. O D14 de 06/12 está resolvido por este sync.
  Backup do ledger de 07/12 no Drive NÃO localizado nesta execução
  (último backup: 06/12, 20h18) — ver QUALIDADE_DOS_DADOS.md, D17.
- Checagem de 07/12, 20h32, pós-corte (VERIFICADO no ledger local e na
  aba VAGAS/EXECUÇÕES; seção ainda não sincronizada no GitHub — lag
  esperado, entra na consolidação de 08/12, 20h04): 5 vagas novas
  pontuadas, todas descartadas abaixo de 70 — Aggreko Technician II
  49, TEC LAR Aux. Manutenção Predial CNH-B 50, ASG Saenz (Jobbol,
  Zona Norte) 54, ASG Copacabana (Jobbol) 48, Aux. Manutenção Flamengo
  (Smart Fit) 61. Nenhuma 70–79 ou 80+; nenhuma candidatura. Alerta
  Indeed das 18h42 (Ajudante Industrial — Oliveira Alpinismo, Centro)
  sem vaga exata localizada e sem jk: não pontuada, pendência
  registrada no ledger. Nenhuma resposta de recrutador; SILIMED segue
  Etapa 1/3. Totais locais pós-corte: 70 pontuadas + 1 manual = 71
  linhas; distribuição local 1/9/21/22/13/4 (80+/70–79/60–69/50–59/
  40–49/<40).
- Registro manual Infojobs (Pro Master, 06/12, 08h40): sem nota,
  descartada por decisão do responsável, fora do escopo Indeed — não
  entra na distribuição acima.

## Protótipo de dashboard por automação (sem números inventados)

Snapshot da Automação 001 na data de corte, 2026-12-07, 20h04. O arquivo
`AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md` existe no GitHub e é gerado a
partir do ledger por `scripts/gerar_dashboard.py`, atualizado na
consolidação diária.

| Indicador | Valor | Estado |
|---|---|---|
| Avaliadas (13 checagens) | 62 linhas | VERIFICADO |
| Total pontuado | 65 linhas (62 + 3 pré-monitoramento) | VERIFICADO |
| Vagas únicas | 64 (65 linhas − 1 duplicata El Misti/V&D) | VERIFICADO (por descrição; por jk, NÃO VERIFICÁVEL — 5 linhas sem jk no ledger/GitHub; planilha mostra 3 — ver D19) |
| Notas 80+ | 1 | VERIFICADO |
| Notas 70–79 | 9 | VERIFICADO |
| Candidaturas enviadas | 1 (SILIMED, Etapa 1/3) | VERIFICADO |
| Respostas de recrutadores | 0 (Gmail até 07/12, 21h02) | VERIFICADO |
| Entrevistas | 0 | VERIFICADO |
| Issues abertas | 3 (#1 E1, #4 jk, #5 Flexpoli/Cladtek); #2 e #3 resolvidas | VERIFICADO |
| Cobertura | Lacuna das 08h32 resolvida em 05/12 14h32 (12 termos enumerados por completo, 84 cartões); checagens seguintes com limitação registrada (cabeçalhos do Indeed maiores que os cartões principais); percentual NÃO VERIFICÁVEL (denominador não registrado) | PARCIAL |
| Validação | 1 semana, até 12/12/2026; revisão 12/12, 9h | CONFIGURADO |

## O que não afirmar com estes números

- Nenhuma taxa de conversão (1 envio não sustenta taxa).
- Nenhuma previsão de volume de 80+ ou de resposta (sem série).
- Nenhuma economia de tempo (sem referência manual).
- Nenhuma causa para variação de volume entre checagens (sem período de comparação).
