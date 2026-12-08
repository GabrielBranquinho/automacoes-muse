# Qualidade dos dados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Verificação feita em 2026-12-07, 21h01–21h03, nas fontes listadas abaixo
## Atualização: análise contínua de 2026-12-07, 21h01 (subagente de análise)

## Fontes verificadas

| Fonte | O que foi lido | Resultado |
|---|---|---|
| Ledger local `vagas-avaliadas.md` | 14 tabelas de checagem + 3 pré + 1 manual Infojobs | 71 linhas locais = 70 pontuadas (9+5+12+17+1+2+3+3+0+0+1+0+9+5) + 1 manual sem nota; checagem de 07/12 20h32 incluída (+5 descartadas) |
| Ledger no GitHub (HEAD 02d766b, sync 07/12 20h04) | 13 tabelas de checagem + 3 pré + 1 manual | 65 pontuadas (62 + 3 pré); seção da checagem de 07/12 20h32 ainda não sincronizada (D18, lag esperado, +5) |
| Planilha Muse_Registro_Operacional, aba VAGAS | A1:U72 | 71 linhas de dados (70 pontuadas + 1 manual Infojobs sem nota); inclui as 3 pré-monitoramento; 3 pontuadas sem jk na coluna R (conferido em 07/12, 21h03 — ver D19) |
| Planilha, aba EXECUÇÕES | A1:H17 | 16 execuções (14 checagens até 07/12 20h32 + 2 consolidações 20h04 de 05/12 e 06/12); versão 1.0.0 em todas; linha da consolidação de 07/12, 20h04 não localizada até 21h03 (ver D20) |
| Gmail | Busca por SILIMED/Sólides/entrevista em 07/12, 21h02 | Nenhuma resposta de recrutador; último e-mail relevante é a confirmação da Sólides de 05/12, 09h36; alertas Indeed de 07/12 (03h05 e 18h42) já processados nas checagens |
| GitHub, AUTOMACAO_001 | README, FUNCIONAMENTO, IMPLEMENTAÇÃO, PROMPT, TESTES, LIMITAÇÕES, DASHBOARD, ANALISE, dados, scripts | DASHBOARD.md atualizado para 07/12, 20h04 (62 nas checagens + 3 pré); ANALISE/ atualizada nesta execução para o corte 07/12; TESTES.md segue congelado em 05/12, 08h32 (26 linhas, 3 checagens) — D8 |
| GitHub, CATÁLOGO / DASHBOARD / CHANGELOG | Arquivos na branch main | CATÁLOGO: 001 e 002; CHANGELOG: 0.4.0 em 5/12; DASHBOARD do repositório: 2 automações, v0.4.0; linha de issues lista #1, #4 e #5 abertas e #2 e #3 resolvidas (D10 resolvido em 05/12) |
| GitHub Issues | Lista de issues abertas e fechadas | Abertas: #1 (E1), #4 (jk), #5 (Flexpoli/Cladtek). Fechadas: #2 (E2), #3 (E3) |
| Notion "Automações Muse: Central" + base Automações | Leitura direta em 07/12, 21h03 (página Central e linhas da base Automações) | 001 e 002 "Implementada" v1.0.0; 001 última execução 2026-12-06, 002 em 2026-12-05. Nenhuma tarefa/decisão/incidente novo em 07/12 (checagens sem 80+, sem mudança de etapa) — Notion não atualizado nesta execução, pela regra dos três destinos |
| Drive (pasta Automações Muse) | Busca por backups do ledger em 07/12, 21h02 | Último backup: 06/12, 20h18 (50.933 bytes); nenhum backup de 07/12 localizado — D17. Pasta MINHA VIDA não acessada |
| Agendamentos | indeed-vagas-triagem-6h, automacao01-consolidacao-diaria, indeed-validacao-revisao-1-semana, alugueis-atualizacao-semanal, central-monitoramento-refresh, subagente-analise-continua, auditoria-diaria-analise, auditores-modo-sombra | Ativos/configurados (conferidos em 07/12, 21h02); 14 checagens executadas até 07/12 20h32 + consolidações diárias 20h04 |

## Inventário documentado vs verificado — Automação 001

