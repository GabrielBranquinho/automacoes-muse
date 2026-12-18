---
name: monitoramento-imoveis
description: Monitorar anúncios de aluguel com teto de custo total mensal verificado e de compra por categoria, em região definida pelo dono, com página de acompanhamento, filtros funcionando e atualização que reporta só o que mudou.
---

# Monitoramento de Imóveis

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir região, teto ou categorias do autor original.

## Quando usar

- Acompanhar aluguéis dentro de um teto de custo total e/ou imóveis para compra numa região, com atualização periódica e preços verificáveis.

## Quando não usar

- Para contatar anunciante, agendar visita ou fechar negócio pelo dono sem aprovação específica.
- Para apresentar preço de lista como anúncio verificado.

## Perguntas de adaptação (obrigatórias antes de começar)

1. Qual região, em ordem de proximidade, e quais bairros estão fora?
2. Qual é o teto de aluguel: custo total mensal (aluguel + condomínio + IPTU) ou só aluguel?
3. Quais categorias de compra acompanhar (apartamento, casa, terreno) e existe teto de preço?
4. Qual cadência de atualização e onde fica a página de acompanhamento?
5. Quais portais usar e algum exige login que você não quer usar?

Registre os parâmetros na configuração acima e nas notas da execução para a próxima rodada repetir o mesmo escopo. Mantenha aluguel e compra separados; nunca misture preço de aluguel com preço de venda.

## Configuração de exemplo (placeholders)

Registre os parâmetros aqui, confirmados pelo dono, para a próxima rodada repetir o mesmo escopo. Campo sem resposta conhecida vira pergunta, nunca presunção; aluguel e compra ficam separados, sem misturar preço de aluguel com preço de venda.

```yaml
imoveis:
  regiao: "<regiao em ordem de proximidade do ponto de referencia; bairros fora>"
  teto_aluguel: "<custo total mensal (aluguel + condominio + IPTU) ou so aluguel, e o valor>"
  categorias_compra: "<apartamento, casa, terreno; teto de preco de compra, se houver>"
  cadencia_e_pagina: "<cadencia de atualizacao e onde fica a pagina de acompanhamento>"
  portais: "<portais a usar; algum exige login que o dono nao quer usar>"
```

## Busque e verifique cada anúncio

- Busque nos portais principais da sua região (por exemplo, no Brasil: VivaReal, Zap Imóveis, OLX, QuintoAndar, Imovelweb, Chaves na Mão e outros que aparecerem).
- Abra cada anúncio antes de reportar. Menção em página de lista é pista, não anúncio verificado; marque como tal.
- Para cada anúncio registre: tipo, bairro, endereço aproximado, quartos, área em m², preço de aluguel ou venda, condomínio, IPTU, custo total mensal (aluguel) ou preço por m² (terreno), mobiliado ou não, data de publicação e link direto.
- Custo total só é confirmado quando aluguel, condomínio e IPTU estão todos declarados. Faltando alguma cobrança, marque o total como "a confirmar" e diga qual cobrança falta. Nunca preencha cobrança faltante por inferência.
- Confira se anúncios já na página continuam ativos e no mesmo preço. Marque anúncio removido ou alugado/vendido como removido, com a data da conferência.
- Nunca invente anúncio, preço ou disponibilidade. Valor não declarado na fonte é "não informado".

## Filtros de preço e proximidade

- Mantenha os filtros da página funcionando: preço máximo, bairro e ordenação por menor preço, maior preço, mais perto do ponto de referência, maior área e, para terreno, menor preço por m².
- Ordene os bairros por proximidade do ponto de referência definido pelo dono.
- Em aluguel, o condomínio costuma ser o que estoura o teto: mostre sempre o total ao lado do aluguel, nunca o aluguel sozinho.

## Financiamento e custos extras (compra)

- Reporte só números vigentes verificados em fonte oficial na data da consulta (programas habitacionais, regras de FGTS quando aplicável, condições do banco e custos de fechamento da sua cidade).
- Sinalize conflito conhecido entre fontes em vez de resolvê-lo em silêncio.
- Marque anúncio "somente à vista" e imóvel retomado/de leilão com seus avisos: pode não haver visita ou financiamento.

