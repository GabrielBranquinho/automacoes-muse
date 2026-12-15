# Qualidade dos dados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Verificação feita em 2026-12-10, 21h01–21h05, nas fontes listadas abaixo
## Atualização: análise contínua de 2026-12-10, 21h01 (subagente de análise)

## Fontes verificadas

| Fonte | O que foi lido | Resultado |
|---|---|---|
| Ledger local `vagas-avaliadas.md` | 26 tabelas de checagem + 3 pré + 1 manual Infojobs | 168 linhas no ledger operacional local = 167 pontuadas (25 checagens do corte: 9+5+12+17+1+2+3+3+0+0+1+0+9+5+7+5+1+30+3+3+6+9+10+3+8=152, +9 da checagem de 09/12, 20h32 já incluída no corte, +3 pré, +12 pós-corte de 10/12, 20h32) + 1 manual sem nota; clone local de trabalho segue no corte de 09/12 (122 nas checagens) com ESPERADO congelado — `pontuacao.py --check` exit 0 nesse corte (Enviadas 2, Respostas 1, Entrevistas 0) e diverge do corte de 10/12 até a revisão de 12/12 (D25) |
| Ledger no GitHub (HEAD 957b3e3e, 10/12, 15h31 -03; commits da Fase D de 10/12 em outros arquivos) | 21 tabelas de checagem + 3 pré + 1 manual (corte de 09/12, 20h04) | 125 pontuadas (122 + 3 pré); sync da consolidação de 10/12 SEGURADO pelo baseline congelado (D25) — GitHub defasado do ledger local por decisão, não por perda |
| Planilha Muse_Registro_Operacional, aba VAGAS | A1:U169 | 168 linhas de dados (167 com nota + 1 manual Infojobs sem nota); inclui as 3 pré-monitoramento e a checagem pós-corte de 10/12, 20h32 (+12); distribuição 2/13/44/70/28/9/1; 3 pontuadas com "sem jk capturado" literal na coluna R (Guerbet, Radix, Brava Energia) e 8 da checagem de 10/12, 14h32 com a coluna R vazia (ver D19); 2 ENVIADA (SILIMED Etapa 1/3; AGR RH) |
| Planilha, aba EXECUÇÕES | A1:H33 | 32 execuções (checagens até 10/12, 20h32 + consolidações de 05/12, 06/12, 08/12, 09/12 e 10/12, 20h04 + recuperação de 08/12, 21h03), versão 1.0.0; linha da consolidação de 07/12, 20h04 segue ausente (ver D20, parcial) |
| Gmail | Busca por AGR RH/SILIMED/Sólides/entrevista/candidatura após 08/12, em 10/12, 21h03 | AGR RH: 2 mensagens de recrutador (09/12, 15h03:55 e 10/12, 09h01:11; corpos só com notificação do Indeed — conteúdo/etapa NÃO VERIFICÁVEIS); SILIMED sem resposta após a confirmação de 05/12; busca por "entrevista" desde 08/12 retornou só a confirmação de inscrição AGR RH (nenhum convite no Gmail) |
| GitHub, AUTOMACAO_001 | README, FUNCIONAMENTO, IMPLEMENTAÇÃO, PROMPT, TESTES, LIMITAÇÕES, DASHBOARD, ANALISE, dados, scripts | DASHBOARD.md no GitHub segue no corte de 09/12, 20h04 (122 nas checagens + 3 pré) porque o sync do ledger está segurando (D25); TESTES.md recebeu a seção Fase D em 10/12 (testes unittest, ESPERADO hardcoded), mas as tabelas operacionais seguem em 05/12, 08h32 (D8); ANALISE/ atualizada nesta execução para o corte 10/12 |
| GitHub, CATÁLOGO / DASHBOARD / CHANGELOG | Arquivos na branch main | CATÁLOGO: 001 e 002; CHANGELOG: 0.4.0 em 5/12; DASHBOARD do repositório: 2 automações, v0.4.0; linha de issues lista #1, #4 e #5 abertas e #2 e #3 resolvidas (D10 resolvido em 05/12) |
| GitHub Issues | Lista de issues abertas e fechadas | Abertas: #1 (E1), #4 (jk), #5 (Flexpoli/Cladtek). Fechadas: #2 (E2), #3 (E3). Conferido em 10/12, 21h01 — sem mudança |
| Notion "Automações Muse: Central" + base Automações | Leitura direta em 10/12, 21h03 (página da 001 na base Automações) | Às 21h03 a página seguia no corte de 09/12, 20h04 (125 pontuadas, 1 resposta, última execução 2026-12-09); ATUALIZADA nesta execução para o corte de 10/12, 20h04 (155 pontuadas no corte, 167 pós-corte na planilha, 2ª mensagem AGR RH e entrevista informada com resultado pendente; última execução 2026-12-10), verificado por leitura de volta |
| Drive (pasta Automações Muse / 05_BACKUPS) | Busca por backups do ledger em 10/12, 21h04 | Último backup anterior: 09/12, 21h03 (148.821 bytes); backup de 10/12 enviado NESTA execução (`vagas-avaliadas-2026-12-10-2004.md`, ledger do corte das 20h04, 198.991 bytes, verificado por leitura de volta). Pasta MINHA VIDA não acessada |
| Agendamentos | indeed-vagas-triagem-6h, automacao01-consolidacao-diaria, indeed-validacao-revisao-1-semana, alugueis-atualizacao-semanal, central-monitoramento-refresh, subagente-analise-continua, auditoria-diaria-analise, auditores-modo-sombra | Ativos/configurados (conferidos em 09/12, 21h03, via cron.list); 22 checagens executadas até 09/12 20h32 (planilha) + consolidações diárias 20h04 |

