---
name: remotion-video
description: Vídeo programático vertical com Remotion: cenas curtas, legenda em slot fixo e verificação técnica antes de entregar.
---

# Vídeo com Remotion (skill individual do projeto agregador)

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente de quem escreveu o arquivo. Genérico aqui significa **adaptável** por placeholders, nunca raso: o texto explica em linguagem simples por que fazer vídeo com código e, em linguagem técnica, como composição, legenda em slot fixo e verificação do arquivo final sustentam a entrega.

## Relação com a biblioteca de skills (projeto 008) — duplicidade declarada

Esta é a mesma ferramenta que vive na biblioteca de skills do projeto 008, em `PROJETOS/008-biblioteca-de-skills/SKILLS/remotion_video/SKILL.md`, com o mesmo `name: remotion-video` no frontmatter. A cópia aqui existe porque o projeto 017 é um agregador: a skill roteadora dele escolhe a ferramenta pelo tipo de saída e carrega a skill individual guardada ao lado dela, na pasta `skills/`. Quem baixar só o projeto 017 leva esta skill completa; quem baixar só a biblioteca leva a outra.

As duas versões têm de dizer a mesma coisa sobre método, números, portões e limites — composição 1080×1920, cenas de 2–3,5s, legenda curta em slot fixo e zona segura, gancho no primeiro frame, microganchos, payoff, um único CTA e verificação com sondagem técnica e frames são os mesmos nas duas. Se um dia divergirem, isso é defeito a corrigir no texto divergente, nunca escolher uma em silêncio e deixar a outra velha. Apagar ou renomear uma das cópias é decisão de quem mantém o repositório, não desta skill.

## O que é, em linguagem simples

Remotion é uma ferramenta para fazer vídeo com código: em vez de arrastar clipes numa linha do tempo, você descreve as cenas em componentes (o mesmo jeito de construir uma página), e o programa renderiza quadro a quadro até virar o arquivo de vídeo. A vantagem é reprodutibilidade: trocou o texto, o número ou a cor, renderiza de novo e sai a mesma peça atualizada, sem remontar nada na mão. É o formato certo para série — mesmo esqueleto, conteúdo novo a cada episódio.

Esta skill é o método de usar isso para vídeo vertical curto: cenas curtas com movimento, legenda em lugar fixo, gancho no primeiro frame e verificação técnica do arquivo final antes de entregar.

## Quando usar

- Reel animado, legendas dinâmicas ou motion graphics gerados por código, de forma reproduzível.

## Quando não usar

- Para fingir sincronia labial que não existe.
- Para publicar sem aprovação específica do dono.

## Perguntas de adaptação (entrevista)

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Tema, roteiro e duração alvo? A narração é voz gravada, TTS (voz sintetizada por programa) ou sem voz?
2. Formato de saída (o padrão desta skill é vertical 1080×1920) e onde será publicado?
3. Remotion, FFmpeg/ffprobe e transcrição por palavra já estão disponíveis no seu ambiente?
4. Quem aprova vídeo, legenda e conta exatos antes de publicar, e onde fica o registro de uso?

## Configuração de exemplo (placeholders)

```yaml
remotion:
  tema_e_duracao: "<tema, roteiro e duracao alvo>"
  narracao: "<voz gravada | TTS | sem voz>"
  formato_e_destino: "<ex.: vertical 1080x1920 e onde publica>"
  ferramentas: "<Remotion, FFmpeg/ffprobe, transcricao por palavra>"
  quem_aprova: "<quem aprova video, legenda e conta exatos>"
  onde_registro_de_uso: "<arquivo ou espaco do registro de uso>"
```

## Passo a passo

1. **Anuncie as ferramentas antes de começar** (regra comum do projeto agregador): declare Remotion e ferramentas de verificação antes de rodar qualquer coisa.
2. **Composição vertical, cenas curtas.** Composição 1080×1920, cenas de 2–3,5s, movimento em toda cena. Cada cena é um componente com entrada, permanência e saída definidos.
3. **Legenda em slot fixo.** Legendas curtas, de 2–4 palavras, em slot fixo (a faixa reservada da tela, sempre no mesmo lugar) e zona segura, sincronizadas com a fala quando houver narração — a sincronia vem da transcrição por palavra, que diz em que instante cada palavra é dita.
4. **Estrutura da peça.** Gancho no frame 0 (o primeiro frame já mostra a promessa), microganchos ao longo da peça, payoff (a entrega da promessa) e um único CTA no fechamento.
5. **Teste curto antes do render completo.** Renderize os primeiros segundos, confira movimento e legenda, e só então renderize a peça inteira.
6. **Verifique o render.** Com ffprobe (resolução, codec, áudio, duração) e frames extraídos antes de entregar: sobreposição, zona segura e cena parada. O código estar certo não garante o arquivo certo; quem se entrega é o arquivo. Nada publicado sem aprovação específica de vídeo, legenda e conta exatos.

