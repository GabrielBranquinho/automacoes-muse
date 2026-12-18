---
name: design-visual
description: Peças visuais limpas e técnicas: uma mensagem por peça, contraste e legibilidade em tela pequena, sem estética genérica.
---

# Design Visual (skill individual do projeto agregador)

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente de quem escreveu o arquivo. Genérico aqui significa **adaptável** por placeholders, nunca raso: o texto explica em linguagem simples o que a peça precisa fazer e, em linguagem técnica, por que hierarquia, redução e render decidem se ela funciona.

## Relação com a biblioteca de skills (projeto 008) — duplicidade declarada

Esta é a mesma ferramenta que vive na biblioteca de skills do projeto 008, em `PROJETOS/008-biblioteca-de-skills/SKILLS/design_visual/SKILL.md`, com o mesmo `name: design-visual` no frontmatter. A cópia aqui existe porque o projeto 017 é um agregador: a skill roteadora dele escolhe a ferramenta pelo tipo de saída e carrega a skill individual guardada ao lado dela, na pasta `skills/`. Quem baixar só o projeto 017 leva esta skill completa; quem baixar só a biblioteca leva a outra.

As duas versões têm de dizer a mesma coisa sobre método, portões e limites — uma mensagem por peça, sistema visual consistente, teste no menor tamanho real e conferência da peça renderizada são a mesma regra nas duas. Esta versão nomeia um caso que a da biblioteca resume em "sem ruído": quando o estilo pede fidelidade de época, elemento fora de época é ruído e sai da peça. É aplicação da mesma regra, não regra contrária. Se um dia divergirem de verdade, isso é defeito a corrigir no texto divergente, nunca escolher uma em silêncio. Apagar ou renomear uma das cópias é decisão de quem mantém o repositório, não desta skill.

## O que é, em linguagem simples

É o método para fazer peças visuais — capa, thumbnail (a imagem de vitrine de um vídeo), página, cartaz — que comunicam uma coisa só, com clareza, e continuam legíveis quando aparecem pequenas na tela do celular. A maioria das peças ruins não falha por falta de talento: falha porque tenta dizer três coisas ao mesmo tempo, com texto pequeno demais, contraste fraco e enfeite competindo com a mensagem.

Aqui a regra é simples e dura: design limpo, técnico e consistente; uma mensagem por peça; paleta e tipografia consistentes; margens seguras; contraste conferido em tamanho real de tela pequena; e conferência da peça já renderizada (o arquivo final que o público vê), não só do prompt ou do arquivo-fonte onde ela foi montada. Sem marca-d'água, sem estética genérica e sem elemento fora de época quando o estilo pede fidelidade.

## Quando usar

- Capas, thumbnails, páginas e peças visuais que precisam ser limpas, técnicas e consistentes.

## Quando não usar

- Para imitar identidade visual, logo ou peça de terceiros.
- Para prometer desempenho (cliques, vendas) a partir do design.

## Perguntas de adaptação (entrevista)

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Qual é a peça, o formato e onde ela vai aparecer (tamanho real de exibição)?
2. Qual é a única mensagem que ela precisa passar?
3. Existe identidade visual sua (paleta, tipografia, logo) ou é para criar do zero? O estilo pede fidelidade de época?
4. Quais ferramentas estão disponíveis no seu ambiente (geração de imagem, editor, Canva ou equivalente)?
5. Quem aprova a peça exata antes de publicar ou usar em canal público, e onde fica o registro de uso?

## Configuração de exemplo (placeholders)

```yaml
design:
  peca_e_formato: "<o que e, dimensoes e onde aparece>"
  menor_tamanho_de_exibicao: "<o menor tamanho real em que sera vista>"
  mensagem_unica: "<a unica coisa que a peca precisa dizer>"
  identidade_visual: "<paleta, tipografia e logo existentes, ou criar do zero>"
  fidelidade_de_epoca: "<nao | sim, e qual epoca/estilo nao pode ser quebrado>"
  ferramentas: "<geracao de imagem, editor, Canva ou equivalente>"
  quem_aprova: "<quem aprova a peca exata antes de publicar>"
  onde_registro_de_uso: "<arquivo ou espaco do registro de uso>"
```

## Passo a passo

1. **Anuncie as ferramentas antes de começar** (regra comum do projeto agregador): declare o que vai gerar a peça e quais licenças estão envolvidas.
2. **Uma mensagem por peça.** Se há duas ideias, são duas peças ou uma hierarquia clara entre elas: uma manda, a outra obedece. Peça que diz tudo não diz nada.
3. **Sistema visual consistente.** Paleta e tipografia únicas por série, grade e margens seguras (a faixa das bordas onde nada importante pode encostar, porque plataformas cortam e sobrepõem elementos ali).
4. **Legibilidade em tela pequena primeiro.** Contraste e tamanho de texto pensados para o menor tamanho em que a peça será vista, não para o monitor onde ela foi feita. Teste nesse tamanho de verdade.
5. **Sem ruído.** Sem estética genérica de IA nem marcas-d'água; elemento decorativo só se reforçar a mensagem. Quando o estilo pede fidelidade de época, elemento fora de época (um aparelho atual num cartaz de época, por exemplo) é ruído e sai — mesmo que seja útil, como um código escaneável numa peça que finge ser antiga.
6. **Confira a peça renderizada.** Não só o arquivo-fonte nem o prompt: abra o arquivo final e olhe texto cortado, contraste, alinhamento e margens. É a renderização que o público vê; é ela que se aprova. Nada publicado sem aprovação específica da peça exata.

