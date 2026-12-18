# Prompt pronto — Design Visual

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo uma peça visual limpa e técnica — capa, thumbnail, página ou cartaz. Em linguagem simples: uma mensagem por peça, paleta e tipografia consistentes, texto que continua legível quando a peça aparece pequena no celular e conferência do arquivo final renderizado, que é o que o público vê, não só do arquivo-fonte onde ela foi montada.

O prompt já carrega as regras que não podem ficar de fora: ferramentas declaradas antes, hierarquia clara, margem segura, teste no menor tamanho real de exibição e licença confirmada para imagem e fonte de terceiros. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<PECA_E_FORMATO>` | Qual é a peça, o formato e onde ela vai aparecer. | thumbnail de 1280 por 720 para o episódio do meu podcast fictício de jardinagem em apartamento |
| `<MENOR_TAMANHO>` | O menor tamanho real em que a peça será vista. | cerca de 160 pixels de largura na grade de vídeos do celular |
| `<MENSAGEM_UNICA>` | A única coisa que a peça precisa dizer. | sua muda murcha não está com sede |
| `<IDENTIDADE_VISUAL>` | Identidade visual existente — paleta, tipografia, logo — ou criar do zero. | a paleta e a tipografia que a série já usa, sem logo novo |
| `<FERRAMENTAS>` | Ferramentas disponíveis no seu ambiente: geração de imagem, editor ou equivalente. | o editor de imagem que eu já uso, com imagem própria da minha muda |
| `<QUEM_APROVA>` | Quem aprova a peça exata antes de publicar ou usar em canal público. | eu aprovo o arquivo final exato antes de publicar |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Design Visual" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Peça e formato: <PECA_E_FORMATO>
- Menor tamanho de exibição: <MENOR_TAMANHO>
- Mensagem única: <MENSAGEM_UNICA>
- Identidade visual: <IDENTIDADE_VISUAL>
- Ferramentas: <FERRAMENTAS>
- Quem aprova: <QUEM_APROVA>

Regras da execução:
- Declare as ferramentas antes de começar: eu preciso saber o que está
  gerando a peça e quais licenças estão envolvidas.
- Uma mensagem por peça. Se há duas ideias, são duas peças ou uma hierarquia
  clara: uma manda, a outra obedece. Peça que diz tudo não diz nada.
- Sistema visual consistente: paleta e tipografia únicas por série, grade e
  margens seguras, a faixa das bordas onde nada importante pode encostar
  porque a plataforma corta e sobrepõe elementos ali.
- Legibilidade em tela pequena primeiro: contraste e tamanho de texto
  pensados para o menor tamanho real de exibição, com teste nesse tamanho de
  verdade, não no monitor onde a peça foi feita.
- Sem ruído: sem estética genérica de IA nem marca-dágua; elemento
  decorativo só se reforçar a mensagem.
- Confira a peça renderizada: abra o arquivo final e olhe texto cortado,
  contraste, alinhamento e margens. É a renderização que o público vê; é ela
  que se aprova.
- Nunca imite identidade visual, logo ou peça de terceiros, e nunca prometa
  desempenho — cliques ou vendas — a partir do design. Imagem, fonte ou logo
  de terceiros só com licença confirmada.
- Publicar ou usar a peça em canal público exige minha aprovação sobre a
  peça exata. Se faltar informação essencial, pergunte antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Design Visual" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Peça e formato: thumbnail de 1280 por 720 para o episódio do meu podcast
  fictício de jardinagem em apartamento
- Menor tamanho de exibição: cerca de 160 pixels de largura na grade de vídeos do
  celular
- Mensagem única: sua muda murcha não está com sede
- Identidade visual: a paleta e a tipografia que a série já usa, sem logo
  novo
- Ferramentas: o editor de imagem que eu já uso, com imagem própria da minha
  muda
- Quem aprova: eu aprovo o arquivo final exato antes de publicar

Regras da execução:
- Declare as ferramentas antes de começar: eu preciso saber o que está
  gerando a peça e quais licenças estão envolvidas.
- Uma mensagem por peça. Se há duas ideias, são duas peças ou uma hierarquia
  clara: uma manda, a outra obedece. Peça que diz tudo não diz nada.
- Sistema visual consistente: paleta e tipografia únicas por série, grade e
  margens seguras, a faixa das bordas onde nada importante pode encostar
  porque a plataforma corta e sobrepõe elementos ali.
- Legibilidade em tela pequena primeiro: contraste e tamanho de texto
  pensados para o menor tamanho real de exibição, com teste nesse tamanho de
  verdade, não no monitor onde a peça foi feita.
- Sem ruído: sem estética genérica de IA nem marca-dágua; elemento
  decorativo só se reforçar a mensagem.
- Confira a peça renderizada: abra o arquivo final e olhe texto cortado,
  contraste, alinhamento e margens. É a renderização que o público vê; é ela
  que se aprova.
- Nunca imite identidade visual, logo ou peça de terceiros, e nunca prometa
  desempenho — cliques ou vendas — a partir do design. Imagem, fonte ou logo
  de terceiros só com licença confirmada.
- Publicar ou usar a peça em canal público exige minha aprovação sobre a
  peça exata. Se faltar informação essencial, pergunte antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: a peça nasce com uma mensagem só, é testada reduzida ao menor tamanho real e o arquivo final renderizado é conferido e entregue para a sua aprovação sobre o arquivo exato.

## Como conferir a resposta do agente

- **Mensagem única** identificável em segundos, sem segunda ideia disputando.
- **Teste de redução feito** no menor tamanho real, com o texto principal legível.
- **Render aberto e conferido:** corte, contraste, alinhamento e margens no arquivo final.
- **Licenças confirmadas** para imagem e fonte que não forem suas.
- **Aprovação sobre o arquivo exato**, não sobre o fonte.

## Limites deste prompt

O prompt pede a peça; design bem executado não garante clique, alcance ou venda — a thumbnail perfeita de um vídeo com título fraco continua sem clique, porque os dois trabalham juntos. A skill não fornece banco de imagens nem licença de fontes, e legibilidade tem teto físico: abaixo de certo tamanho, só forma e contraste sobrevivem. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Três mensagens na mesma peça** — tema, convidado, data, sorteio — e nenhuma é lida.
- **Projetar no monitor grande e nunca reduzir**, quando o público vê a peça pequena.
- **Texto encostado na borda**, cortado pela interface da plataforma.
- **Aprovar pelo arquivo-fonte** e publicar sem abrir o render.

## Critério de pronto e evidência

O pedido está bem executado quando a peça diz uma mensagem só, paleta e tipografia seguem o sistema da série, o teste no menor tamanho real passou com o texto principal legível, o arquivo renderizado foi aberto e conferido, as licenças estão confirmadas e a peça exata foi aprovada por você antes de publicar.

## Privacidade

Peça pública não carrega dado pessoal: nada de telefone, endereço, documento ou rosto de pessoa real sem decisão e consentimento de quem aparece. O arquivo-fonte com camadas pode guardar mais do que a peça mostra; compartilhe o render aprovado. Credencial de ferramenta nunca vai em arquivo da peça. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