| Item documentado | Estado | Evidência |
|---|---|---|
| Monitoramento a cada 6h | VERIFICADO | 14 checagens registradas na aba EXECUÇÕES até 07/12 20h32 |
| Auto-candidatura só nota 80+, máx. 3/dia | VERIFICADO | 1 enviada (SILIMED, 83); nenhuma 80+ deixada de enviar |
| Candidatura SILIMED enviada 5/12 | VERIFICADO | Ledger + planilha + confirmação Sólides "Candidatura efetuada com sucesso!" + Etapa 1/3 na área do candidato + Gmail 09h36 |
| Consolidação diária às 20h | VERIFICADO | Executada em 05/12, 06/12 e 07/12 às 20h04; syncs GitHub a8081caf, 8d78f8cb e 02d766b (07/12, 20h04) |
| Revisão de 1 semana em 12/12, 9h | CONFIGURADO | Agendamento runonce + evento na agenda |
| Dashboard por automação (DASHBOARD.md na pasta 001) | VERIFICADO | Existe no GitHub, gerado por script, atualizado para 07/12, 20h04 (62 nas checagens + 3 pré = 65 pontuadas) |
| GitHub Issues para erros | VERIFICADO | 5 issues criadas em 5/12 (#1–#5); 3 abertas, 2 resolvidas |
| Pasta ANALISE/ por automação | VERIFICADO (001 e 002) | 001: 6 arquivos atualizados nesta execução para o corte 07/12 (METODOLOGIA.md inalterada). 002: 5 arquivos, re-verificados sem nova coleta — ver análise da 002 |
| Medição de tempo por etapa | PARCIAL | Durações aproximadas só nas 3 primeiras checagens; demais sem duração registrada; candidatura SILIMED 32 min (1 caso) |
| OpenTelemetry / SLO formal | PROPOSTO | Arquitetura do Perplexity, não verificada nos conectores |

## Mapa de divergências

### D1 — Notion desatualizado sobre a SILIMED (RESOLVIDO em 5/12, 20h04)
- Em 11h15, a tarefa "Candidatar SILIMED" no Notion dizia "não enviada"
  ("A fazer"), enquanto ledger e GitHub já registravam o envio de 09h37.
- Resolvido na consolidação diária de 5/12 às 20h04: linha da 001 atualizada
  para os números de 20h04 (44 avaliadas, 8 entre 70-79); tarefa SILIMED
  correta (enviada, Etapa 1/3). Fonte: registro da consolidação em
  ~/memory/2026-12-05.md. Releitura direta do Notion não feita nesta
  execução; a auditoria diária pode reconfirmar.

### D2 — Pré-monitoramento só existe no ledger (RESOLVIDO em 5/12)
- Em 11h15, a aba VAGAS tinha 26 linhas e não incluía as 3 pré-monitoramento.
- Resolvido: a aba VAGAS tem hoje 71 linhas de dados (A1:U72), incluindo
  Savixx (55), Flexpoli (75) e Cladtek (51), com as colunas jk (R), CV (S),
  motivo (T) e decisão (U) preenchidas. Verificado por leitura da planilha
  nesta execução (07/12, 21h03).

### D3 — Unicidade (ATUALIZADO, impacto médio)
- No ledger do GitHub (65 pontuadas, corte 07/12, 20h04): 5 linhas como
  "sem jk capturado", todas da checagem de 05/12, 08h32 (os 2 jks da
  checagem de 05/12, 20h32 foram sincronizados em 06/12). A planilha
  mostra 3 pontuadas sem jk — ver D19.
- Uma duplicata de anúncio foi contada 2 vezes: El Misti Hostels e V&D
  Serviços (mesma descrição, empresas diferentes no anúncio, notas 60).
  O ledger sinaliza a duplicata, mas as duas linhas entram na contagem.
- Conclusão: afirmar "65 linhas pontuadas" é VERIFICADO. Afirmar "65 vagas
  únicas" é FALSO (são 64 por descrição, descontando a duplicata).
  Afirmar unicidade por jk é NÃO VERIFICÁVEL (5 linhas sem jk no
  ledger/GitHub). Issue #4 segue aberta.

### D4 — Versão "rascunho" na aba EXECUÇÕES (RESOLVIDO em 5/12)
- Em 11h15, a aba EXECUÇÕES marcava "rascunho" na coluna de versão.
- Resolvido: as 7 execuções registradas mostram versão 1.0.0. Verificado
  por leitura da planilha nesta execução.

### D5 — "Sem Google Agenda" no GitHub (VERIFICADO, sem divergência)
- LIMITAÇÕES.md diz que a automação não usa agenda. A data da revisão de 12/12
  está na agenda como evento, mas a triagem em si não depende de agenda.
- Não é divergência; registrado aqui para evitar leitura errada.

### D6 — Pasta ANALISE/ congelada em 11h15 (RESOLVIDO nesta execução, 21h01)
- Até 21h01, os 7 arquivos de `ANALISE/` estavam na data de corte de 11h15
  (26 linhas, 3 checagens), enquanto ledger, planilha e dashboard estavam em
  47 linhas (20h04). A consolidação de 20h04 atualizou o dashboard, mas não
  a pasta ANALISE/.
- Resolvido nesta execução: os 7 arquivos passam para a data de corte de
  20h04 (47 linhas), com seção "Após a data de corte" registrando a checagem
  de 20h32 (49 linhas, VERIFICADO no ledger local e na planilha).

### D7 — Ledger e dashboard no GitHub atrás do ledger local e da planilha (RESOLVIDO em 06/12, 20h04; ver D14 para o novo lag)
- GitHub (HEAD a8081caf): 47 linhas, 7 sem jk. Ledger local e planilha: 49
  linhas (checagem de 20h32, +2 descartadas), 5 sem jk.
- Causa: a sincronização com o GitHub acontece na consolidação diária
  (20h04); a checagem de 20h32 rodou depois do sync.
- Ação: na próxima consolidação (2026-12-06, 20h04), sincronizar o ledger e
  atualizar o ESPERADO (47 → 49; sem jk 7 → 5), regenerar o dashboard e
  enviar tudo no mesmo commit, pela regra ESPERADO/template/dashboard
  sempre juntos. Não é erro — é lag de cadência, registrado para não virar
  divergência silenciosa.

### D8 — TESTES.md congelado em 08h32 (PENDENTE, impacto médio)
- O `TESTES.md` no GitHub está na data de corte de 08h32: 26 avaliadas, 3
  checagens, Flexpoli e Cladtek listados como "sem leitura completa" e em
  "Pendente de teste".
- As releituras foram concluídas em 05/12 às 14h35 (Flexpoli 74 → 75,
  Cladtek 68 → 51) e estão no ledger e na planilha, mas não no TESTES.md.
- Consequência: a Issue #5 não pode ser fechada — o aceite dela exige o
  registro da nota final no ledger, na planilha e no TESTES.md. Dois dos
  três estão feitos; falta o TESTES.md.
- Ação: na próxima consolidação, acrescentar ao TESTES.md as checagens de
  14h32, 18h37 e 20h32 e as releituras de Flexpoli/Cladtek, e só então
  fechar a #5.

### D9 — Funil e distribuição do dashboard cobrem só as linhas das checagens (PENDENTE, impacto baixo; dashboard de 07/12 declara a população de 62 + 3 pré)
- O `DASHBOARD.md` gerado apresenta funil e distribuição para as 62 linhas
  das 13 checagens (1/8/20/18/11/3/1). As 3 linhas pré-monitoramento
  (Flexpoli 75, Savixx ~55, Cladtek 51) ficam fora do funil, com a
  população declarada no cabeçalho do dashboard.
- Ação: registrar o escopo (checagens vs pré-monitoramento) ou incluir
  as 3 linhas numa próxima regeneração. Nesta execução, o RESULTADOS.md
  apresenta as duas distribuições (65 e 62 linhas).

### D10 — DASHBOARD.md do repositório omite as Issues #4 e #5 (RESOLVIDO nesta execução, 21h01)
- A linha de issues do `DASHBOARD.md` raiz dizia apenas "E1 cobertura
  incompleta aberta; E2 e E3 resolvidas", omitindo as Issues #4 (capturar
  jk) e #5 (Flexpoli/Cladtek), abertas desde 5/12 às 15h34.
