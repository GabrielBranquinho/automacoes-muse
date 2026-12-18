---
name: design-visual
description: Criar capas, thumbnails, páginas e peças visuais limpas e técnicas, com uma mensagem por peça, legibilidade em tela pequena e conferência da peça renderizada antes da entrega.
---

# Design Visual

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## O que é, em linguagem simples

É o método para fazer peças visuais — capa, thumbnail (a imagem de vitrine de um vídeo), página, cartaz — que comunicam uma coisa só, com clareza, e continuam legíveis quando aparecem pequenas na tela do celular. A maioria das peças ruins não falha por falta de talento: falha porque tenta dizer três coisas ao mesmo tempo, com texto pequeno demais, contraste fraco e enfeite competindo com a mensagem.

Aqui a regra é simples e dura: uma mensagem por peça, paleta e tipografia consistentes, teste no menor tamanho real de exibição e conferência da peça já renderizada (o arquivo final que o público vê), não só do arquivo-fonte onde ela foi montada.

## Quando usar

- Capas, thumbnails, páginas e peças visuais que precisam ser limpas, técnicas e consistentes.

## Quando não usar

- Para imitar identidade visual, logo ou peça de terceiros.
- Para prometer desempenho (cliques, vendas) a partir do design.

## Perguntas de adaptação

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Qual é a peça, o formato e onde ela vai aparecer (tamanho real de exibição)?
2. Qual é a única mensagem que ela precisa passar?
3. Existe identidade visual sua (paleta, tipografia, logo) ou é para criar do zero?
4. Quais ferramentas estão disponíveis no seu ambiente (geração de imagem, editor, Canva ou equivalente)?
5. Quem aprova a peça exata antes de publicar ou usar em canal público?

## Configuração de exemplo (placeholders)

```yaml
design:
  peca_e_formato: "<o que e, dimensoes e onde aparece>"
  menor_tamanho_de_exibicao: "<o menor tamanho real em que sera vista>"
  mensagem_unica: "<a unica coisa que a peca precisa dizer>"
  identidade_visual: "<paleta, tipografia e logo existentes, ou criar do zero>"
  ferramentas: "<geracao de imagem, editor, Canva ou equivalente>"
  quem_aprova: "<quem aprova a peca exata antes de publicar>"
```

## Passo a passo

1. **Diga as ferramentas antes.** Antes de começar, declare quais ferramentas vai usar — o dono precisa saber o que está gerando a peça e quais licenças estão envolvidas.
2. **Uma mensagem por peça.** Se há duas ideias, são duas peças ou uma hierarquia clara entre elas: uma manda, a outra obedece. Peça que diz tudo não diz nada.
3. **Sistema visual consistente.** Design limpo, técnico e consistente: paleta e tipografia únicas por série, grade e margens seguras (a faixa das bordas onde nada importante pode encostar, porque plataformas cortam e sobrepõem elementos ali).
4. **Legibilidade em tela pequena primeiro.** Contraste e tamanho de texto pensados para o menor tamanho em que a peça será vista, não para o monitor onde ela foi feita. Teste nesse tamanho de verdade.
5. **Sem ruído.** Sem estética genérica de IA nem marcas-d'água; elemento decorativo só se reforçar a mensagem. Enfeite que não ajuda a dizer é concorrência visual.
6. **Confira a peça renderizada.** Não só o arquivo-fonte: abra o arquivo final e olhe texto cortado, contraste, alinhamento e margens. É a renderização que o público vê; é ela que se aprova.

## Mecanismo técnico

Três mecanismos decidem se a peça funciona. O primeiro é hierarquia: o olho entra pelo elemento de maior contraste e tamanho; se três elementos gritam igual, o olho não entra por nenhum. O segundo é redução: uma thumbnail exibida a 160 pixels de largura apaga detalhe fino, texto pequeno e contraste sutil — o que sobra é forma grande, poucas palavras e contraste forte. Projetar no tamanho grande e só encolher é o caminho do fracasso; projetar já pensando no pequeno e conferir reduzido é o método. O terceiro é a diferença entre fonte e render: fonte é a receita (camadas, vetores, texto editável); render é o prato (pixels finais). Corte de margem, fonte substituída e cor deslocada só aparecem no render — por isso a conferência é nele.

