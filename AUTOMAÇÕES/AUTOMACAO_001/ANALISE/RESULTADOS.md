# Resultados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Data de corte: 2026-12-08, 20h04. Fontes: ledger, aba VAGAS, aba EXECUÇÕES, TESTES.md, Gmail, Notion, Drive
## Atualização: análise contínua de 2026-12-08, 21h01 (subagente de análise)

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
| 2026-12-07 20:32 | 5 | 0 | 0 | 5 | 0 | 0 |
| 2026-12-08 02:32 | 7 | 0 | 0 | 7 | 0 | 0 |
| 2026-12-08 08:32 | 5 | 0 | 0 | 5 | 0 | 0 |
| 2026-12-08 14:32 | 1 | 1 (AGR RH, 81) | 0 | 0 | 1 | 0 |
| **Total (17 checagens)** | **80** | **2** | **8** | **70** | **1 na checagem de 08/12** | **0** |

Candidaturas enviadas: SILIMED (Auxiliar de Controle de Qualidade, nota 83,
CV A), avaliada na checagem de 04/12 e enviada fora do ciclo de checagem, em 2026-12-05, 09h05–09h37, pelo navegador
(Sólides 962940), Etapa 1/3; e AGR RH (Ajudante de Soldador, Cordovil,
nota 81, CV C), na checagem de 08/12, 14h32, enviada pelo Indeed
("Sua inscrição foi enviada", sem protocolo exibido; confirmação no
Gmail em 08/12, 16h34:50), aguardando retorno. Total de envios até a
data de corte: 2.

Pré-monitoramento (3 linhas, com leitura completa, fora das checagens):
Savixx Eletromecânico ~55 (descartada), Flexpoli Mecânico 75 (70–79),
Cladtek Analista de Desenho 51 (descartada). Total do ledger na data de
corte: 83 linhas pontuadas (80 nas checagens + 3 pré-monitoramento), mais 1 registro manual Infojobs sem nota (Pro Master, 06/12 08h40, fora do escopo Indeed) = 84 linhas no ledger do GitHub. No ledger local e na planilha, a checagem pós-corte de 08/12, 20h32 soma +30 pontuadas: 113 pontuadas + 1 manual = 114 linhas (ver seção de sincronização).

## Distribuição das notas finais (83 linhas pontuadas)

| Faixa | Quantidade |
|---|---|
| 80–89 | 2 |
| 70–79 | 9 |
| 60–69 | 23 |
| 50–59 | 29 |
| 40–49 | 15 |
| 30–39 | 4 |
| 20–29 | 1 |

Soma: 2 + 9 + 23 + 29 + 15 + 4 + 1 = 83. Contagem conferida pelo script
`scripts/pontuacao.py --check` no ledger do GitHub (exit 0, 08/12: 80 nas
checagens, distribuição 2/8/23/27/15/4/1) e nota por nota na aba VAGAS
em 08/12, 21h03 (113 pontuadas locais, incluindo a checagem pós-corte
de 20h32). A diferença entre as 83 do corte e as 80 das checagens são
as 3 linhas pré-monitoramento (1 em 70–79, 2 em 50–59). O funil do
`DASHBOARD.md` gerado cobre só as 80 linhas das checagens e declara
essa população; as 3 pré ficam fora do funil (ver
QUALIDADE_DOS_DADOS.md, D9).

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

## Motivos de descarte (72 descartadas, de 83 linhas pontuadas)

Motivo mais citado: exigência de experiência comprovada acima da experiência
atual (CAPEANS 2 anos, MVM 5 anos, Ternium Soldador 6G/NR13, Savixx CCM e
inversores). Contagem exata por motivo: ainda não tabulada — ver backlog,
item B2.

## Tempo até a resposta do recrutador (medição desde a criação)

- Automação criada: 2026-12-04. Primeira checagem: 2026-12-04, 20h32.
- Candidatura SILIMED enviada: 2026-12-05, 09h37.
- Candidatura AGR RH enviada: 2026-12-08, pelo Indeed (navegador
  14h36–16h34; confirmação no Gmail às 16h34:50), CV C, nota 81.
- Resposta do recrutador: PENDENTE (não zero) para as duas candidaturas.
  Gmail verificado em 2026-12-08, 21h03: nenhuma resposta de recrutador;
  SILIMED segue em Etapa 1/3 e AGR RH aguarda retorno (ledger e planilha
  até a checagem de 08/12, 20h32).
