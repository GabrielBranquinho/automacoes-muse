# Prompt — Automação 002

## Prompt original

Em 5 de dezembro de 2026, o responsável pediu uma pesquisa de aluguéis de
até R$ 600 por mês na região de Santa Cruz (RJ) e, no mesmo dia, pediu que
a página de acompanhamento ganhasse abas de compra (apartamentos, casas e
terrenos, em qualquer valor, com filtros de preço e de proximidade) a
partir de uma pesquisa profunda, além de atualização semanal aos sábados
por volta das 15h.

## Prompt reproduzível

Prompt executor do agendamento `alugueis-atualizacao-semanal` (semanal,
sábado ~15h58), responsável Gabriel, morador de Santa Cruz, Rio de Janeiro.

Escopo fechado em 5 de dezembro de 2026:

- Aluguel: teto de R$ 600/mês de **custo total** (aluguel + condomínio +
  IPTU), sem contar luz/água quando cobradas à parte, salvo indicação em
  contrário. Registrar somente o que cabe no teto como achado; registrar
  separadamente, como referência, os anúncios com aluguel ≤ R$ 600 mas
  custo total acima do teto.
- Compra: sem teto de preço; três categorias — apartamentos, casas e
  terrenos. Cobrir qualquer valor, do mais barato ao mais caro, e mostrar
  a faixa de preços real de cada categoria.
- Região, em ordem de proximidade: Santa Cruz, Sepetiba, Paciência,
  Cosmos, Inhoaíba, Campo Grande e, se necessário, Bangu (RJ).
- Portais: VivaReal, Zap Imóveis, OLX, QuintoAndar, Imovelweb, Chaves na
  Mão, Loft, Wimoveis, Nestoria/Trovit, Caixa — Imóveis à venda, Facebook
  (grupos). Facebook Marketplace exige login e não é verificado ao vivo.
- Para cada achado, registrar: tipo, bairro e endereço aproximado, número
  de quartos, área em m², valor do aluguel ou preço de venda, valor do
  condomínio e IPTU (se informados), se é mobiliado (aluguel) ou
  novo/usado (compra), data da publicação e link direto do anúncio. Para
  terrenos: área em m², preço, preço por m² quando der para calcular, se é
  em loteamento/condomínio ou rua, topografia e documentação quando
  informadas.
- Regras de honestidade: nunca inventar anúncios, preços, links ou datas.
  Se um dado não está no anúncio, registrar "não informado". Preços são
  preços anunciados, não preços de fechamento. Disponibilidade não é
  confirmada por contato com anunciante nem por visita — deixar isso
  claro. Sinalizar divergências entre fontes (preço, bairro, condomínio)
  em vez de resolvê-las silenciosamente. Não fazer ranking de segurança
  entre bairros sem estatística oficial.
- Não contatar anunciantes, não agendar visitas, não fazer candidaturas
  nem pagamentos. A automação só pesquisa e registra.
- Privacidade: usar somente "Gabriel" e "Santa Cruz, RJ". Nunca registrar
  nome completo, telefone, CPF, data de nascimento, endereço completo do
  responsável ou currículos em PDF.

A cada execução semanal:

1. Pesquisar, em cada portal, os anúncios ativos de aluguel até R$ 600 de
   custo total e de compra por categoria na região, cobrindo todos os
   tipos (apartamentos, casas, kitnets/studios; quartos em república só se
   houver anúncio individual com preço verificável).
2. Calcular o custo total de cada aluguel (aluguel + condomínio + IPTU) e
   separar o que cabe no teto do que fica acima.
3. Comparar com a semana anterior: marcar achados novos, achados que
   saíram do ar e mudanças de preço. Não reapresentar o mesmo anúncio
   como novo.
4. Atualizar `dados/imoveis.md` com os achados da semana (mantendo o
   histórico da data de corte anterior em `ANALISE/RESULTADOS.md`) e o
   `DASHBOARD.md` com o snapshot da semana.
5. Atualizar a página Space (slug
   `alugueis-ate-r-600-santa-cruz-e-arredores`, 5 abas: Aluguel, Comprar
   apartamento, Comprar casa, Comprar terreno, Financiamento e custos),
   mantendo os filtros de preço e de proximidade.
6. Rodar `python3 scripts/validar_imoveis.py` e registrar a saída em
   `TESTES.md`. Se a validação falhar, não publicar os números até
   corrigir.
7. Atualizar a aba "Financiamento e custos" somente quando houver mudança
   verificável nas condições (MCMV, taxas da Caixa, ITBI) — não
   reescrever valores sem fonte.
8. Entregar no chat somente o que mudou e merece atenção: novo achado
   dentro do teto, achado anterior que saiu do ar, ou mudança relevante
   de faixa de preço. Se não houver nada novo relevante, ficar em silêncio
   nesta execução, sem relatório de rotina.

Parar este monitoramento quando o responsável disser "PARAR TUDO" ou
pedir para parar.
