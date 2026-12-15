# Limitações analíticas — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Atualização: análise contínua de 2026-12-10, 21h01 (subagente de análise)

## Erros classificados (issues)

5 Issues criadas no GitHub em 2026-12-05. Abertas: #1, #4, #5. Resolvidas: #2, #3.

### E1 — Cobertura incompleta (erro de cobertura, impacto alto) — Issue #1, ABERTA
- Data: 2026-12-05, checagem das 08h32.
- Causa: em 4 buscas (eletromecânico, desenhista, trainee, auxiliar de produção
  industrial) a leitura de texto do Indeed mostrou só o detalhe da primeira vaga.
- Impacto: os demais resultados dessas buscas não foram avaliados. Não é possível
  afirmar que não existe vaga 80+ oculta nesses lotes.
- Estado: lacuna das 08h32 RESOLVIDA em 05/12 às 14h32 (12 termos enumerados por
  completo, 84 cartões, 17 avaliadas). A Issue segue aberta porque o aceite
  exige registrar o total de buscas por checagem — ainda não registrado — e
  porque a ressalva persiste: nas checagens de 09/12 e de 10/12 o cabeçalho
  do Indeed veio sem número visível em parte dos 13 termos e só a
  primeira página de cada termo foi coletada (limitação registrada em cada
  checagem). Percentual de cobertura segue NÃO VERIFICÁVEL.

### E2 — Login recusado (bloqueio externo, impacto médio) — Issue #2, RESOLVIDA
- Data: 2026-12-04 e 2026-12-05.
- Causa: login salvo da Sólides rejeitado ("usuário e/ou senha inválido(s)");
  login com Google também rejeitado. O responsável redefiniu a senha e o cofre
  foi atualizado.
- Impacto: candidatura SILIMED atrasada; enviada em 5/12, 09h37, após o desbloqueio.
- Estado: resolvido (VERIFICADO — envio confirmado).

### E3 — Profiler obrigatório (bloqueio externo, impacto médio) — Issue #3, RESOLVIDA
- Data: 2026-12-05.
- Causa: a Sólides exige o questionário de perfil (Profiler) como etapa
  obrigatória; sem ele a candidatura não é salva.
- Impacto: candidatura travada até autorização expressa do responsável para
  responder o questionário, só com base no perfil documentado.
- Estado: resolvido para a SILIMED (VERIFICADO — envio confirmado). O risco se
  repete em cada candidatura que passe por ATS com questionário obrigatório.

### E4 — Capturar o jk em todas as linhas do ledger (erro de dados, impacto médio) — Issue #4, ABERTA
- Data: 2026-12-05, checagem das 08h32 (7 das 12 linhas sem jk).
- Causa: o jk do anúncio exato nem sempre foi capturado na coleta.
- Impacto: sem jk, a dedup é por título + empresa + local (mais fraca) e a
  unicidade por jk é NÃO VERIFICÁVEL (ver D3).
- Estado: em andamento. Na checagem de 05/12, 20h32, 2 jks foram
  capturados (Caderno Nacional, MVM) e sincronizados ao GitHub na
  consolidação de 06/12, 20h04. Em 07/12, 08h32, outros 2 jks foram
  recuperados na planilha (Atento Brasil, Ajudante Geral/Cordovil), sem
  atualização das linhas do ledger. Restam 3 pontuadas sem jk nas duas
  fontes (Guerbet, Radix, Brava Energia); o texto do ledger ainda
  mostra 5 "sem jk capturado" (D19).

### E5 — Releitura completa de Flexpoli e Cladtek (erro de dados, impacto baixo) — Issue #5, ABERTA
- Data: 2026-12-04 (notas preliminares 74 e 68, sem leitura completa).
- Causa: a busca na web em 4/12 não retornou o anúncio exato da Flexpoli, e
  a página de Analista de Desenho Industrial encontrada não nomeava a Cladtek.
- Impacto: notas preliminares não confirmam candidatura; sem a leitura
  completa, a nota final era desconhecida.
