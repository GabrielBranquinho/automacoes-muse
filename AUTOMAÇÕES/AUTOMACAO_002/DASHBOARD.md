# Dashboard — Automação 002 — Monitoramento de imóveis (Santa Cruz)

Snapshot com os números da pesquisa inicial. Data de corte: 05/12/2026.
Fontes: relatórios de pesquisa de 05/12/2026 (aluguel e compra),
fontes externas ao repositório, não versionadas. Preços são preços anunciados, não preços de
fechamento. Disponibilidade não foi confirmada por contato com anunciante
nem por visita.

## Aluguel — teto de R$ 600/mês de custo total

- Achados dentro do teto: 8
- Menor total: R$ 350 (kitnet, Rua Floriano, Sepetiba; cond./IPTU não informados)
- Kitnet Santa Cruz mais barata: R$ 400, água inclusa (OLX id 1548324181)
- Kitnet Cosmos: R$ 500, água inclusa (Santa Margarida)
- Kitnet Paciência: R$ 600 exatos (Rua Lidice; condomínio e IPTU isentos)
- Menor total de apartamento em condomínio em Santa Cruz: R$ 684 (Estrada dos Palmares, R$ 500 + condomínio R$ 184) — acima do teto
- Total típico de apartamento em condomínio em Santa Cruz: R$ 684–980
- Aluguel médio de apartamento em Santa Cruz (VivaReal/Zap): R$ 800/mês (só aluguel)
- Quartos em república com preço verificável: nenhum encontrado
- Anúncios mobiliados ≤ R$ 600: nenhum encontrado (kitnet mobiliada em Santa Cruz: R$ 990–1.090)

## Compra — apartamentos (35 achados)

- Santa Cruz (VivaReal, ao vivo): 851 imóveis à venda, valor médio R$ 139 mil, área média 45 m², R$ 3,1 mil/m²
- Típico em Santa Cruz: R$ 99 mil–R$ 146 mil (2 quartos, 40–45 m²)
- Menor achado individual: R$ 47.168 (retomado Caixa, avaliado R$ 138.000; sem visitação, sem financiamento)
- Maior achado individual verificado: R$ 350.000 (Campo Grande, 3 quartos, 82 m²)
- Médias VivaReal por bairro: Paciência R$ 132,5 mil; Cosmos R$ 142,0 mil; Inhoaíba R$ 187,0 mil
- Campo Grande típico: R$ 125 mil–R$ 250 mil; Bangu típico: R$ 140 mil–R$ 330 mil

## Compra — casas (46 achados)

- Santa Cruz: de R$ 130 mil (3 quartos, 180 m², só à vista) a R$ 1.439.000 (300 m², 3 quartos)
- Sepetiba: de R$ 125 mil (2 quartos, 122 m²) a R$ 3.560.000 (354 m², 6 quartos)
- Cosmos/Paciência: duplex de 2 quartos por R$ 133 mil–R$ 240 mil
- Inhoaíba: de R$ 173 mil a R$ 360 mil
- Bangu: R$ 100.000 (2 quartos, 120 m², lista Zap)

## Compra — terrenos (20 achados)

- Menor: R$ 19.900 (128 m², Rua Nagib Assad, Santa Cruz; R$ 155/m²)
- Lote urbano pequeno: R$ 19,9 mil–R$ 98 mil (105–550 m²)
- Lote em condomínio fechado: R$ 280 mil–R$ 400 mil (Reserva das Garças, Ilha de Guaratiba; Cajueiro; Mansões do Varanda)
- Maior: R$ 15.000.000 (200.000 m², área industrial, 5 min da Av. Brasil)
- R$/m² típico de lote de rua em Santa Cruz/Paciência: R$ 120–R$ 433/m²

## Financiamento e custos (referência — 05/12/2026)

- MCMV Faixas 1–4: rendas até R$ 3.200 / 5.000 / 9.600 / 13.000; tetos de imóvel F3 R$ 400 mil e F4 R$ 600 mil; no Rio, F1/F2 limitadas a R$ 275 mil; subsídio até ~R$ 55 mil
- Caixa SBPE: até 80%, entrada mínima 20%, taxa a partir de ~10,92% a.a. + TR (fontes secundárias, nov/2026)
- Custos de fechamento no Rio: ~4%–6% do preço (ITBI 3%)
- Quase toda a oferta de apartamentos de Santa Cruz (R$ 99 mil–R$ 172 mil) e as casas até R$ 275 mil cabem nas Faixas 1–2 do MCMV no Rio

## O que não afirmar

- Não afirmar que os achados estão disponíveis — disponibilidade não foi confirmada por contato nem por visita.
- Não afirmar que existe apartamento em condomínio em Santa Cruz com custo total ≤ R$ 600 — o menor total verificado foi R$ 684.
- Não afirmar ranking de segurança entre bairros — sem estatística oficial.
- Não afirmar taxas exatas de financiamento — os valores são de fontes secundárias e devem ser confirmados na Caixa.
- Não afirmar que preços de lista são preços de fechamento.

## Atualização

- Frequência: semanal, sábado ~15h58 (agendamento `alugueis-atualizacao-semanal`).
- Próxima atualização: 12 de dezembro de 2026.
- Página Space: slug `alugueis-ate-r-600-santa-cruz-e-arredores` (5 abas).
- Validação: `python3 scripts/validar_imoveis.py` — última execução 2026-12-05, exit 0 (109 achados: 8 + 35 + 46 + 20).
