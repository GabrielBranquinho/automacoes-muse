# Plano de medição — Automação 002
## Monitoramento de imóveis — aluguel e compra em Santa Cruz e arredores

- Automação: AUTOMACAO_002
- Versão do plano: 1.0.0 — Baseline, 2026-12-05
- Estado: EXECUTADO (pesquisa inicial) e VERIFICADO (109 achados conferidos
  em `dados/imoveis.md` e pelo script `validar_imoveis.py`, exit 0, em 2026-12-05)
- Frequência de atualização deste plano: semanal, na verificação de sábado
  (~15h58, agendamento `alugueis-atualizacao-semanal`), somente quando houver
  mudança de pergunta, decisão ou indicador

## Regra de cadência

A frequência de atualização é específica por automação. A 002 é semanal
(sábado, ~15h58). Não herdar a cadência diária da 001 nem impor a cadência
semanal da 002 a outra automação.

## Matriz perguntas / decisões / dados / indicadores

| # | Pergunta | Decisão que apoia | Indicador | Fórmula | Fonte canônica | Frequência |
|---|---|---|---|---|---|---|
| P1 | Os achados da página continuam ativos e com os mesmos valores? | Manter o achado na página, marcar como removido ou atualizar o preço | Achados ativos / achados da semana anterior; removidos; com preço alterado | Contagem em `dados/imoveis.md` por verificação | `dados/imoveis.md` + portais | Semanal, sábado ~15h58 |
| P2 | Há achados novos dentro do teto de aluguel (R$ 600 de custo total)? | Avisar o responsável e incluir na página | Novos achados de aluguel dentro do teto por semana | Contagem de achados novos com total ≤ R$ 600 | Portais + `dados/imoveis.md` | Semanal |
| P3 | Como estão as faixas de preço de compra por categoria e bairro? | Manter o acompanhamento ou ajustar o foco (categoria/bairro) | Menor, típico e maior preço por categoria (apartamento, casa, terreno) e bairro | Faixas registradas por verificação | `dados/imoveis.md` + relatórios de pesquisa | Semanal |
| P4 | A verificação cobre o que foi prometido? | Corrigir a fonte ou aceitar a limitação | Portais verificados / portais previstos; achados sem preço ou sem link | Contagem por verificação | `validar_imoveis.py` + registro da verificação | Semanal |
| P5 | Quanto custa em tempo? | Vale o esforço? | Minutos por verificação semanal | Tempo registrado por verificação | Registro de execução | Quando houver medição |

## Estado atual de cada pergunta (2026-12-05, baseline)

- P1: BASELINE. 109 achados registrados na pesquisa inicial (8 aluguel + 35
  apartamentos + 46 casas + 20 terrenos). Primeira verificação de
  permanência/remoção/alteração: 12/12/2026.
- P2: BASELINE. 8 achados de aluguel dentro do teto; menor total R$ 350
  (kitnet, Sepetiba). Nenhum apartamento em condomínio em Santa Cruz com
  custo total ≤ R$ 600 — menor total verificado: R$ 684.
- P3: BASELINE. Apartamentos em Santa Cruz: típico R$ 99 mil–R$ 146 mil
  (média VivaReal R$ 139 mil). Casas a partir de ~R$ 100 mil–R$ 130 mil.
  Terrenos urbanos pequenos a partir de R$ 19,9 mil. Ver RESULTADOS.md.
- P4: VERIFICADO (baseline). 109/109 achados com preço e link; 0 sem preço,
  0 sem link. Limitações: Facebook Marketplace não verificado ao vivo
  (exige login); QuintoAndar com dados parciais; disponibilidade de nenhum
  anúncio confirmada por contato ou visita.
- P5: NÃO MEDIDO. Tempo da pesquisa inicial não foi registrado por etapa.

## O que este plano não cobre

- Análise econômica (tipo E): proposta, sem dados. Só entra quando P5 tiver medição.
- Análise preditiva (tipo H): proposta futura. Não usar com 1 semana de baseline.
- Comparação com a 001: automações diferentes (vagas diárias vs imóveis
  semanais); comparar só método, nunca os números.
- Disponibilidade em tempo real: nenhum anunciante é contatado e nenhum
  imóvel é visitado; "ativo" significa "anúncio encontrado na verificação",
  não "disponível para visita".

## Re-verificação em 06/12, 21h01

- Sem nova coleta desde a baseline de 05/12; plano inalterado.
  Próxima execução da medição: verificação semanal de 12/12/2026.