- Estado: releituras CONCLUÍDAS em 05/12 às 14h35 (Flexpoli 74 → 75,
  Cladtek 68 → 51), registradas no ledger e na planilha. A Issue segue
  aberta porque o aceite exige o registro também no TESTES.md; as tabelas
  operacionais do TESTES.md seguem em 05/12, 08h32 (a seção Fase D de
  10/12 não as atualizou — ver D8). Fechar a #5 após atualizar o TESTES.md.

## Limitações analíticas

- Amostra pequena: 155 linhas pontuadas no corte, 2 envios, 1 candidatura
  com resposta (conteúdo não verificado). Nada aqui sustenta taxa, previsão
  ou afirmação de causa.
- Sem identificador único em 3 linhas nas duas fontes (texto do ledger
  ainda mostra 5 — D19): a unicidade por jk é NÃO VERIFICÁVEL.
- Sem denominador de cobertura: o total de buscas por checagem não é registrado.
- Medição de tempo por etapa parcial: durações aproximadas registradas
  na aba EXECUÇÕES nas checagens recentes; candidaturas medidas em
  2 casos (SILIMED 32 min; AGR RH ≈118 min de navegador).
- Sem período "antes" para o comparativo por período: os termos de nível de
  entrada entraram antes da primeira checagem.
- Funil do dashboard cobre só as 152 linhas das checagens do corte; as 3 pré ficam fora
  do funil, com a população declarada no cabeçalho (D9).
- Checagem pós-corte de 10/12, 20h32 (+12 pontuadas) no ledger operacional e na
  planilha: lag de cadência até a consolidação de 11/12; sync da consolidação de
  10/12 ao GitHub SEGURADO pelo baseline congelado até a revisão de 12/12 (D25).
- Conteúdo das mensagens da AGR RH (09/12, 15h03:55 e 10/12, 09h01:11) NÃO
  VERIFICÁVEL pelo e-mail: etapa, aprovação/reprovação e teor só na conta Indeed.
  Entrevista de 10/12, 09:00 informada pelo responsável, sem convite verificado
  no Gmail; resultado pendente (D26).

## Backlog priorizado

Ordem do Perplexity, adaptada: primeiro o que expõe dado ou resultado falso,
depois o que falha na coleta, depois o resto.

