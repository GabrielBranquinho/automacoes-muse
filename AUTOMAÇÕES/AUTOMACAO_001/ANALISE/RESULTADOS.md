# Resultados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Data de corte: 2026-12-10, 20h04. Fontes: ledger, aba VAGAS, aba EXECUÇÕES, TESTES.md, Gmail, Notion, Drive
## Atualização: análise contínua de 2026-12-10, 21h01 (subagente de análise)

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
| 2026-12-09 20:32 | 9 | 0 | 1 (AGR RH Soldador Temporário, 73) | 8 | 0 | 0 |
| 2026-12-10 02:32 | 10 | 0 | 1 (AMEP Manipulador, 71) | 9 | 0 | 0 |
| 2026-12-10 08:32 | 3 | 0 | 1 (Pharmes Auxiliar de Laboratório, 72) | 2 | 0 | 0 |
| 2026-12-10 14:32 | 8 | 0 | 0 | 8 | 0 | 0 |
| **Total (25 checagens)** | **152** | **2** | **12** | **138** | **1 na checagem de 08/12** | **1 (AGR RH, 09/12)** |

Candidaturas enviadas: SILIMED (Auxiliar de Controle de Qualidade, nota 83,
CV A), avaliada na checagem de 04/12 e enviada fora do ciclo de checagem, em 2026-12-05, 09h05–09h37, pelo navegador
(Sólides 962940), Etapa 1/3; e AGR RH (Ajudante de Soldador, Cordovil,
nota 81, CV C), na checagem de 08/12, 14h32, enviada pelo Indeed
("Sua inscrição foi enviada", sem protocolo exibido; confirmação no
Gmail em 08/12, 16h34:50). Primeira resposta do recrutador recebida em
2026-12-09, 15h03:55 (e-mail "Nova mensagem de AGR RH - Ajudante de
Soldador") e segunda mensagem em 2026-12-10, 09h01:11, mesmo assunto:
os corpos são só notificações do Indeed; o conteúdo das mensagens só é
visível na conta Indeed — etapa, aprovação/reprovação e teor NÃO
VERIFICÁVEIS a partir do e-mail. Entrevista em 10/12, às 09:00,
informada pelo responsável ao agente principal (sem convite verificado
no Gmail nesta análise; resultado PENDENTE). Total de envios até a
data de corte: 2; respostas de recrutadores: 1 candidatura com resposta
(AGR RH, 2 mensagens).

Pré-monitoramento (3 linhas, com leitura completa, fora das checagens):
Savixx Eletromecânico ~55 (descartada), Flexpoli Mecânico 75 (70–79),
Cladtek Analista de Desenho 51 (descartada). Total do ledger na data de
corte: 155 linhas pontuadas (152 nas checagens + 3 pré-monitoramento), mais 1 registro manual Infojobs sem nota (Pro Master, 06/12 08h40, fora do escopo Indeed) = 156 linhas no ledger local e na planilha no corte. No GitHub, o ledger sincronizado segue o do corte de 09/12, 20h04 (122 em 21 checagens + 3 pré = 125 pontuadas; sync às 21h24 de 09/12, commit b333a7b7, D23): o sync da consolidação de 10/12 foi SEGURADO porque o `pontuacao.py --check` diverge do ESPERADO congelado do baseline (152 nas checagens contra 122 esperados) — divergência esperada até a revisão de 12/12, sem forçar a passagem (D25). Na planilha, a checagem pós-corte de 10/12, 20h32 soma +12 pontuadas: 167 pontuadas + 1 manual = 168 linhas (ver seção de sincronização).

## Distribuição das notas finais (155 linhas pontuadas)

| Faixa | Quantidade |
|---|---|
| 80–89 | 2 |
| 70–79 | 13 |
| 60–69 | 43 |
| 50–59 | 65 |
| 40–49 | 23 |
| 30–39 | 8 |
| 20–29 | 1 |

Soma: 2 + 13 + 43 + 65 + 23 + 8 + 1 = 155. Contagem do corte conferida
na consolidação de 10/12, 20h04 (152 nas checagens, distribuição
2/12/43/63/23/8/1) e, pós-corte, nota por nota na aba VAGAS em
10/12, 21h03 (167 pontuadas na planilha, incluindo a checagem de
20h32; distribuição 2/13/44/70/28/9/1). O script
`scripts/pontuacao.py --check` no clone local segue no ESPERADO
congelado (exit 0 para o corte de 09/12: 122 nas checagens) e, por
isso, diverge do corte de 10/12 até a revisão de 12/12 atualizar o
ESPERADO (D25) — não é erro de contagem. A diferença entre as 155 do
corte e as 152 das checagens são as 3 linhas pré-monitoramento
(1 em 70–79, 2 em 50–59). O funil do `DASHBOARD.md` gerado cobre só as linhas das
checagens e declara essa população; as 3 pré ficam fora do funil (ver
QUALIDADE_DOS_DADOS.md, D9).

## Vagas 70–79 (13, só registrar, sem candidatura)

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
| Soldador Temporário | AGR RH | Cordovil, Rio de Janeiro, RJ | 73 | C |
| Manipulador de Laboratório | AMEP | Taquara, Rio de Janeiro, RJ | 71 | A |
| Auxiliar de Laboratório | Pharmes | Tijuca, Rio de Janeiro, RJ | 72 | A |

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

## Motivos de descarte (140 descartadas, de 155 linhas pontuadas)

Motivo mais citado: exigência de experiência comprovada acima da experiência
atual (CAPEANS 2 anos, MVM 5 anos, Ternium Soldador 6G/NR13, Savixx CCM e
inversores). Contagem exata por motivo: ainda não tabulada — ver backlog,
item B2.

## Tempo até a resposta do recrutador (medição desde a criação)

- Automação criada: 2026-12-04. Primeira checagem: 2026-12-04, 20h32.
- Candidatura SILIMED enviada: 2026-12-05, 09h37.
- Candidatura AGR RH enviada: 2026-12-08, pelo Indeed (navegador
  14h36–16h34; confirmação no Gmail às 16h34:50), CV C, nota 81.
- Resposta do recrutador: AGR RH respondeu em 2026-12-09, 15h03:55 e
  em 2026-12-10, 09h01:11 (VERIFICADO no Gmail em 10/12, 21h03; a
  consolidação de 10/12, 20h04 registrou os dois fatos no ledger). Os
  e-mails são só notificações do Indeed ("Acesse sua conta para
  visualizar e responder à mensagem"): conteúdo, etapa e
  aprovação/reprovação são NÃO VERIFICÁVEIS a partir do e-mail.
  SILIMED: sem resposta até 10/12, 21h03 (Etapa 1/3, PENDENTE — não
  zero; nenhuma mensagem SILIMED/Sólides no Gmail após a confirmação
  de 05/12).
- Tempo desde o envio AGR RH (confirmação em 08/12, 16h34:50) até a
  1ª resposta (09/12, 15h03:55): cerca de 22h29; até a 2ª mensagem
  (10/12, 09h01:11): cerca de 40h26. Desde o envio SILIMED
  (05/12, 09h37) até 10/12, 21h03: cerca de 131h26 sem resposta. Tempo
  desde a criação (04/12/2026, sem hora registrada nas fontes): sem
  cálculo em horas desde a criação — não inventar a hora.
- Entrevista: em 10/12, às 09:00, informada pelo responsável ao agente
  principal (EXECUTADO informado; convite NÃO VERIFICADO no Gmail
  nesta análise — busca por "entrevista" desde 08/12 retornou só a
  confirmação de inscrição). Etapa formal segue "mensagem recebida,
  conteúdo só na conta Indeed" até confirmação na conta; resultado
  PENDENTE (não zero). Contratação: PENDENTE.
- Na contratação, fechar a análise com o tempo total desde a criação
  (04/12/2026) até a contratação; só então a automação é pausada.

## Sincronização de 10/12 e checagem pós-corte de 20h32

- Consolidação de 10/12, 20h04 (VERIFICADO no ledger local e na
  planilha): reconciliação ledger × planilha com 152 avaliadas em 25
  checagens + 3 pré = 155 pontuadas (+1 manual = 156 linhas na
  planilha no corte). O D22 (checagem de 09/12, 20h32 fora do ledger
  local/GitHub) está resolvido: ela entrou no corte de 10/12. O sync
  desta consolidação ao GitHub foi SEGURADO de propósito: o
  `pontuacao.py --check` diverge do ESPERADO congelado do baseline
  (152 nas checagens contra 122; 70–79: 12 contra 9; descartadas:
  138 contra 111) e forçar a passagem quebraria a comparação
  antes/depois da validação — as correções de texto prontas (célula
  "Vagas únicas" do template do dashboard e nota de correção do
  CHANGELOG) sobem após a revisão de 12/12, quando o ESPERADO for
  atualizado (D25). O GitHub segue, no ledger, no corte de 09/12,
  20h04 (sync de 09/12, 21h24, commit b333a7b7), com os commits da
  Fase D de 10/12 em outros arquivos (HEAD 957b3e3e; o arquivo
  alterado pelo commit da linha do tempo da entrevista não foi
  localizado nas leituras desta análise — NÃO VERIFICÁVEL por esta
  rota).
- Notion: a página da 001 seguia no corte de 09/12, 20h04 às 21h03 de
  10/12; atualizada nesta execução de análise contínua para o corte
  de 10/12, 20h04 (2ª mensagem AGR RH e entrevista informada, com
  resultado pendente) — verificado por leitura de volta.
- Drive: backup do ledger de 10/12 enviado nesta execução
  (`vagas-avaliadas-2026-12-10-2004.md`, pasta 05_BACKUPS, ledger do
  corte das 20h04) — verificado por leitura de volta.
- Checagem de 10/12, 20h32, pós-corte (VERIFICADO nas abas
  VAGAS/EXECUÇÕES da planilha e no ledger operacional local): 12 vagas
  novas pontuadas com leitura completa, todas descartadas abaixo de
  70 (maior: Auxiliar de Embalagem, Caderno Nacional, 68), nenhuma
  80+; nenhuma candidatura. Alertas do Indeed das 18h22–18h23
  processados (Caderno Nacional e Grupo Multidiesel, já avaliadas);
  nenhuma resposta nova de recrutador após as 14h32. Totais na
  planilha pós-corte: 167 pontuadas + 1 manual = 168 linhas;
  distribuição 2/13/44/70/28/9/1
  (80–89/70–79/60–69/50–59/40–49/30–39/20–29). Lag esperado: entra na
  consolidação de 11/12, 20h04.
- Registro manual Infojobs (Pro Master, 06/12, 08h40): sem nota,
  descartada por decisão do responsável, fora do escopo Indeed — não
  entra na distribuição acima.

## Protótipo de dashboard por automação (sem números inventados)

Snapshot da Automação 001 na data de corte, 2026-12-10, 20h04. O arquivo
`AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md` existe no GitHub e é gerado a
partir do ledger por `scripts/gerar_dashboard.py`, atualizado na
consolidação diária.

| Indicador | Valor | Estado |
|---|---|---|
| Avaliadas (25 checagens) | 152 linhas | VERIFICADO |
| Total pontuado | 155 linhas (152 + 3 pré-monitoramento) | VERIFICADO |
| Vagas únicas | 153 por descrição no corte (155 linhas − 2 pares de conteúdo idêntico com jk diferente: El Misti/V&D e GOMES/MotoChefe) | VERIFICADO (por descrição; por jk, NÃO VERIFICÁVEL — 5 linhas sem jk no texto do ledger, efetivo pontuado sem jk = 3; planilha com 144 jk únicos no corte e 12 linhas sem jk na coluna R — ver D19) |
| Notas 80+ | 2 (SILIMED 83; AGR RH 81) | VERIFICADO |
| Notas 70–79 | 13 | VERIFICADO |
| Candidaturas enviadas | 2 (SILIMED, Etapa 1/3, sem resposta; AGR RH, com respostas em 09/12 e 10/12) | VERIFICADO |
| Respostas de recrutadores | 1 candidatura com resposta (AGR RH, 09/12, 15h03:55 e 10/12, 09h01:11; conteúdo só na conta Indeed, NÃO VERIFICÁVEL pelo e-mail) | VERIFICADO (existência) / NÃO VERIFICÁVEL (conteúdo) |
| Entrevistas | 1 informada pelo responsável (10/12, 09:00; sem convite verificado no Gmail; resultado pendente, não zero) | EXECUTADO (informado) / NÃO VERIFICÁVEL (Gmail) |
| Issues abertas | 3 (#1 E1, #4 jk, #5 Flexpoli/Cladtek); #2 e #3 resolvidas | VERIFICADO |
| Cobertura | Lacuna das 08h32 resolvida em 05/12 14h32 (12 termos enumerados por completo, 84 cartões); checagens seguintes com limitação registrada (cabeçalhos do Indeed maiores que os cartões principais, inclusive em 08/12, 14h32); percentual NÃO VERIFICÁVEL (denominador não registrado) | PARCIAL |
| Validação | 1 semana, até 12/12/2026; revisão 12/12, 9h | CONFIGURADO |

## O que não afirmar com estes números

- Nenhuma taxa de conversão ou de resposta (2 envios, 1 candidatura com resposta de conteúdo não verificado, não sustentam taxa).
- Nenhuma previsão de volume de 80+ ou de resposta (sem série).
- Nenhuma economia de tempo (sem referência manual).
- Nenhuma causa para variação de volume entre checagens (sem período de comparação).

## Atualização 2026-12-11, 21h01 (análise contínua; corte local 11/12, 20h32)

Fontes relidas nesta execução: ledger local, planilha
Muse_Registro_Operacional (VAGAS 188 linhas de dados; EXECUÇÕES 37
registros, último A01-20261211-2032), Gmail, GitHub (HEAD 7e3312d,
análise de 10/12; issues abertas #1, #4, #5), Notion e Drive.

- Checagens de 11/12: 02h32 +10 pontuadas; 08h32 +0; 14h32 +5
  (3 em 70–79, 2 descartadas); 20h32 +5 (3 em 70–79, 2 descartadas).
  Nenhuma nota 80+ nova. Total: 184 pontuadas em 30 checagens
  + 3 pré-monitoramento = 187 pontuadas; +1 manual Infojobs sem nota
  = 188 linhas (VERIFICADO, ledger = planilha).
- Distribuição das 187 pontuadas: 2 / 20 / 47 / 75 / 29 / 13 / 1
  (80–89/70–79/60–69/50–59/40–49/30–39/20–29). Salário
  "não informado" em 86 linhas da planilha (contagem literal).
- Candidaturas: 4 enviadas. Às 2 automáticas 80+ (SILIMED 83,
  AGR RH 81) somaram-se 2 autorizadas pelo responsável abaixo do
  corte em 11/12: Caderno Nacional, Auxiliar de Manutenção sem
  experiência, nota 74, enviada 15h19 pelo site da empresa
  (confirmação registrada; divergência de salário/jornada entre
  Indeed e site registrada no ledger) e FLEXPOLI, Mecânico de
  Manutenção Industrial, nota 78 após releitura com a regra nova de
  local sem bairro, enviada ~15h26 pelo Indeed (confirmação no
  Gmail 15h26:55). Ambas aguardando retorno (PENDENTE, não zero).
  A regra nova (11/12): vaga com local apenas "Rio de Janeiro", sem
  bairro, é aceita sem penalizar a nota pela incerteza; o
  responsável decide depois se vai. Reavaliação registrada: nenhuma
  outra vaga sem bairro passaria de 80.
- Respostas de recrutadores: nenhuma nova em 11/12 (Gmail relido).
  AGR RH segue com as mensagens de 09/12, 15h03:55 e 10/12,
  09h01:11 (conteúdo só na conta Indeed, NÃO VERIFICÁVEL pelo
  e-mail); entrevista de 10/12, 09:00 informada pelo responsável,
  resultado PENDENTE. SILIMED Etapa 1/3 sem resposta: PENDENTE há
  ≈155h24 desde o envio (05/12, 09h37) até 11/12, 21h01.
- Tempos de coleta registrados em 11/12: ≈6 min (08h35–08h41),
  ≈7 min (14h34–14h41), ≈10 min (20h33–20h43). Tempo economizado:
  NÃO ESTIMADO (sem referência manual comparável).
- Criação da automação (04/12/2026, sem hora registrada) →
  primeira resposta: 09/12, 15h03:55 (AGR RH). → entrevista:
  10/12, 09:00 informada (sem convite verificado no Gmail).
  → contratação: PENDENTE.
- Sync ao GitHub segue SEGURADO pelo baseline congelado até a
  revisão de 12/12 (D25): ledger/dashboard da 001 no GitHub seguem
  no corte de 09/12, 20h04; esta análise atualiza só ANALISE/ e o
  dashboard raiz. Sem perda: ledger local, planilha, Notion
  (atualizada nesta execução) e backup no Drive estão em 11/12.
- Nenhuma taxa de conversão/resposta, previsão ou economia é
  afirmada: 4 envios (2 automáticos + 2 autorizados) não sustentam
  taxa, e os dois grupos não são comparáveis entre si.

## Atualização 2026-12-12, 21h01 — corte verificado 20h04; checagem 20h32 parcial

Estado: VERIFICADO no ledger local e na consolidação de 12/12 20h04
(ledger × planilha reconciliados nessa consolidação; sync ao GitHub
commit c98fa3ca). Checagens de 12/12 até o corte: 02h32, 08h32 e
14h32 (primeira Indeed + LinkedIn, +7 LinkedIn, 0 candidaturas).
Total no corte: 197 pontuadas (194 em 33 checagens + 3 pré) + 1 manual
Infojobs sem nota = 198 linhas; 80+ = 2 (SILIMED 83, AGR RH 81);
70–79 = 22 (21 nas checagens + 1 pré); abaixo de 70 = 173 (171 + 2 pré);
distribuição nas checagens 2/21/48/77/31/14/1. Enviadas = 4
(2 automáticas 80+ + 2 autorizadas abaixo do corte em 11/12, notas 74 e
78 — grupos separados, D27). Respostas: 1 candidatura com resposta
(AGR RH, mensagens 09/12 15:03:55 e 10/12 09:01:11, conteúdo só na
conta Indeed — etapa NÃO VERIFICÁVEL pelo e-mail). Sem resposta nova de
recrutador em 12/12 até 20h04. Entrevista AGR RH 10/12 09:00 informada
pelo responsável, resultado PENDENTE; contratação PENDENTE (não zero).
Repositório tornado público em 12/12 após CI verde (run #31, HEAD
6a3ae385) — VERIFICADO no ledger; D25 (sync segurado pelo baseline)
ENCERRADO: ledger/dashboard sincronizados (fc180405, 6a3ae385, c98fa3ca).

Expansão de portais decidida pelo responsável em 12/12: validação
conjunta de seis portais (Indeed, LinkedIn, Gupy, Vagas.com, InfoJobs,
Catho, nessa ordem, um por vez), sem validação separada por portal;
aviso separado por plataforma. Checagem de 12/12 20h32, primeira com os
seis portais, estava PARCIAL no ledger às 21h03 (registrados Indeed,
LinkedIn, Gupy e Vagas.com; InfoJobs e Catho ainda sem seção):
+9 pontuadas provisórias (Indeed 1, LinkedIn 2, Gupy 2, Vagas.com 4),
todas abaixo de 70, 0 em 80+, 0 em 70–79, 0 candidaturas, 2 duplicatas
entre portais (Araujo Abreu jk novo; Atento Madureira Gupy×Indeed) e
1 a verificar (GHS, anúncio não localizado, sem nota). Esses +9 NÃO
entram nos totais do corte 20h04 nem em taxa alguma até a checagem
fechar e reconciliar com a planilha (D28). Tempos de coleta 20h32:
Indeed 20:35–20:42, LinkedIn 20:44–20:47, Gupy 20:48–20:52,
Vagas.com 20:53–20:58. Tempo economizado: NÃO ESTIMADO (sem referência
manual comparável). Sem previsão (amostra e série insuficientes para H).

Adendo 21h05 (mesma execução): InfoJobs fechou no ledger (coleta
20:59–21:03): +9 pontuadas (0 em 80+, 4 em 70–79, 5 abaixo de 70),
0 candidaturas. Destaque 70–79: Técnico de Laboratório VERO RH nota 79
(InfoJobs 12286483, CV A, temporário 90 dias, bairro a confirmar) — a
1 ponto do corte, exceção é decisão do responsável, não automática;
HKP Trainee 75, Ajudante de Refrigeração Centro 72, Auxiliar de
Produção confidencial 71. Parcial acumulado da checagem 20h32:
+18 pontuadas em 5 portais (0 em 80+, 4 em 70–79, 14 abaixo de 70);
Catho (6º portal) ainda sem seção às 21h05. Totais seguem provisórios
e fora do snapshot 20h04 até fechar e reconciliar (D28).

Fechamento 21h14 (mesma execução, após o push 3a244b9f): a checagem
20h32 fechou nos seis portais — Catho +3 (0 em 80+, 1 em 70–79 nota 71,
2 abaixo de 70; 2 possíveis duplicatas Catho=InfoJobs; sem paywall de
descrição, plano gratuito). Total da checagem: 21 pontuadas
(Indeed 1, LinkedIn 2, Gupy 2, Vagas.com 4, InfoJobs 9, Catho 3);
80+ = 0; 70–79 = 5 (InfoJobs 4, Catho 1); abaixo de 70 = 16;
candidaturas 0 (total 4). Ledger total: 218 pontuadas + 1 manual =
219 linhas; planilha VAGAS linhas 200–220 e EXECUÇÕES A01-20261212-2032
verificados por leitura de volta pela triagem (registrado no ledger).
D28 ENCERRADO (parcial resolvido no fechamento). Destaque para decisão
do responsável: VERO RH Técnico de Laboratório nota 79 — exceção
abaixo do corte só por ordem expressa. Nenhum portal travou.

## Atualização 2026-12-13 (análise contínua, 21h01) — VERIFICADO

Critério binário formalizado pelo responsável em 13/12 substitui o corte
de nota 80 e o limite geográfico até o Centro: candidata quando função,
requisitos obrigatórios, salário (>= piso ou não informado) e local na
cidade do Rio passarem nos portões; nota 0–100 é só prioridade interna.
Varredura de backlog de até 30 dias concluída nos seis portais em 13/12
(55 novas pontuadas, 0 em 80+, 9 em 70–79) e checagem 14:32 com 8 novas
pontuadas, todas abaixo de 70. Corte da consolidação 20h04: planilha
VAGAS 316 linhas de dados, 307 pontuadas (2 em 80+, 37 em 70–79, 268
abaixo de 70), 9 sem nota; 13 candidaturas aguardando retorno (8 novas
em 13/12); respostas de recrutador 2 (AGR RH, 09/12 e 10/12), sem
resposta nova em 13/12; entrevista 10/12 informada, resultado pendente;
contratação PENDENTE (9 dias desde a criação em 04/12). Tempo
economizado: NÃO ESTIMADO. Sem previsão.

## Atualização 2026-12-14 (análise contínua, 21h01) — VERIFICADO

Corte da consolidação 20h04 (ledger × planilha reconciliados):
planilha VAGAS 371 linhas de dados, 358 pontuadas (5 em 80+, 47 em
70–79, 306 abaixo de 70; distribuição 5/47/112/119/53/18/4), 13 sem
nota. Candidaturas: 24 enviadas, 23 aguardando retorno. Novas em
14/12: Ik3 nota 64 (Indeed, 08:32), LRV Recicldora nota 80 e
Hp Refrigeração nota 75 (LinkedIn, 14:32, confirmações no Gmail
14:42:35 e 14:44:37). Mudança de etapa: Adecco Montador A (80)
descartada em 14/12 09:07:28; teste Aegea feito pelo responsável em
14/12 e marcado como feito na Gupy (verificação somente leitura),
aguardando retorno. Respostas de recrutador: AGR RH 09/12 e 10/12 +
descarte Adecco; nenhuma aprovação nova. Entrevista 10/12 informada,
resultado pendente; contratação PENDENTE (10 dias desde a criação em
04/12/2026; primeira resposta 09/12 15:03:55). Bloqueios em 14/12:
LinkedIn HTTP 429 e captcha Vagas.com na checagem 02:32 (só aqueles
portais, sem retry); demais checagens sem bloqueio. Seguradas
aguardando decisão do responsável: Catho PD7 TECH notas 82 e 74
(pergunta de acesso ao Centro) e autorização para atualizar o CV
da Gupy. Checagem 20:32 pós-corte PARCIAL às 21h01 (Indeed e
LinkedIn registrados; 1 candidatura nova Auxiliar de Padeiro nota
63) — fora dos totais do corte até fechar e reconciliar. Tempo
economizado: NÃO ESTIMADO (sem referência manual). Sem previsão.
