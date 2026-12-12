# Dashboard — Automação 001
## Triagem agêntica de vagas industriais (Indeed)

- Automação: AUTOMACAO_001
- Versão: 1.0.0 — criado em 2026-12-05, por decisão do Gabriel ("Sim, criar agora")
- Data de corte: 2026-12-09, 20h04 (consolidação diária; inclui as checagens até 09/12 14h32)
- Fontes: ledger `vagas-avaliadas.md`, planilha Muse_Registro_Operacional (abas VAGAS e EXECUÇÕES), Notion "Automações Muse: Central", GitHub (TESTES.md e pasta ANALISE/)
- População: linhas avaliadas nas 21 checagens do monitoramento (04/12 20h32, 05/12 02h32, 05/12 08h32, 05/12 14h32, 05/12 18h37, 05/12 20h32, 06/12 02h32, 06/12 08h32, 06/12 14h32, 06/12 20h32, 07/12 02h32, 07/12 08h32, 07/12 14h32, 07/12 20h32, 08/12 02h32, 08/12 08h32, 08/12 14h32, 08/12 20h32, 09/12 02h32, 09/12 08h32 e 09/12 14h32). Total do ledger: 125 linhas (122 nas checagens + 3 pré-monitoramento, com leitura completa nas 3 linhas).
- Atualização: na consolidação diária da 001 (20h), somente quando houver mudança. Próxima atualização prevista: 2026-12-10, 20h04.
- Detalhes e metodologia: `ANALISE/RESULTADOS.md`, `ANALISE/METRICAS.md`, `ANALISE/METODOLOGIA.md`, `ANALISE/QUALIDADE_DOS_DADOS.md`, `ANALISE/LIMITACOES_ANALITICAS.md`.

## Regra de leitura

- Todo número traz data de corte, fonte e população. Sem isso, não vai para a versão pública.
- Estados: PROPOSTO, CONFIGURADO, EXECUTADO, VERIFICADO, BLOQUEADO, NÃO VERIFICÁVEL.
- "122 avaliadas" significa 122 linhas avaliadas nas checagens. "122 vagas únicas" é NÃO VERIFICÁVEL (ver D3 em QUALIDADE_DOS_DADOS.md).
- Nota 83 não é 83% de chance de aprovação. A nota mede aderência ao perfil, não probabilidade.
- Ausência de resposta do recrutador não é rejeição. A SILIMED está em Etapa 1/3, sem resposta até 09/12/2026, 20h04. A AGR RH enviou mensagem em 09/12/2026, 15h03:55; o conteúdo só é visível na conta Indeed.
- Nenhuma taxa, previsão ou economia de tempo com estes números: 2 envios não sustentam taxa.

## Snapshot

