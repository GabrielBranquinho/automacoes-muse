---
name: infografico-animado
description: Infográfico animado 9:16 explicativo: gráfico vetorial que mostra o mecanismo, legenda palavra por palavra fora do gráfico, roteiro em 4 batidas e auto-auditoria de frames.
---

# Infográfico Animado (skill individual do projeto agregador)

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente de quem escreveu o arquivo. Genérico aqui significa **adaptável** por placeholders, nunca raso. Os princípios são de formato; tema, roteiro e gráficos são sempre novos.

## Relação com a biblioteca de skills (projeto 008) — duplicidade declarada

Esta é a mesma ferramenta que vive na biblioteca de skills do projeto 008, em `PROJETOS/008-biblioteca-de-skills/SKILLS/infografico_animado/SKILL.md`, com o mesmo `name: infografico-animado` no frontmatter. A cópia aqui existe porque o projeto 017 é um agregador: a skill roteadora dele escolhe a ferramenta pelo tipo de saída e carrega a skill individual guardada ao lado dela, na pasta `skills/`. Quem baixar só o projeto 017 leva esta skill completa; quem baixar só a biblioteca leva a outra.

As duas versões têm de dizer a mesma coisa sobre método, números, portões e limites — formato 1080×1920 a 30 fps, zona segura, faixa exclusiva de legenda, 4 batidas, nada parado por mais de 0,5s, auto-auditoria em 15/40/70/92% e alvo de loudness são os mesmos nas duas. Se um dia divergirem, isso é defeito a corrigir no texto divergente, nunca escolher uma em silêncio e deixar a outra velha. Apagar ou renomear uma das cópias é decisão de quem mantém o repositório, não desta skill.

## O que é, em linguagem simples

É um vídeo vertical curto que explica como algo funciona por dentro — um "raio-X" do mecanismo. Em vez de uma pessoa falando para a câmera, quem fala é o gráfico: setas, barras, contadores e desenhos vetoriais animados mostrando exatamente o que a voz está dizendo, sobre fundo escuro editorial, com legenda palavra por palavra embaixo, fora do gráfico central.

O ritmo é rápido e tem forma fixa: quatro batidas em 12–15 segundos — gancho, mecanismo, virada e síntese. Cada batida tem sua cor de acento, e a troca de cor marca a virada. Comece por 10–15s; só alongue depois de teste aprovado.

## Quando usar

- Vídeo curto vertical explicativo ou de curiosidade, com gráfico que mostra o mecanismo e ritmo rápido. Comece por 10–15s; só alongue depois de teste aprovado.

## Quando não usar

- Para dado sem fonte primária apresentado como fato.
- Para publicar sem aprovação específica do dono.

## Perguntas de adaptação (entrevista)

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Tema e qual mecanismo o gráfico precisa mostrar?
2. Duração alvo e plataforma? Narração é voz gravada ou TTS (voz sintetizada por programa)?
3. Quais ferramentas estão disponíveis (desenho vetorial com Pillow ou equivalente, FFmpeg, transcrição por palavra, TTS, efeitos sonoros com licença)?
4. Qual é a fonte primária de cada dado ou número que entra no roteiro?
5. Quem aprova vídeo, legenda e conta exatos antes de publicar, e onde fica o registro de uso?

## Configuração de exemplo (placeholders)

```yaml
infografico:
  tema_e_mecanismo: "<o que o grafico precisa mostrar por dentro>"
  duracao_e_plataforma: "<ex.: 12-15s, video vertical 9:16>"
  narracao: "<voz gravada | TTS, e qual ferramenta>"
  ferramentas: "<desenho vetorial, FFmpeg, transcricao por palavra, efeitos licenciados>"
  fontes_dos_dados: "<fonte primaria de cada numero do roteiro>"
  quem_aprova: "<quem aprova video, legenda e conta exatos>"
  onde_registro_de_uso: "<arquivo ou espaco do registro de uso>"
```

## Passo a passo

