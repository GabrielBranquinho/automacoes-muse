# Métricas — Automação 002
## Versão 1.0.0 — Baseline, 2026-12-05
## Valores de referência: 2026-12-05 (pesquisa inicial). Fontes: dados/imoveis.md, relatórios de pesquisa, validar_imoveis.py

## Como ler este arquivo

- Cada métrica tem definição operacional, fórmula, denominador e estado.
- "Baseline" significa: primeiro registro, sem série anterior para comparar.
- Nenhuma taxa é publicada sem o numerador e o denominador ao lado.
- Preços são preços anunciados, não preços de fechamento.

## Métricas de volume (baseline)

| Métrica | Definição | Fórmula | Valor em 2026-12-05 | Estado |
|---|---|---|---|---|
| Achados registrados | Anúncios registrados em `dados/imoveis.md` | Contagem por prefixo | 109 (8 aluguel + 35 apartamentos + 46 casas + 20 terrenos) | VERIFICADO |
| Achados de aluguel dentro do teto | Achados com custo total ≤ R$ 600/mês | Contagem (ALUGUEL-NN) | 8 | VERIFICADO |
| Achados de compra — apartamentos | Anúncios de apartamentos à venda | Contagem (APTO-NN) | 35 | VERIFICADO |
| Achados de compra — casas | Anúncios de casas à venda | Contagem (CASA-NN) | 46 | VERIFICADO |
| Achados de compra — terrenos | Anúncios de terrenos à venda | Contagem (TERRENO-NN) | 20 | VERIFICADO |
| Achados com preço | Achados com preço registrado | Contagem | 109/109 | VERIFICADO |
| Achados com link | Achados com link registrado | Contagem | 109/109 com link; 63 links únicos — parte dos links são páginas de busca de portal, não anúncios individuais (ver D4) | VERIFICADO (presença); NÃO VERIFICÁVEL (unicidade por link) |

## Métricas de aluguel (baseline)

| Métrica | Definição | Valor em 2026-12-05 | Estado |
|---|---|---|---|
| Menor total dentro do teto | Menor custo total mensal entre os 8 achados | R$ 350 (kitnet, Rua Floriano, Sepetiba; cond./IPTU não informados) | VERIFICADO (com ressalva: encargos não informados) |
| Menor total de apartamento em condomínio em Santa Cruz | Menor custo total (aluguel + condomínio) | R$ 684 (Estrada dos Palmares) — acima do teto de R$ 600 | VERIFICADO |
| Total típico de apartamento em condomínio em Santa Cruz | Faixa típica de custo total | R$ 684–980 | VERIFICADO |
| Aluguel médio de apartamento em Santa Cruz | Média de aluguel (só aluguel, VivaReal/Zap) | R$ 800/mês | VERIFICADO (fonte: portais) |
| Quartos em república com preço verificável | Anúncios individuais com preço | 0 encontrados | VERIFICADO |
| Anúncios mobiliados ≤ R$ 600 | Anúncios mobiliados dentro do teto | 0 encontrados (kitnet mobiliada em Santa Cruz: R$ 990–1.090) | VERIFICADO |

## Métricas de compra (baseline)

| Métrica | Definição | Valor em 2026-12-05 | Estado |
|---|---|---|---|
| Apartamentos em Santa Cruz — típico | Faixa típica (2q, 40–45 m²) | R$ 99 mil–R$ 146 mil | VERIFICADO |
| Apartamentos em Santa Cruz — média VivaReal | Média de 851 imóveis à venda | R$ 139 mil (45 m², R$ 3,1 mil/m²) | VERIFICADO (fonte: VivaReal ao vivo) |
| Apartamentos — menor achado individual | Menor preço com anúncio individual | R$ 47.168 (retomado Caixa, avaliado R$ 138 mil; sem visitação, sem financiamento) | VERIFICADO (com ressalva: retomado) |
| Casas — menor | Menor preço por bairro | Santa Cruz R$ 130 mil; Sepetiba R$ 125 mil; Bangu R$ 100 mil (lista Zap) | VERIFICADO |
| Terrenos — menor | Menor preço | R$ 19.900 (128 m², Rua Nagib Assad, Santa Cruz; R$ 155/m²) | VERIFICADO |
| Terrenos — lote urbano pequeno típico | Faixa de preço e R$/m² | R$ 19,9 mil–R$ 98 mil; R$ 120–R$ 433/m² | VERIFICADO |

## Métricas de confiabilidade (baseline)

| Métrica | Definição | Valor em 2026-12-05 | Estado |
|---|---|---|---|
| Validação dos dados | Execução de `validar_imoveis.py` | Exit 0 (109 achados: 8 + 35 + 46 + 20) | VERIFICADO |
| Portais verificados ao vivo | Portais com leitura direta na pesquisa | VivaReal, Zap, OLX e outros — ver relatórios; Facebook Marketplace NÃO verificado ao vivo (exige login) | PARCIAL |
| Disponibilidade confirmada | Achados com disponibilidade confirmada por contato ou visita | 0 — nenhum anunciante foi contatado, nenhum imóvel visitado | NÃO VERIFICÁVEL (por desenho) |
| Tempo por verificação | Duração da verificação semanal | NÃO MEDIDO | NÃO VERIFICÁVEL |

## Métricas de mudança (a partir da 1ª atualização, 12/12/2026)

| Métrica | Definição | Fórmula | Valor | Estado |
|---|---|---|---|---|
| Achados ativos | Achados da baseline ainda encontrados | Contagem | — | PENDENTE (1ª verificação em 12/12) |
| Achados removidos | Achados da baseline não encontrados | Contagem | — | PENDENTE |
| Achados novos | Achados novos dentro do teto / nas categorias | Contagem | — | PENDENTE |
| Preços alterados | Achados ativos com preço diferente | Contagem | — | PENDENTE |

## O que não é métrica

- Preço de lista não é preço de fechamento.
- "Anúncio encontrado na verificação" não é "imóvel disponível para visita".
- 8 achados dentro do teto não significam 8 imóveis disponíveis — disponibilidade não foi confirmada.
- Faixas de preço da baseline não são previsão de preço futuro.

## Re-verificação em 06/12, 21h01

- Valores da baseline de 05/12 re-verificados sem nova coleta:
  `validar_imoveis.py` exit 0 (109 achados); 63 links únicos em 109.
- Nenhum valor mudou. Próxima medição: verificação semanal de 12/12.