| Prioridade | Item | Tipo | Estado |
|---|---|---|---|
| P0 | Atualizar a tarefa SILIMED no Notion (D1) na consolidação diária de 5/12 às 20h04 | Correção de registro | RESOLVIDO em 5/12, 20h04 |
| P0 | Verificar se algum item bloqueado já foi cometido no histórico do GitHub, antes de qualquer plano de tornar o repositório público | Privacidade | RESOLVIDO POR DECISÃO — histórico mantido como está (decisão do responsável em 5/12, 21h28); a regra continua valendo para conteúdo novo |
| P1 | Capturar o jk em todas as linhas do ledger; sem jk, registrar "sem jk capturado" e não afirmar unicidade | Coleta | EM ANDAMENTO — Issue #4; restam 3 sem jk efetivo (5 no texto do ledger — D19) |
| P1 | Registrar o total de buscas por checagem e quantas tiveram leitura completa, para calcular cobertura | Coleta | PENDENTE — Issue #1 |
| P1 | Adicionar colunas de jk, CV usado, motivo e decisão na aba VAGAS | Contrato de dados | RESOLVIDO — colunas R:U preenchidas nas 49 linhas |
| P1 | Criar `AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md` com o protótipo de RESULTADOS.md, atualizado na consolidação diária | Dashboard | RESOLVIDO — criado, gerado por script, atualizado para 20h04 |
| P1 | Corrigir a versão "rascunho" na aba EXECUÇÕES para 1.0.0 (D4) | Registro | RESOLVIDO — 7 execuções com versão 1.0.0 |
| P1 | Atualizar CATÁLOGO.md, DASHBOARD.md e CHANGELOG.md para a versão 0.4.0 com a criação da pasta ANALISE/ e da Automação 002 | Documentação | RESOLVIDO (0.4.0 em 5/12) — a linha de issues do DASHBOARD raiz foi corrigida nesta execução (D10) |
| P1 | Atualizar a pasta ANALISE/ da 001 para a data de corte de 20h04 (D6) | Documentação | RESOLVIDO nesta execução (21h01) |
| P1 | Sincronizar o ledger da checagem de 20h32 no GitHub com ESPERADO atualizado (D7) | Sincronização | RESOLVIDO em 06/12, 20h04 (commit 8d78f8cb); novo lag da checagem de 06/12, 20h32 em D14 |
| P1 | Atualizar o TESTES.md com as checagens posteriores a 05/12, 08h32 e as releituras de Flexpoli/Cladtek (D8); fechar a Issue #5 | Registro | PENDENTE — tabelas operacionais seguem em 05/12, 08h32 (conferido em 10/12; seção Fase D de 10/12 não as cobre); próxima consolidação |
| P1 | Sincronizar no GitHub o corte de 10/12 com ESPERADO atualizado na revisão de 12/12 (D25); registrar a linha da consolidação de 07/12 na aba EXECUÇÕES (D20) | Sincronização | PARCIAL — D22 resolvido no ledger local; sync segurando pelo baseline congelado; linha de 09/12 registrada, 07/12 segue ausente |
| P2 | Tabular os motivos de descarte por motivo (contagem exata) | Análise | PENDENTE |
| P2 | Ler a descrição completa dos anúncios exatos de Flexpoli e Cladtek | Validação de nota | RESOLVIDO em 5/12 às 14h35 (ledger e planilha); falta o TESTES.md (D8) |
| P2 | Decidir o destino das issues: GitHub Issues ou só LIMITAÇÕES.md e ANALISE/ | Decisão do responsável | DECIDIDO NA PRÁTICA — 5 issues criadas no GitHub em 5/12; confirmação formal do responsável pendente |
| P3 | Medir tempo por checagem e por candidatura, por etapa, para só então avaliar tempo economizado | Medição | PARCIAL — durações aproximadas nas checagens recentes (aba EXECUÇÕES; 10/12: ≈6, ≈8, ≈6 e ≈6 min); candidaturas medidas: SILIMED 32 min, AGR RH ≈118 min |
| P3 | Repetir este plano de medição para cada automação futura, com pergunta, decisão, indicador e frequência próprios | Generalização | EM ANDAMENTO — Automação 002 criada em 5/12; pasta ANALISE/ da 002 criada nesta execução |

## Decisões pendentes do responsável

1. Quais das 5 análises ficam para a versão pública?
2. Quais gráficos ver primeiro: funil, linha temporal, dispersão preliminar × final ou barras por motivo?
3. Frequência do dashboard por automação: diária (como a 001), semanal ou outra?
4. Issues vão para GitHub Issues ou ficam só em LIMITAÇÕES.md e ANALISE/? — respondido na prática (GitHub Issues, 5 criadas em 5/12); confirmação formal pendente.
5. O que conta como "bem documentado" para tornar o repositório público?
6. A medição de tempo por checagem e por candidatura entra já na Fase 1 ou só na Fase 4?
7. A tarefa SILIMED no Notion pode ser atualizada para "Concluída" (envio) ou
   deve ficar "Em andamento" até a resposta do recrutador?

## Estrutura pronta para automações futuras

Cada automação futura repete esta pasta, com os mesmos 7 arquivos, na sua
própria pasta `AUTOMAÇÕES/AUTOMACAO_NNN/ANALISE/`:

- PLANO_DE_MEDICAO.md — pergunta, decisão, indicador, fórmula, fonte, frequência
- DICIONARIO_DE_DADOS.md — entidades, campos, chaves, privacidade por campo
- METRICAS.md — definições, fórmulas, valores, estado
- METODOLOGIA.md — estados de honestidade, fonte canônica, regras de comparação
- QUALIDADE_DOS_DADOS.md — fontes verificadas, inventário, divergências
- RESULTADOS.md — tabelas e protótipo de dashboard por automação
- LIMITACOES_ANALITICAS.md — erros classificados, limitações, backlog, decisões

Automação 002 criada em 2026-12-05 (monitoramento de imóveis, v0.4.0);
pasta ANALISE/ da 002 criada em 05/12 (21h01), com os 7 arquivos; re-verificada em 10/12 sem nova coleta (ver RESULTADOS da 002).

