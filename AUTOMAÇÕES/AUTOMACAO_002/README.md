# Automação 002 — Monitoramento de imóveis — aluguel e compra em Santa Cruz

- ID: AUTOMACAO_002
- Nome: Monitoramento de imóveis — aluguel e compra em Santa Cruz
- Descrição: Monitoramento semanal de imóveis para aluguel até R$ 600/mês de custo total e para compra (apartamentos, casas e terrenos, sem teto de preço) em Santa Cruz e arredores (Sepetiba, Paciência, Cosmos, Inhoaíba, Campo Grande, Bangu), com atualização da página de acompanhamento.
- Problema resolvido: Gabriel mora em Santa Cruz, RJ, e buscava aluguel de até R$ 600/mês de custo total e, em paralelo, um panorama real de compra na região — sem uma visão consolidada, a busca dependia de consultas avulsas em vários portais, com preços que mudam e anúncios que expiram em dias.
- Objetivo: manter atualizada, toda semana, uma página com os melhores achados de aluguel dentro do teto e as faixas reais de compra por categoria, com preços, bairros, links e datas verificáveis, sem inventar anúncios.
- Funcionamento: ver `FUNCIONAMENTO.md`.
- Fluxo de execução: ver `FUNCIONAMENTO.md`.
- Gatilhos: agendamento semanal `alugueis-atualizacao-semanal`, aos sábados por volta das 15h58.
- Condições:
  - Aluguel: teto de R$ 600/mês de **custo total** (aluguel + condomínio + IPTU), sem contar luz/água quando cobradas à parte, salvo indicação em contrário.
  - Compra: sem teto de preço; três categorias — apartamentos, casas e terrenos.
  - Região: Santa Cruz, Sepetiba, Paciência, Cosmos, Inhoaíba, Campo Grande e, se necessário, Bangu (RJ), nessa ordem de proximidade.
  - Portais: VivaReal, Zap Imóveis, OLX, QuintoAndar, Imovelweb, Chaves na Mão, Loft, Wimoveis, Nestoria/Trovit, Caixa — Imóveis à venda, Facebook (grupos; Marketplace exige login e não foi verificado ao vivo na pesquisa inicial).
  - Somente anúncios encontrados nas fontes são registrados. Dado ausente no anúncio é registrado como "não informado", nunca preenchido por inferência.
- Ações executadas:
  1. Pesquisar, em cada portal, os anúncios ativos de aluguel até R$ 600 de custo total e de compra por categoria na região.
  2. Registrar cada achado com tipo, bairro, endereço aproximado, quartos, área, preço, condomínio, IPTU, mobiliado (aluguel) ou novo/usado (compra), data de publicação e link.
  3. Calcular o custo total do aluguel (aluguel + condomínio + IPTU) e separar o que cabe no teto do que fica acima.
  4. Atualizar `dados/imoveis.md` com os achados da semana e o `DASHBOARD.md` com o snapshot.
  5. Atualizar a página Space (slug `alugueis-ate-r-600-santa-cruz-e-arredores`, 5 abas: Aluguel, Comprar apartamento, Comprar casa, Comprar terreno, Financiamento e custos).
  6. Rodar `scripts/validar_imoveis.py` e registrar a saída em `TESTES.md`.
  7. Avisar no chat somente o que mudou e merece atenção: novo achado dentro do teto, achado anterior que saiu do ar, ou mudança relevante de faixa de preço.
- Variáveis:
  - `TETO_ALUGUEL_TOTAL`: R$ 600,00/mês
  - `REGIAO`: Santa Cruz, Sepetiba, Paciência, Cosmos, Inhoaíba, Campo Grande, Bangu (RJ)
  - `CATEGORIAS_COMPRA`: apartamentos, casas, terrenos (sem teto de preço)
  - `FREQUENCIA`: semanal, sábado ~15h58
  - `NOME_AGENDAMENTO`: alugueis-atualizacao-semanal
  - `SPACE_SLUG`: alugueis-ate-r-600-santa-cruz-e-arredores
  - `PORTAIS`: vivareal, zap, olx, quintoandar, imovelweb, chavesnamao, loft, wimoveis, nestoria, trovit, caixa, facebook
- Dependências:
  - Pesquisa na web (portais de imóveis listados acima).
  - Página Space com o slug `alugueis-ate-r-600-santa-cruz-e-arredores` (5 abas, com filtros de preço e de proximidade).
  - Agendamento `alugueis-atualizacao-semanal` (sábado ~15h58).
  - Python 3.12 (somente biblioteca padrão) para `scripts/validar_imoveis.py`.
- Permissões:
  - Leitura pública dos portais de imóveis (sem login; Facebook Marketplace não é acessado porque exige login).
  - Escrita em `dados/imoveis.md`, `DASHBOARD.md` e na página Space desta automação.
  - Nenhuma candidatura, contato com anunciante ou pagamento é feito por esta automação.
- Requisitos Android: não aplicável. A automação roda em pesquisa na web e atualização de página, não no Android.
- Compatibilidade: portais de imóveis listados acima, página Space, agendamento semanal.
- Implementação passo a passo: ver `IMPLEMENTAÇÃO.md`.
- Instruções de utilização:
  - Não é preciso acionar manualmente: a atualização roda todo sábado por volta das 15h58.
  - Para parar, dizer "PARAR TUDO" ou pedir para parar.
  - O responsável é avisado somente quando há mudança relevante: novo achado dentro do teto, achado que saiu do ar, ou mudança de faixa de preço.
  - Antes de visitar qualquer imóvel, confirmar preço vigente, endereço exato, condomínio, IPTU e disponibilidade — anúncios expiram em dias.
- Prompt original: ver `PROMPT.md`.
- Prompt reproduzível: ver `PROMPT.md`.
- Testes realizados: ver `TESTES.md`.
- Resultados: ver `TESTES.md` e `ANALISE/RESULTADOS.md`.
- Limitações: ver `LIMITAÇÕES.md`.
- Solução de problemas: ver `LIMITAÇÕES.md`.
- Segurança e privacidade:
  - Nenhum telefone, CPF, data de nascimento, endereço completo do responsável ou currículo em PDF é registrado nos arquivos do repositório. O responsável aparece somente como "Gabriel".
  - Endereços que aparecem em `dados/imoveis.md` são endereços públicos de anúncios, não o endereço do responsável.
  - A automação nunca inventa anúncios, preços, links ou datas. Se um dado não está no anúncio, fica como "não informado".
  - Nenhum anunciante é contatado e nenhuma visita é agendada por esta automação.
- Histórico de alterações:
  - 2026-12-05: pesquisa inicial de aluguel (8 achados dentro do teto; menor total de apartamento em condomínio R$ 684) e de compra (35 apartamentos, 46 casas, 20 terrenos) concluída; página Space criada com 5 abas.
  - 2026-12-05: automação aprovada pelo responsável; agendamento semanal `alugueis-atualizacao-semanal` criado (sábado ~15h58); documentação criada neste repositório (v0.4.0).
- Status: Implementada
- Versão: 1.0.0
