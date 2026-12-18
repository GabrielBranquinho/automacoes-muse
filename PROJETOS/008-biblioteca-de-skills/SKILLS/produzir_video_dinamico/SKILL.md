---
name: produzir-video-dinamico
description: Produzir vídeos curtos dinâmicos sem a pessoa aparecer na câmera, com prova no primeiro frame, cortes frequentes, movimento em toda cena, legendas curtas em zona segura e verificação antes da entrega.
---

# Produzir Vídeo Dinâmico

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## O que é, em linguagem simples

É o método para produzir vídeo curto — Reel ou equivalente — sem ninguém aparecer na câmera: a tela mostra diagrama, objeto, texto e movimento, enquanto a narração ou o texto na tela conduz. O vídeo nasce dinâmico por construção: prova ou gancho já no primeiro frame, cortes frequentes, movimento em toda cena e legenda curta que acompanha a fala sem cobrir o conteúdo.

"Dinâmico" aqui não é sinônimo de agitado. É ritmo variado com intenção: cena curta onde a informação é simples, respiro onde ela precisa pousar, e nunca uma tela parada esperando a narração terminar.

## Quando usar

- Vídeo curto (Reel ou equivalente) sem aparecer na câmera, com cortes frequentes, movimento e legendas curtas.

## Quando não usar

- Para fingir sincronia labial que não existe.
- Para publicar sem aprovação específica do dono.

## Perguntas de adaptação

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Tema, roteiro e duração alvo? Narração é voz gravada, TTS (voz sintetizada por programa) ou só texto na tela?
2. Formato e plataforma de publicação? Existe identidade visual da conta?
3. Quais ferramentas estão disponíveis (renderizador HTML-para-vídeo ou Remotion, FFmpeg/ffprobe, diagramas, análise de áudio)?
4. Existem regras de edição já combinadas com você? Quais?
5. Quem aprova vídeo, legenda e conta exatos antes de publicar?

## Configuração de exemplo (placeholders)

```yaml
video:
  tema_e_duracao: "<tema, roteiro e duracao alvo>"
  narracao: "<voz gravada | TTS | so texto na tela>"
  formato_e_plataforma: "<formato de saida e onde publica>"
  identidade_visual: "<paleta, tipografia e grade da conta, ou criar>"
  ferramentas: "<renderizador, FFmpeg/ffprobe, diagramas, audio>"
  regras_de_edicao_do_dono: "<regras ja combinadas, ou nenhuma>"
  quem_aprova: "<quem aprova video, legenda e conta exatos>"
```

## Passo a passo

1. **Diga as ferramentas antes.** Declare renderizador e ferramentas de verificação antes de começar.
2. **Prova ou gancho no primeiro frame.** Nada de introdução lenta: quem abre o vídeo vê de imediato o resultado, o erro ou a promessa.
3. **Cortes com ritmo variado.** Corte até 2s no início e cenas de 2–3,5s, com movimento em toda cena e ritmo variado, sem metrônomo — corte sempre no mesmo intervalo vira relógio, e o olho acostuma e desliga.
4. **Legendas curtas em zona segura.** Legendas de 2–4 palavras, sincronizadas com a fala, na faixa que a plataforma não cobre e sem tampar o elemento principal.
5. **Visual que mostra o mecanismo.** Diagramas e elementos visuais mostram como a coisa funciona, não decoram a tela. Se o visual não ensina, ele está competindo com a narração.
6. **CTA único no fechamento.** Um pedido só, com razão para agir.
7. **Verifique antes de entregar.** Com ffprobe (a ferramenta que lê as propriedades reais do arquivo: resolução, codec, duração, áudio) e frames extraídos, confira o arquivo final — não a prévia do editor.

## Mecanismo técnico

O ritmo é montado sobre a fala: a narração manda nos cortes, e cada cena dura o tempo de uma ideia. Cena de 2–3,5s é o tamanho de uma frase curta dita com calma; abaixo disso a informação não pousa, acima disso sem movimento a atenção vaza. O movimento em toda cena (zoom lento, elemento entrando, diagrama se montando) mantém o olho ocupado enquanto a voz trabalha, mas movimento sem relação com a fala vira ruído — por isso o diagrama mostra o mecanismo que a voz está nomeando naquele instante.