- Corrigido nesta execução para listar #1, #4 e #5 abertas e #2 e #3
  resolvidas.

### D11 — Histórico do GitHub (RESOLVIDO POR DECISÃO em 5/12, 21h28)
- Decisão do responsável: manter o histórico como está; a reescrita não
  será feita. A linha P0 correspondente em LIMITACOES_ANALITICAS.md foi
  corrigida nesta execução. A regra continua valendo para conteúdo novo.

### D12 — Ledger × planilha nos jks da checagem de 05/12, 20h32 (RESOLVIDO em 06/12, 20h04)
- Na consolidação de 06/12, 20h04, as linhas 17–18 da aba VAGAS receberam
  jk/link e as colunas K–R das linhas 51–56 foram corrigidas (verificado
  por leitura de volta na aba EXECUÇÕES). Conferido em 06/12, 21h03:
  planilha e ledger têm as mesmas 5 linhas sem jk.

### D13 — Backup do ledger no Drive (RESOLVIDO para o corte de 06/12, 20h04)
- Backup de 06/12 atualizado em 06/12, 20h18 (horário local), mesmo
  tamanho do ledger sincronizado no GitHub. A checagem de 06/12, 20h32
  entra no próximo backup (lag esperado, ver D14).

### D14 — Seção da checagem de 06/12, 20h32 ainda não está no GitHub (RESOLVIDO em 07/12, 20h04)
- Sincronizada no commit 02d766b (ledger com 62 avaliadas em 13
  checagens + 3 pré = 65 pontuadas, ESPERADO e dashboard atualizados).

