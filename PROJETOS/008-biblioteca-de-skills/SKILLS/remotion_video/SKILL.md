---
name: remotion-video
description: Criar vídeos programáticos verticais com Remotion, cenas curtas com movimento, legendas em slot fixo e zona segura, gancho no primeiro frame e verificação com ffprobe e frames antes da entrega.
---

# Vídeo com Remotion

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## Quando usar

- Reel animado, legendas dinâmicas ou motion graphics gerados por código, de forma reproduzível.

## Quando não usar

- Para fingir sincronia labial que não existe.
- Para publicar sem aprovação específica do dono.

## Perguntas de adaptação

1. Tema, roteiro e duração alvo? A narração é voz gravada, TTS ou sem voz?
2. Formato de saída (o padrão desta skill é vertical 1080×1920) e onde será publicado?
3. Remotion, FFmpeg/ffprobe e transcrição por palavra já estão disponíveis no seu ambiente?

## Método

1. Diga quais ferramentas vai usar antes de começar.
2. Composição 1080×1920, cenas de 2–3,5s, movimento em toda cena.
3. Legendas de 2–4 palavras em slot fixo e zona segura, sincronizadas com a fala quando houver narração.
4. Gancho no frame 0, microganchos ao longo da peça, payoff e CTA único.
5. Verifique com ffprobe (resolução, codec, áudio) e frames extraídos antes de entregar: sobreposição, zona segura e cena parada.

## Portões de aprovação

- Publicar: aprovação do dono sobre vídeo, legenda e conta exatos.
- Dado factual no roteiro precisa de fonte; sem fonte, não entra como fato.

## Limites honestos

Esta skill não instala Remotion nem garante desempenho do vídeo. Render em CPU pode ser lento; teste curto antes do render completo.
