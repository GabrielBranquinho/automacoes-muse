# Limitações analíticas — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05

## Erros classificados (issues)

Decisão do responsável em 2026-12-05: issues vão para GitHub Issues. Em 2026-12-05 (v0.3.0) foram criadas Issues para E1 (aberta), E2 e E3 (resolvidas, com referência). Os 3 erros abaixo estão classificados aqui e nas Issues correspondentes.

### E1 — Cobertura incompleta (erro de cobertura, impacto alto)
- Issue #1 (aberta).
- Data: 2026-12-05, checagem das 08h32.
- Causa: em 4 buscas (eletromecânico, desenhista, trainee, auxiliar de produção
  industrial) a leitura de texto do Indeed mostrou só o detalhe da primeira vaga.
- Impacto: os demais resultados dessas buscas não foram avaliados. Não é possível
  afirmar que não existe vaga 80+ oculta nesses lotes.
- Estado: BLOQUEADO (pendente de verificação nas próximas checagens).

### E2 — Login recusado (bloqueio externo, impacto médio)
- Issue #2 (fechada como resolvida).
- Data: 2026-12-04 e 2026-12-05.
- Causa: login salvo da Sólides rejeitado ("usuário e/ou senha inválido(s)");
  login com Google também rejeitado. O responsável redefiniu a senha e o cofre
  foi atualizado.
- Impacto: candidatura SILIMED atrasada; enviada em 5/12, 09h37, após o desbloqueio.
- Estado: resolvido (VERIFICADO — envio confirmado).

### E3 — Profiler obrigatório (bloqueio externo, impacto médio)
- Issue #3 (fechada como resolvida).
- Data: 2026-12-05.
- Causa: a Sólides exige o questionário de perfil (Profiler) como etapa
  obrigatória; sem ele a candidatura não é salva.
- Impacto: candidatura travada até autorização expressa do responsável para
  responder o questionário, só com base no perfil documentado.
- Estado: resolvido para a SILIMED (VERIFICADO — envio confirmado). O risco se
  repete em cada candidatura que passe por ATS com questionário obrigatório.

## Limitações analíticas

- Amostra pequena: 26 linhas avaliadas, 1 envio, 0 respostas. Nada aqui sustenta
  taxa, previsão ou afirmação de causa.
- Sem identificador único em 7 linhas (sem jk): a unicidade é NÃO VERIFICÁVEL.
- Sem denominador de cobertura: o total de buscas por checagem não é registrado.
- Sem medição de tempo por etapa: só durações aproximadas na aba EXECUÇÕES.
- Sem período "antes" para o comparativo por período: os termos de nível de
  entrada entraram antes da primeira checagem.
- Corrigido em 2026-12-05 (v0.3.0): Notion desatualizado (D1); aba VAGAS sem
  colunas de jk, CV, motivo e decisão (D2/D3 — colunas adicionadas; as 7 linhas
  sem jk seguem sem prova de unicidade); aba EXECUÇÕES com versão "rascunho" (D4).

## Backlog priorizado

Ordem do Perplexity, adaptada: primeiro o que expõe dado ou resultado falso,
depois o que falha na coleta, depois o resto.

| Prioridade | Item | Tipo | Estado em 2026-12-05 |
|---|---|---|---|
| P0 | Atualizar a tarefa SILIMED no Notion (D1) na consolidação diária de 5/12 às 20h04; se não for atualizada, abrir issue de registro | Correção de registro | Feito em 5/12 — tarefa Em andamento, enviada, Etapa 1/3, verificado |
| P0 | Verificar se algum item bloqueado (nome completo, telefone, CPF, data de nascimento, endereço completo, currículos PDF) já foi cometido no histórico do GitHub, antes de qualquer plano de tornar o repositório público | Privacidade | Feito em parte em 5/12 — PROMPT.md continha o nome completo e foi corrigido no commit b47511a5; o histórico antigo ainda contém a versão anterior (remoção do histórico pendente de decisão) |
| P1 | Capturar o jk em todas as linhas do ledger; sem jk, registrar "sem jk capturado" e não afirmar unicidade | Coleta | Em andamento — colunas criadas; 7 linhas antigas sem jk; capturar nas próximas checagens |
| P1 | Registrar o total de buscas por checagem e quantas tiveram leitura completa, para calcular cobertura | Coleta | Pendente |
| P1 | Adicionar colunas de jk, CV usado, motivo e decisão na aba VAGAS, ou registrar que a aba VAGAS não é a fonte de decisão (o ledger é) | Contrato de dados | Feito em 5/12 — colunas R:U preenchidas para as 29 linhas |
| P1 | Criar `AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md` com o protótipo de RESULTADOS.md, atualizado na consolidação diária | Dashboard | Feito em 5/12 (commit 9a599e7); em v0.3.0 o dashboard passa a ser gerado por `scripts/gerar_dashboard.py` |
| P1 | Corrigir a versão "rascunho" na aba EXECUÇÕES para 1.0.0 (D4) | Registro | Feito em 5/12 — 3 linhas em 1.0.0, verificado |
| P1 | Atualizar CATÁLOGO.md, DASHBOARD.md e CHANGELOG.md para a versão 0.3.0 com a criação da pasta ANALISE/ | Documentação | Feito em 5/12 (v0.3.0) |
| P2 | Tabular os motivos de descarte por motivo (contagem exata) | Análise | Pendente |
| P2 | Ler a descrição completa dos anúncios exatos de Flexpoli e Cladtek | Validação de nota | Pendente |
| P2 | Decidir o destino das issues: GitHub Issues ou só LIMITAÇÕES.md e ANALISE/ | Decisão do responsável | Decidido em 5/12 — GitHub Issues; Issues criadas em v0.3.0 |
| P3 | Medir tempo por checagem e por candidatura, por etapa, para só então avaliar tempo economizado | Medição | Decidido em 5/12 — medir já, desde agora; seção de tempos no DASHBOARD da 001 |
| P3 | Repetir este plano de medição para cada automação futura, com pergunta, decisão, indicador e frequência próprios | Generalização | Pendente |

## Decisões do responsável (decididas em 2026-12-05, questionário)

1. Análises para a versão pública: todas as 5.
2. Gráficos: todos, não importa por qual começa.
3. Frequência do dashboard por automação: quando uma automação é criada, o Muse coloca no GitHub, no Notion e no Drive, e o subagente faz a análise e deixa os três completos.
4. Issues: GitHub Issues.
5. "Bem documentado" para tornar público: só quando tiver resultados de 1 mês.
6. Medição de tempo: medir já, desde agora.
7. Tarefa SILIMED no Notion: deixar como "Em andamento" até a resposta do recrutador.

Decisões pendentes: nenhuma das 7 acima. Segue pendente a decisão sobre reescrever o histórico do GitHub para remover o nome completo do commit antigo (o arquivo atual já foi corrigido no commit b47511a5).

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

Nenhuma automação futura foi criada nesta execução. Hoje só existe a 001.
