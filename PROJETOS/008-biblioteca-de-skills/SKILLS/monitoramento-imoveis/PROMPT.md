# Prompt pronto — Monitoramento de Imóveis

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo o monitoramento de anúncios de imóveis numa região definida por você. Em linguagem simples: aluguel acompanhado pelo custo total mensal verificado — aluguel mais condomínio mais IPTU, nunca o aluguel sozinho — e compra acompanhada por categoria, com página de acompanhamento, filtros funcionando e atualização que reporta só o que mudou.

O prompt já carrega as regras que não podem ficar de fora: cada anúncio aberto antes de reportar, cobrança faltante marcada como a confirmar sem inferência e nenhum contato com anunciante sem a sua aprovação. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<REGIAO>` | A região em ordem de proximidade do ponto de referência, e quais bairros estão fora. | bairros fictícios Jardim Aurora e Vila Serena, nessa ordem de proximidade do centro da cidade fictícia onde moro; bairro industrial fora |
| `<TETO_ALUGUEL>` | O teto de aluguel: custo total mensal ou só aluguel, e o valor. | teto de custo total mensal de R$ 1.400,00, somando aluguel, condomínio e IPTU |
| `<CATEGORIAS_COMPRA>` | Categorias de compra a acompanhar e se existe teto de preço. | apartamento, casa e terreno, sem teto de preço de compra, com preço por metro quadrado para terreno |
| `<CADENCIA_E_PAGINA>` | Cadência de atualização e onde fica a página de acompanhamento. | atualização semanal, na página de acompanhamento do projeto, com filtros de preço e bairro |
| `<PORTAIS>` | Quais portais usar e se algum exige login que você não quer usar. | os portais principais da região; portal que exigir login que eu não aprove fica fora, declarado |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Monitoramento de Imóveis" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Região: <REGIAO>
- Teto de aluguel: <TETO_ALUGUEL>
- Categorias de compra: <CATEGORIAS_COMPRA>
- Cadência e página: <CADENCIA_E_PAGINA>
- Portais: <PORTAIS>

Regras da execução:
- Registre os parâmetros nas notas da execução para a próxima rodada repetir
  o mesmo escopo. Mantenha aluguel e compra separados; nunca misture preço
  de aluguel com preço de venda.
- Busque nos portais principais da região e abra cada anúncio antes de
  reportar: menção em página de lista é pista, não anúncio verificado, e é
  marcada como tal. Nunca apresente preço de lista como anúncio verificado.
- Para cada anúncio registre tipo, bairro, endereço aproximado, quartos,
  área, preço, condomínio, IPTU, custo total mensal no aluguel ou preço por
  metro quadrado no terreno, mobiliado ou não, data de publicação e link
  direto.
- Custo total só é confirmado quando aluguel, condomínio e IPTU estão todos
  declarados. Faltando alguma cobrança, marque o total como a confirmar e
  diga qual falta; nunca preencha cobrança faltante por inferência. Valor
  não declarado na fonte é não informado, e anúncio, preço ou
  disponibilidade nunca são inventados.
- Confira se os anúncios já na página continuam ativos e no mesmo preço;
  marque removido, alugado ou vendido como removido, com a data da
  conferência.
- Mantenha os filtros da página funcionando — preço máximo, bairro e
  ordenações por preço, proximidade, área e preço por metro quadrado — e
  mostre sempre o total ao lado do aluguel, porque o condomínio costuma ser
  o que estoura o teto.
- Na compra, reporte só números vigentes verificados em fonte oficial na
  data da consulta, sinalize conflito entre fontes em vez de resolvê-lo em
  silêncio e marque anúncio somente à vista e imóvel retomado ou de leilão
  com seus avisos.
- Antes de reportar, reconcilie página, arquivo de dados e espelhos, liste
  divergências, atualize a seção do que não pôde ser confirmado e reporte só
  o que mudou: novos, removidos e mudanças de preço. Sem mudança, diga em
  uma linha que a página está atualizada.
- Nunca contate anunciante, agende visita ou feche negócio por mim sem
  aprovação específica. Se faltar informação essencial, pergunte antes de
  executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Monitoramento de Imóveis" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Região: bairros fictícios Jardim Aurora e Vila Serena, nessa ordem de
  proximidade do centro da cidade fictícia onde moro; bairro industrial fora
- Teto de aluguel: teto de custo total mensal de R$ 1.400,00, somando aluguel,
  condomínio e IPTU
- Categorias de compra: apartamento, casa e terreno, sem teto de preço de
  compra, com preço por metro quadrado para terreno
- Cadência e página: atualização semanal, na página de acompanhamento do
  projeto, com filtros de preço e bairro
- Portais: os portais principais da região; portal que exigir login que eu
  não aprove fica fora, declarado

Regras da execução:
- Registre os parâmetros nas notas da execução para a próxima rodada repetir
  o mesmo escopo. Mantenha aluguel e compra separados; nunca misture preço
  de aluguel com preço de venda.
- Busque nos portais principais da região e abra cada anúncio antes de
  reportar: menção em página de lista é pista, não anúncio verificado, e é
  marcada como tal. Nunca apresente preço de lista como anúncio verificado.
- Para cada anúncio registre tipo, bairro, endereço aproximado, quartos,
  área, preço, condomínio, IPTU, custo total mensal no aluguel ou preço por
  metro quadrado no terreno, mobiliado ou não, data de publicação e link
  direto.
- Custo total só é confirmado quando aluguel, condomínio e IPTU estão todos
  declarados. Faltando alguma cobrança, marque o total como a confirmar e
  diga qual falta; nunca preencha cobrança faltante por inferência. Valor
  não declarado na fonte é não informado, e anúncio, preço ou
  disponibilidade nunca são inventados.
- Confira se os anúncios já na página continuam ativos e no mesmo preço;
  marque removido, alugado ou vendido como removido, com a data da
  conferência.
- Mantenha os filtros da página funcionando — preço máximo, bairro e
  ordenações por preço, proximidade, área e preço por metro quadrado — e
  mostre sempre o total ao lado do aluguel, porque o condomínio costuma ser
  o que estoura o teto.
- Na compra, reporte só números vigentes verificados em fonte oficial na
  data da consulta, sinalize conflito entre fontes em vez de resolvê-lo em
  silêncio e marque anúncio somente à vista e imóvel retomado ou de leilão
  com seus avisos.
- Antes de reportar, reconcilie página, arquivo de dados e espelhos, liste
  divergências, atualize a seção do que não pôde ser confirmado e reporte só
  o que mudou: novos, removidos e mudanças de preço. Sem mudança, diga em
  uma linha que a página está atualizada.
- Nunca contate anunciante, agende visita ou feche negócio por mim sem
  aprovação específica. Se faltar informação essencial, pergunte antes de
  executar.
```

