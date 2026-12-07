# Qualidade dos dados — Automação 002
## Versão 1.0.0 — Baseline, 2026-12-05
## Verificação feita em 2026-12-05, 21h01; re-verificação em 2026-12-06, 21h01, nas fontes listadas abaixo
## Atualização: análise contínua de 2026-12-06, 21h01 (subagente de análise)

## Fontes verificadas

| Fonte | O que foi lido | Resultado |
|---|---|---|
| `dados/imoveis.md` (local, igual ao GitHub, commit 4a31419) | 109 linhas de achado + total declarado | 8 ALUGUEL + 35 APTO + 46 CASA + 20 TERRENO = 109; todos com preço e link (0 sem preço, 0 sem link, conferido por contagem nesta execução) |
| `scripts/validar_imoveis.py` | Execução registrada em 05/12 e re-executada em 06/12 | Exit 0 nas duas (109 achados: 8 + 35 + 46 + 20), conforme DASHBOARD.md da 002 |
| Relatórios de pesquisa (05/12/2026) | `research_notes/alugueis-ate-600-santa-cruz-rj-20261205-1816/report.md` e `research_notes/compra-apartamentos-casas-terrenos-santa-20261205-2105/report.md` | Fonte dos 109 achados; valores e faixas conferem com RESULTADOS.md e DASHBOARD.md da 002 |
| GitHub, AUTOMACAO_002 | README, FUNCIONAMENTO, IMPLEMENTAÇÃO, PROMPT, TESTES, LIMITAÇÕES, DASHBOARD, dados, scripts, ANALISE | DASHBOARD.md e RESULTADOS.md atualizados para 05/12; ANALISE/ tinha só RESULTADOS.md — os outros 6 arquivos foram criados nesta execução |
| Página Space (slug `alugueis-ate-r-600-santa-cruz-e-arredores`) | Registro da criação em 5/12 | 5 abas (aluguel + compra); atualização semanal aos sábados ~15h58; próxima atualização 12/12/2026 |
| Agendamentos | `alugueis-atualizacao-semanal` | Semanal, sábado ~15h58; próxima execução 12/12/2026 |

## Inventário documentado vs verificado — Automação 002

| Item documentado | Estado | Evidência |
|---|---|---|
| Monitoramento semanal (sábado ~15h58) | CONFIGURADO | Agendamento existe; primeira atualização em 12/12/2026 — ainda não executada |
| 109 achados na pesquisa inicial | VERIFICADO | Contagem por prefixo em `dados/imoveis.md`: 8 + 35 + 46 + 20; todos com preço e link |
| Aluguel até R$ 600 de custo total | VERIFICADO | 8 achados; menor total R$ 350 (com ressalva: encargos não informados) |
| Nenhum apartamento em condomínio em Santa Cruz com total ≤ R$ 600 | VERIFICADO | Menor total verificado: R$ 684 (Estrada dos Palmares) |
| Compra: apartamentos típicos R$ 99 mil–R$ 146 mil em Santa Cruz | VERIFICADO | Relatórios de pesquisa; média VivaReal R$ 139 mil (851 imóveis) |
| Validador executado | VERIFICADO | `validar_imoveis.py`, exit 0, em 05/12 |
| Pasta ANALISE/ por automação | VERIFICADO | 002: RESULTADOS.md existia; os outros 6 arquivos foram criados nesta execução (21h01) |
| Medição de tempo por verificação | PROPOSTO | Tempo da pesquisa inicial não registrado |

## Mapa de divergências

Nenhuma divergência entre fontes na baseline: `dados/imoveis.md`, DASHBOARD.md
da 002, RESULTADOS.md e os relatórios de pesquisa concordam nos 109 achados
e nas faixas. Divergências de conteúdo (entre portais ou entre fontes
secundárias) estão registradas abaixo como limitações, não como erros de
registro.

