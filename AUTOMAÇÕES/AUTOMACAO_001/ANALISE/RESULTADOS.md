# Resultados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Data de corte: 2026-12-05, 11h15. Fontes: ledger, aba VAGAS, aba EXECUÇÕES, TESTES.md

## Funil por checagem

| Checagem | Avaliadas | 80+ | 70–79 | Descartadas | Enviadas | Respostas |
|---|---|---|---|---|---|---|
| 2026-12-04 20:32 | 9 | 1 (SILIMED, 83) | 0 | 8 | 0 | 0 |
| 2026-12-05 02:32 | 5 | 0 | 3 | 2 | 0 | 0 |
| 2026-12-05 08:32 | 12 | 0 | 2 | 10 | 0 | 0 |
| **Total** | **26** | **1** | **5** | **20** | **0 nas checagens** | **0** |

Candidatura enviada fora das checagens: SILIMED, 2026-12-05, 09h05–09h37, pelo
navegador (Sólides 962940), Etapa 1/3. Total de envios até a data de corte: 1.

## Distribuição das notas finais (26 avaliadas)

| Faixa | Quantidade |
|---|---|
| 80–89 | 1 |
| 70–79 | 5 |
| 60–69 | 10 |
| 50–59 | 7 |
| 40–49 | 2 |
| 30–39 | 1 |

Soma: 1 + 5 + 10 + 7 + 2 + 1 = 26. Contagem conferida nota por nota no ledger.

## Vagas 70–79 (só registrar, sem candidatura)

| Vaga | Empresa | Local | Nota | CV indicado |
|---|---|---|---|---|
| SOLDADOR | IB NDT | Santa Cruz, RJ | 70 | C |
| MECÂNICO | IB NDT | Santa Cruz, RJ | 72 | B |
| CALDEIREIRO | IB NDT | Santa Cruz, RJ | 70 | D |
| Mecânico de Manutenção | Atento Brasil | Madureira, RJ | 71 | B |
| Ajudante Geral (Temporário) - Metalúrgica | Consultoria de RH | Cordovil, RJ | 79 | — |

## Qualidade da pontuação

| Vaga | Nota preliminar | Nota final | Variação |
|---|---|---|---|
| Savixx — Eletromecânico Industrial | 82 | cerca de 55 | −27 |
| Flexpoli — Mecânico de Manutenção Industrial | 74 | sem leitura completa | pendente |
| Cladtek — Analista de Desenho Industrial | 68 | sem leitura completa | pendente |

A Savixx prova que a nota preliminar não decide candidatura: sem a descrição
completa, ela teria sido enviada com 82.

## Motivos de descarte (20 descartadas)

Motivo mais citado: exigência de experiência comprovada acima da experiência
atual (CAPEANS 2 anos, MVM 5 anos, Ternium Soldador 6G/NR13, Savixx CCM e
inversores). Contagem exata por motivo: ainda não tabulada — ver backlog, item B2.

## Protótipo de dashboard por automação (sem números inventados)

Snapshot da Automação 001 na data de corte, 2026-12-05, 11h15. O arquivo `AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md` existe no GitHub desde 2026-12-05 (commit 9a599e7) e é gerado a partir do ledger por `scripts/gerar_dashboard.py`, atualizado na consolidação diária.

| Indicador | Valor | Estado |
|---|---|---|
| Avaliadas (3 checagens) | 26 linhas | VERIFICADO |
| Vagas únicas | NÃO VERIFICÁVEL (ver D3) | NÃO VERIFICÁVEL |
| Notas 80+ | 1 | VERIFICADO |
| Candidaturas enviadas | 1 (SILIMED, Etapa 1/3) | VERIFICADO |
| Respostas de recrutadores | 0 | VERIFICADO |
| Entrevistas | 0 | VERIFICADO |
| Issues abertas | 3 erros classificados, 0 Issues no GitHub | VERIFICADO |
| Cobertura | 4 buscas incompletas em 5/12 08h32; percentual NÃO VERIFICÁVEL | PARCIAL |
| Validação | 1 semana, até 12/12/2026; revisão 12/12, 9h | CONFIGURADO |

## O que não afirmar com estes números

- Nenhuma taxa de conversão (1 envio não sustenta taxa).
- Nenhuma previsão de volume de 80+ ou de resposta (sem série).
- Nenhuma economia de tempo (sem referência manual).
- Nenhuma causa para variação de volume entre checagens (sem período de comparação).
