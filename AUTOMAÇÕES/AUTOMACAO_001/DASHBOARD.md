# Dashboard — Automação 001
## Triagem agêntica de vagas industriais (Indeed)

- Automação: AUTOMACAO_001
- Versão: 1.0.0 — criado em 2026-12-05, por decisão do Gabriel ("Sim, criar agora")
- Data de corte: 2026-12-05, 11h15
- Fontes: ledger `vagas-avaliadas.md`, planilha Muse_Registro_Operacional (abas VAGAS e EXECUÇÕES), Notion "Automações Muse: Central", GitHub (TESTES.md e pasta ANALISE/)
- População: linhas avaliadas nas 3 checagens do monitoramento (04/12 20h32, 05/12 02h32, 05/12 08h32). Total do ledger: 29 linhas (26 nas checagens + 3 pré-monitoramento, sem leitura completa).
- Atualização: na consolidação diária da 001 (20h), somente quando houver mudança. Próxima atualização prevista: 2026-12-05, 20h04.
- Detalhes e metodologia: `ANALISE/RESULTADOS.md`, `ANALISE/METRICAS.md`, `ANALISE/METODOLOGIA.md`, `ANALISE/QUALIDADE_DOS_DADOS.md`, `ANALISE/LIMITACOES_ANALITICAS.md`.

## Regra de leitura

- Todo número traz data de corte, fonte e população. Sem isso, não vai para a versão pública.
- Estados: PROPOSTO, CONFIGURADO, EXECUTADO, VERIFICADO, BLOQUEADO, NÃO VERIFICÁVEL.
- "26 avaliadas" significa 26 linhas avaliadas. "26 vagas únicas" é NÃO VERIFICÁVEL (ver D3 em QUALIDADE_DOS_DADOS.md).
- Nota 83 não é 83% de chance de aprovação. A nota mede aderência ao perfil, não probabilidade.
- Ausência de resposta do recrutador não é rejeição. A SILIMED está em Etapa 1/3, aguardando retorno.
- Nenhuma taxa, previsão ou economia de tempo com estes números: 1 envio não sustenta taxa.

## Snapshot