- Tempo desde o envio SILIMED (05/12, 09h37) até 08/12, 21h03: cerca de
  83h26 sem resposta. Desde o envio AGR RH (08/12, 16h34:50) até
  08/12, 21h03: cerca de 4h28 sem resposta. Tempo desde a criação
  (04/12/2026, sem hora registrada nas fontes): PENDENTE, sem cálculo
  em horas — não inventar a hora.
- Entrevista: PENDENTE. Contratação: PENDENTE.
- Na contratação, fechar a análise com o tempo total desde a criação
  (04/12/2026) até a contratação; só então a automação é pausada.

## Sincronização de 08/12 e checagem pós-corte de 20h32

- Consolidação de 08/12, 20h04 (VERIFICADO): sync no GitHub (commit
  a45720f6) com ledger, ESPERADO e dashboard — 80 avaliadas em 17
  checagens + 3 pré = 83 pontuadas; dashboard da 001 regenerado com
  corte 08/12, 20h04. O D18 (checagem de 07/12, 20h32 fora do GitHub)
  está resolvido por este sync. Backup do ledger no Drive NÃO
  localizado para 07/12 nem 08/12 nesta execução (último backup:
  06/12, 20h18; a consolidação de 08/12 registrou "Drive sem upload")
  — ver QUALIDADE_DOS_DADOS.md, D17.
- Checagem de 08/12, 20h32, pós-corte (VERIFICADO no ledger local e na
  aba VAGAS/EXECUÇÕES; seção ainda não sincronizada no GitHub — lag
  esperado, entra na consolidação de 09/12, 20h04): 30 vagas novas
  pontuadas com leitura completa — 1 em 70–79 (Auxiliar de
  Laboratório, AMEP, 71, só registrar), 29 descartadas abaixo de 70,
  nenhuma 80+; nenhuma candidatura. Alertas Indeed das 15h07 (Técnico
  de Fibra Óptica, Ilha, fora do escopo) e 16h15 (AGR RH, já
  candidatada; pendência Oliveira Alpinismo localizada e pontuada
  nesta checagem) já processados. Nenhuma resposta de recrutador;
  SILIMED segue Etapa 1/3 e AGR RH aguarda retorno. Totais locais
  pós-corte: 113 pontuadas + 1 manual = 114 linhas; distribuição
  local 2/10/34/45/16/5/1 (80–89/70–79/60–69/50–59/40–49/30–39/20–29).
- Registro manual Infojobs (Pro Master, 06/12, 08h40): sem nota,
  descartada por decisão do responsável, fora do escopo Indeed — não
  entra na distribuição acima.

## Protótipo de dashboard por automação (sem números inventados)

Snapshot da Automação 001 na data de corte, 2026-12-08, 20h04. O arquivo
`AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md` existe no GitHub e é gerado a
partir do ledger por `scripts/gerar_dashboard.py`, atualizado na
consolidação diária.

| Indicador | Valor | Estado |
|---|---|---|
| Avaliadas (17 checagens) | 80 linhas | VERIFICADO |
| Total pontuado | 83 linhas (80 + 3 pré-monitoramento) | VERIFICADO |
| Vagas únicas | 82 (83 linhas − 1 duplicata El Misti/V&D) | VERIFICADO (por descrição; por jk, NÃO VERIFICÁVEL — 5 linhas sem jk no texto do ledger/GitHub; planilha mostra 3 — ver D19) |
| Notas 80+ | 2 (SILIMED 83; AGR RH 81) | VERIFICADO |
| Notas 70–79 | 9 | VERIFICADO |
| Candidaturas enviadas | 2 (SILIMED, Etapa 1/3; AGR RH, aguardando retorno) | VERIFICADO |
| Respostas de recrutadores | 0 (Gmail até 08/12, 21h03) | VERIFICADO |
| Entrevistas | 0 | VERIFICADO |
| Issues abertas | 3 (#1 E1, #4 jk, #5 Flexpoli/Cladtek); #2 e #3 resolvidas | VERIFICADO |
| Cobertura | Lacuna das 08h32 resolvida em 05/12 14h32 (12 termos enumerados por completo, 84 cartões); checagens seguintes com limitação registrada (cabeçalhos do Indeed maiores que os cartões principais, inclusive em 08/12, 14h32); percentual NÃO VERIFICÁVEL (denominador não registrado) | PARCIAL |
| Validação | 1 semana, até 12/12/2026; revisão 12/12, 9h | CONFIGURADO |

## O que não afirmar com estes números

- Nenhuma taxa de conversão (2 envios não sustentam taxa).
- Nenhuma previsão de volume de 80+ ou de resposta (sem série).
- Nenhuma economia de tempo (sem referência manual).
- Nenhuma causa para variação de volume entre checagens (sem período de comparação).
