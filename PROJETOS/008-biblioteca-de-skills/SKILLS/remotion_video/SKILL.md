---
name: remotion-video
description: Criar vídeos programáticos verticais com Remotion, cenas curtas com movimento, legendas em slot fixo e zona segura, gancho no primeiro frame e verificação com ffprobe e frames antes da entrega.
---

# Vídeo com Remotion

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## O que é, em linguagem simples

Remotion é uma ferramenta para fazer vídeo com código: em vez de arrastar clipes numa linha do tempo, você descreve as cenas em componentes (o mesmo jeito de construir uma página), e o programa renderiza quadro a quadro até virar o arquivo de vídeo. A vantagem é reprodutibilidade: trocou o texto, o número ou a cor, renderiza de novo e sai a mesma peça atualizada, sem remontar nada na mão. É o formato certo para série — mesmo esqueleto, conteúdo novo a cada episódio.

Esta skill é o método de usar isso para vídeo vertical curto: cenas curtas com movimento, legenda em lugar fixo, gancho no primeiro frame e verificação do arquivo final antes de entregar.

## Quando usar

- Reel animado, legendas dinâmicas ou motion graphics gerados por código, de forma reproduzível.

## Quando não usar

- Para fingir sincronia labial que não existe.
- Para publicar sem aprovação específica do dono.

## Perguntas de adaptação

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Tema, roteiro e duração alvo? A narração é voz gravada, TTS (voz sintetizada por programa) ou sem voz?
2. Formato de saída (o padrão desta skill é vertical 1080×1920) e onde será publicado?
3. Remotion, FFmpeg/ffprobe e transcrição por palavra já estão disponíveis no seu ambiente?
4. Quem aprova vídeo, legenda e conta exatos antes de publicar?

## Configuração de exemplo (placeholders)

```yaml
remotion:
  tema_e_duracao: "<tema, roteiro e duracao alvo>"
  narracao: "<voz gravada | TTS | sem voz>"
  formato_e_destino: "<ex.: vertical 1080x1920 e onde publica>"
  ferramentas: "<Remotion, FFmpeg/ffprobe, transcricao por palavra>"
  quem_aprova: "<quem aprova video, legenda e conta exatos>"
```

## Passo a passo

1. **Diga as ferramentas antes.** Declare Remotion e ferramentas de verificação antes de começar.
2. **Composição vertical, cenas curtas.** Composição 1080×1920, cenas de 2–3,5s, movimento em toda cena. Cada cena é um componente com entrada, permanência e saída definidos.
3. **Legenda em slot fixo.** Legendas de 2–4 palavras em slot fixo (a faixa reservada da tela, sempre no mesmo lugar) e zona segura, sincronizadas com a fala quando houver narração — a sincronia vem da transcrição por palavra, que diz em que instante cada palavra é dita.
4. **Estrutura da peça.** Gancho no frame 0, microganchos ao longo da peça, payoff (a entrega da promessa) e CTA único no fechamento.
5. **Verifique o render.** Com ffprobe (resolução, codec, áudio) e frames extraídos antes de entregar: sobreposição, zona segura e cena parada. O código estar certo não garante o arquivo certo; quem se entrega é o arquivo.

## Mecanismo técnico

No Remotion, o vídeo é uma função do número do quadro: para cada frame, os componentes calculam posição, opacidade e texto a partir daquele instante. Isso torna a peça determinística e parametrizável — o mesmo componente de legenda serve a série inteira, e corrigir o slot da legenda corrige todos os episódios futuros de uma vez. O preço é o render: cada quadro é desenhado por código, e vídeo longo ou efeito pesado em CPU demora. Por isso o teste curto antes do render completo: renderizar 3 segundos para conferir movimento e legenda custa minutos; descobrir o erro no render de 60 segundos custa a hora.