## Reconcilie registros antes de reportar

- Compare página de acompanhamento, arquivo de dados e qualquer espelho (notas, planilha, repositório) e liste cada divergência.
- Atualize a página com os valores verificados e a nova data de pesquisa. Mantenha atualizada a seção "o que não pôde ser confirmado".
- Reporte só o que mudou: anúncios novos, removidos e mudanças de preço. Sem mudança, diga em uma linha que a página está atualizada.

## Privacidade

- Nunca publique nome completo, telefone, documento, data de nascimento, endereço completo ou currículo do dono na página, no repositório ou nas notas compartilhadas.
- Endereço que aparece é o endereço público do anúncio, nunca o endereço do dono.
- Antes de qualquer passo para tornar um repositório público, reconfira arquivos e histórico em busca de itens bloqueados.

## Alternativas para resultado melhor

- Quando nenhum anúncio couber no teto no bairro principal, amplie primeiro para os bairros vizinhos mais próximos (kitnets e casas simples sem condomínio de prédio costumam caber) antes de ampliar o preço.
- Mantenha lista curta de anúncios limítrofes (total logo acima do teto) para a próxima atualização, em vez de descartá-los.
- Quando um portal mostrar preço conflitante com outro para o mesmo endereço, reporte os dois valores e marque o total como não verificado.

## Limites honestos

Anúncio expira e preço muda em dias: antes de visitar, confirme preço vigente, endereço exato, condomínio, IPTU e disponibilidade com o anunciante. Esta skill não contata anunciante nem agenda visita.

## Exemplo preenchido (fictício, completo)

Situação fictícia: uma pessoa fictícia acompanha aluguel com teto de custo total mensal de R$ 1.400,00 e compra de apartamento, casa e terreno sem teto de preço, nos bairros fictícios Jardim Aurora e Vila Serena, nessa ordem de proximidade do centro da cidade fictícia onde mora, com atualização semanal na página de acompanhamento e filtros de preço máximo, bairro e ordenação funcionando. Todos os anúncios abaixo são inventados, com link direto fictício registrado na página.

**Aluguel, com o total sempre ao lado do aluguel:**

- **Anúncio A1, Jardim Aurora:** aluguel de R$ 1.100,00, condomínio de R$ 220,00 e IPTU de R$ 80,00, total confirmado de R$ 1.400,00 — exatamente no teto, dentro do critério. Aberto e conferido, com quartos, área, mobiliado ou não e data de publicação registrados.
- **Anúncio A2, Vila Serena:** aluguel de R$ 1.000,00 e condomínio de R$ 250,00, soma conhecida de R$ 1.250,00, mas IPTU não informado no anúncio. O total ficou marcado como "a confirmar", com a cobrança faltante nomeada — sem inferir o IPTU e sem apresentar o anúncio como dentro do teto confirmado.
- **Anúncio A3, Jardim Aurora:** estava na página na rodada anterior e foi marcado como removido, com a data da conferência, depois de a página do anúncio não estar mais ativa.

**Compra, separada do aluguel:**

- **Terreno T1, Vila Serena:** preço de R$ 90.000,00 para 300 metros quadrados, ou seja, R$ 300,00 por metro quadrado, registrado para a ordenação por menor preço por metro quadrado.
- **Apartamento C1, Jardim Aurora:** marcado como "somente à vista", com o aviso de que pode não haver financiamento; nenhum número de programa habitacional, FGTS ou condição de banco foi afirmado sem fonte oficial vigente na data da consulta.

**Reconciliação e reporte só do que mudou:** página, arquivo de dados e notas foram comparados e nenhuma divergência ficou sem lista; a seção "o que não pôde ser confirmado" registra o IPTU do A2. O reporte da rodada traz só as mudanças: 2 anúncios novos (A2 e T1) e 1 removido (A3); A1 e C1, que já estavam na página, continuam ativos e no mesmo preço conferido. Nenhum anunciante foi contatado e nenhuma visita foi agendada: contato e visita só com aprovação específica da pessoa.
