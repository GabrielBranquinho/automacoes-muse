# Qualidade dos dados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Verificação feita em 2026-12-05, 11h15, nas fontes listadas abaixo

## Fontes verificadas

| Fonte | O que foi lido | Resultado |
|---|---|---|
| Ledger `vagas-avaliadas.md` | 3 tabelas de checagem + 3 linhas pré-monitoramento | 26 linhas avaliadas (9 + 5 + 12) + 3 preliminares |
| Planilha Muse_Registro_Operacional, aba VAGAS | A1:J30 | 26 linhas (1 cabeçalho + 26 vagas), notas conferem com o ledger |
| Planilha, aba EXECUÇÕES | A1:H10 | 3 execuções (A01-20261204-2032, A01-20261205-0232, A01-20261205-0832) |
| Notion "Automações Muse: Central" | Busca + página da tarefa SILIMED | Central existe; 7 bases; tarefa SILIMED com divergência (D1) |
| GitHub, AUTOMACAO_001 | README, FUNCIONAMENTO, IMPLEMENTAÇÃO, PROMPT, TESTES, LIMITAÇÕES, IMAGENS | Arquivos do commit d6eb1ab; TESTES.md confere com o ledger |
| GitHub, CATÁLOGO / DASHBOARD / CHANGELOG | Arquivos na branch main | CATÁLOGO: 001 Implementada v1.0.0; CHANGELOG: 0.2.0 em 5/12; DASHBOARD: total 1, ativa 1 |
| GitHub Issues | Lista de issues abertas | 0 issues abertas |
| Agendamentos | indeed-vagas-triagem-6h, automacao01-consolidacao-diaria, indeed-validacao-revisao-1-semana | Os 3 existem e estão ativos/configurados |

## Inventário documentado vs verificado — Automação 001

| Item documentado | Estado | Evidência |
|---|---|---|
| Monitoramento a cada 6h | VERIFICADO | 3 execuções registradas na aba EXECUÇÕES |
| Auto-candidatura só nota 80+, máx. 3/dia | VERIFICADO | 1 enviada (SILIMED, 83); nenhuma 80+ deixada de enviar |
| Candidatura SILIMED enviada 5/12 | VERIFICADO | Ledger + TESTES.md + confirmação Sólides "Candidatura efetuada com sucesso!" + Etapa 1/3 na área do candidato |
| Consolidação diária às 20h | CONFIGURADO | Agendamento criado 5/12; primeira execução prevista 5/12 às 20h04 — ainda não executada em 11h15 |
| Revisão de 1 semana em 12/12, 9h | CONFIGURADO | Agendamento runonce + evento na agenda |
| Dashboard por automação (DASHBOARD.md na pasta 001) | EXECUTADO | Criado em 5/12 (commit 9a599e7); em v0.3.0 gerado por scripts/gerar_dashboard.py |
| GitHub Issues para erros | EXECUTADO | Decisão do responsável em 5/12: GitHub Issues; Issues criadas em v0.3.0 |
| Medição de tempo por etapa | EXECUTADO | Decisão do responsável em 5/12: medir já, desde agora; seção de tempos no DASHBOARD da 001 |
| OpenTelemetry / SLO formal | PROPOSTO | Arquitetura do Perplexity, não verificada nos conectores |

## Mapa de divergências

### D1 — Notion desatualizado sobre a SILIMED (CORRIGIDO em 2026-12-05, impacto médio)
- Notion, tarefa "Candidatar SILIMED", última edição 2026-12-04T23:42: Status "A fazer",
  texto "candidatura NÃO enviada. Bloqueada em 2026-12-04 no passo do login do Indeed".
- Ledger e GitHub TESTES.md: ENVIADA em 2026-12-05, Sólides 962940, Etapa 1/3.
- Correção: em 2026-12-05 a tarefa foi atualizada no Notion para Status "Em andamento",
  título "enviada, Etapa 1/3", verificado por leitura de volta. Decisão do responsável
  em 2026-12-05: deixar como Em andamento até a resposta do recrutador.

