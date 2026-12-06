# Resultados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Data de corte: 2026-12-05, 20h04. Fontes: ledger, aba VAGAS, aba EXECUÇÕES, TESTES.md, Gmail
## Atualização: análise contínua de 2026-12-05, 21h01 (subagente de análise)

## Funil por checagem

| Checagem | Avaliadas | 80+ | 70–79 | Descartadas | Enviadas | Respostas |
|---|---|---|---|---|---|---|
| 2026-12-04 20:32 | 9 | 1 (SILIMED, 83) | 0 | 8 | 0 | 0 |
| 2026-12-05 02:32 | 5 | 0 | 3 | 2 | 0 | 0 |
| 2026-12-05 08:32 | 12 | 0 | 2 | 10 | 0 | 0 |
| 2026-12-05 14:32 | 17 | 0 | 3 | 14 | 0 | 0 |
| 2026-12-05 18:37 | 1 | 0 | 0 | 1 | 0 | 0 |
| **Total (5 checagens)** | **44** | **1** | **8** | **35** | **0 nas checagens** | **0** |

Candidatura enviada fora das checagens: SILIMED, 2026-12-05, 09h05–09h37, pelo
navegador (Sólides 962940), Etapa 1/3. Total de envios até a data de corte: 1.

Pré-monitoramento (3 linhas, com leitura completa, fora das 5 checagens):
Savixx Eletromecânico ~55 (descartada), Flexpoli Mecânico 75 (70–79),
Cladtek Analista de Desenho 51 (descartada). Total do ledger na data de
corte: 47 linhas (44 nas checagens + 3 pré-monitoramento).

## Distribuição das notas finais (47 linhas)

| Faixa | Quantidade |
|---|---|
| 80–89 | 1 |
| 70–79 | 9 |
| 60–69 | 16 |
| 50–59 | 15 |
| 40–49 | 5 |
| 30–39 | 1 |

Soma: 1 + 9 + 16 + 15 + 5 + 1 = 47. Contagem conferida nota por nota no
ledger. Só nas 5 checagens (44 linhas), a distribuição é 1/8/16/13/5/1 — a
diferença são as 3 linhas pré-monitoramento (1 em 70–79, 2 em 50–59). O
funil e a distribuição do `DASHBOARD.md` gerado cobrem só as 44 linhas das
checagens; as 3 pré ficam fora do funil sem motivo registrado (ver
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

## Motivos de descarte (37 descartadas, de 47 linhas)

Motivo mais citado: exigência de experiência comprovada acima da experiência
atual (CAPEANS 2 anos, MVM 5 anos, Ternium Soldador 6G/NR13, Savixx CCM e
inversores). Contagem exata por motivo: ainda não tabulada — ver backlog,
item B2.

## Tempo até a resposta do recrutador (medição desde a criação)

- Automação criada: 2026-12-04. Primeira checagem: 2026-12-04, 20h32.
- Candidatura SILIMED enviada: 2026-12-05, 09h37.
- Resposta do recrutador: PENDENTE (não zero). Gmail verificado em
  2026-12-05, 21h10: nenhuma resposta; SILIMED segue em Etapa 1/3.
- Tempo desde o envio até 21h10 de 05/12: cerca de 11h33 sem resposta.
- Entrevista: PENDENTE. Contratação: PENDENTE.
- Na contratação, fechar a análise com o tempo total desde a criação
  (04/12/2026) até a contratação; só então a automação é pausada.

## Após a data de corte — checagem de 2026-12-05, 20h32 (VERIFICADO no ledger local e na planilha; sincronização no GitHub pendente)

- 2 vagas novas avaliadas, ambas descartadas abaixo de 70: Supervisor de
  Manutenção em Elevadores (ONE Elevadores, 34) e Inspetor de Controle de
  Qualidade (SILIMED, Vigário Geral, 68).
- Total avaliadas passa a 49 (47 + 2); distribuição 1/9/17/15/5/2;
  descartadas 39; vagas únicas 48 (49 linhas − 1 duplicata El Misti/V&D).
- 2 jks capturados para vagas sem jk: Mecânico/Alinhador Caderno Nacional
  (51ade3aeb6a43018) e Montador Industrial MVM (6792d081914cc318). Restam 5
  vagas avaliadas sem jk (Guerbet, Radix, Brava Energia, Ajudante Geral
  Cordovil, Atento Madureira).
- Ressalvas de cobertura: em "soldador" o cabeçalho indicava 2 vagas, mas
  só 1 cartão foi exibido — o 2º cartão segue pendente de verificação na
  próxima checagem. O jk 1e12c5e3f8d81da9 foi reportado para 2 anúncios
  distintos fora dos termos — inconsistência do relato do navegador, sem
  impacto na triagem.
- Estes números entram no GitHub na próxima consolidação diária
  (2026-12-06, 20h04), junto com a atualização do ESPERADO e a regeneração
  do dashboard — ver QUALIDADE_DOS_DADOS.md, D7.

## Protótipo de dashboard por automação (sem números inventados)

Snapshot da Automação 001 na data de corte, 2026-12-05, 20h04. O arquivo
`AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md` existe no GitHub e é gerado a
partir do ledger por `scripts/gerar_dashboard.py`, atualizado na
consolidação diária.

| Indicador | Valor | Estado |
|---|---|---|
| Avaliadas (5 checagens) | 44 linhas | VERIFICADO |
| Total do ledger | 47 linhas (44 + 3 pré-monitoramento) | VERIFICADO |
| Vagas únicas | 46 (47 linhas − 1 duplicata El Misti/V&D) | VERIFICADO (por descrição; por jk, NÃO VERIFICÁVEL — 7 linhas sem jk no ledger do GitHub) |
| Notas 80+ | 1 | VERIFICADO |
| Notas 70–79 | 9 | VERIFICADO |
| Candidaturas enviadas | 1 (SILIMED, Etapa 1/3) | VERIFICADO |
| Respostas de recrutadores | 0 (Gmail até 05/12, 21h10) | VERIFICADO |
| Entrevistas | 0 | VERIFICADO |
| Issues abertas | 3 (#1 E1, #4 jk, #5 Flexpoli/Cladtek); #2 e #3 resolvidas | VERIFICADO |
| Cobertura | Lacuna das 08h32 resolvida em 05/12 14h32 (12 termos enumerados por completo, 84 cartões); checagens de 14h32 e 18h37 sem lacuna registrada; percentual NÃO VERIFICÁVEL | PARCIAL |
| Validação | 1 semana, até 12/12/2026; revisão 12/12, 9h | CONFIGURADO |

## O que não afirmar com estes números

- Nenhuma taxa de conversão (1 envio não sustenta taxa).
- Nenhuma previsão de volume de 80+ ou de resposta (sem série).
- Nenhuma economia de tempo (sem referência manual).
- Nenhuma causa para variação de volume entre checagens (sem período de comparação).
