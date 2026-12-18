# Prompt pronto — Monitoramento de imóveis

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo o monitoramento de imóveis do seu jeito: toda semana o agente pesquisa os portais que você escolher, soma o custo total de cada aluguel — aluguel mais condomínio mais IPTU — separa o que cabe no seu teto do que é preço-isca e avisa só o que mudou. Você para de abrir portal por portal e de descobrir o condomínio escondido só na visita.

O prompt já carrega as regras que não podem ficar de fora: custo total decide, dado que falta fica "não informado" sem estimativa, custo incompleto não vira "dentro do teto" e nenhum anunciante é contatado sem seu pedido. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: teto, região e categorias precisam estar escritos antes da primeira pesquisa.
2. **Troque os placeholders**: aluguel e/ou compra, teto de custo total, bairros em ordem de proximidade, categorias de compra, portais, frequência e o que merece aviso.
3. **Confira a primeira rodada linha a linha:** a conta do custo total exibida, o item incompleto classificado como "a confirmar" e a contagem por situação batendo com o total.
4. **Decida o aviso:** aviso de mudança só sai com novidade; se quiser prova periódica de que roda, combine um resumo de rotina separado, com frequência própria.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<ALUGUEL_OU_COMPRA>` | O que monitorar: só aluguel, só compra ou os dois, em abas separadas. | aluguel e compra de casa |
| `<TETO_CUSTO_TOTAL>` | Teto mensal do aluguel somando aluguel + condomínio + IPTU. Se o seu teto for só do aluguel, diga isso explicitamente. | R$ 1.100 de custo total |
| `<REGIAO_EM_ORDEM>` | Bairros ou região aceitáveis, em ordem de proximidade, para o filtro e o ranking fazerem sentido. | Jardim Alto, Vila Serena, Parque Novo |
| `<CATEGORIAS_COMPRA>` | Tipos de imóvel de compra e teto de preço, se houver. Sem teto definido, diga "sem teto definido". | casa, sem teto definido |
| `<PORTAIS>` | Portais a pesquisar, sempre na mesma ordem. Diga se algum exige login que você não quer usar. | Portal Imóvel Alfa e Portal Imóvel Beta; sem login |
| `<FREQUENCIA_E_AVISO>` | Frequência da atualização, canal e o que merece aviso de mudança. | semanal; avisar achado novo dentro do teto, queda de preço e anúncio fora do ar |

Seu orçamento, sua região real e suas credenciais ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você monitore imóveis para mim seguindo a skill
"Monitoramento de imóveis" (SKILL.md desta pasta). Leia a skill inteira
antes de agir e faça a entrevista de adaptação comigo antes da
primeira rodada, registrando minhas respostas numa ficha de
configuração confirmada por mim. Campo sem resposta minha vira
pergunta, nunca estimativa.

Meus critérios de partida (confirme e complete na entrevista):
- Monitorar: <ALUGUEL_OU_COMPRA>
- Teto de aluguel: <TETO_CUSTO_TOTAL>
- Região, em ordem de proximidade: <REGIAO_EM_ORDEM>
- Categorias de compra: <CATEGORIAS_COMPRA>
- Portais, sempre nesta ordem: <PORTAIS>
- Frequência e aviso: <FREQUENCIA_E_AVISO>

Regras de cada rodada:
- Pesquise cada portal configurado na mesma ordem e com os mesmos
  filtros toda rodada, para a comparação ser válida. Portal fora do
  ar, com login expirado ou bloqueio é registrado como não pesquisado
  na rodada, sem tentativa em loop e sem fingir cobertura completa.
- Registre só anúncio realmente encontrado, com tipo, bairro,
  quartos, área, preço, condomínio, IPTU, mobiliado ou novo/usado
  conforme a categoria, data de publicação e link. Nunca invente
  anúncio, preço, link ou data. Campo que o anúncio não mostra fica
  "não informado", nunca estimado.
- Calcule o custo total do aluguel: aluguel + condomínio + IPTU, com
  a conta exibida em cada linha. Classifique em três situações:
  dentro do teto, quando o custo total completo cabe; acima do teto,
  quando o custo total completo passa (pode ficar como referência de
  mercado, claramente marcado, sem aviso de achado); a confirmar
  (custo incompleto), quando falta condomínio ou IPTU e a soma
  conhecida ainda não decide. Nunca classifique custo incompleto como
  dentro do teto.
- Compra entra em aba própria por categoria, com área e preço, sem
  misturar com o custo mensal do aluguel.
- Atualize a página de acompanhamento com abas por categoria e
  filtros de preço e proximidade funcionando, e releia a página após
  atualizar. Anúncio de rodada anterior que saiu do ar é marcado como
  fora do ar, nunca mantido como ativo.
- Rode a validação dos dados (contagens por situação, somas e links)
  e registre a saída, incluindo o que falhar. A contagem por situação
  tem que bater com o total de linhas.
- Avise somente mudança relevante: achado novo dentro do teto, achado
  anterior fora do ar e mudança relevante de faixa de preço. Sem
  novidade, silêncio no aviso de mudança; resumo de rotina, se eu
  pedir, é combinado separado com frequência própria. Falha crítica
  da rodada é aviso imediato.
- Nunca contate anunciante nem agende visita sem meu pedido expresso.
  Antes de qualquer visita, confirme preço vigente, endereço exato,
  condomínio, IPTU e disponibilidade. Gasto, sinal ou proposta só com
  minha decisão expressa sobre valor e destino exatos.
- Se faltar informação essencial, pergunte antes de executar. Não
  complete lacuna com o valor mais plausível apresentando como fato.
```

## Exemplo preenchido (fictício)

