---
name: infografico-animado
description: Criar vídeo curto vertical explicativo com cara de infográfico animado, gráfico que mostra o mecanismo, ritmo rápido em quatro batidas e auto-auditoria de frames, áudio e loudness antes da entrega.
---

# Infográfico Animado (Raio-X 9:16)

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original. Os princípios são de formato; tema, roteiro e gráficos são sempre novos.

## O que é, em linguagem simples

É um vídeo vertical curto que explica como algo funciona por dentro — um "raio-X" do mecanismo. Em vez de uma pessoa falando para a câmera, quem fala é o gráfico: setas, barras, contadores e desenhos vetoriais animados mostrando exatamente o que a voz está dizendo, sobre fundo escuro editorial, com legenda palavra por palavra embaixo.

O ritmo é rápido e tem forma fixa: quatro batidas em 12–15 segundos — gancho, mecanismo, virada e síntese. Cada batida tem sua cor de acento, e a troca de cor marca a virada. Comece por 10–15s; só alongue depois de teste aprovado.

## Quando usar

- Vídeo curto vertical explicativo ou de curiosidade, com gráfico que mostra o mecanismo e ritmo rápido. Comece por 10–15s; só alongue depois de teste aprovado.

## Quando não usar

- Para dado sem fonte primária apresentado como fato.
- Para publicar sem aprovação específica do dono.

## Perguntas de adaptação

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Tema e qual mecanismo o gráfico precisa mostrar?
2. Duração alvo e plataforma? Narração é voz gravada ou TTS (voz sintetizada por programa)?
3. Quais ferramentas estão disponíveis (desenho vetorial com Pillow ou equivalente, FFmpeg, transcrição por palavra, TTS, efeitos sonoros com licença)?
4. Qual é a fonte primária de cada dado ou número que entra no roteiro?
5. Quem aprova vídeo, legenda e conta antes de publicar?

## Configuração de exemplo (placeholders)

```yaml
infografico:
  tema_e_mecanismo: "<o que o grafico precisa mostrar por dentro>"
  duracao_e_plataforma: "<ex.: 12-15s, video vertical 9:16>"
  narracao: "<voz gravada | TTS, e qual ferramenta>"
  ferramentas: "<desenho vetorial, FFmpeg, transcricao por palavra, efeitos licenciados>"
  fontes_dos_dados: "<fonte primaria de cada numero do roteiro>"
  quem_aprova: "<quem aprova video, legenda e conta>"
```

## Formato e zona segura

- 1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo.
- Área útil: x 108–972 (da metade para baixo, até x 930 por causa dos botões laterais), y 220–1470. Fora disso, a interface da plataforma cobre o conteúdo.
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

- Narração gerada em trechos naturais (nunca picotada); tempos por palavra via transcrição com timestamps (os instantes de cada palavra, para a legenda e o gráfico baterem com a voz).
- Efeitos sonoros reais com licença compatível (whoosh de transição, tick de contador, pop de entrada, click de métrica, riser antes da virada, impact no clímax), cue sheet alinhada aos tempos (a lista de qual efeito entra em qual instante), efeitos 10–14 dB abaixo da voz. Nunca bipes sintetizados.
- Masterize com loudnorm (I=-16, TP=-2) ou o alvo vigente do seu projeto. Loudness é o volume percebido; sem padronizar, cada vídeo sai num volume e o espectador ajusta o dedo em vez de assistir.

## Render em CPU

Desenho vetorial em supersampling 2x (desenhar no dobro do tamanho e reduzir, para a borda sair limpa), quadros por pipe rawvideo direto ao FFmpeg; evite navegador pesado em CPU. Renderizadores web só se já estiverem rápidos no ambiente.

## Auto-auditoria antes de entregar

- Inspecione quadros em 15/40/70/92% da duração.
- Detecção de trechos pretos sem cortes pretos indevidos.
- Duração áudio × vídeo com diferença menor que 0,15s e loudness conferida.
- Não publicar sem aprovação específica do dono sobre vídeo, legenda e conta.

## Portões de aprovação

