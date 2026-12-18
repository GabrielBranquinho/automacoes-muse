# Metodologia de análise — Monitoramento de imóveis

## Para que serve, em linguagem simples

Este arquivo diz **como medir se o monitoramento está servindo** — e como decidir, com número observado, se teto, região ou portais precisam de ajuste. O monitoramento pesquisa aluguel dentro de um teto de custo total e compra por categoria, e avisa só do que mudou. Sem medição, a conversa vira impressão: "não aparece nada" pode ser teto abaixo do mercado, portal errado ou anúncio que sai do ar antes da atualização semanal — três problemas com três correções diferentes.

A regra de ouro: **número só medido, com fonte e data**. Preço sem data é foto velha apresentada como atual. E nenhuma métrica daqui garante disponibilidade nem preço final: ela mede o processo de pesquisa, não o mercado imobiliário.

## O que se mede: as quatro quantidades

### 1. Achados por situação — dentro, acima e incompleto

**Definição:** por ciclo, anúncios de aluguel separados em dentro do teto de custo total, acima do teto (referência de mercado) e custo incompleto por condomínio ou IPTU não informado. As três parcelas somam o total de aluguéis do ciclo; compra é contada por categoria, separada do aluguel. Todo total exibe a quebra por portal e por bairro.

**Leitura do dado:** muito "incompleto" indica portal que esconde condomínio/IPTU, não falta de imóvel; muito "acima" com custo total perto do teto indica teto colado no mercado; zero dentro por vários ciclos, com cobertura saudável, é dado para a pessoa decidir entre teto, região e espera — decisão dela, nunca afrouxamento silencioso do critério.

### 2. Mudança entre ciclos — o que o aviso realmente capturou

**Definição:** achados novos dentro do teto, achados anteriores que saíram do ar e mudanças relevantes de faixa de preço, ciclo a ciclo, sempre na mesma ordem de portais para a comparação ser válida. Aviso de mudança é distinto de resumo de rotina: mudança interrompe, rotina resume.

**Armadilha:** trocar portal ou ordem no meio da série quebra a comparabilidade. Se a fonte muda, a série nova começa declarada, sem emendar com a antiga como se fosse contínua.

### 3. Frescor — idade do dado quando a pessoa o vê

**Definição:** data de publicação de cada anúncio e data da última reverificação. Anúncio antigo ainda no ar pode ser oportunidade esquecida ou isca de portal; anúncio que some entre ciclos mede a velocidade do mercado naquela faixa. Idade sem data registrada não entra na conta — entra na contagem de registros incompletos.

### 4. Custo e falhas do processo

**Definição:** tempo e token por ciclo, links quebrados encontrados na validação, preços divergentes da fonte, portais fora por login ou bloqueio. Falha conta: anúncio expirado mantido como ativo, custo calculado com parcela estimada e preço-isca classificado dentro do teto entram no relatório com causa, mesmo num ciclo bom.

## Como decidir o ajuste com esses números

- **Zero dentro do teto por vários ciclos:** apresentar o dado com as leituras possíveis (teto abaixo do mercado, região estreita demais, portal sem oferta na faixa) e deixar a pessoa escolher o que mexer. O sistema não decide por ela nem maquia o critério para produzir achado.
- **Incompleto dominando:** trocar ou complementar o portal que esconde condomínio/IPTU ataca a causa; estimar a parcela que falta só produz classificação falsa com aparência de conta fechada.
- **Achado bom saindo do ar antes do aviso:** a frequência semanal é o gargalo; encurtar o ciclo ou avisar na hora do achado dentro do teto são as opções, com o custo de mais interrupções declarado.
- **Preço caindo em anúncios repetidos:** dado de negociação, registrado com as duas datas e os dois preços — nunca resolvido escolhendo o menor como se sempre tivesse sido ele.

Limiares ("três ciclos sem achado pedem revisão de teto") são escolha de quem opera, registrada antes de olhar os ciclos. Limiar inventado depois é justificativa, não critério.

## Exemplo preenchido (fictício)

Ciclos, região e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Período fictício:** 4 ciclos semanais, teto de custo total de R$ 1.100, três bairros fictícios, dois portais fictícios na mesma ordem.

**Achados:** no ciclo 4, 11 aluguéis: 3 dentro do teto, 6 acima, 2 incompletos (3+6+2=11). Compra no mesmo ciclo: 8 casas e 5 terrenos, contados à parte. Nos 4 ciclos, dentro do teto foram 2, 4, 3 e 3 — série estável, sem tendência declarada com só quatro pontos.

**Mudança:** 2 achados novos dentro do teto no ciclo 4; 1 achado do ciclo 3 saiu do ar antes da reverificação; 1 anúncio repetido caiu de R$ 1.180 para R$ 1.090 de custo total entre os ciclos 2 e 4, registrado com as duas datas — e só então entrou no teto.

**Frescor:** dos 3 dentro do teto, publicações de 2, 5 e 19 dias atrás; o de 19 dias foi reverificado na fonte antes do aviso e continuava no ar, marcado como antigo para a pessoa pesar.

**Custo e falhas:** validação encontrou 2 links quebrados em 4 ciclos, corrigidos a partir da fonte; 1 preço-isca (aluguel baixo, condomínio alto) classificado acima do teto pelo custo total, como manda a regra; nenhum anunciante contatado sem pedido.

**Decisão registrada do exemplo:** manter teto, região e frequência; o dado não mostra teto inviável (há achado dentro em todo ciclo) nem portal dominante em incompleto (2 de 11). Remedir em 4 ciclos.

## Registro histórico (rotulado)

A operação original tem registro histórico próprio, com pesquisa inicial e validação por script na pasta legada do repositório. Contagem da época é registro histórico do ambiente do autor, não promessa de quantos achados outra região ou outro teto produzirão — por isso não é copiada para cá como resultado esperado. Quem instala mede os próprios ciclos a partir do próprio registro, com fonte e data em cada anúncio.

## Limites desta metodologia

- **Amostra de bairro é pequena.** Três achados dentro do teto não sustentam "preço médio do bairro"; sustentam só a lista daqueles três, com link e data.
- **Medição não prova causa.** Achados aumentaram depois de trocar de portal pode ser o portal ou pode ser o mês; a comparação declara o que mudou junto.
- **O que não foi registrado não entra.** Anúncio sem data ou sem componente de custo é dado sobre a fonte, não buraco para preencher com estimativa.