### D1 — Facebook Marketplace não verificado ao vivo (VERIFICADO, impacto médio)
- O Marketplace exige login e não foi verificado ao vivo na pesquisa de
  05/12. Dois achados de aluguel citam links do Facebook (kitnet Veridiana
  e casa Estrada da Pedra), lidos via links públicos, sem confirmação de
  disponibilidade.
- Ação: na verificação semanal, tentar o acesso; se continuar bloqueado,
  manter a ressalva e não afirmar disponibilidade desses achados.

### D2 — Totais "a confirmar" em parte dos achados de aluguel (VERIFICADO, impacto baixo)
- Em 3 dos 8 achados dentro do teto, condomínio e/ou IPTU não foram
  informados no anúncio (Rua Floriano R$ 350; Rua Antenor Guirlanda R$ 400;
  kitnet Santa Cruz R$ 400). O total registrado é o aluguel, com a ressalva.
- Consequência: o "menor total" (R$ 350) pode subir quando os encargos forem
  conhecidos. Não afirmar que R$ 350 é o custo total fechado.

### D3 — Divergências entre fontes secundárias (VERIFICADO, impacto baixo)
- Teto do FGTS (R$ 1,5 mi vs R$ 2,25 mi) e taxa da Caixa SBPE (10,92% vs
  11,19% a.a.) divergem entre fontes. Registrado em RESULTADOS.md como
  "não foi possível confirmar" — não resolvido em silêncio.

### D4 — Links nem sempre identificam o anúncio individual (VERIFICADO, impacto médio)
- Dos 109 achados, há 63 links únicos. Os 10 URLs repetidos são páginas de
  busca de portal (ex.: listagem do VivaReal de Santa Cruz, buscas do
  QuintoAndar e do Imovelweb), não anúncios individuais.
- Consequência: a dedup por link é NÃO VERIFICÁVEL na baseline, e a
  rastreabilidade do achado até o anúncio exato é parcial — em parte dos
  casos, o link leva à busca, não ao anúncio.
- Ação: nas verificações semanais, trocar o link de busca pelo link do
  anúncio individual quando ele existir; registrar "link de busca" vs
  "link de anúncio" em `dados/imoveis.md`.

## Dimensões de qualidade (resumo)

| Dimensão | Avaliação | Nota |
|---|---|---|
| Completude | 109/109 achados com preço e link; campos "não informado" onde o anúncio omite | Boa |
| Unicidade | Dedup por link NÃO VERIFICÁVEL (63 links únicos em 109 achados; D4) | Parcial |
| Validade | Preços conferem com os relatórios de origem; faixas por bairro conferem | Boa |
| Consistência | `dados/imoveis.md` = DASHBOARD da 002 = RESULTADOS.md = relatórios | Boa |
| Atualidade | Baseline de 05/12/2026; 1ª atualização em 12/12/2026 | Baseline |
| Rastreabilidade | Link em todo achado, mas parte dos links são páginas de busca, não anúncios individuais (D4) | Parcial |
| Cobertura | Facebook Marketplace e QuintoAndar com acesso parcial; demais portais verificados | Parcial |

## Re-verificação em 06/12, 21h01

- `validar_imoveis.py --check` re-executado em 06/12: exit 0, 109
  achados (8 + 35 + 46 + 20), preços, links e privacidade conferem.
- Links únicos recontados: 63 em 109 (D4 inalterado).
- Notion (base Automações, leitura direta em 06/12): 002
  "Implementada" v1.0.0, última execução registrada 2026-12-05.
  Nenhuma tarefa/decisão/incidente novo — Notion não atualizado,
  pela regra dos três destinos. Sem nova coleta até 12/12.

## O que é NÃO VERIFICÁVEL hoje

- Disponibilidade em tempo real de nenhum anúncio (nenhum anunciante contatado, nenhum imóvel visitado).
- Totais fechados dos 3 achados de aluguel com encargos não informados (D2).
- Teto do FGTS e taxa exata da Caixa SBPE (D3).
- Tendência de preço (1 semana de baseline, sem série).
- Segurança por bairro e qualidade de comércio/serviços além do citado nos relatórios.
