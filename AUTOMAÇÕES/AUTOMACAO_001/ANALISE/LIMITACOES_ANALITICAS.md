# Limitações analíticas — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05

## Erros classificados (issues)

Nenhuma Issue aberta no GitHub até 2026-12-05, 11h15. Os 3 erros abaixo estão
classificados aqui; o destino (GitHub Issues ou só este arquivo e
LIMITAÇÕES.md) depende de decisão do responsável — ver decisões pendentes.

### E1 — Cobertura incompleta (erro de cobertura, impacto alto)
- Data: 2026-12-05, checagem das 08h32.
- Causa: em 4 buscas (eletromecânico, desenhista, trainee, auxiliar de produção
  industrial) a leitura de texto do Indeed mostrou só o detalhe da primeira vaga.
- Impacto: os demais resultados dessas buscas não foram avaliados. Não é possível
  afirmar que não existe vaga 80+ oculta nesses lotes.
- Estado: BLOQUEADO (pendente de verificação nas próximas checagens).

### E2 — Login recusado (bloqueio externo, impacto médio)
- Data: 2026-12-04 e 2026-12-05.
- Causa: login salvo da Sólides rejeitado ("usuário e/ou senha inválido(s)");
  login com Google também rejeitado. O responsável redefiniu a senha e o cofre
  foi atualizado.
- Impacto: candidatura SILIMED atrasada; enviada em 5/12, 09h37, após o desbloqueio.
- Estado: resolvido (VERIFICADO — envio confirmado).

### E3 — Profiler obrigatório (bloqueio externo, impacto médio)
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
- Notion desatualizado (D1): a tarefa SILIMED ainda diz "não enviada".
- Aba VAGAS sem colunas de jk, CV, motivo e decisão (D2/D3).
- Aba EXECUÇÕES com versão "rascunho" (D4).

## Backlog priorizado

Ordem do Perplexity, adaptada: primeiro o que expõe dado ou resultado falso,
depois o que falha na coleta, depois o resto.

| Prioridade | Item | Tipo |
|---|---|---|
| P0 | Atualizar a tarefa SILIMED no Notion (D1) na consolidação diária de 5/12 às 20h04; se não for atualizada, abrir issue de registro | Correção de registro |
| P0 | Verificar se algum item bloqueado (nome completo, telefone, CPF, data de nascimento, endereço completo, currículos PDF) já foi cometido no histórico do GitHub, antes de qualquer plano de tornar o repositório público | Privacidade |
| P1 | Capturar o jk em todas as linhas do ledger; sem jk, registrar "sem jk capturado" e não afirmar unicidade | Coleta |
| P1 | Registrar o total de buscas por checagem e quantas tiveram leitura completa, para calcular cobertura | Coleta |
| P1 | Adicionar colunas de jk, CV usado, motivo e decisão na aba VAGAS, ou registrar que a aba VAGAS não é a fonte de decisão (o ledger é) | Contrato de dados |
| P1 | Criar `AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md` com o protótipo de RESULTADOS.md, atualizado na consolidação diária | Dashboard |
| P1 | Corrigir a versão "rascunho" na aba EXECUÇÕES para 1.0.0 (D4) | Registro |
| P1 | Atualizar CATÁLOGO.md, DASHBOARD.md e CHANGELOG.md para a versão 0.3.0 com a criação da pasta ANALISE/ | Documentação |
| P2 | Tabular os motivos de descarte por motivo (contagem exata) | Análise |
| P2 | Ler a descrição completa dos anúncios exatos de Flexpoli e Cladtek | Validação de nota |
| P2 | Decidir o destino das issues: GitHub Issues ou só LIMITAÇÕES.md e ANALISE/ | Decisão do responsável |
| P3 | Medir tempo por checagem e por candidatura, por etapa, para só então avaliar tempo economizado | Medição |
| P3 | Repetir este plano de medição para cada automação futura, com pergunta, decisão, indicador e frequência próprios | Generalização |

## Decisões pendentes do responsável

1. Quais das 5 análises ficam para a versão pública?
2. Quais gráficos ver primeiro: funil, linha temporal, dispersão preliminar × final ou barras por motivo?
3. Frequência do dashboard por automação: diária (como a 001), semanal ou outra?
4. Issues vão para GitHub Issues ou ficam só em LIMITAÇÕES.md e ANALISE/?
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

Nenhuma automação futura foi criada nesta execução. Hoje só existe a 001.
