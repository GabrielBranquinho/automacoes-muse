# Limitações analíticas — Automação 002
## Versão 1.0.0 — Baseline, 2026-12-05
## Atualização: análise contínua de 2026-12-06, 21h01 (subagente de análise)

## Erros classificados (issues)

Nenhuma Issue da Automação 002 aberta no GitHub até 2026-12-06, 21h01
(conferência das 5 issues do repositório: abertas #1, #4, #5 e fechadas
#2, #3 — todas da Automação 001). Os itens abaixo estão
classificados aqui; se algum virar recorrente ou acionável, vira Issue no
GitHub (uma por problema, não por tentativa).

### L1 — Facebook Marketplace não verificado ao vivo (limitação conhecida, impacto médio)
- Data: 2026-12-05, pesquisa inicial.
- Causa: o Marketplace exige login; a pesquisa não o verificou ao vivo.
- Impacto: 2 achados de aluguel citam links do Facebook, sem confirmação de
  disponibilidade. A cobertura de portais é parcial.
- Estado: BLOQUEADO (acesso). Tentar o acesso na verificação semanal; se
  continuar bloqueado, manter a ressalva.

### L2 — Links de busca em vez de anúncios individuais (erro de dados, impacto médio)
- Data: 2026-12-05, baseline.
- Causa: parte dos achados registra o link da página de busca do portal, não
  do anúncio individual — 63 links únicos em 109 achados.
- Impacto: dedup por link NÃO VERIFICÁVEL; rastreabilidade parcial.
- Estado: em andamento. Nas verificações semanais, trocar o link de busca
  pelo link do anúncio individual quando ele existir (ver D4 em
  QUALIDADE_DOS_DADOS.md).

## Limitações analíticas

- Baseline de 1 semana: 109 achados, 0 verificações de permanência. Nada
  aqui sustenta tendência de preço ou afirmação de causa.
- Disponibilidade não confirmada: nenhum anunciante foi contatado e nenhum
  imóvel foi visitado; "ativo" significa "anúncio encontrado", não
  "disponível para visita".
- Preços de lista não são preços de fechamento.
- Totais "a confirmar" em 3 dos 8 achados de aluguel dentro do teto
  (encargos não informados no anúncio).
- Teto do FGTS e taxa da Caixa SBPE divergem entre fontes secundárias.
- Segurança por bairro e qualidade de comércio/serviços não avaliados.
- Sem medição de tempo por verificação.
- QuintoAndar com dados parciais na pesquisa inicial.

## Backlog priorizado

| Prioridade | Item | Tipo | Estado |
|---|---|---|---|
| P1 | Na verificação de 12/12, conferir cada um dos 109 achados (ativo/removido/preço alterado) e registrar novos achados dentro do teto | Coleta | PENDENTE — 1ª atualização em 12/12/2026 |
| P1 | Trocar links de busca por links de anúncios individuais onde existirem (L2/D4) | Coleta | PENDENTE |
| P1 | Tentar acesso ao Facebook Marketplace na verificação semanal (L1) | Coleta | PENDENTE |
| P2 | Medir o tempo por verificação semanal | Medição | PENDENTE |
| P2 | Confirmar teto do FGTS e taxa da Caixa SBPE em fonte oficial antes de publicar | Validação | PENDENTE |
| P3 | Criar Issues no GitHub para L1/L2 se virarem recorrentes | Acompanhamento | PENDENTE |

## Decisões pendentes do responsável

1. A página de imóveis (Space) continua como apresentação principal, com o
   GitHub como registro dos achados?
2. Quando um achado some do portal: marcar como removido na página ou
   manter com ressalva por uma semana?
3. Avisar no chat somente o que mudou (regra atual) ou também um resumo
   semanal mesmo sem mudança?

## Estrutura da pasta ANALISE/ da 002

Os mesmos 7 arquivos da 001, adaptados ao monitoramento semanal de imóveis:

- PLANO_DE_MEDICAO.md — pergunta, decisão, indicador, fórmula, fonte, frequência
- DICIONARIO_DE_DADOS.md — entidades, campos, chaves, privacidade por campo
- METRICAS.md — definições, fórmulas, valores, estado
- METODOLOGIA.md — estados de honestidade, fonte canônica, regras de comparação
- QUALIDADE_DOS_DADOS.md — fontes verificadas, inventário, divergências
- RESULTADOS.md — faixas e achados da pesquisa inicial (já existia)
- LIMITACOES_ANALITICAS.md — este arquivo
