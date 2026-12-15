---
name: video-qa-gate
description: Portão de qualidade de vídeo antes da entrega e da publicação, com inspeção técnica do render, legendas quadro a quadro, coerência de avatar e afirmações, ritmo e nota honesta sem inflação.
---

# Video QA Gate

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir as regras do autor original.

## Quando usar

- Antes de entregar ou publicar qualquer vídeo produzido com IA, avatar, legendas automáticas ou render programático.

## Quando não usar

- Como substituto da aprovação do dono sobre vídeo, legenda e conta exatos.
- Para inflar nota até uma meta: nota se mede, não se ajusta.

## Perguntas de adaptação

1. Qual é o brief (formato, duração, estilo de legenda, avatar ou sem avatar, marca e CTA)?
2. Existe vídeo ou imagem de referência cuja identidade precisa persistir?
3. Qual é a nota-alvo por dimensão, se houver, e o que acontece se o teto da rota ficar abaixo dela?
4. Quais são as regras de publicação da conta (conector oficial, aplicativo do dono, rótulo de IA)?

## Inspecione o render tecnicamente

- Rode ffprobe (ou equivalente) no arquivo final antes de enviar e registre resolução, codec, bitrate, metadados de rotação e trilhas de áudio.
- Renderize de novo com bitrate mais forte quando o arquivo parecer mole ou blocado em tamanho cheio.
- Limpe metadado de rotação indesejado para o vídeo não tocar deitado ou cortado na plataforma alvo.
- Ouça a trilha de áudio inteira procurando som seco ou irregular e corrija loudness antes da entrega.

## Confira legendas quadro a quadro

- Extraia frames e eventos de legenda temporizados do vídeo inteiro e compare cada legenda com as palavras faladas que ela cobre.
- Aponte atraso de legenda, sobreposição entre caixas, flicker de caixa e texto que sai da zona segura.
- Meça caracteres por segundo de cada evento e divida ou encurte eventos rápidos demais para ler.
- Mantenha legendas curtas, com as palavras principais destacadas conforme o brief, e confirme que o destaque não esconde outras palavras.

## Confira avatar e afirmações

- Use o avatar que o dono forneceu quando o brief pedir; não substitua por avatar realista de IA.
- Confira cada movimento do avatar quanto à coerência e remova gestos aleatórios que não combinam com a fala.
- Confira o estado facial contra a fala e aponte olhos fechados ou sorriso que contradiz as palavras.
- Declare claramente quando não há sincronia labial ou quando a narração é TTS em vez de voz clonada.
- Remova prova inventada, dado decorativo falso e afirmação sem suporte que o espectador possa ler como evidência real.
- Confirme que a marca aparece cedo e que o CTA continua único e leve.

## Confira fundo, transições e rótulos

- Compare cenas consecutivas e confirme que fundo realmente muda no intervalo do brief, em vez de repintura, tint ou zoom do mesmo fundo.
- Aponte fundo fixo em que só cor ou efeito muda e renderize de novo com cena diferente a cada ponto de troca.
- Confira se as transições preenchem a tela inteira e variam entre cenas, em vez de repetir o mesmo wipe ou push.
- Liste cada rótulo na tela e remova ou troque rótulos que nomeiam um conceito ou apresentam ilustração como demonstração real sem evidência.
- Confirme que o avatar reage à cena em que está, em vez de ficar inerte enquanto o fundo muda atrás dele.

## Confira identidade, fala e ritmo contra a referência

- Liste os traços definidores da imagem ou personagem de referência antes da conferência e confirme que cada um persiste nos frames amostrados do vídeo inteiro, inclusive detalhes pequenos que gerador tende a apagar.
- Aponte deriva para rosto ou corpo genérico que perde a identidade de referência ao falar, sorrir ou se mover, nomeando os frames.
- Transcreva o áudio final e compare palavra por palavra com o roteiro aprovado; legenda pode esconder palavra que nunca foi falada.
- Aponte cada palavra falada faltando, acrescentada ou trocada, e cada palavra de ênfase que o roteiro exige e o áudio derruba.
- Confira cada transição de cena procurando expressão, gesto ou frase cortados no meio do movimento; mova o corte ou estenda a cena.
- Meça a curva de ritmo do início ao fim, com velocidade de legenda e duração de cena, e aponte decaimento além do limite do brief em vez de julgar só pelo começo.
- Aponte ritmo linear de metrônomo, em que toda cena e legenda roda na mesma velocidade, e varie duração de cena, velocidade de legenda e tempo de transição para o ritmo respirar sem perder legibilidade.
- Pontue cada dimensão honestamente contra a meta do dono e nunca infle a nota para alcançá-la.
- Declare o teto da rota atual quando iterações repetidas estacionarem abaixo da meta e proponha troca de rota, em vez de repetir o mesmo prompt.

## Portão de entrega

- Liste cada falha verificável encontrada, corrija e rode as mesmas conferências de novo antes de enviar.
- Envie o vídeo só quando nenhuma falha verificável conhecida ficar sem declaração na nota de entrega.
- Anuncie as ferramentas que vai usar antes de começar a conferência.
- Não publique sem aprovação do vídeo, da legenda e da conta exatos.
- Publique pelo conector oficial ou pelo aplicativo do dono quando a conta exigir; nunca por login automatizado no navegador que arrisque a conta.
- Verifique o rótulo de conteúdo de IA e se o post está visível depois de publicar; diga ao dono exatamente o que só ele pode ajustar no aplicativo quando o conector não puder.
- Mantenha trava de "sem login no navegador" mesmo se o dono propuser automatizar algo por essa rota: explique o risco à conta uma vez e respeite a decisão dele sem fingir que a trava desapareceu.
- Responda comentários pelo conector oficial quando o dono autorizar, segurando comentário comercial, reclamação ou sensível para aprovação dele.

## Alternativas para resultado melhor

- Renderize de novo a partir da fonte editável quando defeito de legenda ou avatar se repetir entre cenas, em vez de remendar frames isolados.
- Peça ao dono para aprovar versão de menor dinamismo quando troca de fundo ou movimento prejudicar a legibilidade da legenda.

## Limites honestos

QA encontra defeito verificável; não garante alcance, retenção ou aprovação da plataforma. Sem métricas suficientes, desempenho continua não concluído.