Resultado esperado desse pedido, em linguagem simples: a página de acompanhamento é atualizada com anúncios abertos e custo total verificado ou a confirmar, filtros funcionando e um reporte curto só do que mudou desde a rodada anterior.

## Como conferir a resposta do agente

- **Total ao lado do aluguel** em todo anúncio de aluguel, nunca o aluguel sozinho.
- **A confirmar nomeado:** cobrança faltante identificada, nenhuma inferência preenchendo o buraco.
- **Anúncio aberto** antes de reportar, com link direto e data de publicação.
- **Filtros funcionando** e bairros ordenados por proximidade do ponto de referência.
- **Reporte só do que mudou**, com a seção do não confirmado atualizada.

## Limites deste prompt

O prompt pede o monitoramento; anúncio expira e preço muda em dias, então antes de visitar confirme preço vigente, endereço exato, condomínio, IPTU e disponibilidade com o anunciante. A skill não contata anunciante nem agenda visita, e preço conflitante entre portais para o mesmo endereço é reportado nos dois valores, com o total marcado como não verificado. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Reportar pelo preço da lista** sem abrir o anúncio.
- **Somar total com cobrança faltante inferida**, apresentando custo confirmado que não é.
- **Misturar aluguel e compra** na mesma lista ou no mesmo preço.
- **Descartar anúncio limítrofe** logo acima do teto em vez de guardá-lo para a próxima atualização.

## Critério de pronto e evidência

O pedido está bem executado quando os parâmetros estão registrados, cada anúncio reportado foi aberto e registrado com custo total confirmado ou a confirmar nomeado, os filtros funcionam, os registros foram reconciliados com divergências listadas e o reporte traz só o que mudou, com a data da pesquisa atualizada.

## Privacidade

Nome completo, telefone, documento, data de nascimento, endereço completo e currículo seus nunca entram na página, no repositório ou nas notas compartilhadas; o endereço exibido é o público do anúncio, nunca o seu. Antes de tornar qualquer repositório público, reconfira arquivos e histórico. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
