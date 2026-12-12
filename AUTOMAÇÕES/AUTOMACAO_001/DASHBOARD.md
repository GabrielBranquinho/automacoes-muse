# Dashboard — Automação 001
## Triagem agêntica de vagas industriais (Indeed + LinkedIn)

- Automação: AUTOMACAO_001
- Versão: 1.0.0 — criado em 2026-12-05, por decisão do Gabriel ("Sim, criar agora")
- Data de corte: 2026-12-12, 20h04 (consolidação diária; checagens até 12/12 14h32, primeira com Indeed + LinkedIn; revisão de 12/12/2026 encerrou o baseline congelado da validação)
- Fontes: ledger `vagas-avaliadas.md`, planilha Muse_Registro_Operacional (abas VAGAS e EXECUÇÕES), Notion "Automações Muse: Central", GitHub (TESTES.md e pasta ANALISE/)
- População: linhas avaliadas nas 33 checagens do monitoramento (de 04/12 20h32 a 12/12 14h32, a cada 6h, mais a checagem extra de 05/12 18h37). Total do ledger: 197 linhas pontuadas (194 nas checagens + 3 pré-monitoramento, com leitura completa nas 3 linhas); +1 registro manual Infojobs sem nota (Pro Master), fora das pontuadas.
- Atualização: na consolidação diária da 001 (20h), somente quando houver mudança.
- Detalhes e metodologia: `ANALISE/RESULTADOS.md`, `ANALISE/METRICAS.md`, `ANALISE/METODOLOGIA.md`, `ANALISE/QUALIDADE_DOS_DADOS.md`, `ANALISE/LIMITACOES_ANALITICAS.md`.

## Regra de leitura

- Todo número traz data de corte, fonte e população. Sem isso, não vai para a versão pública.
- Estados: PROPOSTO, CONFIGURADO, EXECUTADO, VERIFICADO, BLOQUEADO, NÃO VERIFICÁVEL.
- "194 avaliadas" significa 194 linhas avaliadas nas checagens. "194 vagas únicas" é NÃO VERIFICÁVEL (ver D3 em QUALIDADE_DOS_DADOS.md).
- Nota 83 não é 83% de chance de aprovação. A nota mede aderência ao perfil, não probabilidade.
- Ausência de resposta do recrutador não é rejeição. Até 12/12/2026, 20h04: SILIMED em Etapa 1/3, sem resposta; AGR RH enviou 2 mensagens (09/12, 15h03:55 e 10/12, 09h01:11), conteúdo só visível na conta Indeed, com entrevista em 10/12 informada por Gabriel (sem convite verificado no Gmail); Caderno Nacional (11/12, 15h19) e FLEXPOLI (11/12, 15h26) aguardando retorno.
- Nenhuma taxa, previsão ou economia de tempo com estes números: 4 envios não sustentam taxa.

## Snapshot