## Atualização 2026-12-11, 21h01

- D25 mantido (baixo, por decisão): sync do ledger/dashboard da
  001 ao GitHub segurado pelo baseline congelado até a revisão de
  12/12; GitHub segue no corte de 09/12, 20h04 nesses arquivos.
- D26 mantido (baixo): entrevista AGR RH de 10/12, 09:00 informada
  pelo responsável, sem convite verificado no Gmail; resultado
  PENDENTE. Conteúdo das mensagens da AGR RH só na conta Indeed.
- D27 NOVO (médio, definição de métrica): ver
  QUALIDADE_DOS_DADOS.md — separar enviadas automáticas 80+ das
  autorizadas abaixo do corte.
- Issue #5 parcialmente avançada: o anúncio da FLEXPOLI foi relido
  integralmente em 11/12 (nota 78) e houve candidatura autorizada;
  Cladtek segue sem leitura do anúncio exato. Fechamento da #5
  depende de registro no TESTES.md (D8) e da parte Cladtek —
  decisão na revisão de 12/12, não nesta análise.
- Cobertura: checagens de 11/12 só com a 1ª página e cartões
  principais; cabeçalhos do Indeed maiores que os cartões em
  vários termos. Percentual de cobertura NÃO VERIFICÁVEL.
- Preditiva e econômica seguem suspensas: amostra pequena e sem
  referência manual — não prever, tempo economizado NÃO ESTIMADO.

## Atualização 2026-12-12, 21h01

- Cobertura: 1ª página/cartões principais por portal; LinkedIn com
  busca por IA e raio de 80 km; Gupy/Vagas.com sem filtro de data
  equivalente (recorte de leitura de 7 dias registrado). Cobertura em
  percentual segue NÃO VERIFICÁVEL (denominador de anúncios em escopo
  por portal não defensável). Issue #1 (E1) aberta.
- D28: checagem 20h32 de 12/12 parcial (InfoJobs/Catho sem seção no
  ledger às 21h03) — classificação: integração/atualidade; acionável
  só se não fechar na próxima consolidação; sem Issue nova por ora
  (uma Issue por problema recorrente, não por tentativa).
- Comparativo antes/depois da expansão de portais: NÃO VERIFICÁVEL como
  efeito causal com uma checagem parcial; registrar mudança e data
  (12/12) e só comparar após série completa por portal (G experimental).
- Preditiva (H): não aplicada. Econômica (E): tempo economizado
  NÃO ESTIMADO. Vaga 80+ atrás de paywall/assinatura (Catho): registrar
  bloqueada, sem gasto — regra vigente, nenhum caso ainda.

## Atualização 2026-12-13 (análise contínua, 21h01)

- D29 (integração): parser do ledger não cobre backlog/candidaturas
  avulsas; sync ao GitHub segurado para não regredir números (ver
  QUALIDADE_DOS_DADOS.md). Acionável: estender pontuacao.py e revalidar
  contra a planilha antes de retomar o sync.
- Currículo cadastrado em portal que não aceita PDF deve ser verificado
  (e atualização autorizada) antes de candidatar — regra de 13/12 após
  envio com currículo desatualizado na Catho; currículo corrigido e
  relido em 13/12. Pretensão do Vagas.com corrigida de R$ 600 para
  R$ 2.000 em 13/12, verificada por leitura de volta.
- Issues abertas: #1, #4, #5 (verificado 13/12 21h01).

## Atualização 2026-12-14 (análise contínua, 21h01)

- D29 (integração/dados) segue acionável: estender o parser e
  revalidar contra a planilha antes de retomar o sync; até lá os
  números de ledger/dashboard da 001 no GitHub estão defasados
  desde 12/12 (documentado aqui e no dashboard raiz).
- Bloqueios externos pontuais em 14/12 02:32 (LinkedIn 429,
  Vagas.com captcha) pararam só aqueles portais, sem retry — regra
  funcionando; cobertura percentual segue NÃO VERIFICÁVEL.
- Econômica: tempo economizado NÃO ESTIMADO. Preditiva: não aplicada.
- Issues abertas: #1, #4, #5 (verificado 14/12).
