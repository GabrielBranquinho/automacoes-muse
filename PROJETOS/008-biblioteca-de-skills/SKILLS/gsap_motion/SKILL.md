---
name: gsap-motion
description: Animar textos, diagramas e interfaces com GSAP de forma curta e legível, um foco por vez, com arquivo local em produção e conferência de frames renderizados.
---

# Motion com GSAP

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## Quando usar

- Animações curtas de texto, diagrama ou interface para vídeo ou página, quando o dono pedir movimento fluido e controlado.

## Quando não usar

- Para animação longa ou complexa de personagem: esta skill cobre entrada, ênfase e saída de elementos.
- Carregando GSAP de CDN em produção quando o ambiente exige arquivo local.

## Perguntas de adaptação

1. Onde a animação roda (vídeo renderizado, página, apresentação) e em qual formato/duração?
2. Quais elementos animam e qual é o foco de cada momento?
3. O GSAP já está disponível localmente no seu ambiente? Qual ferramenta renderiza (por exemplo, um renderizador HTML-para-vídeo e FFmpeg)?

## Método

1. Diga quais ferramentas vai usar antes de começar.
2. Cada elemento tem entrada, ênfase e saída definidos; um foco por vez, sem sobreposição de textos.
3. Easing consistente na peça inteira; durações curtas e legíveis, sem movimento decorativo que roube a leitura.
4. Em produção, GSAP como arquivo local, não CDN, para o render não depender de rede.
5. Renderize e confira frames nos momentos-chave: sobreposição, texto fora da zona segura e elemento parado sem intenção.

## Portões de aprovação

- Publicar o vídeo ou a página: aprovação do dono sobre o arquivo exato.

## Limites honestos

Esta skill não instala GSAP nem renderizador. Fluidez final depende do ambiente de render; confira o arquivo exportado, não só a prévia.