Bairros, valores e portais abaixo são inventados para mostrar o nível de preenchimento esperado; não são anúncios nem dados de ninguém.

```text
Quero que você monitore imóveis para mim seguindo a skill
"Monitoramento de imóveis" (SKILL.md desta pasta). Leia a skill inteira
antes de agir e faça a entrevista de adaptação comigo antes da
primeira rodada, registrando minhas respostas numa ficha de
configuração confirmada por mim. Campo sem resposta minha vira
pergunta, nunca estimativa.

Meus critérios de partida (confirme e complete na entrevista):
- Monitorar: aluguel e compra de casa, em abas separadas.
- Teto de aluguel: R$ 1.100 por mês de custo total, somando aluguel,
  condomínio e IPTU.
- Região, em ordem de proximidade: Jardim Alto, Vila Serena e
  Parque Novo, todos bairros fictícios deste exemplo.
- Categorias de compra: casa, sem teto de preço definido por
  enquanto.
- Portais, sempre nesta ordem: Portal Imóvel Alfa, depois Portal
  Imóvel Beta. Não use portal que exija meu login; se um deles passar
  a exigir, registre como não pesquisado e me avise.
- Frequência e aviso: atualização semanal; avise achado novo dentro
  do teto, queda relevante de preço e anúncio que saiu do ar. Resumo
  de rotina só no fim do mês, separado do aviso de mudança.

Regras de cada rodada:
- Pesquise cada portal configurado na mesma ordem e com os mesmos
  filtros toda rodada, para a comparação ser válida. Portal fora do
  ar, com login expirado ou bloqueio é registrado como não pesquisado
  na rodada, sem tentativa em loop e sem fingir cobertura completa.
- Registre só anúncio realmente encontrado, com tipo, bairro,
  quartos, área, preço, condomínio, IPTU, mobiliado ou novo/usado
  conforme a categoria, data de publicação e link. Nunca invente
  anúncio, preço, link ou data. Campo que o anúncio não mostra fica
  "não informado", nunca estimado.
- Calcule o custo total do aluguel: aluguel + condomínio + IPTU, com
  a conta exibida em cada linha. Classifique em três situações:
  dentro do teto, quando o custo total completo cabe; acima do teto,
  quando o custo total completo passa, podendo ficar como referência
  de mercado claramente marcada, sem aviso de achado; a confirmar
  (custo incompleto), quando falta condomínio ou IPTU e a soma
  conhecida ainda não decide. Nunca classifique custo incompleto como
  dentro do teto.
- Compra entra em aba própria por categoria, com área e preço, sem
  misturar com o custo mensal do aluguel.
- Atualize a página de acompanhamento com abas por categoria e
  filtros de preço e proximidade funcionando, e releia a página após
  atualizar. Anúncio de rodada anterior que saiu do ar é marcado como
  fora do ar, nunca mantido como ativo.
- Rode a validação dos dados (contagens por situação, somas e links)
  e registre a saída, incluindo o que falhar. A contagem por situação
  tem que bater com o total de linhas.
- Avise somente mudança relevante: achado novo dentro do teto, achado
  anterior fora do ar e mudança relevante de faixa de preço. Sem
  novidade, silêncio no aviso de mudança; o resumo de rotina do fim
  do mês é combinado separado. Falha crítica da rodada é aviso
  imediato.
- Nunca contate anunciante nem agende visita sem meu pedido expresso.
  Antes de qualquer visita, confirme preço vigente, endereço exato,
  condomínio, IPTU e disponibilidade. Gasto, sinal ou proposta só com
  minha decisão expressa sobre valor e destino exatos.
- Se faltar informação essencial, pergunte antes de executar. Não
  complete lacuna com o valor mais plausível apresentando como fato.
```

Resultado esperado desse pedido, em linguagem simples: na primeira rodada o agente devolve o registro com a conta de cada linha — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), 14 aluguéis classificados em 5 dentro do teto, 6 acima e 3 a confirmar, com o preço-isca de R$ 700 virando custo total de R$ 1.210 e ficando fora do aviso de achado.

## Como conferir a resposta do agente

- **Conta exibida:** cada linha mostra aluguel + condomínio + IPTU = custo total; total sem parcelas não se confere.
- **Item incompleto honesto:** falta condomínio ou IPTU, a situação é "a confirmar", nunca "dentro do teto" por otimismo.
- **Contagem que bate:** dentro + acima + a confirmar = total de linhas de aluguel da rodada.
- **Cobertura declarada:** portal não pesquisado aparece nomeado, com o motivo.
- **Aviso enxuto:** só mudança relevante; lista inteira republicada como novidade reprova.

## Limites deste prompt

O prompt pede o monitoramento; ele não garante que o imóvel continue disponível, que o preço anunciado seja o final nem que portal com login seja alcançado. Prova de execução é o registro com contas exibidas, a página relida e a saída da validação — limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Definir o teto só pelo aluguel** sem dizer, e receber achado que estoura no condomínio.
- **Não ordenar os bairros por proximidade**, e o filtro virar lista sem critério.
- **Pedir aviso de tudo toda semana**, até ignorar o canal quando o achado real chegar.
- **Autorizar contato com anunciante no prompt genérico**, em vez de pedir caso a caso.

## Critério de pronto e evidência

O pedido está bem executado quando os critérios estão registrados e confirmados, a primeira rodada declara os portais realmente pesquisados, cada linha tem custo total calculado ou item faltante nomeado, as contagens batem, a página foi relida com filtros funcionando e o aviso corresponde à mudança real.

## Privacidade

Orçamento, região real e credenciais ficam no seu ambiente; o prompt público só carrega o método e exemplos fictícios. Endereço de anúncio não é o seu endereço e os dois nunca se misturam. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