| Indicador | Valor | Estado |
|---|---|---|
| Avaliadas (21 checagens) | 122 linhas (9 + 5 + 12 + 17 + 1 + 2 + 3 + 3 + 0 + 0 + 1 + 0 + 9 + 5 + 7 + 5 + 1 + 30 + 3 + 3 + 6) | VERIFICADO |
| Vagas únicas | NÃO VERIFICÁVEL (5 linhas com "sem jk capturado" no texto do ledger; 2 com jk recuperado em 07/12/2026 — Atento Brasil, nota 71, e Ajudante Geral Cordovil, nota 79; efetivo pontuado sem jk = 3 — Guerbet, Radix e Brava Energia; +1 registro manual sem jk — Pro Master; 1 duplicata contada 2 vezes; unicidade não comprovável — D3) | NÃO VERIFICÁVEL |
| Notas 80+ | 2 (SILIMED, 83; AGR RH, 81) | VERIFICADO |
| Notas 70–79 | 9 | VERIFICADO |
| Descartadas abaixo de 70 | 111 | VERIFICADO |
| Candidaturas enviadas | 2 (SILIMED, 05/12, Sólides 962940, Etapa 1/3, sem resposta até 09/12/2026, 20h04; AGR RH Ajudante de Soldador, 08/12, Indeed, CV C, mensagem do recrutador em 09/12/2026, 15h03:55) | VERIFICADO |
| Respostas de recrutadores | 1 | VERIFICADO |
| Entrevistas | 0 | VERIFICADO |
| Issues no GitHub | 5 criadas em 2026-12-05 (E1 #1 aberta; E2 #2 e E3 #3 resolvidas; backlog #4 e #5 abertas) | VERIFICADO |
| Cobertura | Lacuna das 08h32 resolvida em 05/12 14h32 (12 termos enumerados por completo, 84 cartões); checagens seguintes com limitação registrada (cabeçalhos do Indeed maiores que os cartões principais exibidos); percentual NÃO VERIFICÁVEL (denominador não registrado) | VERIFICADO |
| Validação | 1 semana, até 12/12/2026; revisão 12/12, 9h | CONFIGURADO |

## 1. Funil por semana — 21 checagens

Semana de validação, 04–09/12/2026 (parcial, 6 dias). Funil em contagens, não em taxas.

| Etapa | Contagem | Fonte |
|---|---|---|
| Avaliadas com descrição completa | 122 linhas | Ledger, 21 checagens |
| Notas 80+ | 2 | Ledger |
| Candidaturas enviadas | 2 | Ledger + confirmações Sólides (SILIMED) e Indeed (AGR RH) |
| Respostas de recrutadores | 1 | Gmail, até 09/12 20h04 |
| Entrevistas (convite com data e hora) | 0 | Gmail |

![Funil](IMAGENS/funil.svg)

Gráfico sugerido (quando houver série suficiente): funil por semana — avaliadas → 80+ → enviadas → respostas → entrevistas. Com 2 envios, preferir esta tabela.

Decisão que apoia: se o volume de 80+ é suficiente ou se precisa expandir a fonte (LinkedIn, etc.). Decisão sobre expansão: revisão de 12/12/2026.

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
| **Total (21 checagens)** | **122** | **2** | **9** | **111** | **1** |

Candidaturas enviadas: SILIMED, 2026-12-05, 09h05–09h37, pelo navegador (Sólides 962940), Etapa 1/3, sem resposta do recrutador até 09/12/2026, 20h04; AGR RH Ajudante de Soldador (nota 81), 2026-12-08, pelo Indeed (CV C), com mensagem do recrutador em 09/12/2026, 15h03:55 (conteúdo somente na conta Indeed). Total de envios até a data de corte: 2.

![Linha temporal](IMAGENS/linha-temporal.svg)

Gráfico sugerido: linha por dia com duas séries — avaliadas e 80+. Com 6 dias, preferir esta tabela. Não afirmar causa para a variação de volume entre checagens (sem período de comparação).

## 3. Distribuição das notas finais

Contagem conferida nota por nota no ledger. Soma: 2 + 9 + 37 + 49 + 18 + 6 + 1 = 122.

| Faixa de nota | Quantidade |
|---|---|
| 80–89 | 2 |
| 70–79 | 9 |
| 60–69 | 37 |
| 50–59 | 49 |
| 40–49 | 18 |
| 30–39 | 6 |
| 20–29 | 1 |

![Distribuição das notas](IMAGENS/distribuicao-notas.svg)

Gráfico sugerido: histograma / barras por faixa. Com 122 linhas, esta tabela já basta para a versão pública.

### Qualidade da pontuação — preliminar × final

| Vaga | Nota preliminar | Nota final | Variação |
|---|---|---|---|
| Savixx — Eletromecânico Industrial | 82 | cerca de 55 | −27 |
| Flexpoli — Mecânico de Manutenção Industrial | 74 | 75 | +1 |
| Cladtek — Analista de Desenho Industrial | 68 | 51 | −17 |

Falso 80+: 1 (Savixx). A nota preliminar não decide candidatura: sem a descrição completa, a Savixx teria sido enviada com 82.

Gráfico sugerido: dispersão preliminar × final, com a linha do corte 80. Com 3 pares completos, preferir esta tabela.

## 4. Vagas 70–79 — só registrar, sem candidatura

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

Ajudante Geral, nota 79, está a 1 ponto do corte de 80. Sem experiência exigida, metalúrgica com manutenção preventiva, temporário com possibilidade de efetivação.

## 5. Comparativo por CV, região e salário — contagens, não taxas

Com 2 envios, não calcular taxas por dimensão. Apresentar contagens.

### Por CV indicado

| CV | Avaliadas com CV indicado | 80+ |
|---|---|---|
| A (Técnico em Química) | 7 (SILIMED) | 1 |
| B (Mecânico) | 16 (IB NDT Mecânico 72; Atento 71; Estagiário Técnico 3corações 71; Auxiliar de Manutenção Revitalis 72) | 0 |
| C (Soldador) | 7 (IB NDT Soldador 70; Ternium Soldador 62; soldador industrial Multidiesel 63) | 1 |
| D (Caldeireiro) | 1 (IB NDT Caldeireiro 70) | 0 |
| Sem CV indicado | 91 | 0 |

### Por região (contagens)

| Região / local | Avaliadas | 80+ |
|---|---|---|
| Santa Cruz, RJ | 4 (3 IB NDT + Ternium Soldador) | 0 |
| Vigário Geral, RJ | 2 (SILIMED) | 1 |
| Madureira, RJ | 1 (Atento) | 0 |
| Cordovil, RJ | 2 (Ajudante Geral) | 1 |
| Demais localidades no Rio de Janeiro | 113 | 0 |

### Por faixa salarial (contagens)

| Salário | Avaliadas | 80+ |
|---|---|---|
| Não informado (literal) | 49 | 0 |
| Só na entrevista ou "a combinar" | 5 | 0 |
| Informado (inclui 4 no piso de R$ 1.621,00) | 68 | 2 |

Gráfico sugerido: barras por CV e por região, com taxa de 80+ — somente quando houver amostra suficiente. Hoje, usar estas tabelas.

Decisão que apoia: focar num tipo de vaga ou manter a busca ampla. Com estes números, ainda não há base para focar.

## 6. Motivos de descarte — 111 descartadas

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

Decisão do Gabriel em 2026-12-05: a medição de tempo entra já, desde agora — não só na Fase 4. Passa a ser registrada por checagem e por candidatura, por etapa, quando houver medição.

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
| Tempo da candidatura até a resposta do recrutador | AGR RH: mensagem em 09/12/2026, 15h03:55 (≈22h29 após a confirmação de envio de 08/12, 16h34:50; conteúdo somente na conta Indeed); SILIMED: sem resposta até 09/12/2026, 20h04 (pendente, não zero) | PARCIAL (Gmail; conteúdo da mensagem não verificado) |
| Tempo economizado | NÃO ESTIMADO — sem referência manual comparável medida | NÃO VERIFICÁVEL |

Regra: 32 minutos de navegador não equivalem a 32 minutos de trabalho humano economizado. Sem referência manual medida, não afirmar economia.

## 9. Divergências que afetam este dashboard

- D1 (média) — Notion desatualizado: CORRIGIDO em 2026-12-05 — a tarefa SILIMED foi atualizada para Status "Em andamento", enviada, Etapa 1/3, verificado por leitura de volta.
- D2 (baixa) — Pré-monitoramento só no ledger: CORRIGIDO em 2026-12-05 — as 3 linhas foram registradas na aba VAGAS (linhas 28–30), marcadas como pré-monitoramento. "122 avaliadas" = 21 checagens; total do ledger = 125 (122 + 3 pré-monitoramento). O registro manual Infojobs de 06/12 (Pro Master, sem nota) está na planilha, fora da contagem de avaliadas pontuadas. Em 2026-12-05 as linhas 28–30 foram realinhadas (a coluna L, Risco, estava ausente e o jk estava na coluna errada); jk agora na coluna R, verificado por leitura de volta.
- D3 (alta) — Unicidade não comprovável: 5 linhas pontuadas de 05/12 08h32 seguem com "sem jk capturado" no texto do ledger; dessas, 2 tiveram o jk recuperado em 07/12/2026 (Atento Brasil, nota 71, e Ajudante Geral Cordovil, nota 79), restando efetivo pontuado sem jk = 3 (Guerbet, Radix e Brava Energia); há ainda +1 registro manual sem jk (Pro Master, Infojobs, sem nota, fora das pontuadas). Os jks de Mecânico/Alinhador (51ade3aeb6a43018) e Montador MVM (6792d081914cc318), observados em 05/12 20h32, não fazem parte dessas 5 linhas. A aba VAGAS tem as colunas de jk, CV, motivo e decisão (R:U) desde 2026-12-05, e as linhas 28–30 (pré-monitoramento) foram realinhadas em 2026-12-05 com o jk na coluna R; duplicata El Misti/V&D contada 2 vezes. Unicidade segue sem prova (D3).
- D4 (baixa) — Aba EXECUÇÕES com versão "rascunho": CORRIGIDO em 2026-12-05 — versão nas 3 execuções corrigida para 1.0.0, verificado por leitura de volta.

Detalhes em `ANALISE/QUALIDADE_DOS_DADOS.md`.

## 10. O que não afirmar com estes números

- Nenhuma taxa de conversão (2 envios não sustentam taxa).
- Nenhuma previsão de volume de 80+ ou de resposta (sem série).
- Nenhuma economia de tempo (sem referência manual).
- Nenhuma causa para variação de volume entre checagens (sem período "antes" medido).
- Nenhuma taxa por CV, região, salário ou cargo (amostra de 2 envios).

## Privacidade

- Pode ir para o GitHub: cidade/região, e-mail, experiência Ternium, formação, foto, piso salarial.
- Não pode ir para o GitHub: nome completo, telefone, CPF, data de nascimento, endereço completo, currículos completos em PDF.
- Só incluir um item permitido quando necessário para a documentação; permitido não é obrigação de publicar. Campo não previsto = bloqueio até esclarecer.
- Nenhum item bloqueado foi incluído neste arquivo. Antes de tornar o repositório público, revisar arquivos e histórico de commits.

## Como atualizar

- Atualizar na consolidação diária da 001 (20h), somente quando houver mudança de número, etapa ou erro.
- Fonte canônica: ledger + planilha como registro de execução; GitHub como documentação; Notion como gestão; Drive como arquivo. Se divergir, o ledger vence.
- Cada atualização traz nova data de corte e registra a mudança no CHANGELOG.md.
- Análises públicas: todas as 21 checagens (volume e funil, qualidade da pontuação, comparativo por período, comparativo por dimensão, erros e confiabilidade). Gráficos: todos, não importa por qual começa — com poucos dados, preferir tabela.