## Mecanismo técnico

Três mecanismos decidem se a peça funciona. O primeiro é hierarquia: o olho entra pelo elemento de maior contraste e tamanho; se três elementos gritam igual, o olho não entra por nenhum. O segundo é redução: uma peça exibida a 160–180 pixels de largura apaga detalhe fino, texto pequeno e contraste sutil — o que sobra é forma grande, poucas palavras e contraste forte. Projetar no tamanho grande e só encolher é o caminho do fracasso; projetar já pensando no pequeno e conferir reduzido é o método. O terceiro é a diferença entre fonte e render: fonte é a receita (camadas, vetores, texto editável); render é o prato (pixels finais). Corte de margem, fonte substituída e cor deslocada só aparecem no render — por isso a conferência é nele.

## Portões de aprovação

- Publicar ou usar a peça em canal público: aprovação do dono sobre a peça exata.
- Usar imagem, fonte ou logo de terceiros: só com licença confirmada.

## Exemplo preenchido (fictício, completo)

Situação fictícia: cartaz vertical para a oficina fictícia de conserto de bicicletas "Pedal Livre", em estilo de cartaz impresso dos anos 1970, para divulgar um mutirão de conserto gratuito.

- **Mensagem única:** "Traga sua bike, saia pedalando." Data e horário entram subordinados, pequenos, embaixo — hierarquia clara, não segunda mensagem competindo.
- **Peça:** 1080×1350, publicada em rede social e, no menor tamanho, vista a cerca de 180 pixels de largura no celular.
- **Sistema:** paleta de época (fundo papel amarelado, tinta verde-escura, acento vermelho-tijolo), tipografia única de cartaz antigo, grade com margem segura de 64 pixels nas bordas.
- **Composição:** desenho de uma bicicleta em traço grosso ocupando a metade inferior; acima, três linhas grandes: "TRAGA SUA BIKE / SAIA / PEDALANDO", com "PEDALANDO" no acento. Embaixo, em corpo bem menor: "Mutirão de conserto — sábado, 9h".
- **Fidelidade de época:** a primeira versão tinha um código escaneável no canto para inscrição; ele quebrava a época do cartaz e ainda exigia celular na mão de quem só estava vendo a peça pequena. Foi removido; a inscrição ficou para a legenda da publicação, fora da peça.
- **Teste de redução:** a peça foi reduzida a 180 pixels de largura e as três linhas principais continuaram legíveis; a linha do mutirão virou detalhe — aceitável, porque ela é informação subordinada, não a mensagem.
- **Conferência do render:** arquivo final aberto e conferido: nenhum texto cortado, contraste do vermelho-tijolo sobre o papel legível, alinhamento dentro da margem, nenhuma marca-d'água. Peça entregue para aprovação do dono sobre o arquivo exato antes de publicar.

## Limites honestos

- Design bem executado não garante clique, alcance ou venda. Caso concreto: o cartaz perfeito publicado com legenda confusa continua sem inscrição, porque peça e legenda trabalham juntas — esta skill cuida da peça, não do pacote inteiro.
- Esta skill não fornece banco de imagens nem licença de fontes; isso depende das ferramentas e licenças do seu ambiente. Fonte bonita sem licença de uso comercial é risco, não recurso.
- Consistência de série exige repetir paleta e tipografia mesmo quando dá vontade de variar: variar toda peça apaga o reconhecimento que a série constrói.
- Legibilidade tem teto físico: abaixo de certo tamanho, só forma e contraste sobrevivem; prometer detalhe fino em peça pequena é prometer o que a tela não entrega.
- Fidelidade de época tem custo: caso concreto, tirar o código escaneável do cartaz de época deixa a peça coerente, mas quem quiser se inscrever precisa de outro caminho — declarado na legenda, não escondido.

## Critério de pronto e evidência

Pronto quando: a peça diz uma mensagem só; paleta e tipografia seguem o sistema da série; fidelidade de época respeitada, quando pedida; o teste no menor tamanho real passou com o texto principal legível; o arquivo renderizado foi aberto e conferido (corte, contraste, alinhamento, margens); licenças de imagem e fonte estão confirmadas; a peça exata foi aprovada pelo dono antes de publicar. Evidência: o arquivo final entregue junto do registro da mensagem única, do tamanho testado, da aprovação e do registro de uso.

## Erros comuns

- Três mensagens na mesma peça (tema, convidado, data, sorteio): nenhuma é lida.
- Projetar no monitor grande e nunca reduzir: o público vê a peça pequena, não o seu monitor.
- Texto encostado na borda, cortado pela interface da plataforma.
- Trocar paleta e fonte a cada peça da série "para variar".
- Elemento fora de época numa peça que pede fidelidade, porque "é prático".
- Aprovar pelo arquivo-fonte ou pelo prompt e publicar sem abrir o render: a fonte substituída e a margem cortada só aparecem no arquivo final.
- Usar imagem ou fonte de terceiros sem confirmar a licença.

## Privacidade

Peça pública não carrega dado pessoal: nada de telefone, endereço, documento ou rosto de pessoa real sem decisão e consentimento de quem aparece. Arquivo-fonte com camadas pode guardar mais do que a peça mostra (texto oculto, imagem original); compartilhe o render aprovado, e o fonte só com quem precisa editar. Credencial de ferramenta de design nunca vai em arquivo da peça — só referência ao cofre do ambiente.
