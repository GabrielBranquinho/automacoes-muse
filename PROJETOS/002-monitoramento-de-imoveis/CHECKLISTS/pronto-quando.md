# Pronto quando — Monitoramento de imóveis

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** do monitoramento de imóveis: a pesquisa periódica de aluguel dentro de um teto de **custo total** (aluguel + condomínio + IPTU, nunca só o aluguel anunciado) e de compra por categoria, numa região definida, com aviso só do que mudou. Cada item só pode ser marcado com evidência observada — anúncio realmente encontrado, custo calculado com os três componentes, link relido. Item marcado por impressão não fecha a instalação; o erro aparece depois como visita a imóvel que já saiu do ar ou "barato" que estoura o teto no condomínio.

Use assim: copie a lista para o registro da sua instalação, marque conforme a evidência aparece e anote onde ela está. Item que não puder ser marcado vira tarefa com motivo exato, nunca item pulado em silêncio. O fluxo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes em [`../TESTES.md`](../TESTES.md).

## A lista

### Critérios (antes de pesquisar)

- [ ] **Entrevista de adaptação respondida e critérios confirmados.**
  Evidência: registro de aluguel, compra ou os dois; teto declarado como custo total ou só aluguel (a distinção muda tudo); região em ordem de proximidade; categorias de compra e teto, se houver; portais e frequência. Reprova se: teto for ambíguo — "até R$ 900" sem dizer se condomínio e IPTU entram dentro ou fora.
- [ ] **Regra do dado ausente escrita: "não informado" nunca vira estimativa.**
  Evidência: regra registrada de que condomínio ou IPTU ausentes no anúncio ficam "não informado" e o custo é declarado incompleto, sem classificação de dentro/fora do teto. Reprova se: custo total for calculado com chute para fechar a conta — soma com parcela inventada decide errado com cara de precisão.

### Primeira pesquisa

- [ ] **Primeira execução completa registrada, só com anúncio realmente encontrado.**
  Evidência: linhas com tipo, bairro, quartos, área, preço, condomínio, IPTU, custo total calculado, data de publicação, link e situação. Reprova se: algum anúncio tiver preço, link ou data inventados ou copiados de memória sem abrir a fonte.
- [ ] **Custo total calculado e separação pelo teto conferida.**
  Evidência: cada aluguel com os três componentes somados; dentro do teto, acima do teto (registrado como referência de mercado, claramente marcado) e custo incompleto (a confirmar) são três situações distintas. Reprova se: preço-isca com condomínio alto aparecer como "dentro do teto" olhando só o aluguel.
- [ ] **Página ou lista de acompanhamento atualizada e relida.**
  Evidência: categorias separadas (aluguel e cada categoria de compra), filtros de preço e proximidade funcionando quando a plataforma permite, e leitura de volta conferindo contagens e links. Reprova se: contagem do cabeçalho não bater com a lista exibida.
- [ ] **Validação dos dados rodada e saída registrada.**
  Evidência: conferência de contagens, preços e links executada (script ou conferência manual declarada), com divergências listadas. Reprova se: link quebrado ou preço divergente da fonte continuar publicado como se estivesse certo.
- [ ] **Divergências e não verificáveis listados.**
  Evidência: portal que exige login fica fora ou marcado não verificado; anúncio sem IPTU aparece como custo incompleto. Reprova se: item não verificável for apresentado como achado confirmado.

### Avisos e conduta

- [ ] **Aviso só de mudança relevante, configurado e testado.**
  Evidência: aviso recebido apenas para achado novo dentro do teto, achado anterior que saiu do ar ou mudança relevante de faixa de preço — distinguindo aviso de mudança de resumo de rotina. Reprova se: toda atualização repetir a lista inteira como se fosse novidade, treinando a pessoa a ignorar o aviso.
- [ ] **Nenhum anunciante contatado e nenhuma visita agendada sem pedido expresso.**
  Evidência: registro sem contato externo; regra escrita de que antes de visitar se confirma preço vigente, endereço exato, condomínio, IPTU e disponibilidade. Reprova se: contato tiver sido feito "para adiantar" sem a pessoa pedir.
- [ ] **Reverificação a cada ciclo: anúncio expirado não fica como ativo.**
  Evidência: ciclo seguinte relê os achados anteriores e marca os que saíram do ar. Reprova se: imóvel alugado há semanas continuar na lista de disponíveis.
- [ ] **Nenhum dado pessoal desnecessário registrado ou publicado.**
  Evidência: varredura sem endereço da pessoa, documento, telefone ou credencial; endereço de anúncio público não é misturado com endereço de quem procura. Reprova se: a página pública revelar onde a pessoa mora ou quanto exatamente pode pagar além do necessário.

## Exemplo preenchido (fictício)

Região, teto e anúncios inventados para mostrar a lista fechada; não são dados de ninguém.

- [x] Critérios confirmados: aluguel com teto de custo total de R$ 1.100 e compra de casa e terreno sem teto; três bairros fictícios em ordem de proximidade; dois portais fictícios; atualização semanal.
- [x] Regra do dado ausente registrada: sem condomínio ou IPTU, custo incompleto e sem classificação.
- [x] Primeira pesquisa: 23 anúncios reais registrados com link e data; 9 de aluguel, 8 casas e 6 terrenos à venda (9+8+6=23).
- [x] Aluguéis separados: 4 dentro do teto (exemplo: R$ 750 + R$ 180 + R$ 90 = R$ 1.020), 3 acima (exemplo: R$ 700 + R$ 350 + R$ 80 = R$ 1.130, preço-isca nomeado), 2 com custo incompleto a confirmar (4+3+2=9).
- [x] Lista relida: contagens do cabeçalho batem com as linhas; filtros de preço e proximidade testados.
- [x] Validação rodada: 1 link quebrado encontrado e corrigido a partir da fonte; nenhum preço divergente restante.
- [x] Um portal com login marcado não verificado, fora da contagem de achados.
- [x] Aviso de teste recebido só com os 4 dentro do teto; nenhum anunciante contatado.
- [x] Varredura sem dado pessoal.

## O que esta lista não prova

Lista fechada prova que a instalação pesquisou e calculou certo na data da conferência; não garante que o imóvel continua disponível nem que o preço anunciado é o final — preços e disponibilidade envelhecem em dias, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Antes de visitar ou pagar qualquer sinal, preço vigente, endereço exato e disponibilidade são reconfirmados na fonte. Mudança de teto, região ou portal reabre os itens afetados.