A legenda de 2–4 palavras funciona como metrônomo de leitura: acompanha a fala sem virar parágrafo, e quem assiste sem som entende a peça. A verificação com ffprobe e frames fecha o ciclo porque o arquivo exportado pode diferir do projeto: resolução trocada, áudio cortado, legenda fora da zona segura no render final. Conferir o arquivo é conferir o que o público recebe.

## Portões de aprovação

- Publicar: aprovação do dono sobre vídeo, legenda e conta exatos.
- Dado factual no roteiro precisa de fonte; sem fonte, não entra como fato.

## Exemplo preenchido (fictício, completo)

Vídeo fictício de 24 segundos, sem câmera, para uma conta fictícia de organização doméstica: "A despensa que se organiza sozinha não existe. Existe ordem de uso."

- **Primeiro frame:** foto da despensa bagunçada com a legenda "NÃO É FALTA DE ESPAÇO" — prova e gancho de imediato, sem introdução.
- **Cenas:** 8 cenas somando 24s — gancho 2,0s; o erro (guardar por tipo de embalagem) 3,5s; a regra (ordem de uso: o que usa todo dia na frente) 3,5s; diagrama das três prateleiras se montando 3,0s; exemplo do café e do arroz trocando de lugar 3,0s; o teste dos 10 segundos para achar qualquer item 3,0s; resultado com a despensa arrumada 3,0s; CTA 3,0s. Movimento em toda cena: zoom lento nas fotos, diagrama montando peça a peça, setas de troca animadas.
- **Legendas:** 2–4 palavras por vez, sincronizadas com a narração por TTS, na faixa inferior segura, sem cobrir as prateleiras do diagrama.
- **CTA único:** "Salva e arruma uma prateleira hoje, só uma."
- **Verificação:** ffprobe confirmou 1080×1920, H.264, áudio presente e duração de 24,0s; frames extraídos em 1s, 8s, 15s e 22s conferidos sem legenda fora da zona segura e sem cena parada. Entregue para aprovação de vídeo, legenda e conta exatos.

## Limites honestos

- Esta skill não instala ferramentas de render e não garante alcance. Sem métricas suficientes da conta, não conclua que o formato falhou ou funcionou.
- Caso concreto: vídeo tecnicamente perfeito numa conta sem distribuição pode ter poucas visualizações; o gargalo é distribuição, não a edição — e trocar o formato a cada vídeo por causa disso impede qualquer aprendizado.
- Corte frequente não salva roteiro sem promessa: ritmo acelera o que existe, inclusive o vazio.
- Narração por TTS tem teto de naturalidade conforme a ferramenta; voz robótica em tema que pede confiança cobra caro, e isso se decide ouvindo o teste, não presumindo.

## Critério de pronto e evidência

Pronto quando: prova ou gancho no primeiro frame; cenas de 2–3,5s com movimento e ritmo variado; legendas de 2–4 palavras sincronizadas e em zona segura; visual mostrando o mecanismo; CTA único; ffprobe e frames do arquivo final conferidos; dado factual com fonte ou fora do roteiro. Evidência: o arquivo final junto do resultado da verificação (propriedades lidas pelo ffprobe e frames conferidos) e da aprovação do dono.

## Erros comuns

- Introdução lenta com logo e saudação antes da promessa.
- Corte sempre no mesmo intervalo, virando metrônomo.
- Cena parada esperando a narração acabar.
- Legenda longa em parágrafo ou cobrindo o elemento principal.
- Diagrama decorativo que não mostra o mecanismo nomeado pela voz.
- Entregar sem verificar o arquivo final, só a prévia do editor.
- Fingir sincronia labial de avatar que não está falando aquilo.

## Privacidade

Sem pessoa na câmera, o risco muda de lugar: foto de ambiente real pode mostrar endereço, documento, tela com dado pessoal ou rotina da casa. Use material próprio com decisão do dono sobre o que aparece, ou material fictício. Voz gravada de pessoa real só com decisão dela. Credencial de renderizador ou TTS nunca vai em arquivo do projeto — só referência ao cofre do ambiente.