### D17 — Backup do ledger de 07/12 no Drive não localizado (PENDENTE, impacto baixo)
- Drive: último backup do ledger em 06/12, 20h18 (50.933 bytes, corte
  06/12). Nenhum arquivo de backup de 07/12 localizado na busca de
  07/12, 21h02, embora a consolidação de 07/12, 20h04 tenha sincronizado
  o GitHub. Nada foi perdido (ledger atual existe localmente, na
  planilha e no GitHub).
- Ação: incluir o backup no Drive no checklist da consolidação diária;
  sincronizar na consolidação de 08/12, 20h04.

### D18 — Seção da checagem de 07/12, 20h32 ainda não está no GitHub (PENDENTE, impacto baixo, lag esperado)
- GitHub (HEAD 02d766b): ledger até a checagem de 07/12, 14h32.
  Ledger local e planilha incluem a checagem de 07/12, 20h32
  (+5 pontuadas descartadas; total local 70 pontuadas + 1 manual).
- Ação: sincronizar na consolidação de 08/12, 20h04, com ESPERADO
  atualizado (65 → 70 pontuadas).

### D19 — jk: planilha (3 sem jk) × ledger/GitHub (5 sem jk) (PENDENTE, impacto baixo)
- Leitura direta da aba VAGAS em 07/12, 21h03: 3 pontuadas com "sem jk
  capturado" na coluna R (Especialista de Qualidade 53; Projetista de
  Elétrica e Instrumentação 59; Especialista de Engenharia Elétrica
  37). O script `pontuacao.py --check` no ledger do GitHub reporta 5
  linhas sem jk. Em 06/12 as duas fontes tinham 5.
- Conclusão: unicidade por jk segue NÃO VERIFICÁVEL; divergência de jk
  em 2 linhas a reconciliar na consolidação de 08/12, 20h04. Nenhum jk
  foi inventado nesta execução.

### D20 — Linha da consolidação de 07/12, 20h04 ausente na aba EXECUÇÕES (PENDENTE, impacto baixo)
- A aba EXECUÇÕES tem 16 registros até 07/12, 21h03 (14 checagens + as
  consolidações de 05/12 e 06/12, 20h04). A consolidação de 07/12, 20h04
  sincronizou o GitHub (commit 02d766b), mas sua linha não foi
  localizada na aba nesta leitura.
- Ação: registrar/verificar na consolidação de 08/12, 20h04.

### D15 — População: 65 pontuadas × 66 linhas no GitHub (70 × 71 local) (ESCLARECIDO)
- O ledger do GitHub tem 66 linhas de dados: 65 pontuadas com nota + 1
  registro manual Infojobs (Pro Master, 06/12) sem nota, descartado por
  decisão do responsável e fora do escopo Indeed. Ledger local e
  planilha: 70 pontuadas + 1 manual = 71 linhas (pós-corte de 07/12).
- Toda contagem de notas do corte usa 65 como denominador de pontuadas
  (70 no local pós-corte). A linha manual não entra em distribuição,
  funil ou taxas.

## Dimensões de qualidade (resumo)

| Dimensão | Avaliação | Nota |
|---|---|---|
| Completude | Ledger e planilha completos para as 14 checagens e as 3 pré; ressalvas de cobertura registradas nas checagens recentes | Boa, com pendência |
| Unicidade | Dedup por jk onde há jk; 5 linhas sem jk no ledger/GitHub, 3 na planilha (D19); 1 duplicata contada 2 vezes (El Misti/V&D) | Parcial |
| Validade | Notas conferem entre ledger e planilha; 3 pares preliminar × final; TESTES.md desatualizado (D8) | Boa, com pendência |
| Consistência | Ledger local = planilha (71 linhas); GitHub = 66 (D18, lag esperado); Notion sem mudança em 07/12 (regra dos três destinos) | Parcial |
| Atualidade | Última checagem 07/12 20h32; Gmail verificado 21h02 sem resposta; GitHub sincronizado até 07/12, 20h04 | Boa |
| Rastreabilidade | jk e links nas linhas com jk; 5 linhas sem identificador | Parcial |
| Cobertura | Lacuna das 08h32 resolvida em 14h32 (84 cartões); ressalva na 20h32 (soldador); total de buscas por checagem não registrado | Não mensurável em percentual |

## O que é NÃO VERIFICÁVEL hoje

- Unicidade por jk (ver D3).
- Cobertura em percentual (denominador total de buscas não registrado).
- Tempo economizado (sem referência manual).
- Qualquer taxa de conversão ou previsão (amostra de 1 envio).
- Causa de qualquer mudança de volume (não há período "antes" medido).
- Resposta do recrutador, entrevista e contratação (pendentes, não zero).