## Mecanismo técnico

No Remotion, o vídeo é uma função do número do quadro: para cada frame, os componentes calculam posição, opacidade e texto a partir daquele instante. Isso torna a peça determinística e parametrizável — o mesmo componente de legenda serve a série inteira, e corrigir o slot da legenda corrige todos os episódios futuros de uma vez. O preço é o render: cada quadro é desenhado por código, e vídeo longo ou efeito pesado em CPU demora. Por isso o teste curto antes do render completo: renderizar 3 segundos para conferir movimento e legenda custa minutos; descobrir o erro no render de 60 segundos custa a hora.

A legenda em slot fixo é decisão de leitura: o olho sabe onde a palavra vai aparecer e não caça texto pela tela. Sincronizada por transcrição de palavra, ela troca junto com a voz; sem narração, troca no ritmo das cenas, nunca adiantada em relação ao visual que ela nomeia.

## Portões de aprovação

- Publicar: aprovação do dono sobre vídeo, legenda e conta exatos.
- Dado factual no roteiro precisa de fonte; sem fonte, não entra como fato.

## Exemplo preenchido (fictício, completo)

Vídeo fictício de 15 segundos para uma biblioteca comunitária fictícia anunciar a semana de troca de livros usados, sem voz, só texto e movimento.

- **Composição:** 1080×1920, 30 fps; 5 cenas de 3,0s cada, somando 15,0s.
- **Cenas:** cena 1 — gancho no frame 0, uma pilha de livros entra grande com o texto "SEU LIVRO PARADO?"; cena 2 — a pilha se abre em leque e cada capa vira um cartão; cena 3 — microgancho, "troque por um que você ainda não leu"; cena 4 — payoff, dois cartões trocam de lugar e um marcador de página pousa entre eles; cena 5 — pilha de volta, arrumada, com o CTA único "Traga um, leve outro".
- **Legendas:** texto de 2–4 palavras por vez no slot fixo inferior, dentro da zona segura, trocando junto com cada cena, sem cobrir a pilha nem os cartões.
- **Teste curto:** os primeiros 3 segundos foram renderizados antes e conferidos; o texto do gancho encostava na margem e foi recuado no componente, valendo para a peça inteira.
- **Verificação final:** ffprobe confirmou 1080×1920, H.264, faixa de áudio presente (trilha instrumental licenciada) e duração de 15,0s; frames em 0,5s, 4s, 9s e 14s conferidos sem sobreposição, sem texto fora da zona segura e sem cena parada. Entregue para aprovação de vídeo, legenda e conta exatos.

## Limites honestos

- Esta skill não instala Remotion nem garante desempenho do vídeo. Render em CPU pode ser lento; teste curto antes do render completo.
- Caso concreto: composição com efeito pesado em todos os quadros pode levar muito mais tempo de render do que a duração do vídeo sugere; sem teste curto, o prazo estoura no render final, não no código.
- Vídeo por código brilha em série e em peça parametrizada; para peça única e orgânica, montar na mão pode ser mais rápido que programar componentes.
- Componente reutilizável propaga acerto e erro: legenda fora da zona segura no componente sai errada em todos os episódios até alguém conferir um frame.

## Critério de pronto e evidência

Pronto quando: composição no formato combinado; cenas de 2–3,5s com movimento; legenda de 2–4 palavras em slot fixo e zona segura, sincronizada quando há narração; gancho no frame 0, payoff e CTA único; ffprobe e frames do arquivo final conferidos; dado factual com fonte ou fora do roteiro. Evidência: o arquivo final junto das propriedades lidas pelo ffprobe, dos frames conferidos, da aprovação do dono e do registro de uso.

## Erros comuns

- Renderizar a peça inteira sem teste curto e descobrir o erro no fim.
- Legenda mudando de lugar a cada cena, obrigando o olho a caçar texto.
- Cena parada porque o componente só tem entrada e nenhum movimento de permanência.
- Conferir o código e a prévia, nunca o arquivo exportado.
- Fingir sincronia labial de avatar que não está falando aquilo.
- Número ou fato no roteiro sem fonte, com cara de dado medido.

## Privacidade

A peça carrega só o conteúdo dela: nenhum dado pessoal em texto, imagem ou nome de arquivo sem decisão do dono. Se o vídeo mostrar tela de sistema real, use dados fictícios ou decisão registrada. Credencial de ferramenta de render ou TTS nunca vai no código do projeto — só referência ao cofre do ambiente; código de vídeo costuma ser compartilhado, e segredo dentro dele viaja junto.
