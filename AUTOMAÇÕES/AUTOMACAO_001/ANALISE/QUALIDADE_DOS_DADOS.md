# Qualidade dos dados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Verificação feita em 2026-12-09, 21h01–21h03, nas fontes listadas abaixo
## Atualização: análise contínua de 2026-12-09, 21h01 (subagente de análise)

## Fontes verificadas

| Fonte | O que foi lido | Resultado |
|---|---|---|
| Ledger local `vagas-avaliadas.md` | 21 tabelas de checagem + 3 pré + 1 manual Infojobs | 126 linhas locais no corte = 125 pontuadas (9+5+12+17+1+2+3+3+0+0+1+0+9+5+7+5+1+30+3+3+6) + 1 manual sem nota; `pontuacao.py --check` exit 0 em 09/12 (Enviadas 2, Respostas 1, Entrevistas 0; 5 linhas sem jk no texto) |
| Ledger no GitHub (HEAD 76dbcae, análise de 08/12, sobre 2d55b606, sync de recuperação de 08/12 21h03) | 18 tabelas de checagem + 3 pré + 1 manual | 113 pontuadas (110 + 3 pré); consolidação de 09/12, 20h04 (122 em 21 checagens) sincronizada às 21h24 (commit b333a7b7, D23) |
| Planilha Muse_Registro_Operacional, aba VAGAS | A1:U136 | 135 linhas de dados (134 com nota + 1 manual Infojobs sem nota); inclui as 3 pré-monitoramento e a checagem pós-corte de 09/12, 20h32 (+9); distribuição 2/11/41/55/18/6/1; 3 pontuadas com "sem jk capturado" literal na coluna R (conferido em 09/12, 21h03 — ver D19); 2 ENVIADA (SILIMED Etapa 1/3; AGR RH) |
| Planilha, aba EXECUÇÕES | A1:H27 | 26 execuções (22 checagens até 09/12 20h32 + consolidações de 05/12, 06/12 e 08/12, 20h04 + recuperação de 08/12, 21h03); versão 1.0.0; linhas das consolidações de 07/12, 20h04 e de 09/12, 20h04 ausentes (ver D20) |
| Gmail | Busca por AGR RH/SILIMED/Sólides/entrevista/candidatura após 08/12, em 09/12, 21h03 | 1ª resposta de recrutador: AGR RH em 09/12, 15h03:55 ("Nova mensagem de AGR RH - Ajudante de Soldador"; corpo é só notificação do Indeed — conteúdo NÃO VERIFICÁVEL pelo e-mail); SILIMED sem resposta; alertas de 09/12 (18h23 HSJ, 18h44 Litografia Valença) processados na checagem de 20h32 |
| GitHub, AUTOMACAO_001 | README, FUNCIONAMENTO, IMPLEMENTAÇÃO, PROMPT, TESTES, LIMITAÇÕES, DASHBOARD, ANALISE, dados, scripts | DASHBOARD.md local regenerado para 09/12, 20h04 (122 nas checagens + 3 pré), sync ao GitHub pendente (D23); ANALISE/ atualizada nesta execução para o corte 09/12; TESTES.md segue congelado em 05/12, 08h32 (26 linhas, 3 checagens) — D8 |
| GitHub, CATÁLOGO / DASHBOARD / CHANGELOG | Arquivos na branch main | CATÁLOGO: 001 e 002; CHANGELOG: 0.4.0 em 5/12; DASHBOARD do repositório: 2 automações, v0.4.0; linha de issues lista #1, #4 e #5 abertas e #2 e #3 resolvidas (D10 resolvido em 05/12) |
| GitHub Issues | Lista de issues abertas e fechadas | Abertas: #1 (E1), #4 (jk), #5 (Flexpoli/Cladtek). Fechadas: #2 (E2), #3 (E3). Conferido em 09/12, 21h01 |
| Notion "Automações Muse: Central" + base Automações | Leitura direta em 09/12, 21h03 (página da 001 na base Automações) | Às 21h03 a página seguia no corte de 08/12, 21h03 (110/113, 0 respostas, última execução 2026-12-08) — a consolidação de 09/12 não a atualizou até a leitura. Atualizada NESTA execução para o corte de 09/12, 20h04 (125 pontuadas, 1ª resposta AGR RH), com leitura de volta OK (D24). Tarefa AGR RH segue na base pela triagem |
| Drive (pasta Automações Muse / 05_BACKUPS) | Busca por backups do ledger em 09/12, 21h03 | Backup de 08/12 localizado (08/12, 21h08, 119.543 bytes); backup de 09/12 enviado NESTA execução (`vagas-avaliadas-2026-12-09-2004.md`, corte da consolidação das 20h04) — D17 resolvido. Pasta MINHA VIDA não acessada |
| Agendamentos | indeed-vagas-triagem-6h, automacao01-consolidacao-diaria, indeed-validacao-revisao-1-semana, alugueis-atualizacao-semanal, central-monitoramento-refresh, subagente-analise-continua, auditoria-diaria-analise, auditores-modo-sombra | Ativos/configurados (conferidos em 09/12, 21h03, via cron.list); 22 checagens executadas até 09/12 20h32 (planilha) + consolidações diárias 20h04 |