| Indicador | Valor | Estado |
|---|---|---|
| Avaliadas (3 checagens) | 26 linhas (9 + 5 + 12) | VERIFICADO |
| Vagas únicas | NÃO VERIFICÁVEL (7 linhas sem jk; 1 duplicata contada 2 vezes) | NÃO VERIFICÁVEL |
| Notas 80+ | 1 (SILIMED, 83) | VERIFICADO |
| Notas 70–79 | 5 | VERIFICADO |
| Descartadas abaixo de 70 | 20 | VERIFICADO |
| Candidaturas enviadas | 1 (SILIMED, 05/12, Sólides 962940, Etapa 1/3) | VERIFICADO |
| Respostas de recrutadores | 0 | VERIFICADO |
| Entrevistas | 0 | VERIFICADO |
| Issues no GitHub | 5 criadas em 2026-12-05 (E1 #1 aberta; E2 #2 e E3 #3 resolvidas; backlog #4 e #5 abertas) | VERIFICADO |
| Cobertura | 4 buscas incompletas em 05/12 08h32; percentual NÃO VERIFICÁVEL (denominador não registrado) | PARCIAL |
| Validação | 1 semana, até 12/12/2026; revisão 12/12, 9h | CONFIGURADO |

## 1. Funil por semana — todas as 5 análises públicas

Semana de validação, 04–05/12/2026 (parcial, 2 dias). Funil em contagens, não em taxas.

| Etapa | Contagem | Fonte |
|---|---|---|
| Avaliadas com descrição completa | 26 linhas | Ledger, 3 checagens |
| Notas 80+ | 1 | Ledger |
| Candidaturas enviadas | 1 | Ledger + confirmação Sólides |
| Respostas de recrutadores | 0 | Gmail, até 05/12 08h32 |
| Entrevistas (convite com data e hora) | 0 | Gmail |

![Funil](IMAGENS/funil.svg)

Gráfico sugerido (quando houver série suficiente): funil por semana — avaliadas → 80+ → enviadas → respostas → entrevistas. Com 1 envio, preferir esta tabela.

Decisão que apoia: se o volume de 80+ é suficiente ou se precisa expandir a fonte (LinkedIn, etc.). Decisão sobre expansão: revisão de 12/12/2026.

## 2. Linha temporal por dia

| Data / checagem | Avaliadas | 80+ | 70–79 | Descartadas | Enviadas na checagem |
|---|---|---|---|---|---|
| 2026-12-04 20h32 | 9 | 1 (SILIMED, 83) | 0 | 8 | 0 |
| 2026-12-05 02h32 | 5 | 0 | 3 | 2 | 0 |
| 2026-12-05 08h32 | 12 | 0 | 2 | 10 | 0 |
| **Total (3 checagens)** | **26** | **1** | **5** | **20** | **0** |

Candidatura enviada fora das checagens: SILIMED, 2026-12-05, 09h05–09h37, pelo navegador (Sólides 962940), Etapa 1/3. Total de envios até a data de corte: 1.

![Linha temporal](IMAGENS/linha-temporal.svg)

Gráfico sugerido: linha por dia com duas séries — avaliadas e 80+. Com 2 dias, preferir esta tabela. Não afirmar causa para a variação de volume entre checagens (sem período de comparação).

## 3. Distribuição das notas finais

Contagem conferida nota por nota no ledger. Soma: 1 + 5 + 10 + 7 + 2 + 1 = 26.

| Faixa de nota | Quantidade |
|---|---|
| 80–89 | 1 |
| 70–79 | 5 |
| 60–69 | 10 |
| 50–59 | 7 |
| 40–49 | 2 |
| 30–39 | 1 |

![Distribuição das notas](IMAGENS/distribuicao-notas.svg)

Gráfico sugerido: histograma / barras por faixa. Com 26 linhas, esta tabela já basta para a versão pública.

### Qualidade da pontuação — preliminar × final

| Vaga | Nota preliminar | Nota final | Variação |
|---|---|---|---|
| Savixx — Eletromecânico Industrial | 82 | cerca de 55 | −27 |
| Flexpoli — Mecânico de Manutenção Industrial | 74 | sem leitura completa | pendente |
| Cladtek — Analista de Desenho Industrial | 68 | sem leitura completa | pendente |

Falso 80+: 1 (Savixx). A nota preliminar não decide candidatura: sem a descrição completa, a Savixx teria sido enviada com 82.

Gráfico sugerido: dispersão preliminar × final, com a linha do corte 80. Com 1 par completo, preferir esta tabela.

## 4. Vagas 70–79 — só registrar, sem candidatura

| Vaga | Empresa | Local | Nota | CV indicado |
|---|---|---|---|---|
| SOLDADOR | IB NDT | Santa Cruz, RJ | 70 | C |
| MECÂNICO | IB NDT | Santa Cruz, RJ | 72 | B |
| CALDEIREIRO | IB NDT | Santa Cruz, RJ | 70 | D |
| Mecânico de Manutenção | Atento Brasil | Madureira, RJ | 71 | B |
| Ajudante Geral (Temporário) - Metalúrgica | Consultoria de RH | Cordovil, RJ | 79 | — |

Ajudante Geral, nota 79, está a 1 ponto do corte de 80. Sem experiência exigida, metalúrgica com manutenção preventiva, temporário com possibilidade de efetivação.

## 5. Comparativo por CV, região e salário — contagens, não taxas

Com 1 envio, não calcular taxas por dimensão. Apresentar contagens.

### Por CV indicado

| CV | Avaliadas com CV indicado | 80+ |
|---|---|---|
| A (Técnico em Química) | 1 (SILIMED) | 1 |
| B (Mecânico) | 2 (IB NDT Mecânico 72; Atento 71) | 0 |
| C (Soldador) | 2 (IB NDT Soldador 70; Ternium Soldador 62) | 0 |
| D (Caldeireiro) | 1 (IB NDT Caldeireiro 70) | 0 |
| Sem CV indicado | 20 | 0 |

### Por região (contagens)

| Região / local | Avaliadas | 80+ |
|---|---|---|
| Santa Cruz, RJ | 4 (3 IB NDT + Ternium Soldador) | 0 |
| Vigário Geral, RJ | 1 (SILIMED) | 1 |
| Madureira, RJ | 1 (Atento) | 0 |
| Cordovil, RJ | 1 (Ajudante Geral) | 0 |
| Demais localidades no Rio de Janeiro | 19 | 0 |

### Por faixa salarial (contagens)

| Salário | Avaliadas | 80+ |
|---|---|---|
| Não informado (literal) | 7 | 0 |
| Só na entrevista ou "a combinar" | 5 | 0 |
| Informado (inclui 3 no piso de R$ 1.621,00) | 14 | 1 (SILIMED, R$ 1.950) |

Gráfico sugerido: barras por CV e por região, com taxa de 80+ — somente quando houver amostra suficiente. Hoje, usar estas tabelas.

Decisão que apoia: focar num tipo de vaga ou manter a busca ampla. Com estes números, ainda não há base para focar.

## 6. Motivos de descarte — 20 descartadas

Contagem exata por motivo: ainda não tabulada (backlog B2 em LIMITACOES_ANALITICAS.md). Não publicar contagem por motivo até a tabulação.

Motivo mais citado na leitura do ledger: exigência de experiência comprovada acima da experiência atual (ex.: CAPEANS 2 anos, MVM 5 anos, Ternium Soldador 6G/NR13, Savixx CCM e inversores). Outros motivos presentes: fora do foco industrial (manutenção predial, produção alimentícia, comunicação visual), formação exigida acima da atual (superior completo, graduação em andamento, estar cursando técnico) e salário/local não informados.

Gráfico sugerido: barras ordenadas / Pareto por motivo — somente após a tabulação. Até lá, esta seção fica como texto.

## 7. Erros e confiabilidade — issues

Decisão do Gabriel em 2026-12-05: issues — GitHub Issues. Issues criadas em 2026-12-05 (v0.3.0): E1 #1 aberta; E2 #2 e E3 #3 resolvidas; backlog #4 (capturar jk) e #5 (Flexpoli/Cladtek) abertas. Os 3 erros abaixo estão classificados em `ANALISE/LIMITACOES_ANALITICAS.md` (E1–E3).

| Erro | Tipo | Data | Estado | Impacto |
|---|---|---|---|---|
| E1 — Cobertura incompleta | Cobertura | 2026-12-05 08h32 | BLOQUEADO | 4 buscas com leitura só da primeira vaga (eletromecânico, desenhista, trainee, auxiliar de produção industrial); demais resultados não avaliados; não é possível afirmar que não existe vaga 80+ oculta |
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
| Tempo do navegador para candidatar — SILIMED | 32 min (09h05–09h37, 05/12), 1 caso | VERIFICADO (1 caso) |
| Tempo da candidatura até a resposta do recrutador | Ainda não medido — 0 respostas até 05/12 08h32; candidatura enviada 05/12 09h37, aguardando retorno | NÃO VERIFICÁVEL (pendente) |
| Tempo economizado | NÃO ESTIMADO — sem referência manual comparável medida | NÃO VERIFICÁVEL |

Regra: 32 minutos de navegador não equivalem a 32 minutos de trabalho humano economizado. Sem referência manual medida, não afirmar economia.

## 9. Divergências que afetam este dashboard

- D1 (média) — Notion desatualizado: CORRIGIDO em 2026-12-05 — a tarefa SILIMED foi atualizada para Status "Em andamento", enviada, Etapa 1/3, verificado por leitura de volta.
- D2 (baixa) — Pré-monitoramento só no ledger: CORRIGIDO em 2026-12-05 — as 3 linhas foram registradas na aba VAGAS (linhas 28–30), marcadas como pré-monitoramento. "26 avaliadas" = 3 checagens; total do ledger = 29. Em 2026-12-05 as linhas 28–30 foram realinhadas (a coluna L, Risco, estava ausente e o jk estava na coluna errada); jk agora na coluna R, verificado por leitura de volta.
- D3 (alta) — Unicidade não comprovável: 7 de 12 linhas de 05/12 08h32 sem jk; a aba VAGAS tem as colunas de jk, CV, motivo e decisão (R:U) desde 2026-12-05, e as linhas 28–30 (pré-monitoramento) foram realinhadas em 2026-12-05 com o jk na coluna R; as 7 linhas sem jk seguem registradas como "sem jk capturado"; duplicata El Misti/V&D contada 2 vezes. Vagas únicas entre 25 e um valor menor, sem prova.
- D4 (baixa) — Aba EXECUÇÕES com versão "rascunho": CORRIGIDO em 2026-12-05 — versão nas 3 execuções corrigida para 1.0.0, verificado por leitura de volta.

Detalhes em `ANALISE/QUALIDADE_DOS_DADOS.md`.

## 10. O que não afirmar com estes números

- Nenhuma taxa de conversão (1 envio não sustenta taxa).
- Nenhuma previsão de volume de 80+ ou de resposta (sem série).
- Nenhuma economia de tempo (sem referência manual).
- Nenhuma causa para variação de volume entre checagens (sem período "antes" medido).
- Nenhuma taxa por CV, região, salário ou cargo (amostra de 1 envio).

## Privacidade

- Pode ir para o GitHub: cidade/região, e-mail, experiência Ternium, formação, foto, piso salarial.
- Não pode ir para o GitHub: nome completo, telefone, CPF, data de nascimento, endereço completo, currículos completos em PDF.
- Só incluir um item permitido quando necessário para a documentação; permitido não é obrigação de publicar. Campo não previsto = bloqueio até esclarecer.
- Nenhum item bloqueado foi incluído neste arquivo. Antes de tornar o repositório público, revisar arquivos e histórico de commits.

## Como atualizar

- Atualizar na consolidação diária da 001 (20h), somente quando houver mudança de número, etapa ou erro.
- Fonte canônica: ledger + planilha como registro de execução; GitHub como documentação; Notion como gestão; Drive como arquivo. Se divergir, o ledger vence.
- Cada atualização traz nova data de corte e registra a mudança no CHANGELOG.md.
- Análises públicas: todas as 5 (volume e funil, qualidade da pontuação, comparativo por período, comparativo por dimensão, erros e confiabilidade). Gráficos: todos, não importa por qual começa — com poucos dados, preferir tabela.
