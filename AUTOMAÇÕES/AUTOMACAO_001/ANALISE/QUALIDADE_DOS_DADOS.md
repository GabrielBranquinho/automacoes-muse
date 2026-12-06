# Qualidade dos dados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Verificação feita em 2026-12-05, 21h01, nas fontes listadas abaixo
## Atualização: análise contínua de 2026-12-05, 21h01 (subagente de análise)

## Fontes verificadas

| Fonte | O que foi lido | Resultado |
|---|---|---|
| Ledger local `vagas-avaliadas.md` | 6 tabelas de checagem + 3 linhas pré-monitoramento | 49 linhas avaliadas (9 + 5 + 12 + 17 + 1 + 2) |
| Ledger no GitHub (HEAD a8081caf) | 5 tabelas de checagem + 3 linhas pré-monitoramento | 47 linhas (44 + 3 pré); checagem de 20h32 ainda não sincronizada (D7) |
| Planilha Muse_Registro_Operacional, aba VAGAS | A1:U50 | 49 linhas (1 cabeçalho + 49 vagas); inclui as 3 pré-monitoramento (Savixx 55, Flexpoli 75, Cladtek 51) e as colunas jk (R), CV (S), motivo (T) e decisão (U) preenchidas nas 49 linhas |
| Planilha, aba EXECUÇÕES | A1:F8 | 7 execuções (A01-20261204-2032, A01-20261205-0232, A01-20261205-0832, A01-20261205-1432, A01-20261205-1837, A01-20261205-2004, A01-20261205-2032); versão 1.0.0 em todas |
| Gmail | Busca por SILIMED/Sólides/entrevista em 05/12 | Nenhuma resposta de recrutador até 21h10; último e-mail relevante é a confirmação da Sólides de 09h36; alerta Indeed 16h14 já processado às 18h37 |
| GitHub, AUTOMACAO_001 | README, FUNCIONAMENTO, IMPLEMENTAÇÃO, PROMPT, TESTES, LIMITAÇÕES, DASHBOARD, ANALISE, dados, scripts | DASHBOARD.md atualizado para 20h04 (47 linhas); ANALISE/ congelada em 11h15 (26 linhas) — D6; TESTES.md congelado em 08h32 (26 linhas, 3 checagens) — D8 |
| GitHub, CATÁLOGO / DASHBOARD / CHANGELOG | Arquivos na branch main | CATÁLOGO: 001 e 002; CHANGELOG: 0.4.0 em 5/12; DASHBOARD do repositório: 2 automações, v0.4.0; linha de issues omite #4 e #5 — D10 |
| GitHub Issues | Lista de issues abertas e fechadas | Abertas: #1 (E1), #4 (jk), #5 (Flexpoli/Cladtek). Fechadas: #2 (E2), #3 (E3) |
| Notion "Automações Muse: Central" | Registro da consolidação de 5/12 às 20h04 | Linha da 001 atualizada para os números de 20h04; tarefa SILIMED correta (enviada, Etapa 1/3). Releitura direta do Notion não feita nesta execução — D1 dado como resolvido pelo registro da consolidação |
| Agendamentos | indeed-vagas-triagem-6h, automacao01-consolidacao-diaria, indeed-validacao-revisao-1-semana | Ativos/configurados; 6 checagens executadas (04/12 20h32, 05/12 02h32, 08h32, 14h32, 18h37 intermediária, 20h32) + 1 consolidação (20h04) |

## Inventário documentado vs verificado — Automação 001