## Inventário documentado vs verificado — Automação 001

| Item documentado | Estado | Evidência |
|---|---|---|
| Monitoramento a cada 6h | VERIFICADO | 22 checagens registradas na aba EXECUÇÕES até 09/12 20h32 (21 no ledger local do corte; 18 sincronizadas no GitHub) |
| Auto-candidatura só nota 80+, máx. 3/dia | VERIFICADO | 2 enviadas (SILIMED 83; AGR RH 81); nenhuma 80+ deixada de enviar até o corte |
| Candidatura SILIMED enviada 5/12 | VERIFICADO | Ledger + planilha + confirmação Sólides "Candidatura efetuada com sucesso!" + Etapa 1/3 na área do candidato + Gmail 09h36 |
| Candidatura AGR RH enviada 8/12 | VERIFICADO | Ledger + planilha + confirmação Indeed "Sua inscrição foi enviada" + Gmail 08/12, 16h34:50; aviso Telegram via Zapier confirmado no ledger (08/12, 19h35:56Z) |
| Resposta do recrutador AGR RH (09/12) | VERIFICADO (existência) / NÃO VERIFICÁVEL (conteúdo) | Gmail 09/12, 15h03:55 ("Nova mensagem de AGR RH - Ajudante de Soldador", verificado direto em 09/12, 21h03) + registro na consolidação de 09/12, 20h04 e na checagem de 20h32; corpo do e-mail é só notificação — teor, etapa e entrevista só na conta Indeed |
| Consolidação diária às 20h | VERIFICADO | Executada em 05/12 a 09/12 às 20h04; syncs GitHub a8081caf, 8d78f8cb, 02d766b, a45720f6, recuperação 2d55b606 (08/12, 21h03) e b333a7b7 (09/12, 21h24; D23) |
| Revisão de 1 semana em 12/12, 9h | CONFIGURADO | Agendamento runonce + evento na agenda |
| Dashboard por automação (DASHBOARD.md na pasta 001) | VERIFICADO | Gerado por script, regenerado para 09/12, 20h04 (122 nas checagens + 3 pré = 125 pontuadas) e sincronizado às 21h24 (commit b333a7b7) |
| GitHub Issues para erros | VERIFICADO | 5 issues criadas em 5/12 (#1–#5); 3 abertas, 2 resolvidas |
| Pasta ANALISE/ por automação | VERIFICADO (001 e 002) | 001: 6 arquivos atualizados nesta execução para o corte 09/12 (METODOLOGIA.md inalterada). 002: RESULTADOS.md re-verificado em 09/12 sem nova coleta — ver análise da 002 |
| Medição de tempo por etapa | PARCIAL | Durações aproximadas registradas nas checagens recentes na aba EXECUÇÕES; candidaturas medidas: SILIMED 32 min e AGR RH ≈118 min de navegador (2 casos) |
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
- Resolvido: a aba VAGAS tem hoje 135 linhas de dados (A1:U136), incluindo
  Savixx (55), Flexpoli (75) e Cladtek (51), com as colunas jk (R), CV (S),
  motivo (T) e decisão (U) preenchidas. Verificado por leitura da planilha
  nesta execução (09/12, 21h03).

### D3 — Unicidade (ATUALIZADO, impacto médio)
- No ledger local (125 pontuadas, corte 09/12, 20h04): 5 linhas como
  "sem jk capturado" no texto, todas da checagem de 05/12, 08h32 (script
  `pontuacao.py --check`, 09/12). A planilha mostra 3 pontuadas sem jk — ver D19.
- Uma duplicata de anúncio foi contada 2 vezes: El Misti Hostels e V&D
  Serviços (mesma descrição, empresas diferentes no anúncio, notas 60).
  O ledger sinaliza a duplicata, mas as duas linhas entram na contagem.
- Conclusão: afirmar "125 linhas pontuadas" é VERIFICADO. Afirmar "125 vagas
  únicas" é FALSO (são 124 por descrição, descontando a duplicata).
  Afirmar unicidade por jk é NÃO VERIFICÁVEL (5 linhas sem jk no texto
  do ledger). Issue #4 segue aberta.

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
- Ação: na próxima consolidação (10/12, 20h04), acrescentar ao TESTES.md
  as checagens posteriores a 05/12, 08h32 e as releituras de
  Flexpoli/Cladtek, e só então fechar a #5. Conferido em 09/12, 21h03:
  TESTES.md segue congelado (mtime de 05/12; as consolidações de 08/12 e
  de 09/12 não o atualizaram).

### D9 — Funil e distribuição do dashboard cobrem só as linhas das checagens (PENDENTE, impacto baixo; dashboard local de 09/12 declara a população de 122 + 3 pré)
- O `DASHBOARD.md` gerado apresenta funil e distribuição para as 122 linhas
  das 21 checagens (2/9/37/49/18/6/1). As 3 linhas pré-monitoramento
  (Flexpoli 75, Savixx ~55, Cladtek 51) ficam fora do funil, com a
  população declarada no cabeçalho do dashboard.
- Ação: registrar o escopo (checagens vs pré-monitoramento) ou incluir
  as 3 linhas numa próxima regeneração. Nesta execução, o RESULTADOS.md
  apresenta as duas distribuições (125 e 122 linhas).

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

### D17 — Backup do ledger no Drive (RESOLVIDO nesta execução, 09/12)
- Backup de 08/12 localizado em 09/12, 21h03 (08/12, 21h08, 119.543 bytes,
  pasta 05_BACKUPS) — a recuperação de 08/12, 21h03 o enviou. O backup de
  09/12 não existia às 21h03; enviado NESTA execução
  (`vagas-avaliadas-2026-12-09-2004.md`, ledger do corte das 20h04, na
  pasta 05_BACKUPS, verificado pelo retorno da API). Nada foi perdido em
  nenhum momento (ledger local, planilha e GitHub).
- Ação: manter o backup no checklist da consolidação diária.

### D18 — Seção da checagem de 07/12, 20h32 ainda não está no GitHub (RESOLVIDO em 08/12, 20h04)
- Sincronizada no commit a45720f6 (ledger com 80 avaliadas em 17
  checagens + 3 pré = 83 pontuadas, ESPERADO e dashboard atualizados).

### D19 — jk: planilha (3 sem jk) × ledger (5 sem jk no texto) (PENDENTE, impacto baixo)
- Leitura direta da aba VAGAS em 09/12, 21h03: 3 pontuadas com "sem jk
  capturado" literal na coluna R (Especialista de Qualidade — Guerbet,
  53; Projetista de Elétrica e Instrumentação — Radix, 59;
  Especialista de Engenharia Elétrica — Brava Energia, 37). O script
  `pontuacao.py --check` no ledger local reporta 5 linhas sem jk no
  texto: as 3 acima mais Atento Brasil (71) e Ajudante Geral/Cordovil
  (79), cujos jks foram recuperados na planilha em 07/12, 08h32, mas
  não atualizados nas linhas do ledger. A consolidação de 09/12, 20h04
  registrou 3 pontuadas sem jk + 1 manual — a divergência é de texto do
  ledger, não de contagem de linhas.