## Portões de aprovação

- Publicar ou usar a peça em canal público: aprovação do dono sobre a peça exata.
- Usar imagem, fonte ou logo de terceiros: só com licença confirmada.

## Exemplo preenchido (fictício, completo)

Situação fictícia: thumbnail para o episódio de um podcast fictício de culinária caseira, "Panela de Domingo", sobre o erro que deixa o arroz empapado.

- **Mensagem única:** "Seu arroz empapa por um erro só." Nada de também anunciar o episódio, o convidado e o sorteio na mesma peça.
- **Peça:** 1280×720, exibida na grade de vídeos e, no menor tamanho, a cerca de 160 pixels de largura no celular.
- **Sistema:** paleta da série (fundo creme, texto marrom-escuro, acento laranja), tipografia única da série, grade com margem segura de 48 pixels nas bordas.
- **Composição:** foto de uma panela de arroz à direita ocupando metade da peça; à esquerda, três palavras grandes empilhadas: "ARROZ / EMPAPADO / NUNCA MAIS", com "EMPAPADO" no acento laranja. Nenhum outro texto.
- **Teste de redução:** a peça foi reduzida a 160 pixels de largura e as três palavras continuaram legíveis; a primeira versão tinha uma quarta linha pequena com o nome do episódio, ilegível no tamanho pequeno — foi removida.
- **Conferência do render:** arquivo final aberto e conferido: nenhum texto cortado, contraste do laranja sobre o creme legível, alinhamento dentro da margem. Peça entregue para aprovação da dona sobre o arquivo exato antes de publicar.

## Limites honestos

- Design bem executado não garante clique, alcance ou venda. Caso concreto: a thumbnail perfeita de um vídeo com título fraco continua sem clique, porque os dois trabalham juntos — esta skill cuida da peça, não do pacote inteiro.
- Esta skill não fornece banco de imagens nem licença de fontes; isso depende das ferramentas e licenças do seu ambiente. Fonte bonita sem licença de uso comercial é risco, não recurso.
- Consistência de série exige repetir paleta e tipografia mesmo quando dá vontade de variar: variar toda peça apaga o reconhecimento que a série constrói.
- Legibilidade tem teto físico: abaixo de certo tamanho, só forma e contraste sobrevivem; prometer detalhe fino em thumbnail pequena é prometer o que a tela não entrega.

## Critério de pronto e evidência

Pronto quando: a peça diz uma mensagem só; paleta e tipografia seguem o sistema da série; o teste no menor tamanho real passou com o texto principal legível; o arquivo renderizado foi aberto e conferido (corte, contraste, alinhamento, margens); licenças de imagem e fonte estão confirmadas; a peça exata foi aprovada pelo dono antes de publicar. Evidência: o arquivo final entregue junto do registro da mensagem única, do tamanho testado e da aprovação.

## Erros comuns

- Três mensagens na mesma peça (tema, convidado, data, sorteio): nenhuma é lida.
- Projetar no monitor grande e nunca reduzir: o público vê a peça pequena, não o seu monitor.
- Texto encostado na borda, cortado pela interface da plataforma.
- Trocar paleta e fonte a cada peça da série "para variar".
- Aprovar pelo arquivo-fonte e publicar sem abrir o render: a fonte substituída e a margem cortada só aparecem no arquivo final.
- Usar imagem ou fonte de terceiros sem confirmar a licença.

## Privacidade

Peça pública não carrega dado pessoal: nada de telefone, endereço, documento ou rosto de pessoa real sem decisão e consentimento de quem aparece. Arquivo-fonte com camadas pode guardar mais do que a peça mostra (texto oculto, imagem original); compartilhe o render aprovado, e o fonte só com quem precisa editar. Credencial de ferramenta de design nunca vai em arquivo da peça — só referência ao cofre do ambiente.
