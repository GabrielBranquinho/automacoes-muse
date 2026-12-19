# 002 — Monitoramento de imóveis para alugar e comprar

Quem procura imóvel para alugar descobre rápido o truque do anúncio: o aluguel anunciado é baixo, mas o condomínio e o IPTU empurram o custo real para muito acima do que cabe no bolso. E quem procura para comprar perde tempo abrindo os mesmos portais toda semana para ver se apareceu algo novo na região.

Este projeto é um método para um agente de IA pesquisar imóveis por você numa região definida: aluguel sempre julgado pelo **custo total** (aluguel + condomínio + IPTU) contra um teto que você define, e compra separada por categoria (apartamento, casa, terreno). Tudo vai para uma página ou registro de acompanhamento com data e link de cada achado, e o aviso só chega quando algo muda de verdade: achado novo dentro do teto, queda relevante de preço ou anúncio que saiu do ar. Serve para quem tem teto e região claros e quer parar de garimpar portal na mão.

- Categoria: monitoramento
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta; preço e disponibilidade envelhecem em dias, por isso cada achado guarda data e link

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela é autossuficiente: entrevista de adaptação, passo a passo, portões e modelo de registro.
2. Responda à entrevista: aluguel, compra ou os dois; teto de custo total do aluguel; região e ordem de proximidade dos bairros; categorias e teto de compra; portais; frequência; o que merece aviso.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) trocando cada `<...>` pelos seus valores; segredo, se algum portal exigir login, fica só como referência ao cofre, nunca como valor no arquivo.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o fluxo completo.
5. Na primeira rodada, confira alguns achados abrindo os links: preço, condomínio, IPTU e bairro têm que bater com o anúncio.
6. Nas rodadas seguintes, leia só o aviso de mudança; a página de acompanhamento guarda o histórico completo.

Sem conectores, você fornece os links encontrados e a IA calcula custos, classifica e devolve o registro. Sem agendamento, cada rodada é disparada por você, na mesma ordem de portais para a comparação valer.

## Exemplo de uso completo (fictício)

Bairros, valores e links abaixo são inventados para mostrar o método; não são anúncios reais.

**Entrada.** Uma pessoa fictícia define: aluguel com teto de custo total de R$ 900 por mês; região com três bairros fictícios em ordem de proximidade — Jardim Alto, Vila Serena e Parque Novo; compra só de terreno, sem teto definido; atualização semanal.

**O que acontece numa rodada.** A pesquisa encontra, entre outros, três anúncios de aluguel que mostram a regra funcionando:

- Apartamento no Jardim Alto: aluguel R$ 500 + condomínio R$ 350 + IPTU R$ 80 = **R$ 930 de custo total, acima do teto de R$ 900**. É o preço-isca clássico: o anúncio grita "R$ 500", mas o custo real estoura. Fica registrado como acima do teto, referência de mercado, sem aviso de achado.
- Casa na Vila Serena: aluguel R$ 620 + condomínio R$ 0 + IPTU R$ 60 = **R$ 680, dentro do teto**. Entra como achado novo e gera aviso, com link fictício `https://exemplo.invalid/imoveis/casa-vila-serena` e data da rodada.
- Kitnet no Parque Novo: aluguel R$ 550 + IPTU R$ 50, condomínio **não informado**. Soma conhecida de R$ 600, mas custo total incompleto: a situação registrada é "a confirmar (custo incompleto)", porque classificar como dentro do teto sem o condomínio seria decidir sem dado.

Na compra, dois terrenos fictícios entram na aba própria, com área e preço, sem misturar com o aluguel. Um anúncio da semana anterior que saiu do ar é marcado como fora do ar e avisado uma vez, em vez de continuar aparecendo como ativo.

**Resultado entregue.** Registro atualizado com custo total calculado linha a linha, página de acompanhamento por categoria e um aviso curto só com o que mudou: 1 achado novo dentro do teto, 1 anúncio fora do ar, 1 item a confirmar.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: entrevista, cálculo de custo total, situações possíveis e portões (nenhum anunciante contatado sem pedido seu).
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo da rodada semanal, da pesquisa ao aviso de mudança.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — teto, região, categorias e portais comentados, com placeholders.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do registro de achados, com exemplo preenchido e as situações explicadas.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada rodada, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir cobertura e mudança sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: preço-isca, custo incompleto, anúncio expirado.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra no registro público e como conferir.
- [`scripts/README.md`](scripts/README.md) — validador executável sanitizado (contagens, custo total, preço e link) com testes e exemplo fictício; rode `python3 scripts/validar_imoveis.py --check` a partir desta pasta.

## Medição real agregada

O validador deste projeto conferiu uma pesquisa real antes de virar método
público. Só o agregado fica público, sem bairro, preço individual, link ou
teto pessoal: na rodada inicial de 05/12/2026 foram 109 achados validados
(8 aluguéis dentro do teto configurado na época, 35 apartamentos, 46 casas
e 20 terrenos para compra; 8 + 35 + 46 + 20 = 109). Tabela e limites dessa
medição em [`scripts/README.md`](scripts/README.md).

## Como funciona por dentro

O mecanismo é **custo total com dado ausente declarado**. O julgamento nunca usa o aluguel anunciado sozinho: soma aluguel, condomínio e IPTU e compara com o teto. Dado que o anúncio não informa fica "não informado", nunca estimado — e item com custo incompleto não recebe classificação de dentro/fora do teto, porque a soma conhecida não é o custo. A pesquisa roda nos mesmos portais, na mesma ordem, a cada rodada: é isso que torna "novo", "saiu do ar" e "mudou de preço" afirmações conferíveis, e não impressão. Cada achado guarda data de publicação, data da rodada e link, porque preço sem data vira boato em uma semana. Validação de contagens, preços e links fecha a rodada antes do aviso.

## Limites principais

- **Não garante disponibilidade nem preço final.** Anúncio pode sair do ar ou mudar de valor entre rodadas. Caso concreto: o achado dentro do teto de hoje pode estar alugado amanhã; antes de visitar, confirme preço vigente, endereço exato, condomínio, IPTU e disponibilidade.
- **Portal que exige login fica fora ou marcado como não verificado.** Cobertura declarada é só a dos portais realmente pesquisados.
- **Custo incompleto não é custo baixo.** Kitnet sem condomínio informado pode esconder o valor que estoura o teto; o registro diz "a confirmar" em vez de comemorar cedo.
- **Nenhum contato é feito por você.** Anunciante só é contatado e visita só é agendada com pedido expresso seu.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Uma rodada está pronta quando: todos os portais configurados foram pesquisados na ordem combinada; cada achado tem custo total calculado ou situação "a confirmar" com o dado faltante nomeado; anúncios antigos foram reverificados (ativos ou fora do ar); a validação de contagens e links passou; o aviso contém só mudança relevante. A evidência é o registro datado com links em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), conferível anúncio a anúncio.

## Privacidade

Endereço de anúncio público não é o seu endereço e os dois nunca se misturam no registro. Seu teto, sua região de interesse detalhada e qualquer credencial de portal ficam fora de repositório público; senha só como referência ao cofre. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