- Conclusão: unicidade por jk segue NÃO VERIFICÁVEL; reconciliar o
  texto das 2 linhas do ledger na consolidação de 10/12, 20h04.
  Nenhum jk foi inventado nesta execução.

### D20 — Linhas das consolidações de 07/12 e de 09/12 ausentes na aba EXECUÇÕES (PENDENTE, impacto baixo)
- A aba EXECUÇÕES tem 26 registros em 09/12, 21h03 (22 checagens até
  09/12 20h32 + consolidações de 05/12, 06/12 e 08/12, 20h04 +
  recuperação de 08/12, 21h03). A consolidação de 07/12, 20h04
  sincronizou o GitHub (commit 02d766b) e a de 09/12, 20h04 executou
  (ledger local e dashboard regenerados), mas as duas linhas seguem não
  localizadas na aba nesta leitura.
- Ação: registrar/verificar na consolidação de 10/12, 20h04.

### D15 — População: 125 pontuadas × 126 linhas no corte (134 × 135 na planilha pós-corte) (ESCLARECIDO)
- O ledger local no corte de 09/12, 20h04 tem 126 linhas de dados: 125
  pontuadas com nota + 1 registro manual Infojobs (Pro Master, 06/12)
  sem nota, descartado por decisão do responsável e fora do escopo
  Indeed. Planilha pós-corte de 09/12, 20h32: 134 pontuadas + 1 manual
  = 135 linhas.
- Toda contagem de notas do corte usa 125 como denominador de pontuadas
  (134 na planilha pós-corte). A linha manual não entra em distribuição,
  funil ou taxas.

