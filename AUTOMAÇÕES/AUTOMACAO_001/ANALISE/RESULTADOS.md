# Resultados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Data de corte: 2026-12-09, 20h04. Fontes: ledger, aba VAGAS, aba EXECUÇÕES, TESTES.md, Gmail, Notion, Drive
## Atualização: análise contínua de 2026-12-09, 21h01 (subagente de análise)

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
| 2026-12-08 20:32 | 30 | 0 | 1 | 29 | 0 | 0 |
| 2026-12-09 02:32 | 3 | 0 | 0 | 3 | 0 | 0 |
| 2026-12-09 08:32 | 3 | 0 | 0 | 3 | 0 | 0 |
| 2026-12-09 14:32 | 6 | 0 | 0 | 6 | 0 | 0 |
| **Total (21 checagens)** | **122** | **2** | **9** | **111** | **1 na checagem de 08/12** | **1 (AGR RH, 09/12)** |

Candidaturas enviadas: SILIMED (Auxiliar de Controle de Qualidade, nota 83,
CV A), avaliada na checagem de 04/12 e enviada fora do ciclo de checagem, em 2026-12-05, 09h05–09h37, pelo navegador
(Sólides 962940), Etapa 1/3; e AGR RH (Ajudante de Soldador, Cordovil,
nota 81, CV C), na checagem de 08/12, 14h32, enviada pelo Indeed
("Sua inscrição foi enviada", sem protocolo exibido; confirmação no
Gmail em 08/12, 16h34:50). Primeira resposta do recrutador recebida em
2026-12-09, 15h03:55 (e-mail "Nova mensagem de AGR RH - Ajudante de
Soldador"): o corpo do e-mail é só a notificação do Indeed; o conteúdo
da mensagem só é visível na conta Indeed — etapa, entrevista e teor
NÃO VERIFICÁVEIS a partir do e-mail. Total de envios até a data de
corte: 2; respostas de recrutadores: 1 (AGR RH).

Pré-monitoramento (3 linhas, com leitura completa, fora das checagens):
Savixx Eletromecânico ~55 (descartada), Flexpoli Mecânico 75 (70–79),
Cladtek Analista de Desenho 51 (descartada). Total do ledger na data de
corte: 125 linhas pontuadas (122 nas checagens + 3 pré-monitoramento), mais 1 registro manual Infojobs sem nota (Pro Master, 06/12 08h40, fora do escopo Indeed) = 126 linhas no ledger local e na planilha. No GitHub, o ledger sincronizado segue o do corte de 08/12, 21h03 (110 em 18 checagens + 3 pré = 113 pontuadas; commit 2d55b606, sobre ele o HEAD 76dbcae desta análise de 08/12) — o sync da consolidação de 09/12 pousou no GitHub às 21h24 de 09/12 (commit b333a7b7, D23). Na planilha, a checagem pós-corte de 09/12, 20h32 soma +9 pontuadas: 134 pontuadas + 1 manual = 135 linhas (ver seção de sincronização).

## Distribuição das notas finais (125 linhas pontuadas)

| Faixa | Quantidade |
|---|---|
| 80–89 | 2 |
| 70–79 | 10 |
| 60–69 | 37 |
| 50–59 | 51 |
| 40–49 | 18 |
| 30–39 | 6 |
| 20–29 | 1 |

Soma: 2 + 10 + 37 + 51 + 18 + 6 + 1 = 125. Contagem conferida pelo script
`scripts/pontuacao.py --check` no ledger local (exit 0, 09/12: 122 nas
checagens, distribuição 2/9/37/49/18/6/1; Enviadas 2, Respostas 1,
Entrevistas 0) e nota por nota na aba VAGAS em 09/12, 21h03 (134
pontuadas na planilha, incluindo a checagem pós-corte de 20h32;
distribuição 2/11/41/55/18/6/1). A diferença entre as 125 do corte e as
122 das checagens são as 3 linhas pré-monitoramento (1 em 70–79, 2 em
50–59). O funil do `DASHBOARD.md` gerado cobre só as linhas das
checagens e declara essa população; as 3 pré ficam fora do funil (ver
QUALIDADE_DOS_DADOS.md, D9).

## Vagas 70–79 (10, só registrar, sem candidatura)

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
| Auxiliar de Laboratório | AMEP | Taquara, Rio de Janeiro, RJ | 71 | A |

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

## Motivos de descarte (113 descartadas, de 125 linhas pontuadas)

Motivo mais citado: exigência de experiência comprovada acima da experiência
atual (CAPEANS 2 anos, MVM 5 anos, Ternium Soldador 6G/NR13, Savixx CCM e
inversores). Contagem exata por motivo: ainda não tabulada — ver backlog,
item B2.

## Tempo até a resposta do recrutador (medição desde a criação)

- Automação criada: 2026-12-04. Primeira checagem: 2026-12-04, 20h32.
- Candidatura SILIMED enviada: 2026-12-05, 09h37.
- Candidatura AGR RH enviada: 2026-12-08, pelo Indeed (navegador
  14h36–16h34; confirmação no Gmail às 16h34:50), CV C, nota 81.
- Resposta do recrutador: AGR RH respondeu em 2026-12-09, 15h03:55
  (VERIFICADO no Gmail em 09/12, 21h03; a consolidação de 09/12, 20h04
  registrou o mesmo fato no ledger). O e-mail é só a notificação do
  Indeed: conteúdo, etapa e eventual convite são NÃO VERIFICÁVEIS a
  partir do e-mail. SILIMED: sem resposta até 09/12, 21h03 (Etapa 1/3,
  PENDENTE — não zero).
- Tempo desde o envio AGR RH (confirmação em 08/12, 16h34:50) até a
  resposta (09/12, 15h03:55): cerca de 22h29. Desde o envio SILIMED
  (05/12, 09h37) até 09/12, 21h03: cerca de 107h26 sem resposta. Tempo
  desde a criação (04/12/2026, sem hora registrada nas fontes): sem
  cálculo em horas desde a criação — não inventar a hora.
- Entrevista: PENDENTE (nenhuma verificada até 09/12, 21h03; o
  conteúdo da mensagem da AGR RH não foi lido). Contratação: PENDENTE.
- Na contratação, fechar a análise com o tempo total desde a criação
  (04/12/2026) até a contratação; só então a automação é pausada.

## Linha do tempo — entrevista AGR RH (registro de 10/12/2026)

- Automação 001 criada em 04/12/2026 (hora não documentada; tempos em
  dias corridos).
- Candidatura AGR RH, Ajudante de Soldador, Cordovil, nota 81, CV C,
  Indeed em 08/12/2026 às 16h34.
- Resposta do recrutador em 09/12/2026 às 15h03 (~22h29 após envio);
  convite informado pelo candidato na noite de 09/12. Tempo desde
  criação: 5 dias corridos.
- Entrevista 10/12/2026 às 09h00; atraso na rota, aviso do próprio
  candidato pelo Indeed antes das 09h00 prevendo chegada ~10h00, RH
  respondeu "ok", entrevista realizada. Tempo desde criação: 6 dias
  corridos.
- Relato de 10/12 às 14h53: entrevista ótima, saiu-se bem, aguardando
  resposta; sem aprovação/contratação presumida.

## Sincronização de 09/12 e checagem pós-corte de 20h32

- Consolidação de 09/12, 20h04 (VERIFICADO no ledger local e na
  planilha): reconciliação ledger × planilha com 122 avaliadas em 21
  checagens + 3 pré = 125 pontuadas (+1 manual = 126 linhas);
  dashboard da 001 regenerado localmente (20h06). O D21 (checagem de
  08/12, 20h32 fora do GitHub) está resolvido: ela entrou no corte
  (recuperação de 08/12, 21h03, commit 2d55b606, e consolidação de
  09/12). O sync desta consolidação ao GitHub pousou às 21h24 de 09/12
  (commit b333a7b7), após a leitura das 21h03 desta análise — D23
  resolvido no mesmo dia.
- Notion: a página da 001 seguia no corte de 08/12, 21h03 (0 respostas)
  às 21h03 de 09/12; atualizada nesta execução de análise contínua
  para o corte de 09/12, 20h04, com a primeira resposta (AGR RH) —
  D24 resolvido nesta execução, verificado por leitura de volta.
- Drive: backup do ledger de 09/12 enviado nesta execução
  (`vagas-avaliadas-2026-12-09-2004.md`, pasta 05_BACKUPS); o backup de
  08/12, 21h08 também foi localizado (119.543 bytes) — D17 resolvido.
- Checagem de 09/12, 20h32, pós-corte (VERIFICADO na aba
  VAGAS/EXECUÇÕES da planilha; ainda não no ledger local nem no
  GitHub — D22, lag esperado, entra na consolidação de 10/12, 20h04):
  9 vagas novas pontuadas com leitura completa — 1 em 70–79 (Soldador
  Temporário, AGR RH, Cordovil, 73, só registrar), 8 descartadas abaixo
  de 70, nenhuma 80+; nenhuma candidatura. Alertas do Indeed das 18h23
  (HSJ Auxiliar de Oficina, Ipanema, fora da região, não pontuada) e
  18h44 (Litografia Valença, já avaliada) processados; resposta da AGR
  RH (15h03:55) registrada na checagem. Totais na planilha pós-corte:
  134 pontuadas + 1 manual = 135 linhas; distribuição 2/11/41/55/18/6/1
  (80–89/70–79/60–69/50–59/40–49/30–39/20–29).
- Registro manual Infojobs (Pro Master, 06/12, 08h40): sem nota,
  descartada por decisão do responsável, fora do escopo Indeed — não
  entra na distribuição acima.

## Protótipo de dashboard por automação (sem números inventados)

Snapshot da Automação 001 na data de corte, 2026-12-09, 20h04. O arquivo
`AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md` existe no GitHub e é gerado a
partir do ledger por `scripts/gerar_dashboard.py`, atualizado na
consolidação diária.

| Indicador | Valor | Estado |
|---|---|---|
| Avaliadas (21 checagens) | 122 linhas | VERIFICADO |
| Total pontuado | 125 linhas (122 + 3 pré-monitoramento) | VERIFICADO |
| Vagas únicas | 124 (125 linhas − 1 duplicata El Misti/V&D) | VERIFICADO (por descrição; por jk, NÃO VERIFICÁVEL — 5 linhas sem jk no texto do ledger; planilha mostra 3 — ver D19) |
| Notas 80+ | 2 (SILIMED 83; AGR RH 81) | VERIFICADO |
| Notas 70–79 | 10 | VERIFICADO |
| Candidaturas enviadas | 2 (SILIMED, Etapa 1/3, sem resposta; AGR RH, com resposta em 09/12) | VERIFICADO |
| Respostas de recrutadores | 1 (AGR RH, 09/12, 15h03:55; conteúdo só na conta Indeed, NÃO VERIFICÁVEL pelo e-mail) | VERIFICADO (existência) / NÃO VERIFICÁVEL (conteúdo) |
| Entrevistas | Nenhuma verificada (pendente, não zero) | PENDENTE |
| Issues abertas | 3 (#1 E1, #4 jk, #5 Flexpoli/Cladtek); #2 e #3 resolvidas | VERIFICADO |
| Cobertura | Lacuna das 08h32 resolvida em 05/12 14h32 (12 termos enumerados por completo, 84 cartões); checagens seguintes com limitação registrada (cabeçalhos do Indeed maiores que os cartões principais, inclusive em 08/12, 14h32); percentual NÃO VERIFICÁVEL (denominador não registrado) | PARCIAL |
| Validação | 1 semana, até 12/12/2026; revisão 12/12, 9h | CONFIGURADO |

## O que não afirmar com estes números

- Nenhuma taxa de conversão ou de resposta (2 envios, 1 resposta de conteúdo não verificado, não sustentam taxa).
- Nenhuma previsão de volume de 80+ ou de resposta (sem série).
- Nenhuma economia de tempo (sem referência manual).
- Nenhuma causa para variação de volume entre checagens (sem período de comparação).