## Inventário documentado vs verificado — Automação 001

| Item documentado | Estado | Evidência |
|---|---|---|
| Monitoramento a cada 6h | VERIFICADO | 26 checagens no ledger operacional local até 10/12, 20h32 (25 no corte de 10/12, 20h04; 21 sincronizadas no GitHub pelo baseline congelado) |
| Auto-candidatura só nota 80+, máx. 3/dia | VERIFICADO | 2 enviadas (SILIMED 83; AGR RH 81); nenhuma 80+ deixada de enviar até o corte |
| Candidatura SILIMED enviada 5/12 | VERIFICADO | Ledger + planilha + confirmação Sólides "Candidatura efetuada com sucesso!" + Etapa 1/3 na área do candidato + Gmail 09h36 |
| Candidatura AGR RH enviada 8/12 | VERIFICADO | Ledger + planilha + confirmação Indeed "Sua inscrição foi enviada" + Gmail 08/12, 16h34:50; aviso Telegram via Zapier confirmado no ledger (08/12, 19h35:56Z) |
| Resposta do recrutador AGR RH (09/12 e 10/12) | VERIFICADO (existência) / NÃO VERIFICÁVEL (conteúdo) | Gmail 09/12, 15h03:55 e 10/12, 09h01:11 ("Nova mensagem de AGR RH - Ajudante de Soldador", verificado direto em 10/12, 21h03) + registros nas consolidações de 09/12 e 10/12 |
| Consolidação diária às 20h | VERIFICADO | Executada em 05/12 a 10/12 às 20h04; syncs GitHub a8081caf, 8d78f8cb, 02d766b, a45720f6, recuperação 2d55b606 (08/12, 21h03) e b333a7b7 (09/12, 21h24; D23); consolidação de 10/12 com sync segurando pelo baseline congelado (D25) |
| Revisão de 1 semana em 12/12, 9h | CONFIGURADO | Agendamento runonce + evento na agenda |
| Dashboard por automação (DASHBOARD.md na pasta 001) | VERIFICADO | Gerado por script; no GitHub segue no corte de 09/12, 20h04 (122 nas checagens + 3 pré = 125 pontuadas) porque o sync está segurando (D25); template local corrigido (célula "Vagas únicas") aguarda a revisão de 12/12 |
| GitHub Issues para erros | VERIFICADO | 5 issues criadas em 5/12 (#1–#5); 3 abertas, 2 resolvidas |
| Pasta ANALISE/ por automação | VERIFICADO (001 e 002) | 001: 6 arquivos atualizados nesta execução para o corte 10/12 (METODOLOGIA.md inalterada). 002: RESULTADOS.md re-verificado em 10/12 sem nova coleta — ver análise da 002 |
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
- Resolvido: a aba VAGAS tem hoje 168 linhas de dados (A1:U169), incluindo
  Savixx (55), Flexpoli (75) e Cladtek (51), com as colunas jk (R), CV (S),
  motivo (T) e decisão (U) preenchidas. Verificado por leitura da planilha
  nesta execução (10/12, 21h03).

### D3 — Unicidade (ATUALIZADO, impacto médio)
- No ledger local (155 pontuadas, corte 10/12, 20h04): 5 linhas como
  "sem jk capturado" no texto, todas da checagem de 05/12, 08h32 (script
  `pontuacao.py --check`). A planilha mostra 3 pontuadas sem jk literais
  (+8 colunas R vazias de 10/12, 14h32) — ver D19.
- Duplicatas de anúncio contadas 2 vezes: El Misti Hostels e V&D
  Serviços (mesma descrição, notas 60) e GOMES/MotoChefe (conteúdo
  idêntico, jk diferente). O ledger sinaliza, mas as linhas entram na contagem.
- Conclusão: afirmar "155 linhas pontuadas" é VERIFICADO. Afirmar "155 vagas
  únicas" é FALSO (são 153 por descrição, descontando os 2 pares).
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

### D8 — TESTES.md: tabelas operacionais congeladas em 08h32 de 05/12 (PENDENTE, impacto médio; atualizado parcialmente em 10/12)
- O `TESTES.md` no GitHub está na data de corte de 08h32: 26 avaliadas, 3
  checagens, Flexpoli e Cladtek listados como "sem leitura completa" e em
  "Pendente de teste".
- As releituras foram concluídas em 05/12 às 14h35 (Flexpoli 74 → 75,
  Cladtek 68 → 51) e estão no ledger e na planilha, mas não no TESTES.md.
- Consequência: a Issue #5 não pode ser fechada — o aceite dela exige o
  registro da nota final no ledger, na planilha e no TESTES.md. Dois dos
  três estão feitos; falta o TESTES.md.
- Ação: na próxima consolidação, acrescentar ao TESTES.md
  as checagens posteriores a 05/12, 08h32 e as releituras de
  Flexpoli/Cladtek, e só então fechar a #5.
- Atualização 10/12 (VERIFICADO no GitHub): a Fase D de 10/12 acrescentou
  ao TESTES.md a seção de testes automatizados (unittest, 12 testes) e a
  pendência documentada do ESPERADO hardcoded, mas as tabelas operacionais
  seguem no corte de 05/12, 08h32 ("Respostas de recrutadores: nenhuma
  encontrada até 05/12, 08h32"; Flexpoli/Cladtek ainda em "Pendente de
  teste"). A #5 segue aberta; o registro operacional continua pendente.

### D9 — Funil e distribuição do dashboard cobrem só as linhas das checagens (PENDENTE, impacto baixo; corte de 10/12: 152 + 3 pré)
- O `DASHBOARD.md` gerado apresenta funil e distribuição para as linhas
  das checagens (no corte de 10/12, 152 linhas: 2/12/43/63/23/8/1; no
  GitHub, ainda o corte de 09/12, 122 linhas, pelo sync segurando — D25). As 3 linhas pré-monitoramento
  (Flexpoli 75, Savixx ~55, Cladtek 51) ficam fora do funil, com a
  população declarada no cabeçalho do dashboard.
- Ação: registrar o escopo (checagens vs pré-monitoramento) ou incluir
  as 3 linhas numa próxima regeneração. Nesta execução, o RESULTADOS.md
  apresenta as duas distribuições (155 e 152 linhas no corte).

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

### D17 — Backup do ledger no Drive (RESOLVIDO em 09/12; backup de 10/12 enviado nesta execução)
- Backup de 08/12 localizado em 09/12, 21h03 (08/12, 21h08, 119.543 bytes,
  pasta 05_BACKUPS) — a recuperação de 08/12, 21h03 o enviou. O backup de
  09/12 não existia às 21h03; enviado NESTA execução
  (`vagas-avaliadas-2026-12-09-2004.md`, ledger do corte das 20h04, na
  pasta 05_BACKUPS, verificado pelo retorno da API). Nada foi perdido em
  nenhum momento (ledger local, planilha e GitHub).
- Atualização 10/12: backup de 09/12 localizado (09/12, 21h03, 148.821
  bytes); backup de 10/12 enviado NESTA execução
  (`vagas-avaliadas-2026-12-10-2004.md`, ledger do corte das 20h04, na
  pasta 05_BACKUPS, verificado por leitura de volta).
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
- Atualização 10/12 (VERIFICADO na planilha e no ledger local): 3
  pontuadas com "sem jk capturado" literal na coluna R (Guerbet 53,
  Radix 59, Brava Energia 37) e 8 linhas da checagem de 10/12, 14h32
  com a coluna R vazia cujos jks constam no texto do ledger
  operacional (planilha: 144 jk únicos no corte, 156 com jk no
  pós-corte; 12 linhas sem jk na coluna R no corte). O texto do
  ledger segue com 5 linhas sem jk (script), efetivo pontuado sem
  jk = 3. Avisos de dedup: 2 pares de conteúdo idêntico com jk
  diferente contados 2 vezes (El Misti/V&D; GOMES/MotoChefe).
- Conclusão: unicidade por jk segue NÃO VERIFICÁVEL; reconciliar o
  texto das linhas do ledger e preencher a coluna R das 8 linhas de
  10/12, 14h32 na próxima consolidação. Nenhum jk foi inventado
  nesta execução.

### D20 — Linha da consolidação de 07/12 segue ausente na aba EXECUÇÕES (PARCIAL, impacto baixo)
- A aba EXECUÇÕES tem 26 registros em 09/12, 21h03 (22 checagens até
  09/12 20h32 + consolidações de 05/12, 06/12 e 08/12, 20h04 +
  recuperação de 08/12, 21h03). A consolidação de 07/12, 20h04
  sincronizou o GitHub (commit 02d766b) e a de 09/12, 20h04 executou
  (ledger local e dashboard regenerados), mas as duas linhas seguem não
  localizadas na aba nesta leitura.
- Atualização 10/12 (VERIFICADO): a aba EXECUÇÕES tem 32 registros; a
  linha da consolidação de 09/12, 20h04 (A01-20261209-2004) agora está
  presente, assim como a de 10/12, 20h04. Segue ausente apenas a de
  07/12, 20h04.
- Ação: registrar/verificar a linha de 07/12 na próxima consolidação.

### D15 — População: 155 pontuadas × 156 linhas no corte (167 × 168 na planilha pós-corte) (ESCLARECIDO)
- O ledger local no corte de 10/12, 20h04 tem 156 linhas de dados: 155
  pontuadas com nota + 1 registro manual Infojobs (Pro Master, 06/12)
  sem nota, descartado por decisão do responsável e fora do escopo
  Indeed. Planilha pós-corte de 10/12, 20h32: 167 pontuadas + 1 manual
  = 168 linhas.
- Toda contagem de notas do corte usa 155 como denominador de pontuadas
  (167 na planilha pós-corte). A linha manual não entra em distribuição,
  funil ou taxas.

### D21 — Seção da checagem de 08/12, 20h32 ainda não está no GitHub (RESOLVIDO em 08/12, 21h03)
- Sincronizada na recuperação de 08/12, 21h03 (commit 2d55b606, ledger
  com 110 avaliadas em 18 checagens) e incluída no corte de 09/12
  (122 em 21 checagens no ledger local).

### D22 — Checagem de 09/12, 20h32 só na planilha (RESOLVIDO em 10/12, 20h04)
- A checagem de 09/12, 20h32 (+9 pontuadas: 1 em 70–79 — Soldador
  Temporário AGR RH, Cordovil, 73, só registrar; 8 descartadas; nenhuma
  candidatura; resposta da AGR RH de 15h03:55 registrada) está nas abas
  VAGAS (linhas 128–136) e EXECUÇÕES (A01-20261209-2032) da planilha,
  verificada em 09/12, 21h03, mas ainda não no ledger local (que parou
  na consolidação das 20h04) nem no GitHub.
- Ação: sincronizar na consolidação de 10/12, 20h04, com ESPERADO
  atualizado (125 → 134 pontuadas).
- Atualização 10/12: RESOLVIDO no ledger local e na planilha — a
  checagem entrou no corte de 10/12 (152 nas checagens). No GitHub,
  segue pendente pelo sync segurando do baseline (D25), sem perda.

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

### D25 — Sync da consolidação de 10/12 segurando pelo baseline congelado (ESPERADO, impacto baixo)
- A consolidação de 10/12, 20h04 executou a reconciliação (152 nas
  checagens + 3 pré = 155 pontuadas) mas o sync ao GitHub foi segurando
  de propósito: o `pontuacao.py --check` diverge do ESPERADO congelado
  (152 contra 122; 70–79: 12 contra 9; descartadas: 138 contra 111) e
  forçar a passagem quebraria a comparação antes/depois da validação
  de 1 semana. Não é erro de contagem nem perda: ledger local, planilha
  e backup no Drive estão no corte de 10/12; o GitHub segue no corte de
  09/12 (com os commits da Fase D de 10/12 em outros arquivos).
- Ação: na revisão de 12/12, atualizar o ESPERADO e sincronizar ledger,
  dashboard e correções de texto prontas (template "Vagas únicas" e
  nota do CHANGELOG). HEAD em 10/12, 21h01: 957b3e3e.

### D26 — Entrevista AGR RH de 10/12, 09:00 sem convite verificado no Gmail (PENDENTE de verificação formal, impacto baixo)
- A entrevista em 10/12, às 09:00, foi informada pelo responsável ao
  agente principal e registrada no ledger/planilha com essa ressalva.
  Nesta análise, a busca no Gmail por "entrevista" desde 08/12 retornou
  só a confirmação de inscrição da AGR RH (08/12, 16h34:50); a 2ª
  mensagem da AGR RH (10/12, 09h01:11) é só notificação do Indeed.
- Conclusão: ocorrência EXECUTADA informada pelo responsável;
  convite, etapa formal e resultado NÃO VERIFICÁVEIS pelo Gmail —
  seguem "mensagem recebida, conteúdo só na conta Indeed" até
  confirmação na conta. Resultado PENDENTE (não zero). Nenhuma
  afirmação de aprovação/reprovação a partir do e-mail.

## Dimensões de qualidade (resumo)

| Dimensão | Avaliação | Nota |
|---|---|---|
| Completude | Ledger e planilha completos para as 25 checagens do corte e as 3 pré (+12 pós-corte de 10/12, 20h32, no ledger operacional e na planilha); ressalvas de cobertura registradas nas checagens de 10/12 | Boa, com pendência |
| Unicidade | Dedup por jk onde há jk; 5 linhas sem jk no texto do ledger (efetivo pontuado sem jk = 3), planilha com 3 literais + 8 colunas R vazias de 10/12, 14h32 (D19); 2 pares de conteúdo idêntico contados 2 vezes (El Misti/V&D; GOMES/MotoChefe) | Parcial |
| Validade | Notas conferem entre ledger e planilha; 3 pares preliminar × final; TESTES.md desatualizado (D8) | Boa, com pendência |
| Consistência | Ledger local = planilha no corte (156 linhas); planilha +12 pós-corte (lag esperado); GitHub = 125 pontuadas no corte de 09/12 com sync de 10/12 segurando pelo baseline (D25); Notion atualizada por esta análise para 10/12 | Parcial |
| Atualidade | Última checagem 10/12, 20h32 (ledger operacional e planilha); Gmail verificado 10/12, 21h03 com a 2ª mensagem (AGR RH); GitHub no corte de 09/12 por decisão do baseline (D25) | Boa |
| Rastreabilidade | jk e links nas linhas com jk; 3 linhas sem identificador em ambas as fontes | Parcial |
| Cobertura | Lacuna das 08h32 resolvida em 14h32 (84 cartões); em 10/12, cabeçalhos sem número visível em parte dos 13 termos e só a 1ª página coletada (ressalva registrada); total de buscas por checagem não registrado | Não mensurável em percentual |

## O que é NÃO VERIFICÁVEL hoje

- Unicidade por jk (ver D3).
- Cobertura em percentual (denominador total de buscas não registrado).
- Tempo economizado (sem referência manual).
- Qualquer taxa de conversão ou previsão (amostra de 2 envios).
- Causa de qualquer mudança de volume (não há período "antes" medido).
- Conteúdo, etapa e eventual teor das mensagens da AGR RH de 09/12, 15h03:55
  e de 10/12, 09h01:11 (os e-mails são só notificações do Indeed; teor só
  na conta Indeed).
- Convite formal, etapa e resultado da entrevista informada de 10/12,
  09:00 (sem verificação no Gmail — D26); contratação (pendente, não
  zero); resposta da SILIMED (pendente, não zero).

## Atualização 2026-12-11, 21h01

- Ledger × planilha conferem em 11/12, 20h32: 188 linhas
  (187 com nota + 1 manual sem nota); EXECUÇÕES com 37 registros
  (último A01-20261211-2032). A linha da consolidação de 07/12,
  20h04 segue ausente em EXECUÇÕES (D20 parcial, baixo).
- Unicidade por jk segue NÃO VERIFICÁVEL (D19): planilha com
  176 jk preenchidos e únicos, 3 "sem jk capturado" literais e
  9 células de jk vazias; 2 pares de conteúdo idêntico com jk
  diferente contados 2 vezes. Efetivo pontuado sem jk = 3.
- D27 NOVO (médio, definição): candidaturas autorizadas abaixo do
  corte (74 e 78) quebram a suposição "enviadas ⊆ 80+" do funil;
  métricas devem separar automáticas de autorizadas (ver
  METRICAS.md). Sem isso, qualquer taxa futura fica inválida.
- Divergência de fonte registrada em 11/12: salário/jornada da
  vaga do Caderno Nacional divergem entre Indeed e site da
  empresa; vale o registro do ledger, sem escolher um como fato.

## Atualização 2026-12-12, 21h01

- Ledger × planilha reconciliados na consolidação 12/12 20h04:
  198 linhas (197 pontuadas + 1 manual). VERIFICADO nessa consolidação;
  esta análise não relê a planilha célula a célula.
- D25 ENCERRADO: baseline liberado na revisão de 12/12; sync do ledger
  ao GitHub retomado (fc180405, 6a3ae385, c98fa3ca) e repositório público
  após CI verde. Cabeçalhos antigos deste arquivo (corte 10/12) são
  histórico; vale esta atualização e a de RESULTADOS.md.
- D3 mantido: unicidade NÃO VERIFICÁVEL (efetivo pontuado sem jk = 3;
  planilha 189 células de ID preenchidas, 187 distintos incl. literal
  "sem jk capturado" ×3, 9 em branco no corte 20h04). IDs novos por
  portal (LinkedIn jobId, Gupy ID, Vagas.com v-código) melhoram a dedup,
  mas duplicatas entre portais seguem por título+empresa+local.
- D28 NOVO (médio, atualidade/integridade): checagem 12/12 20h32
  parcial no ledger às 21h03 (4 de 6 portais); totais provisórios +9
  não reconciliados com planilha/EXECUÇÕES. Não somar ao snapshot 20h04
  até fechar. Item GHS "a verificar" sem jk/descrição: ausência não é
  zero nem descarte pontuado.
- D27/D26/D19/D20 parcial/D8 mantidos. Issues abertas: #1, #4, #5
  (verificado 12/12 21h01); #5 avançada (FLEXPOLI relida/candidatada),
  Cladtek pendente.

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

## Atualização 2026-12-13 (análise contínua, 21h01)

D29 (NOVO, integração/dados): sync do ledger ao GitHub SEGURADO na
consolidação de 13/12 20h04 — o parser pontuacao.py não cobre varreduras
de backlog nem candidaturas fora de checagem e zerou a checagem 14:32
(240+3 no parser vs 307 pontuadas na planilha; enviadas 7 vs 13 reais).
GitHub permanece no corte de 12/12 (HEAD 9a19a21c) até o parser cobrir
os novos tipos de seção; publicar agora regrediria os números. Planilha
com duplicatas e linhas placeholder a limpar (unicidade D3 segue NÃO
VERIFICÁVEL). Cobertura segue 1ª página/cartões principais; rotação de
cartões InfoJobs/Catho deixou vagas a verificar.

## Atualização 2026-12-14 (análise contínua, 21h01)

D29 MANTIDO: sync ledger→GitHub segurado na consolidação de 14/12
20h04 — pontuacao.py/gerar_dashboard.py --check exit 1; parser conta
240 nas checagens e 7 enviadas vs 358 pontuadas e 24 enviadas
verificadas na planilha (não cobre backlog, candidaturas fora de
checagem nem checagens em prosa pós-12/12). Não atualizar o ESPERADO
para números do parser. Unicidade D3 NÃO VERIFICÁVEL: 345 células de
jk/ID preenchidas, 334 distintos, 26 em branco, 3 "sem jk capturado".
Checagem 20:32 parcial às 21h01 (2 de 6 portais no ledger) — números
provisórios fora do corte. Issues abertas: #1, #4, #5 (verificado
14/12 via GitHub; HEAD f9ab0d81 da análise de 13/12).