- Publicar: aprovação específica do dono sobre vídeo, legenda e conta exatos.
- Dado ou número afirmado no roteiro: só com fonte primária registrada na configuração; sem fonte, não entra como fato.

## Exemplo preenchido (fictício, completo)

Vídeo fictício de 14 segundos: "Por que a cafeteira italiana sobe o café sozinha?" Nenhum número factual é afirmado; o mecanismo é mostrado, não medido.

- **Batida 1 — gancho (0–3s, ciano):** etiqueta "CAFÉ SEM BOMBA"; gráfico da cafeteira em corte, água embaixo, pó no meio, vazio em cima; título "SEM BOMBA?" com "BOMBA" acesa; voz: "Não tem bomba nenhuma aqui dentro."
- **Batida 2 — mecanismo (3–8s, dourado):** a base aquece, setas de pressão crescem no reservatório inferior e empurram a água pelo tubo central até o pó; contador de pressão ilustrativo sobe junto; voz: "O calor cria pressão, e a pressão empurra a água quente pelo tubo, através do pó."
- **Batida 3 — virada (8–11s, coral):** a válvula de segurança abre em miniatura no gráfico; voz: "Se entupir, quem salva é essa válvula — não a força."
- **Batida 4 — síntese (11–14s, dourado+ciano):** o café jorra no compartimento superior, gráfico completo aceso; voz: "Pressão embaixo, café em cima: é só física trabalhando."
- **Produção:** narração por TTS em trechos naturais, transcrição por palavra para a legenda na faixa y 1330–1460; efeitos licenciados 12 dB abaixo da voz, tick no contador e impact curto na virada; desenho vetorial em supersampling 2x, pipe rawvideo ao FFmpeg; master loudnorm I=-16, TP=-2.
- **Auto-auditoria:** quadros em 2,1s, 5,6s, 9,8s e 12,9s (15/40/70/92% de 14s) inspecionados sem texto fora da área útil; nenhum trecho preto indevido; áudio 14,02s contra vídeo 14,00s, diferença de 0,02s, abaixo do teto de 0,15s; loudness conferida no alvo. Entregue para aprovação de vídeo, legenda e conta.

## Limites honestos

- Esta skill não instala ferramentas nem fornece efeitos sonoros licenciados. Precisão do gráfico depende da fonte do dado; sem fonte primária, o número não entra.
- Caso concreto: um contador animado com número inventado parece medição e ensina errado com cara de precisão. Gráfico ilustrativo precisa ser lido como ilustração; número afirmado precisa de fonte.
- O formato comprime: mecanismo com muitas etapas não cabe em 4 batidas sem virar lista corrida. Aí o tema pede outro formato ou uma série, não um vídeo mais apertado.
- Render em CPU leva tempo; vídeo longo neste formato multiplica quadros desenhados um a um. Começar curto é também economia de render.

## Critério de pronto e evidência

Pronto quando: as 4 batidas estão no roteiro e no gráfico; formato e zona segura respeitados; legenda palavra por palavra fora do gráfico central; nada parado por mais de 0,5s; áudio masterizado no alvo de loudness; auto-auditoria feita (quadros em 15/40/70/92%, sem preto indevido, diferença áudio×vídeo menor que 0,15s); cada dado afirmado tem fonte primária registrada. Evidência: o arquivo final junto dos quadros auditados e das fontes dos dados.

## Erros comuns

- Caixinha de texto no lugar do gráfico: o formato promete mostrar o mecanismo, não legendar a voz duas vezes.
- Legenda sobre o gráfico central ou fora da faixa exclusiva.
- Número sem fonte com contador animado, parecendo medição.
- Efeito sonoro por cima da voz ou bipe sintetizado.
- Fundo chapado ou vídeo borrado atrás, apagando a cara editorial.
- Publicar sem a auto-auditoria porque "o render terminou".

## Privacidade

Tema, roteiro e gráficos são novos e sem dado pessoal. Efeitos sonoros e fontes tipográficas entram só com licença compatível, registrada na configuração. Se a voz for gravada por pessoa real, o uso é decisão dela. Credencial de TTS ou de banco de efeitos nunca vai em arquivo do projeto — só referência ao cofre do ambiente.