### D2 — Pré-monitoramento só existe no ledger (CORRIGIDO em 2026-12-05, impacto baixo)
- Ledger tem 3 linhas pré-monitoramento (Savixx ~55, Flexpoli 74 preliminar,
  Cladtek 68 preliminar). Em 2026-12-05 as 3 foram registradas na aba VAGAS
  (linhas 28–30), marcadas como pré-monitoramento, fora das 26. As linhas
  28–30 estavam desalinhadas (coluna L, Risco, ausente; jk na coluna errada)
  e foram realinhadas em 2026-12-05, com o jk na coluna R, verificado por
  leitura de volta.
- Consequência: "26 avaliadas" é o total das 3 checagens; o total de linhas do
  ledger e da aba VAGAS é 29. Qualquer contagem deve dizer qual dos dois totais usa.

### D3 — Unicidade das 26 não comprovável (VERIFICADO, impacto alto para o público)
- 7 das 12 linhas da checagem de 5/12 às 08h32 estão no ledger como
  "sem jk capturado". Sem jk, a dedup é por título + empresa + local, mais fraca.
- Em 2026-12-05 a aba VAGAS ganhou as colunas de jk, CV, motivo e decisão
  (colunas R:U), preenchidas para as 29 linhas; a coluna R das linhas 28–30
  (pré-monitoramento) ficou vazia até o realinhamento de 2026-12-05, que
  colocou o jk na coluna R. As 7 linhas sem jk seguem registradas como
  "sem jk capturado" — nenhum jk foi inventado.
- Uma duplicata de anúncio foi contada 2 vezes: El Misti Hostels e V&D Serviços
  (mesma descrição, empresas diferentes no anúncio). O ledger sinaliza a duplicata,
  mas as duas linhas entram na contagem de 26.
- Conclusão: afirmar "26 vagas avaliadas" é VERIFICADO como linhas avaliadas;
  afirmar "26 vagas únicas" é NÃO VERIFICÁVEL. O número único fica entre 25
  (descontando a duplicata sinalizada) e um valor menor, sem prova por falta de jk.
  Só será resolvido capturando o jk do anúncio exato em checagens futuras.

### D4 — Versão "rascunho" na aba EXECUÇÕES (CORRIGIDO em 2026-12-05, impacto baixo)
- A aba EXECUÇÕES marcava "rascunho" na coluna de versão das 3 execuções.
- O GitHub marca a automação como Implementada (v1.0.0) e o repositório como 0.3.0.
- Correção: em 2026-12-05 a versão nas 3 linhas foi corrigida para 1.0.0,
  verificado por leitura de volta; nenhum "rascunho" restante na aba.

### D5 — "Sem Google Agenda" no GitHub (VERIFICADO, sem divergência)
- LIMITAÇÕES.md diz que a automação não usa agenda. A data da revisão de 12/12
  está na agenda como evento, mas a triagem em si não depende de agenda.
- Não é divergência; registrado aqui para evitar leitura errada.

## Dimensões de qualidade (resumo)

| Dimensão | Avaliação | Nota |
|---|---|---|
| Completude | Ledger e planilha completos para as 3 checagens; 4 buscas com leitura incompleta | Parcial |
| Unicidade | Dedup por jk onde há jk; 7 linhas sem jk; 1 duplicata contada 2 vezes | Fraca |
| Validade | Notas conferem entre ledger e planilha; 2 notas preliminares sem leitura completa | Boa, com pendência |
| Consistência | Ledger = planilha = GitHub nos números; Notion desatualizado (D1) | Parcial |
| Atualidade | Última checagem 5/12 08h32; candidatura 5/12 09h37 registrada no ledger e no GitHub, não no Notion | Parcial |
| Rastreabilidade | jk e links nas linhas com jk; 7 linhas sem identificador | Parcial |
| Cobertura | 4 buscas incompletas em 5/12 08h32; total de buscas por checagem não registrado | Não mensurável hoje |

## O que é NÃO VERIFICÁVEL hoje

- 26 vagas únicas (ver D3).
- Cobertura em percentual (denominador total de buscas não registrado).
- Tempo economizado (sem referência manual).
- Qualquer taxa de conversão ou previsão (amostra de 1 envio).
- Causa de qualquer mudança de volume (não há período "antes" medido).