A legenda em slot fixo é decisão de leitura: o olho sabe onde a palavra vai aparecer e não caça texto pela tela. Sincronizada por transcrição de palavra, ela troca junto com a voz; sem narração, troca no ritmo das cenas, nunca adiantada em relação ao visual que ela nomeia.

## Portões de aprovação

- Publicar: aprovação do dono sobre vídeo, legenda e conta exatos.
- Dado factual no roteiro precisa de fonte; sem fonte, não entra como fato.

## Exemplo preenchido (fictício, completo)

Vídeo fictício de 18 segundos para uma editora fictícia anunciar a contagem regressiva do lançamento de um livro de receitas, sem voz, só texto e movimento.

- **Composição:** 1080×1920, 30 fps; 6 cenas de 3,0s cada, somando 18,0s.
- **Cenas:** cena 1 — gancho no frame 0, a capa do livro entra grande com o texto "FALTAM 7 DIAS"; cena 2 — o número 7 vira 6, 5, 4 em contagem rápida sobre páginas virando; cena 3 — três receitas aparecem em cartões que deslizam; cena 4 — microgancho, "e uma delas leva só 4 ingredientes"; cena 5 — payoff, o cartão da receita de 4 ingredientes abre inteiro; cena 6 — capa de volta com a data do lançamento e o CTA único "Salva para não perder o lançamento".
- **Legendas:** texto de 2–4 palavras por vez no slot fixo inferior, dentro da zona segura, trocando junto com cada cena, sem cobrir a capa nem os cartões.
- **Teste curto:** os primeiros 3 segundos foram renderizados antes e conferidos; o texto do gancho encostava na margem e foi recuado no componente, valendo para a peça inteira.
- **Verificação final:** ffprobe confirmou 1080×1920, H.264, faixa de áudio presente (trilha instrumental licenciada) e duração de 18,0s; frames em 0,5s, 6s, 12s e 17s conferidos sem sobreposição, sem texto fora da zona segura e sem cena parada. Entregue para aprovação de vídeo, legenda e conta exatos.

## Limites honestos

- Esta skill não instala Remotion nem garante desempenho do vídeo. Render em CPU pode ser lento; teste curto antes do render completo.
- Caso concreto: composição com efeito pesado em todos os quadros pode levar muito mais tempo de render do que a duração do vídeo sugere; sem teste curto, o prazo estoura no render final, não no código.
- Vídeo por código brilha em série e em peça parametrizada; para peça única e orgânica, montar na mão pode ser mais rápido que programar componentes.
- Componente reutilizável propaga acerto e erro: legenda fora da zona segura no componente sai errada em todos os episódios até alguém conferir um frame.

## Critério de pronto e evidência

Pronto quando: composição no formato combinado; cenas de 2–3,5s com movimento; legenda de 2–4 palavras em slot fixo e zona segura, sincronizada quando há narração; gancho no frame 0, payoff e CTA único; ffprobe e frames do arquivo final conferidos; dado factual com fonte ou fora do roteiro. Evidência: o arquivo final junto das propriedades lidas pelo ffprobe, dos frames conferidos e da aprovação do dono.

## Erros comuns

- Renderizar a peça inteira sem teste curto e descobrir o erro no fim.
- Legenda mudando de lugar a cada cena, obrigando o olho a caçar texto.
- Cena parada porque o componente só tem entrada e nenhum movimento de permanência.
- Conferir o código e a prévia, nunca o arquivo exportado.
- Fingir sincronia labial de avatar que não está falando aquilo.
- Número ou fato no roteiro sem fonte, com cara de dado medido.

## Privacidade

A peça carrega só o conteúdo dela: nenhum dado pessoal em texto, imagem ou nome de arquivo sem decisão do dono. Se o vídeo mostrar tela de sistema real, use dados fictícios ou decisão registrada. Credencial de ferramenta de render ou TTS nunca vai no código do projeto — só referência ao cofre do ambiente; código de vídeo costuma ser compartilhado, e segredo dentro dele viaja junto.
