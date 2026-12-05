# Funcionamento — Automação 002

## Visão geral

Todo sábado por volta das 15h58, o agendamento
`alugueis-atualizacao-semanal` pesquisa os portais de imóveis em busca de
aluguéis até R$ 600/mês de custo total e de imóveis à venda (apartamentos,
casas e terrenos, sem teto de preço) em Santa Cruz e arredores. Os achados
são registrados em `dados/imoveis.md`, o painel em `DASHBOARD.md` é
atualizado com o snapshot da semana e a página Space é atualizada. O
responsável é avisado somente quando há algo que merece atenção.

## Critério de teto — aluguel

| Item | Regra |
|---|---|
| Custo total | Aluguel + condomínio + IPTU. Luz/água à parte, salvo indicação em contrário no anúncio. |
| Teto | R$ 600/mês. Achado com total ≤ R$ 600 entra na lista priorizada; acima disso, fica como referência (não é achado dentro do teto). |
| Condomínio | É o que mais estoura o teto: em Santa Cruz, apartamentos de 2 quartos têm aluguel de R$ 450–600, mas condomínio de R$ 130–520 (mais comum R$ 184–380), com total típico de R$ 684–980. |
| IPTU | Frequentemente isento, R$ 0 ou "não informado" nesses imóveis. Não assumir isenção — pedir o carnê. |

## Classificação dos achados

- **Dentro do teto (aluguel):** custo total ≤ R$ 600, com preço e link registrados. Na pesquisa inicial: 8 achados.
- **Referência acima do teto (aluguel):** aluguel ≤ R$ 600, mas custo total acima de R$ 600. Na pesquisa inicial: o menor total de apartamento em condomínio foi R$ 684 (Estrada dos Palmares).
- **Compra — apartamentos:** sem teto; faixa típica em Santa Cruz R$ 99 mil–R$ 146 mil (2 quartos, 40–45 m²). Na pesquisa inicial: 35 achados.
- **Compra — casas:** sem teto; entrada em Santa Cruz R$ 130 mil–R$ 170 mil. Na pesquisa inicial: 46 achados.
- **Compra — terrenos:** sem teto; lote urbano pequeno R$ 19,9 mil–R$ 98 mil. Na pesquisa inicial: 20 achados.

## Faixas de referência — financiamento e custos (05/12/2026)

| Item | Valor |
|---|---|
| MCMV Faixa 1 | Renda até R$ 3.200/mês |
| MCMV Faixa 2 | Renda de R$ 3.200,01 a R$ 5.000/mês |
| MCMV Faixa 3 | Renda de R$ 5.000,01 a R$ 9.600/mês; teto do imóvel R$ 400 mil |
| MCMV Faixa 4 (Classe Média) | Renda até R$ 13.000/mês; teto do imóvel R$ 600 mil |
| MCMV no Rio (Faixas 1–2) | Imóvel limitado a R$ 275 mil; subsídio de até ~R$ 55 mil |
| Caixa SBPE | Até 80% do valor de avaliação (SAC, entrada mínima de 20%); taxa a partir de ~10,92% a.a. + TR (fontes secundárias, nov/2026) |
| Custos de fechamento (Rio) | ~4%–6% do preço (ITBI 3% + escritura e registro + advogado opcional ~1%) |

Quase todos os apartamentos de Santa Cruz (R$ 99 mil–R$ 172 mil) e as
casas até R$ 275 mil cabem nas Faixas 1–2 do MCMV no Rio; casas de R$ 300
mil–R$ 400 mil cabem na Faixa 3; imóveis de R$ 400 mil–R$ 600 mil, na
Faixa 4. Confirmar na Caixa antes de fechar qualquer negócio.

## Portais pesquisados

VivaReal, Zap Imóveis, OLX, QuintoAndar, Imovelweb, Chaves na Mão, Loft,
Wimoveis, Nestoria/Trovit, Caixa — Imóveis à venda, Facebook (grupos).
Facebook Marketplace exige login e não é verificado ao vivo.

## Fluxo — quem faz o quê

**Pesquisa (todo sábado ~15h58):**
1. Pesquisar em cada portal os anúncios ativos de aluguel até R$ 600 de custo total e de compra por categoria na região.
2. Para cada anúncio, registrar tipo, bairro, endereço aproximado, quartos, área, preço, condomínio, IPTU, mobiliado (aluguel) ou novo/usado (compra), data de publicação e link.
3. Calcular o custo total do aluguel e separar o que cabe no teto do que fica acima.

**Muse — julgamento:**
4. Comparar com a semana anterior: marcar achados novos, achados que saíram do ar e mudanças de preço. Não reapresentar o mesmo anúncio como novo.
5. Sinalizar divergências entre fontes (preço, bairro, condomínio) em vez de resolvê-las silenciosamente.
6. Atualizar `dados/imoveis.md`, `DASHBOARD.md` e a página Space (5 abas, com filtros de preço e de proximidade).

**Validação:**
7. Rodar `python3 scripts/validar_imoveis.py` e registrar a saída em `TESTES.md`. Se a validação falhar, não publicar os números até corrigir.

**Aviso:**
8. Avisar o responsável somente quando há novo achado dentro do teto, achado anterior que saiu do ar, ou mudança relevante de faixa de preço. Sem novidade relevante, não há relatório de rotina.

## Falha

- Se um portal falhar ou um anúncio não abrir, o erro é registrado e nenhum anúncio é inventado.
- Se o preço ou o condomínio não estiver no anúncio, o campo fica como "não informado" — nunca preenchido por inferência.
- Se um anúncio tiver preços divergentes entre fontes (ex.: kitnet "Brisa" em Sepetiba, R$ 420 / R$ 440 / R$ 450), a faixa é registrada com a divergência anotada.
- Anúncios antigos (julho–setembro/2026) têm alta chance de indisponibilidade; a idade é registrada e o achado não é apresentado como confirmado.
- A automação não contata anunciantes, não agenda visitas e não confirma disponibilidade — isso só se verifica por contato ou visita.
