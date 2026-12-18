# Limitações — Monitoramento de imóveis

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que o monitoramento de imóveis **não** garante, mesmo rodando toda semana do jeito certo. Ele serve para você não confundir "anúncio encontrado e registrado" com "imóvel disponível por aquele preço", e para reconhecer as armadilhas clássicas de anúncio — preço-isca, custo escondido, imóvel que já saiu — pelo nome, com a rede de segurança que o método usa em cada uma. Leia antes de ligar a rotina e sempre que um achado parecer bom demais.

## O que este projeto não promete

Não garante que o imóvel continua disponível, que o preço anunciado é o preço final, nem que o anúncio descreve o imóvel real. O monitoramento organiza a busca — região fixa, teto de custo total, categorias de compra, aviso só do que mudou — e a decisão de visitar, negociar e fechar continua sua, com conferência presencial e documental que nenhum anúncio substitui.

## Limite 1 — Preço-isca: o aluguel cabe, o custo total não

**Caso concreto (fictício):** seu teto de custo total é R$ 900. Aparece um apartamento anunciado por R$ 500 de aluguel — parece folga de sobra. No corpo do anúncio: condomínio de R$ 350 e IPTU de R$ 80. Custo total: R$ 930, acima do teto. Quem filtra só pelo aluguel visita imóvel que não pode pagar.

**Por que acontece:** portal ordena e destaca pelo preço do aluguel, e anunciante sabe disso. Condomínio e IPTU ficam em campos menores, às vezes nem preenchidos.

**Mitigação e rede de segurança:** o teto é de **custo total** (aluguel + condomínio + IPTU), calculado para cada anúncio e registrado na página de acompanhamento. Acima do teto não some: pode ficar como referência de mercado, claramente marcado, para você enxergar a faixa real da região sem confundir com opção viável.

## Limite 2 — Custo incompleto não é custo baixo

**Caso concreto (fictício):** anúncio de casa por R$ 650, sem condomínio informado e sem IPTU. A soma conhecida é R$ 650, abaixo do teto de R$ 900 — mas faltam duas parcelas. Classificar como "dentro do teto" seria decidir sem dado; o IPTU sozinho pode passar da folga.

**Por que acontece:** campo vazio no anúncio é ausência de informação, não valor zero. Tratar vazio como zero é o erro que transforma monitoramento em armadilha.

**Mitigação e rede de segurança:** dado ausente fica registrado como **"não informado"**, nunca estimado, e o anúncio recebe a situação "a confirmar (custo incompleto)" com a soma conhecida exibida. Ele não entra na lista de dentro do teto nem é descartado: fica visível para você decidir se vale perguntar ao anunciante — contato que só acontece com seu pedido expresso.

## Limite 3 — Anúncio velho continua no ar depois de o imóvel sair

**Caso concreto (fictício):** o apartamento que cabia no teto foi alugado na terça; o anúncio continua publicado no sábado, quando a rotina semanal roda. O monitoramento registra o achado, avisa como novidade, e você perde tempo ligando para imóvel que não existe mais para você.

**Por que acontece:** portal não sabe que o imóvel saiu até o anunciante baixar o anúncio, e anunciante esquece, ou mantém o anúncio para captar interessados para outros imóveis.

**Mitigação e rede de segurança:** cada ciclo reverifica os achados anteriores e avisa também o que **saiu do ar**, não só o que entrou. Antes de qualquer visita, a regra é confirmar preço vigente, endereço exato, condomínio, IPTU e disponibilidade com o anunciante. Data de publicação é registrada em cada anúncio justamente para você pesar anúncio velho com desconfiança proporcional.

## Limite 4 — Portal com login e anúncio duplicado distorcem a foto da região

**Caso concreto (fictício):** um dos portais da sua região só mostra preço completo para quem entra com conta, e o mesmo apartamento aparece em três portais com fotos cortadas de jeitos diferentes. Sem cuidado, o relatório diz "4 opções no bairro" quando há 2, e silencia sobre o portal que não foi lido.

**Por que acontece:** cada portal tem sua regra de acesso e seu identificador; imobiliária anuncia o mesmo imóvel em todos, e o monitoramento enxerga anúncios, não imóveis.

**Mitigação e rede de segurança:** portal que exige login que você não quer usar fica fora da rotina **declarado** ou marcado como não verificado — nunca contado como lido. Anúncios repetidos são agrupados por características (bairro, quartos, área, preço) antes de qualquer contagem, e a página de acompanhamento mostra a situação de cada um. Cobertura parcial declarada vale mais que cobertura total fingida.

## Limite 5 — Foto e descrição são propaganda, não vistoria

**Caso concreto (fictício):** as fotos mostram sala ampla e cozinha reformada; na visita, a "sala ampla" é foto com lente que estica o ambiente e a reforma é pintura sobre infiltração. O monitoramento registrou área, quartos e preço corretamente — e mesmo assim a realidade era outra.

**Por que acontece:** anúncio é peça de venda. Área pode incluir vaga e varanda, "mobiliado" pode ser um armário, e bairro anunciado pode ser o bairro vizinho, mais valorizado.

**Mitigação e rede de segurança:** o registro guarda só o que o anúncio afirma, como afirmação do anúncio — tipo, bairro, quartos, área, preço, condomínio, IPTU, mobiliado ou novo/usado, data e link — sem transformar propaganda em fato conferido. A conferência de verdade é a visita, que o método nunca agenda nem substitui sem seu pedido expresso.

## Limite 6 — Compra sem teto vira lista infinita; região sem ordem vira bagunça

**Caso concreto (fictício):** você pede "compra em qualquer preço" numa região grande, sem ordem de proximidade. Em poucas semanas a página tem centenas de anúncios, os bons somem no meio e o aviso semanal vira ruído que você para de ler — o monitoramento continua rodando e deixa de servir.

**Por que acontece:** aluguel tem teto natural de custo total; compra, se você não definir categorias e algum critério, não tem filtro nenhum. E proximidade importa: o mesmo preço a 5 minutos e a 50 minutos não é a mesma oferta.

**Mitigação e rede de segurança:** categorias de compra separadas (apartamento, casa, terreno), região registrada em ordem de proximidade e filtros de preço e proximidade na página de acompanhamento. Aviso só de mudança relevante — achado novo dentro do teto, achado anterior fora do ar, mudança relevante de faixa — para o sinal não morrer no ruído.

## Como usar estes limites na prática

1. **Ao configurar:** defina se o teto é custo total (recomendado) e a ordem de proximidade dos bairros. Limites 1, 2 e 6 nascem aqui.
2. **Ao ler o aviso:** "a confirmar (custo incompleto)" e "acima do teto (referência)" são situações legítimas, não defeito do relatório. Desconfie de relatório onde tudo cabe no teto.
3. **Antes de visitar:** confirme preço vigente, endereço exato, condomínio, IPTU e disponibilidade. O monitoramento entrega candidatos; quem confirma é você, com o anunciante.

## Resumo em uma frase

O monitoramento garante busca organizada e custo total calculado com o que o anúncio informa, declarando o que falta e o que saiu do ar; ele não garante disponibilidade, preço final nem que a foto seja o imóvel.
