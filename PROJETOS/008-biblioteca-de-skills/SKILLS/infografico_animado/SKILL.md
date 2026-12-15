---
name: infografico-animado
description: Criar vídeo curto vertical explicativo com cara de infográfico animado, gráfico que mostra o mecanismo, ritmo rápido em quatro batidas e auto-auditoria de frames, áudio e loudness antes da entrega.
---

# Infográfico Animado (Raio-X 9:16)

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original. Os princípios são de formato; tema, roteiro e gráficos são sempre novos.

## Quando usar

- Vídeo curto vertical explicativo ou de curiosidade, com gráfico que mostra o mecanismo e ritmo rápido. Comece por 10–15s; só alongue depois de teste aprovado.

## Quando não usar

- Para dado sem fonte primária apresentado como fato.
- Para publicar sem aprovação específica do dono.

## Perguntas de adaptação

1. Tema e qual mecanismo o gráfico precisa mostrar?
2. Duração alvo e plataforma? Narração é voz gravada ou TTS?
3. Quais ferramentas estão disponíveis (desenho vetorial com Pillow ou equivalente, FFmpeg, transcrição por palavra, TTS, efeitos sonoros com licença)?

## Formato e zona segura

- 1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo.
- Área útil: x 108–972 (da metade para baixo, até x 930 por causa dos botões laterais), y 220–1470.
- Faixa exclusiva da legenda: y 1330–1460, nunca sobre o gráfico central.

## Direção visual

- Fundo escuro editorial com textura sutil (grade fina, brilho radial na cor da cena); nunca fundo chapado nem vídeo borrado atrás.
- Uma cor de acento por batida (por exemplo: gancho ciano, mecanismo dourado, virada coral, fechamento dourado+ciano); a troca de cor marca a virada.
- Cada cena: etiqueta de contexto em caixa alta + contador/cronômetro vivo no topo quando o tema tem tempo/número; gráfico vetorial animado central (y 440–1140) que mostra o que a voz diz, nunca caixinha de texto no lugar do gráfico; título de 1–3 palavras com uma palavra acesa na cor da cena; legenda palavra por palavra na faixa inferior destacando a palavra falada.
- Movimento contínuo: nada parado por mais de 0,5s (ease-out/mola, barras crescendo, pulso, varredura, partículas leves).

## Roteiro em 4 batidas (12–15s)

1. Gancho imediato com dado/tempo, direto na ação, sem saudação.
2. O mecanismo interno, mostrado no gráfico.
3. A virada ou o erro prático.
4. Síntese memorável ligando os marcos anteriores.

Frases curtas em português natural, sem adjetivos vazios. Dado sem fonte primária não entra como fato.

## Áudio

- Narração gerada em trechos naturais (nunca picotada); tempos por palavra via transcrição com timestamps.
- Efeitos sonoros reais com licença compatível (whoosh de transição, tick de contador, pop de entrada, click de métrica, riser antes da virada, impact no clímax), cue sheet alinhada aos tempos, efeitos 10–14 dB abaixo da voz. Nunca bipes sintetizados.
- Masterize com loudnorm (I=-16, TP=-2) ou o alvo vigente do seu projeto.

## Render em CPU

Desenho vetorial em supersampling 2x, quadros por pipe rawvideo direto ao FFmpeg; evite navegador pesado em CPU. Renderizadores web só se já estiverem rápidos no ambiente.

## Auto-auditoria antes de entregar

- Inspecione quadros em 15/40/70/92% da duração.
- Detecção de trechos pretos sem cortes pretos indevidos.
- Duração áudio × vídeo com diferença menor que 0,15s e loudness conferida.
- Não publicar sem aprovação específica do dono sobre vídeo, legenda e conta.

## Limites honestos

Esta skill não instala ferramentas nem fornece efeitos sonoros licenciados. Precisão do gráfico depende da fonte do dado; sem fonte primária, o número não entra.
