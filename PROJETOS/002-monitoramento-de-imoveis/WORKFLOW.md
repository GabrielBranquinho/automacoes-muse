# Workflow — Monitoramento de imóveis

## Para que serve este arquivo, em linguagem simples

Este arquivo é o **roteiro de execução** do monitoramento de imóveis: toda semana, na mesma ordem, o agente pesquisa os portais configurados, registra só anúncio que realmente encontrou, soma o custo total do aluguel — aluguel mais condomínio mais IPTU — e avisa apenas o que mudou de verdade. É o antídoto contra o anúncio-isca: aquele que grita um aluguel baixo na vitrine e esconde um condomínio que estoura o orçamento.

A regra completa, com a entrevista de adaptação, está em [`SKILL.md`](SKILL.md). Aqui está a sequência: o que cada etapa recebe, o que ela entrega e onde ela para. Quem compara só o aluguel anunciado, ou estima o condomínio que o anúncio não informou, entrega uma lista bonita e uma decisão errada.

## Antes de começar: o que precisa existir

- **Critérios fixados na entrevista de adaptação:** aluguel, compra ou os dois; teto de aluguel como **custo total** (ou só aluguel, se for essa a decisão registrada); região com bairros em ordem de proximidade; categorias de compra (apartamento, casa, terreno) e teto de compra, se houver.
- **Portais configurados em ordem fixa** e a decisão sobre portal que exige login: entra, fica fora ou entra marcado como não verificado.
- **Destino do registro e da página de acompanhamento**, no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md), e o canal de aviso.
- **O que merece aviso**, combinado antes: achado novo dentro do teto, queda relevante de preço, anúncio que saiu do ar.

Sem teto e região escritos, cada rodada pesquisa um mercado diferente e a comparação semana a semana perde o sentido.

## Fluxo passo a passo

### Etapa 1 — Fixar região, teto e categorias

**Entrada:** respostas da entrevista. **Ação:** registrar região em ordem de proximidade, teto de custo total do aluguel e categorias de compra com teto, se houver. Se o teto de compra não foi definido, ele fica registrado como não definido — não vira zero nem infinito silencioso. **Saída:** critérios escritos na configuração, iguais para todas as rodadas até a pessoa mudar. **Portão:** mudar critério no meio da rodada para um achado "caber" reprova a rodada; critério novo vale da próxima, registrado.

### Etapa 2 — Pesquisar cada portal, na mesma ordem

**Entrada:** portais configurados e critérios da etapa 1. **Ação:** pesquisar portal a portal, sempre na mesma ordem e com os mesmos filtros, para a comparação entre semanas ser válida. **Saída:** anúncios encontrados por portal, com origem identificada. **Portão:** portal fora do ar, com login expirado ou bloqueio é registrado como não pesquisado na rodada, sem tentativa em loop e sem fingir cobertura completa; a rodada declara quais portais realmente entraram.

### Etapa 3 — Registrar só anúncio realmente encontrado

**Entrada:** anúncios da etapa 2. **Ação:** registrar cada um com tipo, bairro, quartos, área, preço, condomínio, IPTU, mobiliado ou novo/usado conforme a categoria, data de publicação e link. **Saída:** linhas completas no registro. **Portão:** nunca inventar anúncio, preço, link ou data; campo que o anúncio não mostra fica "não informado", nunca estimado pela média do bairro.

### Etapa 4 — Calcular o custo total e classificar contra o teto

**Entrada:** linhas registradas. **Ação:** somar aluguel + condomínio + IPTU e classificar cada aluguel em uma de três situações: **dentro do teto**, quando o custo total completo é menor ou igual ao teto; **acima do teto**, quando o custo total completo passa do teto — pode ficar registrado como referência de mercado, claramente marcado, sem aviso de achado; **a confirmar (custo incompleto)**, quando falta condomínio ou IPTU e a soma conhecida ainda não decide. **Saída:** situação por linha, com a conta exibida. **Reprova se:** soma conhecida abaixo do teto com item faltando for classificada como "dentro do teto" — isso é decidir sem dado, o erro que este método existe para evitar. Na compra, o preço entra na aba da categoria, sem misturar com o custo mensal do aluguel.

### Etapa 5 — Atualizar a página de acompanhamento

**Entrada:** registro classificado. **Ação:** atualizar a página com abas por categoria e filtros de preço e proximidade funcionando, se a plataforma permitir; anúncio de rodada anterior que saiu do ar é marcado como fora do ar, não mantido como ativo. **Saída:** página relida após a atualização, mostrando o que o registro diz. **Portão:** filtro que não filtra e aba que mistura aluguel com compra reprovam a entrega — página de acompanhamento que não acompanha é enfeite.

### Etapa 6 — Validar os dados e registrar a saída

**Entrada:** registro e página atualizados. **Ação:** rodar a validação de contagens, preços somados e links; registrar o resultado, incluindo o que falhou. **Saída:** contagem por situação que bate com o total de linhas e links conferidos. **Reprova se:** a validação for declarada aprovada sem ter rodado, ou divergência de soma for corrigida em silêncio sem registro.

### Etapa 7 — Avisar só a mudança relevante

**Entrada:** diferença entre esta rodada e a anterior. **Ação:** avisar apenas achado novo dentro do teto, achado anterior que saiu do ar e mudança relevante de faixa de preço, no canal combinado. **Saída:** aviso curto com o que mudou, ou silêncio quando nada relevante mudou. Aqui vale a distinção que evita ruído e evita abandono: **aviso de mudança** só sai com novidade — sem novidade, silêncio, porque aviso semanal idêntico ensina a pessoa a ignorar o canal; **resumo de rotina**, se a pessoa quiser um, é um combinado separado, com frequência própria, e não se confunde com o aviso de mudança. Falha crítica da rodada — nenhum portal pesquisado, por exemplo — é aviso imediato, não silêncio.