1. **Anuncie a ferramenta antes de começar** (regra comum do projeto agregador): infográfico animado, tema, mecanismo e ferramentas que vão rodar.
2. **Escreva o roteiro em 4 batidas**, com a fonte primária de cada dado registrada; dado sem fonte não entra como fato.
3. **Desenhe o gráfico que mostra o mecanismo** — nunca caixinha de texto no lugar do gráfico — dentro da zona segura, com uma cor de acento por batida.
4. **Grave a narração em trechos naturais**, mapeie os tempos por palavra e monte a legenda palavra por palavra na faixa exclusiva, abaixo do gráfico central.
5. **Renderize** em CPU com desenho vetorial e pipe direto ao codificador quando navegador pesado não compensa; masterize o áudio no alvo de loudness.
6. **Faça a auto-auditoria de frames** e confira o artefato final antes de entregar. Nada publicado sem aprovação específica de vídeo, legenda e conta exatos.

## Formato, zona segura e direção visual

- 1080×1920, 30 fps, H.264 yuv420p, AAC 48 kHz estéreo.
- Área útil: x 108–972 (da metade para baixo, até x 930 por causa dos botões laterais), y 220–1470. Fora disso, a interface da plataforma cobre o conteúdo.
- Faixa exclusiva da legenda: y 1330–1460, nunca sobre o gráfico central.
- Fundo escuro editorial com textura sutil (grade fina, brilho radial na cor da cena); nunca fundo chapado nem vídeo borrado atrás.
- Uma cor de acento por batida (por exemplo: gancho ciano, mecanismo dourado, virada coral, fechamento dourado+ciano); a troca de cor marca a virada.
- Cada cena: etiqueta de contexto em caixa alta + contador/cronômetro vivo no topo quando o tema tem tempo/número; gráfico vetorial animado central (y 440–1140) que mostra o que a voz diz; título de 1–3 palavras com uma palavra acesa na cor da cena; legenda palavra por palavra na faixa inferior destacando a palavra falada.
- Movimento contínuo: nada parado por mais de 0,5s (ease-out/mola, barras crescendo, pulso, varredura, partículas leves).

## Roteiro em 4 batidas (12–15s)

1. Gancho imediato com dado/tempo, direto na ação, sem saudação.
2. O mecanismo interno, mostrado no gráfico.
3. A virada ou o erro prático.
4. Síntese memorável ligando os marcos anteriores.

Frases curtas em português natural, sem adjetivos vazios. Dado sem fonte primária não entra como fato.

## Áudio, render e mecanismo técnico

Narração gerada em trechos naturais (nunca picotada); tempos por palavra via transcrição com timestamps (os instantes de cada palavra, para a legenda e o gráfico baterem com a voz). Efeitos sonoros reais com licença compatível (whoosh de transição, tick de contador, pop de entrada, click de métrica, riser antes da virada, impact no clímax), cue sheet alinhada aos tempos (a lista de qual efeito entra em qual instante), efeitos 10–14 dB abaixo da voz. Nunca bipes sintetizados. Masterize com loudnorm (I=-16, TP=-2) ou o alvo vigente do seu projeto. Loudness é o volume percebido; sem padronizar, cada vídeo sai num volume e o espectador ajusta o dedo em vez de assistir.

Desenho vetorial em supersampling 2x (desenhar no dobro do tamanho e reduzir, para a borda sair limpa), quadros por pipe rawvideo direto ao FFmpeg; evite navegador pesado em CPU. Renderizadores web só se já estiverem rápidos no ambiente. O mecanismo é sincronia por timestamp: gráfico, legenda e efeito derivam dos tempos da narração, não de relógio próprio — é isso que faz a seta crescer exatamente quando a voz nomeia a peça.

## Auto-auditoria e portões de aprovação

- Inspecione quadros em 15/40/70/92% da duração.
- Detecção de trechos pretos sem cortes pretos indevidos.
- Duração áudio × vídeo com diferença menor que 0,15s e loudness conferida.
- Publicar: aprovação específica do dono sobre vídeo, legenda e conta exatos.
- Dado ou número afirmado no roteiro: só com fonte primária registrada na configuração; sem fonte, não entra como fato.