### D21 — Seção da checagem de 08/12, 20h32 ainda não está no GitHub (RESOLVIDO em 08/12, 21h03)
- Sincronizada na recuperação de 08/12, 21h03 (commit 2d55b606, ledger
  com 110 avaliadas em 18 checagens) e incluída no corte de 09/12
  (122 em 21 checagens no ledger local).

### D22 — Checagem de 09/12, 20h32 só na planilha (PENDENTE, impacto baixo, lag esperado)
- A checagem de 09/12, 20h32 (+9 pontuadas: 1 em 70–79 — Soldador
  Temporário AGR RH, Cordovil, 73, só registrar; 8 descartadas; nenhuma
  candidatura; resposta da AGR RH de 15h03:55 registrada) está nas abas
  VAGAS (linhas 128–136) e EXECUÇÕES (A01-20261209-2032) da planilha,
  verificada em 09/12, 21h03, mas ainda não no ledger local (que parou
  na consolidação das 20h04) nem no GitHub.
- Ação: sincronizar na consolidação de 10/12, 20h04, com ESPERADO
  atualizado (125 → 134 pontuadas).

### D23 — Sync da consolidação de 09/12 ao GitHub (RESOLVIDO em 09/12, 21h24, após a leitura das 21h03)
- Às 21h03, o GitHub seguia no HEAD 76dbcae (análise de 08/12; ledger
  até a recuperação de 08/12, 21h03, 110 em 18 checagens), enquanto o
  ledger local e o dashboard local já estavam no corte de 09/12, 20h04
  (122 em 21 checagens). O sync da consolidação de 09/12 pousou às
  21h24 (commit b333a7b7: ledger 122 em 21 checagens, ESPERADO e
  dashboard), durante a espera de aprovação do push desta análise —
  que falhou uma vez por não-fast-forward e foi refeito sobre o novo
  HEAD. Lag de horário, sem perda.

### D24 — Notion da 001 no corte de 08/12, sem a 1ª resposta (RESOLVIDO nesta execução, 09/12)
- Às 21h03 de 09/12, a página da 001 na base Automações do Notion seguia
  com os números de 08/12, 21h03 (110/113, 0 respostas, última execução
  2026-12-08): a consolidação de 09/12, 20h04 não a atualizou até a
  leitura, embora a resposta da AGR RH (09/12, 15h03:55) seja mudança
  de incidente/status pela regra dos três destinos.
- Resolvido nesta execução: resumo operacional e propriedade "Última
  execução" (2026-12-09) atualizados para o corte de 09/12, 20h04, com
  a 1ª resposta registrada sem afirmar conteúdo/etapa; verificado por
  leitura de volta do Notion.

## Dimensões de qualidade (resumo)

| Dimensão | Avaliação | Nota |
|---|---|---|
| Completude | Ledger e planilha completos para as 21 checagens do corte e as 3 pré (+9 pós-corte só na planilha); ressalvas de cobertura registradas nas checagens de 09/12 | Boa, com pendência |
| Unicidade | Dedup por jk onde há jk; 5 linhas sem jk no texto do ledger, 3 na planilha (D19); 1 duplicata contada 2 vezes (El Misti/V&D) | Parcial |
| Validade | Notas conferem entre ledger e planilha; 3 pares preliminar × final; TESTES.md desatualizado (D8) | Boa, com pendência |
| Consistência | Ledger local = planilha no corte (126 linhas); planilha +9 pós-corte (D22); GitHub = 126 linhas no corte de 09/12 após sync das 21h24 (D23 resolvido); Notion atualizada por esta análise para 09/12 (D24) | Parcial |
| Atualidade | Última checagem 09/12 20h32 (planilha); Gmail verificado 09/12, 21h03 com a 1ª resposta (AGR RH); GitHub sincronizado até 09/12, 20h04 (sync às 21h24) | Boa |
| Rastreabilidade | jk e links nas linhas com jk; 3 linhas sem identificador em ambas as fontes | Parcial |
| Cobertura | Lacuna das 08h32 resolvida em 14h32 (84 cartões); em 09/12, cabeçalhos sem número visível nos 13 termos e só a 1ª página coletada (ressalva registrada); total de buscas por checagem não registrado | Não mensurável em percentual |

## O que é NÃO VERIFICÁVEL hoje

- Unicidade por jk (ver D3).
- Cobertura em percentual (denominador total de buscas não registrado).
- Tempo economizado (sem referência manual).
- Qualquer taxa de conversão ou previsão (amostra de 2 envios).
- Causa de qualquer mudança de volume (não há período "antes" medido).
- Conteúdo, etapa e eventual convite da mensagem da AGR RH de 09/12, 15h03:55
  (o e-mail é só notificação do Indeed; teor só na conta Indeed).
- Entrevista e contratação (pendentes, não zero); resposta da SILIMED
  (pendente, não zero).