## Portões de aprovação (resumo)

- Nenhum anunciante é contatado e nenhuma visita é agendada sem pedido expresso da pessoa.
- Antes de visitar, confirmar preço vigente, endereço exato, condomínio, IPTU e disponibilidade — anúncio é vitrine, não contrato.
- Gasto, sinal ou proposta: só com decisão expressa da pessoa sobre valor e destino exatos.
- Dado ausente fica "não informado"; estimativa disfarçada de fato reprova a linha.

## Exemplo preenchido (fictício)

Bairros, valores e links abaixo são inventados para mostrar o roteiro inteiro; não são anúncios reais.

**Etapa 1 — critérios.** Uma pessoa fictícia define: aluguel com teto de custo total de R$ 1.100 por mês; região com três bairros fictícios em ordem de proximidade — Jardim Alto, Vila Serena e Parque Novo; compra só de casa, sem teto definido; atualização semanal em dois portais fictícios, sempre nessa ordem.

**Etapas 2 e 3 — pesquisa e registro.** A rodada encontra 14 anúncios de aluguel e 3 casas à venda. Cada linha entra com tipo, bairro, quartos, área, preço, condomínio, IPTU, data de publicação e link fictício no domínio de exemplo. Um dos portais pede login que a pessoa decidiu não usar: fica registrado como não pesquisado nesta rodada, e o aviso declara a cobertura parcial.

**Etapa 4 — custo total e classificação.** Três linhas mostram a regra funcionando. Apartamento no Jardim Alto: aluguel R$ 700 + condomínio R$ 420 + IPTU R$ 90 = **R$ 1.210, acima do teto de R$ 1.100** — o anúncio destacava "R$ 700", mas o custo real estoura; fica como referência de mercado, sem aviso de achado. Casa na Vila Serena: aluguel R$ 850 + condomínio R$ 0 + IPTU R$ 70 = **R$ 920, dentro do teto** — achado novo, gera aviso. Kitnet no Parque Novo: aluguel R$ 780 + IPTU R$ 55, condomínio não informado; soma conhecida de R$ 835, mas custo incompleto — situação **"a confirmar (custo incompleto)"**, porque classificar como dentro do teto sem o condomínio seria decidir sem dado. No total da rodada: 5 dentro do teto, 6 acima, 3 a confirmar — 5 + 6 + 3 = 14, batendo com as linhas registradas. As 3 casas à venda entram na aba de compra, com área e preço, sem misturar com o aluguel.

**Etapas 5 e 6 — página e validação.** A página é atualizada com abas de aluguel e compra e filtros de preço e proximidade; um anúncio da semana anterior que saiu do ar é marcado como fora do ar. A validação confere somas, contagens por situação e links, e a saída fica registrada.

**Etapa 7 — aviso.** O aviso da rodada traz só a mudança: 2 achados novos dentro do teto, 1 anúncio anterior fora do ar e 1 item a confirmar que era achado potencial. Na semana seguinte, sem mudança relevante, não sai aviso de mudança; o resumo de rotina, combinado separadamente para o fim do mês, é que prova que o monitoramento continua rodando.

**Resultado do exemplo:** registro com custo total calculado linha a linha, classificação honesta inclusive do item incompleto, página por categoria conferida e aviso curto só do que mudou.

## Limites, com caso concreto

- **Não garante disponibilidade nem preço final.** Caso concreto: a casa de R$ 920 dentro do teto pode ter sido alugada no dia seguinte à rodada; o monitoramento mostra o anúncio como ele estava, e a confirmação antes da visita é etapa obrigatória, não formalidade.
- **Portal que exige login pode ficar fora.** A cobertura declarada é a dos portais realmente pesquisados; rodada parcial se declara parcial.
- **Anúncio omite e enfeita.** Condomínio "a consultar" e área que inclui vaga de garagem são comuns; o método registra o que está escrito e marca o que falta, em vez de completar.
- **Preço anunciado não é custo de morar.** Mudança, caução, fiador e reajuste ficam fora do custo total mensal e precisam ser perguntados antes de qualquer decisão.

Limites completos, com mitigação de cada um, em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns neste roteiro

- **Comparar só o aluguel anunciado** e cair no preço-isca com condomínio alto.
- **Estimar o condomínio que falta** e classificar custo incompleto como dentro do teto.
- **Mudar a ordem dos portais ou os filtros a cada semana**, destruindo a comparação entre rodadas.
- **Manter anúncio expirado como ativo**, gerando aviso de achado que não existe mais.
- **Avisar tudo toda semana**, até a pessoa ignorar o canal — ou nunca avisar, até ela achar que o monitoramento morreu. Aviso de mudança e resumo de rotina são combinados diferentes.
- **Contatar anunciante ou agendar visita por conta própria**, sem pedido expresso.

## Critério de pronto e evidência

Uma rodada está pronta quando: os critérios usados são os registrados, sem ajuste no meio do caminho; os portais pesquisados estão declarados, inclusive o que ficou fora e por quê; cada linha tem custo total calculado com a conta exibida ou situação "a confirmar" nomeando o item que falta; a contagem por situação bate com o total de linhas; a página foi atualizada e relida com filtros funcionando; a validação rodou e a saída está registrada; e o aviso — ou o silêncio — corresponde à diferença real para a rodada anterior. A evidência é o registro linha a linha mais a saída da validação.

## Privacidade

Região, teto e orçamento são dados da pessoa e ficam no ambiente dela; neste projeto público só entra o método, com bairros e valores fictícios declarados. Endereço de anúncio público não é endereço da pessoa e os dois nunca se misturam no registro. Credencial de portal nunca entra em arquivo ou conversa. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