| Item documentado | Estado | Evidência |
|---|---|---|
| Monitoramento a cada 6h | VERIFICADO | 6 checagens registradas na aba EXECUÇÕES (04/12 20h32, 05/12 02h32, 08h32, 14h32, 18h37 intermediária, 20h32) |
| Auto-candidatura só nota 80+, máx. 3/dia | VERIFICADO | 1 enviada (SILIMED, 83); nenhuma 80+ deixada de enviar |
| Candidatura SILIMED enviada 5/12 | VERIFICADO | Ledger + planilha + confirmação Sólides "Candidatura efetuada com sucesso!" + Etapa 1/3 na área do candidato + Gmail 09h36 |
| Consolidação diária às 20h | VERIFICADO | Executada 5/12 às 20h04 (EXECUÇÕES A01-20261205-2004); sync GitHub a8081caf; Actions run #5 verde |
| Revisão de 1 semana em 12/12, 9h | CONFIGURADO | Agendamento runonce + evento na agenda |
| Dashboard por automação (DASHBOARD.md na pasta 001) | VERIFICADO | Existe no GitHub, gerado por script, atualizado para 20h04 (47 linhas) |
| GitHub Issues para erros | VERIFICADO | 5 issues criadas em 5/12 (#1–#5); 3 abertas, 2 resolvidas |
| Pasta ANALISE/ por automação | VERIFICADO (001) / PARCIAL (002) | 001: 7 arquivos, atualizados nesta execução para 20h04. 002: só RESULTADOS.md — ver análise da 002 |
| Medição de tempo por etapa | PARCIAL | Durações aproximadas só nas 3 primeiras checagens; 14h32, 18h37 e 20h32 sem duração registrada; candidatura SILIMED 32 min (1 caso) |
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
- Resolvido: a aba VAGAS tem hoje 49 linhas (A1:U50), incluindo Savixx (55),
  Flexpoli (75) e Cladtek (51), com as colunas jk (R), CV (S), motivo (T) e
  decisão (U) preenchidas nas 49 linhas. Verificado por leitura da planilha
  nesta execução.

### D3 — Unicidade (ATUALIZADO, impacto médio)
- No ledger do GitHub (47 linhas, corte 20h04): 7 linhas como "sem jk
  capturado", todas da checagem de 08h32. Na checagem de 20h32, 2 jks foram
  capturados (Caderno Nacional 51ade3aeb6a43018; MVM 6792d081914cc318) e
  estão no ledger local e na planilha — restam 5 sem jk (Guerbet, Radix,
  Brava Energia, Ajudante Geral Cordovil, Atento Madureira).
- Uma duplicata de anúncio foi contada 2 vezes: El Misti Hostels e V&D
  Serviços (mesma descrição, empresas diferentes no anúncio, notas 60).
  O ledger sinaliza a duplicata, mas as duas linhas entram na contagem.
- Conclusão: afirmar "47 linhas avaliadas" é VERIFICADO. Afirmar "47 vagas
  únicas" é FALSO (são 46, descontando a duplicata). Afirmar unicidade por
  jk é NÃO VERIFICÁVEL (7 linhas sem jk no GitHub). Issue #4 segue aberta.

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

### D7 — Ledger e dashboard no GitHub atrás do ledger local e da planilha (PENDENTE, impacto baixo, lag esperado)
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

### D9 — Funil e distribuição do dashboard cobrem só as 44 linhas das checagens (PENDENTE, impacto baixo)
- O `DASHBOARD.md` gerado apresenta funil e distribuição para as 44 linhas
  das 5 checagens (1/8/16/13/5/1). As 3 linhas pré-monitoramento (Flexpoli
  75, Savixx ~55, Cladtek 51) ficam fora do funil, sem motivo registrado,
  embora o cabeçalho do dashboard cite o total de 47 linhas do ledger.
- Ação: na próxima regeneração do dashboard, registrar o escopo (checagens
  vs pré-monitoramento) ou incluir as 3 linhas. Nesta execução, o
  RESULTADOS.md apresenta as duas distribuições (47 e 44 linhas).

### D10 — DASHBOARD.md do repositório omite as Issues #4 e #5 (RESOLVIDO nesta execução, 21h01)
- A linha de issues do `DASHBOARD.md` raiz dizia apenas "E1 cobertura
  incompleta aberta; E2 e E3 resolvidas", omitindo as Issues #4 (capturar
  jk) e #5 (Flexpoli/Cladtek), abertas desde 5/12 às 15h34.
- Corrigido nesta execução para listar #1, #4 e #5 abertas e #2 e #3
  resolvidas.

## Dimensões de qualidade (resumo)

| Dimensão | Avaliação | Nota |
|---|---|---|
| Completude | Ledger e planilha completos para as 6 checagens e as 3 pré; 1 ressalva de cobertura na 20h32 (soldador, 2º cartão pendente) | Boa, com pendência |
| Unicidade | Dedup por jk onde há jk (44 jks únicos no ledger local); 5 linhas sem jk; 1 duplicata contada 2 vezes (El Misti/V&D) | Parcial |
| Validade | Notas conferem entre ledger e planilha; 3 pares preliminar × final; TESTES.md desatualizado (D8) | Boa, com pendência |
| Consistência | Ledger local = planilha (49); GitHub = 47 (D7, lag esperado); Notion atualizado em 20h04 (D1 resolvido) | Parcial |
| Atualidade | Última checagem 5/12 20h32; Gmail verificado 21h10 sem resposta; GitHub sincronizado até 20h04 | Boa |
| Rastreabilidade | jk e links nas linhas com jk; 5 linhas sem identificador | Parcial |
| Cobertura | Lacuna das 08h32 resolvida em 14h32 (84 cartões); ressalva na 20h32 (soldador); total de buscas por checagem não registrado | Não mensurável em percentual |

## O que é NÃO VERIFICÁVEL hoje

- Unicidade por jk (ver D3).
- Cobertura em percentual (denominador total de buscas não registrado).
- Tempo economizado (sem referência manual).
- Qualquer taxa de conversão ou previsão (amostra de 1 envio).
- Causa de qualquer mudança de volume (não há período "antes" medido).
- Resposta do recrutador, entrevista e contratação (pendentes, não zero).