## Exemplo preenchido (fictício, completo)

Vídeo fictício de 13 segundos: "Por que o espelho do banheiro embaça no banho?" Nenhum número factual é afirmado; o mecanismo é mostrado, não medido.

- **Batida 1 — gancho (0–3s, ciano):** etiqueta "ESPELHO EMBAÇADO"; gráfico do espelho em corte, vapor subindo do chuveiro desenhado; título "DE ONDE VEM?" com "ONDE" acesa; voz: "O espelho não sujou. Ele molhou por dentro do ar."
- **Batida 2 — mecanismo (3–7s, dourado):** pontinhos de vapor animados viajam pelo ar quente e pousam na superfície fria do espelho, virando gotinhas que crescem e se juntam; voz: "O ar quente carrega água invisível. Quando encosta no vidro frio, ela vira gotinha."
- **Batida 3 — virada (7–10s, coral):** um ventiladorzinho desenhado sopra o vapor para longe e as gotinhas somem da metade do espelho; voz: "O truque não é limpar o vidro. É tirar o vapor do ar."
- **Batida 4 — síntese (10–13s, dourado+ciano):** espelho inteiro limpo, gráfico completo aceso; voz: "Ar quente, vidro frio: o embaçado é só água mudando de lugar."
- **Produção:** narração por TTS em trechos naturais, transcrição por palavra para a legenda na faixa y 1330–1460; efeitos licenciados 12 dB abaixo da voz, tick nas gotinhas e whoosh curto no ventilador; desenho vetorial em supersampling 2x, pipe rawvideo ao FFmpeg; master loudnorm I=-16, TP=-2.
- **Auto-auditoria:** quadros em 2,0s, 5,2s, 9,1s e 12,0s (15/40/70/92% de 13s) inspecionados sem texto fora da área útil; nenhum trecho preto indevido; áudio 13,04s contra vídeo 13,00s, diferença de 0,04s, abaixo do teto de 0,15s; loudness conferida no alvo. Entregue para aprovação de vídeo, legenda e conta exatos.

## Limites honestos

- Esta skill não instala ferramentas nem fornece efeitos sonoros licenciados. Precisão do gráfico depende da fonte do dado; sem fonte primária, o número não entra.
- Caso concreto: um contador animado com número inventado parece medição e ensina errado com cara de precisão. Gráfico ilustrativo precisa ser lido como ilustração; número afirmado precisa de fonte.
- O formato comprime: mecanismo com muitas etapas não cabe em 4 batidas sem virar lista corrida. Aí o tema pede outro formato ou uma série, não um vídeo mais apertado.
- Render em CPU leva tempo; vídeo longo neste formato multiplica quadros desenhados um a um. Começar curto é também economia de render.

## Critério de pronto e evidência

Pronto quando: as 4 batidas estão no roteiro e no gráfico; formato e zona segura respeitados; legenda palavra por palavra fora do gráfico central; nada parado por mais de 0,5s; áudio masterizado no alvo de loudness; auto-auditoria feita (quadros em 15/40/70/92%, sem preto indevido, diferença áudio×vídeo menor que 0,15s); cada dado afirmado tem fonte primária registrada. Evidência: o arquivo final junto dos quadros auditados, das fontes dos dados e do registro de uso.

## Erros comuns

- Caixinha de texto no lugar do gráfico: o formato promete mostrar o mecanismo, não legendar a voz duas vezes.
- Legenda sobre o gráfico central ou fora da faixa exclusiva.
- Número sem fonte com contador animado, parecendo medição.
- Efeito sonoro por cima da voz ou bipe sintetizado.
- Fundo chapado ou vídeo borrado atrás, apagando a cara editorial.
- Publicar sem a auto-auditoria porque "o render terminou".

## Privacidade

Tema, roteiro e gráficos são novos e sem dado pessoal. Efeitos sonoros e fontes tipográficas entram só com licença compatível, registrada na configuração. Se a voz for gravada por pessoa real, o uso dela é decisão dela. Credencial de TTS ou de banco de efeitos nunca vai em arquivo do projeto — só referência ao cofre do ambiente.