| Indicador | Valor | Estado |
|---|---|---|
| Avaliadas (33 checagens) | 194 linhas (9 + 5 + 12 + 17 + 1 + 2 + 3 + 3 + 0 + 0 + 1 + 0 + 9 + 5 + 7 + 5 + 1 + 30 + 3 + 3 + 6 + 9 + 10 + 3 + 8 + 12 + 10 + 0 + 5 + 5 + 2 + 1 + 7) | VERIFICADO |
| Vagas únicas | NÃO VERIFICÁVEL (5 linhas com "sem jk capturado" no texto do ledger; 2 com jk recuperado em 07/12/2026 — Atento Brasil, nota 71, e Ajudante Geral Cordovil, nota 79; efetivo pontuado sem jk = 3 — Guerbet, Radix e Brava Energia; +1 registro manual sem jk — Pro Master; 3 pares com conteúdo idêntico e jk diferente contados 2 vezes (El Misti/V&D e GOMES/MotoChefe ×2); unicidade não comprovável — D3) | NÃO VERIFICÁVEL |
| Notas 80+ | 2 (SILIMED, 83; AGR RH, 81) | VERIFICADO |
| Notas 70–79 | 21 | VERIFICADO |
| Descartadas abaixo de 70 | 171 | VERIFICADO |
| Candidaturas enviadas | 4 (SILIMED, 05/12, Sólides 962940, Etapa 1/3, sem resposta até 12/12/2026, 20h04; AGR RH Ajudante de Soldador, 08/12, Indeed, CV C, mensagens do recrutador em 09/12, 15h03:55 e 10/12, 09h01:11; Caderno Nacional Auxiliar de Manutenção, nota 74, 11/12 15h19, CV B; FLEXPOLI Mecânico, nota 78 após reavaliação, 11/12 15h26, Indeed, CV B — as duas últimas abaixo do corte 80, por decisão de Gabriel) | VERIFICADO |
| Respostas de recrutadores | 2 mensagens da AGR RH (09/12, 15h03:55 e 10/12, 09h01:11; e-mails são só notificações do Indeed — conteúdo e etapa NÃO verificáveis a partir do e-mail) | VERIFICADO (existência); conteúdo NÃO VERIFICÁVEL |
| Entrevistas | 0 com convite verificável no Gmail (entrevista AGR RH em 10/12 informada por Gabriel, sem convite no Gmail) | VERIFICADO |
| Issues no GitHub | 5 criadas em 2026-12-05 (E1 #1 aberta; E2 #2 e E3 #3 resolvidas; backlog #4 e #5 abertas) | VERIFICADO |
| Cobertura | Lacuna das 08h32 resolvida em 05/12 14h32 (12 termos enumerados por completo, 84 cartões); checagens seguintes com limitação registrada (cabeçalhos do Indeed maiores que os cartões principais exibidos); percentual NÃO VERIFICÁVEL (denominador não registrado) | VERIFICADO |
| Validação | 1 semana, até 12/12/2026; revisão realizada em 12/12/2026 — baseline congelado encerrado e sync do ledger liberado | VERIFICADO |

## 1. Funil do período — 33 checagens

Período de validação, 04–12/12/2026 (9 dias, checagens a cada 6h). Funil em contagens, não em taxas.

| Etapa | Contagem | Fonte |
|---|---|---|
| Avaliadas com descrição completa | 194 linhas | Ledger, 33 checagens |
| Notas 80+ | 2 | Ledger |
| Candidaturas enviadas | 4 | Ledger + confirmações Sólides (SILIMED), Indeed (AGR RH e FLEXPOLI) e Caderno Nacional |
| Respostas de recrutadores | 2 | Gmail, até 12/12 20h04 (conteúdo só na conta Indeed) |
| Entrevistas (convite com data e hora) | 0 | Gmail |

![Funil](IMAGENS/funil.svg)

Gráfico sugerido (quando houver série suficiente): funil por semana — avaliadas → 80+ → enviadas → respostas → entrevistas. Com 4 envios, preferir esta tabela.

Decisão que apoia: se o volume de 80+ é suficiente ou se precisa expandir a fonte. A revisão de 12/12/2026 encerrou a validação, manteve o corte em 80 e aprovou o LinkedIn como 2º portal (primeira checagem conjunta em 12/12 14h32: 7 vagas novas, nenhuma 80+); em 12/12 à noite Gabriel aprovou validar os seis portais juntos (Indeed, LinkedIn, InfoJobs, Gupy, Catho e Vagas.com).

## 2. Linha temporal por dia

| Data / checagem | Avaliadas | 80+ | 70–79 | Descartadas | Enviadas na checagem |
|---|---|---|---|---|---|
| 2026-12-04 20h32 | 9 | 1 (SILIMED, 83) | 0 | 8 | 0 |
| 2026-12-05 02h32 | 5 | 0 | 3 | 2 | 0 |
| 2026-12-05 08h32 | 12 | 0 | 2 | 10 | 0 |
| 2026-12-05 14h32 | 17 | 0 | 3 | 14 | 0 |
| 2026-12-05 18h37 | 1 | 0 | 0 | 1 | 0 |
| 2026-12-05 20h32 | 2 | 0 | 0 | 2 | 0 |
| 2026-12-06 02h32 | 3 | 0 | 0 | 3 | 0 |
| 2026-12-06 08h32 | 3 | 0 | 0 | 3 | 0 |
| 2026-12-06 14h32 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-06 20h32 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-07 02h32 | 1 | 0 | 0 | 1 | 0 |
| 2026-12-07 08h32 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-07 14h32 | 9 | 0 | 0 | 9 | 0 |
| 2026-12-07 20h32 | 5 | 0 | 0 | 5 | 0 |
| 2026-12-08 02h32 | 7 | 0 | 0 | 7 | 0 |
| 2026-12-08 08h32 | 5 | 0 | 0 | 5 | 0 |
| 2026-12-08 14h32 | 1 | 1 (AGR RH, 81) | 0 | 0 | 1 |
| 2026-12-08 20h32 | 30 | 0 | 1 | 29 | 0 |
| 2026-12-09 02h32 | 3 | 0 | 0 | 3 | 0 |
| 2026-12-09 08h32 | 3 | 0 | 0 | 3 | 0 |
| 2026-12-09 14h32 | 6 | 0 | 0 | 6 | 0 |
| 2026-12-09 20h32 | 9 | 0 | 1 | 8 | 0 |
| 2026-12-10 02h32 | 10 | 0 | 1 | 9 | 0 |
| 2026-12-10 08h32 | 3 | 0 | 1 | 2 | 0 |
| 2026-12-10 14h32 | 8 | 0 | 0 | 8 | 0 |
| 2026-12-10 20h32 | 12 | 0 | 0 | 12 | 0 |
| 2026-12-11 02h32 | 10 | 0 | 1 | 9 | 0 |
| 2026-12-11 08h32 | 0 | 0 | 0 | 0 | 0 |
| 2026-12-11 14h32 | 5 | 0 | 3 | 2 | 0 |
| 2026-12-11 20h32 | 5 | 0 | 3 | 2 | 0 |
| 2026-12-12 02h32 | 2 | 0 | 0 | 2 | 0 |
| 2026-12-12 08h32 | 1 | 0 | 0 | 1 | 0 |
| 2026-12-12 14h32 | 7 | 0 | 2 | 5 | 0 |
| **Total (33 checagens)** | **194** | **2** | **21** | **171** | **1** |

Candidaturas enviadas: SILIMED, 2026-12-05, 09h05–09h37, pelo navegador (Sólides 962940), Etapa 1/3, sem resposta do recrutador até 12/12/2026, 20h04; AGR RH Ajudante de Soldador (nota 81), 2026-12-08, pelo Indeed (CV C), mensagens do recrutador em 09/12, 15h03:55 e 10/12, 09h01:11 (conteúdo somente na conta Indeed); Caderno Nacional Auxiliar de Manutenção (nota 74), 2026-12-11, 15h19, pelo site da empresa (CV B); FLEXPOLI Mecânico (nota 78 após reavaliação; vaga pré-monitoramento), 2026-12-11, 15h26, pelo Indeed (CV B). Total de envios até a data de corte: 4. Na coluna "Enviadas na checagem" só conta envio feito durante a checagem (AGR RH, 08/12 14h32); os demais foram fora das checagens.

![Linha temporal](IMAGENS/linha-temporal.svg)

Gráfico sugerido: linha por dia com duas séries — avaliadas e 80+. Com 9 dias, preferir esta tabela. Não afirmar causa para a variação de volume entre checagens (sem período de comparação).

## 3. Distribuição das notas finais

Contagem conferida nota por nota no ledger. Soma: 2 + 21 + 48 + 77 + 31 + 14 + 1 = 194.

| Faixa de nota | Quantidade |
|---|---|
| 80–89 | 2 |
| 70–79 | 21 |
| 60–69 | 48 |
| 50–59 | 77 |
| 40–49 | 31 |
| 30–39 | 14 |
| 20–29 | 1 |

![Distribuição das notas](IMAGENS/distribuicao-notas.svg)

Gráfico sugerido: histograma / barras por faixa. Com 194 linhas, esta tabela já basta para a versão pública.

### Qualidade da pontuação — preliminar × final

| Vaga | Nota preliminar | Nota final | Variação |
|---|---|---|---|
| Savixx — Eletromecânico Industrial | 82 | cerca de 55 | −27 |
| Flexpoli — Mecânico de Manutenção Industrial | 74 | 75, depois 78 na reavaliação de 11/12 | +1, depois +4 |
| Cladtek — Analista de Desenho Industrial | 68 | 51 | −17 |

Falso 80+: 1 (Savixx). A nota preliminar não decide candidatura: sem a descrição completa, a Savixx teria sido enviada com 82.

Gráfico sugerido: dispersão preliminar × final, com a linha do corte 80. Com 3 pares completos, preferir esta tabela.

## 4. Vagas 70–79 — só registrar (corte de candidatura: 80+)

| Vaga | Empresa | Local | Nota | CV indicado |
|---|---|---|---|---|
| SOLDADOR | IB NDT | Santa Cruz, RJ | 70 | C |
| MECÂNICO | IB NDT | Santa Cruz, RJ | 72 | B |
| CALDEIREIRO | IB NDT | Santa Cruz, RJ | 70 | D |
| Mecânico de Manutenção | Atento Brasil | Madureira, RJ | 71 | B |
| Ajudante Geral (Temporário) - Metalúrgica | Consultoria de RH | Cordovil, RJ | 79 | — |
| ESTAGIARIO TECNICO | 3corações | Rio de Janeiro, RJ (sem bairro) | 71 | B |
| Auxiliar de Manutenção | Revitalis Barra | Barra da Tijuca, RJ | 72 | B |
| AJUDANTE GERAL - Barros Filho | Jobbol | Barros Filho, RJ | 72 | — |
| Auxiliar de Laboratório | AMEP | Taquara, RJ | 71 | A |
| Soldador (Temporário) | AGR RH | Cordovil, RJ | 73 | C |
| Manipulador de Laboratório | AMEP ASSISTENCIA MEDICA ESPECIALIZADA | Taquara, RJ | 71 | A |
| Auxiliar de Laboratório (Farmácia de Manipulação) | Farmácia de manipulação Pharmes | Tijuca, RJ | 72 | A |
| TÉCNICO DE MANUTENÇÃO INDUSTRIAL | Jobbol | Ilha do Governador, RJ | 70 | B |
| Profissional de manutenção | SKILLFORCE | Zona Norte, RJ | 74 | B |
| Auxiliar de Manutenção - Sem experiência | Caderno Nacional | Rio de Janeiro, RJ (sem bairro) | 74 | B |
| Ferramenteiro Júnior | NOVAXIS MACHINING | Penha, RJ | 73 | B |
| Auxiliar de Mecânico | FLEXPOLI | Rio de Janeiro, RJ (sem bairro; bairro a confirmar) | 78 | B |
| montador industrial | Armco Staco | Honório Gurgel | 73 | D |
| AJUDANTE DE MECÂNICO DE REFRIGERAÇÃO | JG VIEIRA | Rio de Janeiro, RJ (sem bairro; clientes na região metropolitana) | 70 | B |
| Mecânico Industrial | Megalabs Brasil | Turiaçu, RJ | 71 | B |
| Operador de Manipulação - Fabricação | Megalabs Brasil | Turiaçu, RJ | 71 | A |

Ajudante Geral, nota 79, está a 1 ponto do corte de 80. Sem experiência exigida, metalúrgica com manutenção preventiva, temporário com possibilidade de efetivação. Exceções por decisão de Gabriel em 11/12/2026: Caderno Nacional (74, na tabela acima) e FLEXPOLI Mecânico pré-monitoramento (78 após reavaliação, fora das checagens) foram candidatadas abaixo do corte; a FLEXPOLI Auxiliar de Mecânico (78, checagem de 11/12 20h32) é vaga distinta e não foi candidatada.

## 5. Comparativo por CV, região e salário — contagens, não taxas

Com 4 envios, não calcular taxas por dimensão. Apresentar contagens.

### Por CV indicado

| CV | Avaliadas com CV indicado | 80+ |
|---|---|---|
| A (Técnico em Química) | 11 | 1 |
| B (Mecânico) | 41 | 0 |
| C (Soldador) | 8 | 1 |
| D (Caldeireiro) | 4 | 0 |
| Sem CV indicado | 130 | 0 |

### Por região (contagens)

| Região / local | Avaliadas | 80+ |
|---|---|---|
| Santa Cruz, RJ | 4 | 0 |
| Vigário Geral, RJ | 3 | 1 |
| Madureira, RJ | 2 | 0 |
| Cordovil, RJ | 4 | 1 |
| Demais localidades no Rio de Janeiro | 181 | 0 |

### Por faixa salarial (contagens)

| Salário | Avaliadas | 80+ |
|---|---|---|
| Não informado (literal) | 84 | 0 |
| Só na entrevista ou "a combinar" | 5 | 0 |
| Informado (inclui 5 no piso de R$ 1.621,00) | 105 | 2 |

Gráfico sugerido: barras por CV e por região, com taxa de 80+ — somente quando houver amostra suficiente. Hoje, usar estas tabelas.

Decisão que apoia: focar num tipo de vaga ou manter a busca ampla. Com estes números, ainda não há base para focar.

## 6. Motivos de descarte — 171 descartadas

Contagem exata por motivo: ainda não tabulada (backlog B2 em LIMITACOES_ANALITICAS.md). Não publicar contagem por motivo até a tabulação.

Motivo mais citado na leitura do ledger: exigência de experiência comprovada acima da experiência atual (ex.: CAPEANS 2 anos, MVM 5 anos, Ternium Soldador 6G/NR13, Savixx CCM e inversores). Outros motivos presentes: fora do foco industrial (manutenção predial, produção alimentícia, comunicação visual), formação exigida acima da atual (superior completo, graduação em andamento, estar cursando técnico) e salário/local não informados.

Gráfico sugerido: barras ordenadas / Pareto por motivo — somente após a tabulação. Até lá, esta seção fica como texto.

## 7. Erros e confiabilidade — issues

Decisão do Gabriel em 2026-12-05: issues — GitHub Issues. Issues criadas em 2026-12-05 (v0.3.0): E1 #1 aberta (lacuna resolvida em 14h32, fechamento pendente); E2 #2 e E3 #3 resolvidas; backlog #4 (capturar jk) aberta e #5 (Flexpoli/Cladtek) aberta (releituras concluídas em 14h32, fechamento pendente). Os 3 erros abaixo estão classificados em `ANALISE/LIMITACOES_ANALITICAS.md` (E1–E3).

| Erro | Tipo | Data | Estado | Impacto |
|---|---|---|---|---|
| E1 — Cobertura incompleta | Cobertura | 2026-12-05 08h32 | Resolvido em 05/12 14h32 (issue #1 segue aberta — fechamento pendente) | 4 buscas com leitura só da primeira vaga (eletromecânico, desenhista, trainee, auxiliar de produção industrial); demais resultados não avaliados; não era possível afirmar que não existe vaga 80+ oculta — lacuna resolvida em 14h32, com os 12 termos enumerados por completo (84 cartões) |
| E2 — Login recusado | Bloqueio externo / autenticação | 2026-12-04 e 2026-12-05 | Resolvido (VERIFICADO) | Candidatura SILIMED atrasada; enviada em 05/12, 09h37, após redefinição de senha e atualização do cofre |
| E3 — Profiler obrigatório | Bloqueio externo | 2026-12-05 | Resolvido para a SILIMED (VERIFICADO) | Candidatura travada até autorização expressa para responder o questionário, só com base no perfil documentado; o risco se repete em cada candidatura por ATS com questionário obrigatório |

Gráfico sugerido: linha de cobertura por dia (% de buscas completas) — somente quando o total de buscas por checagem passar a ser registrado. Hoje, o percentual é NÃO VERIFICÁVEL.

## 8. Tempos medidos — medição já, desde agora

Decisão do Gabriel em 2026-12-05: a medição de tempo entra já, desde agora — não só na Fase 4. Passa a ser registrada por checagem e por candidatura, por etapa, quando houver medição. Tabela tabulada até a checagem de 09/12 14h32; os tempos das checagens de 09/12 20h32 a 12/12 14h32 constam em prosa no ledger e ainda não foram tabulados aqui.

| Medição | Valor | Estado |
|---|---|---|
| Tempo por checagem — 04/12 20h32 | ≈11 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 05/12 02h32 | ≈3 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 05/12 08h32 | ≈5 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 05/12 14h32 | ≈12 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 05/12 18h37 (alerta, fora do ciclo) | não medido — duração total não registrada; leitura do anúncio 18:36–18:37 | NÃO VERIFICÁVEL |
| Tempo por checagem — 05/12 20h32 | ≈6 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 06/12 02h32 | não registrado na aba EXECUÇÕES | NÃO VERIFICÁVEL |
| Tempo por checagem — 06/12 08h32 | ≈3 min (navegador 08:33–08:35) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 06/12 14h32 | ≈2 min (navegador 14:33–14:34) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 06/12 20h32 | ≈2 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 07/12 02h32 | ≈1 min (navegador 02:33–02:34) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 07/12 08h32 | ≈15 min (navegador 08:33–08:47) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 07/12 14h32 | ≈3 min (navegador 14:33–14:35) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 07/12 20h32 | ≈6 min (navegador 20:33–20:38) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 08/12 02h32 | ≈4 min (navegador 02:33–02:36) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 08/12 08h32 | ≈3 min (navegador 08:33–08:36) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 08/12 14h32 | ≈2h (coleta + candidatura, navegador 14:33–16:34) | PARCIAL (aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 08/12 20h32 | ≈14 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 09/12 02h32 | ≈5 min (navegador 02:33–02:37) | PARCIAL (aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 09/12 08h32 | ≈6 min (navegador 08:33–08:39) | PARCIAL (aba EXECUÇÕES, não medição por etapa) |
| Tempo por checagem — 09/12 14h32 | ≈7 min (navegador 14:33–14:40) | PARCIAL (aba EXECUÇÕES, não medição por etapa) |
| Tempo do navegador para candidatar — SILIMED | 32 min (09h05–09h37, 05/12), 1 caso | VERIFICADO (1 caso) |
| Tempo da candidatura — AGR RH Ajudante de Soldador | ≈2h de coleta + envio (14h36–16:34, 08/12), 1 caso | PARCIAL (aba EXECUÇÕES; o Indeed exibiu apenas "Sua inscrição foi enviada", sem protocolo) |
| Tempo da candidatura até a resposta do recrutador | AGR RH: 1ª mensagem em 09/12/2026, 15h03:55 (≈22h29 após a confirmação de envio de 08/12, 16h34:50; conteúdo somente na conta Indeed); 2ª mensagem em 10/12/2026, 09h01:11; SILIMED: sem resposta até 12/12/2026, 20h04 (pendente, não zero) | PARCIAL (Gmail; conteúdo da mensagem não verificado) |
| Tempo economizado | NÃO ESTIMADO — sem referência manual comparável medida | NÃO VERIFICÁVEL |

Regra: 32 minutos de navegador não equivalem a 32 minutos de trabalho humano economizado. Sem referência manual medida, não afirmar economia.

## 9. Divergências que afetam este dashboard

- D1 (média) — Notion desatualizado: CORRIGIDO em 2026-12-05 — a tarefa SILIMED foi atualizada para Status "Em andamento", enviada, Etapa 1/3, verificado por leitura de volta.
- D2 (baixa) — Pré-monitoramento só no ledger: CORRIGIDO em 2026-12-05 — as 3 linhas foram registradas na aba VAGAS (linhas 28–30), marcadas como pré-monitoramento. "194 avaliadas" = 33 checagens; total do ledger = 197 linhas pontuadas (194 + 3 pré-monitoramento). O registro manual Infojobs de 06/12 (Pro Master, sem nota) está na planilha, fora da contagem de avaliadas pontuadas. Em 2026-12-05 as linhas 28–30 foram realinhadas (a coluna L, Risco, estava ausente e o jk estava na coluna errada); jk agora na coluna R, verificado por leitura de volta.
- D3 (alta) — Unicidade não comprovável: 5 linhas pontuadas de 05/12 08h32 seguem com "sem jk capturado" no texto do ledger; dessas, 2 tiveram o jk recuperado em 07/12/2026 (Atento Brasil, nota 71, e Ajudante Geral Cordovil, nota 79), restando efetivo pontuado sem jk = 3 (Guerbet, Radix e Brava Energia); há ainda +1 registro manual sem jk (Pro Master, Infojobs, sem nota, fora das pontuadas). Os jks de Mecânico/Alinhador (51ade3aeb6a43018) e Montador MVM (6792d081914cc318), observados em 05/12 20h32, não fazem parte dessas 5 linhas. A aba VAGAS tem as colunas de jk, CV, motivo e decisão (R:U) desde 2026-12-05, e as linhas 28–30 (pré-monitoramento) foram realinhadas em 2026-12-05 com o jk na coluna R; 3 pares com conteúdo idêntico e jk diferente contados 2 vezes (El Misti/V&D, nota 60; GOMES/MotoChefe Auxiliar de Mecânica, nota 58; GOMES/MotoChefe Mecânico Automobilístico, nota 54 — avisos de dedup de pontuacao.py). Unicidade segue sem prova (D3).
- D4 (baixa) — Aba EXECUÇÕES com versão "rascunho": CORRIGIDO em 2026-12-05 — versão nas 3 execuções corrigida para 1.0.0, verificado por leitura de volta.

Detalhes em `ANALISE/QUALIDADE_DOS_DADOS.md`.

## 10. O que não afirmar com estes números

- Nenhuma taxa de conversão (4 envios não sustentam taxa).
- Nenhuma previsão de volume de 80+ ou de resposta (sem série).
- Nenhuma economia de tempo (sem referência manual).
- Nenhuma causa para variação de volume entre checagens (sem período "antes" medido).
- Nenhuma taxa por CV, região, salário ou cargo (amostra de 4 envios).

## Privacidade

- Pode ir para o GitHub: cidade/região, e-mail, experiência Ternium, formação, foto, piso salarial.
- Não pode ir para o GitHub: nome completo, telefone, CPF, data de nascimento, endereço completo, currículos completos em PDF.
- Só incluir um item permitido quando necessário para a documentação; permitido não é obrigação de publicar. Campo não previsto = bloqueio até esclarecer.
- Nenhum item bloqueado foi incluído neste arquivo. Antes de tornar o repositório público, revisar arquivos e histórico de commits.

## Como atualizar

- Atualizar na consolidação diária da 001 (20h), somente quando houver mudança de número, etapa ou erro.
- Fonte canônica: ledger + planilha como registro de execução; GitHub como documentação; Notion como gestão; Drive como arquivo. Se divergir, o ledger vence.
- Cada atualização traz nova data de corte e registra a mudança no CHANGELOG.md.
- Análises públicas: todas as 33 checagens (volume e funil, qualidade da pontuação, comparativo por período, comparativo por dimensão, erros e confiabilidade). Gráficos: todos, não importa por qual começa — com poucos dados, preferir tabela.
