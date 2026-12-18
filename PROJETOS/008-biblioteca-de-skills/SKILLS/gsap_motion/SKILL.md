---
name: gsap-motion
description: Animar textos, diagramas e interfaces com GSAP de forma curta e legível, um foco por vez, com arquivo local em produção e conferência de frames renderizados.
---

# Motion com GSAP

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## O que é, em linguagem simples

GSAP é uma biblioteca de animação para páginas e vídeos feitos a partir de HTML: ela move, amplia, apaga e revela textos e desenhos com controle fino de tempo e suavidade. Esta skill é o método para usar isso sem virar bagunça: animação curta, um foco por vez, cada elemento com entrada, ênfase e saída definidos — como um apresentador que aponta para uma coisa de cada vez em vez de acenar para a tela inteira.

Serve para texto que entra com intenção, diagrama que se monta passo a passo e interface que mostra onde olhar. Não serve para personagem animado nem cena longa: aqui o movimento explica, não interpreta.

## Quando usar

- Animações curtas de texto, diagrama ou interface para vídeo ou página, quando o dono pedir movimento fluido e controlado.

## Quando não usar

- Para animação longa ou complexa de personagem: esta skill cobre entrada, ênfase e saída de elementos.
- Carregando GSAP de CDN em produção quando o ambiente exige arquivo local. CDN é o servidor externo que entrega a biblioteca pela rede: em produção, depender dele é depender de rede e da disponibilidade de terceiros no meio do render.

## Perguntas de adaptação

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Onde a animação roda (vídeo renderizado, página, apresentação) e em qual formato/duração?
2. Quais elementos animam e qual é o foco de cada momento?
3. O GSAP já está disponível localmente no seu ambiente? Qual ferramenta renderiza (por exemplo, um renderizador HTML-para-vídeo e FFmpeg)?
4. Quem aprova o arquivo exato antes de publicar?

## Configuração de exemplo (placeholders)

```yaml
gsap:
  destino_e_formato: "<video renderizado, pagina ou apresentacao; formato e duracao>"
  elementos_e_focos: "<lista de elementos e o foco de cada momento>"
  gsap_local: "<caminho do arquivo local da biblioteca>"
  renderizador: "<ferramenta que gera o video ou a pagina final>"
  quem_aprova: "<quem aprova o arquivo exato antes de publicar>"
```

## Passo a passo

1. **Diga as ferramentas antes.** Declare GSAP local e renderizador antes de começar.
2. **Um foco por vez.** Cada elemento tem entrada, ênfase e saída definidos; sem sobreposição de textos disputando a leitura. Se dois elementos precisam de atenção ao mesmo tempo, a sequência está errada, não o espectador.
3. **Easing consistente.** Easing é a curva de aceleração do movimento (começa rápido e pousa suave, por exemplo). Use a mesma família de easing na peça inteira; durações curtas e legíveis, sem movimento decorativo que roube a leitura.
4. **GSAP como arquivo local em produção.** Não CDN, para o render não depender de rede. O arquivo da biblioteca mora junto do projeto, na versão registrada.
5. **Renderize e confira frames.** Nos momentos-chave, olhe os frames renderizados: sobreposição, texto fora da zona segura (a área da tela que a plataforma não cobre com botões e legenda) e elemento parado sem intenção.

## Mecanismo técnico

Uma animação GSAP é uma linha do tempo de tweens: cada tween leva uma propriedade (posição, opacidade, escala) de um valor a outro, numa duração, com um easing. A legibilidade mora em três números: duração (curta o bastante para não arrastar, longa o bastante para o olho acompanhar), atraso entre elementos (o escalonamento que guia o olhar em ordem) e o tempo de permanência parado no fim de cada entrada (é nele que a leitura acontece). Movimento contínuo sem pausa de leitura é o erro clássico: tudo se mexe, nada se lê.

O render HTML-para-vídeo fotografa a página quadro a quadro num relógio controlado; por isso a animação precisa ser determinística — mesmo código, mesmos frames. Dependência de rede (CDN) ou de relógio real quebra esse determinismo: um frame atrasa, a biblioteca não carregou, e o vídeo sai com elemento faltando sem erro visível no código. Arquivo local e linha do tempo controlada são a proteção.

## Portões de aprovação

- Publicar o vídeo ou a página: aprovação do dono sobre o arquivo exato.
- Trocar a versão da biblioteca no meio de uma série: decisão do dono, porque muda o movimento de todas as peças seguintes.

## Exemplo preenchido (fictício, completo)

Situação fictícia: animação de 6 segundos para um vídeo fictício que explica, num diagrama, como a água circula numa cafeteira de filtro.

- **Elementos e focos:** reservatório (foco 1), resistência que aquece (foco 2), tubo de subida (foco 3), chuveirinho sobre o pó (foco 4). Um de cada vez, nessa ordem.
- **Linha do tempo:** cada elemento entra em 0,4s com easing de pouso suave, fica em ênfase por 0,8s (contorno aceso e rótulo legível) e o foco passa ao seguinte; o elemento anterior apaga para 40% de opacidade, sem sair da tela, para o diagrama se montar inteiro. Total: 4 elementos × 1,2s = 4,8s de montagem, mais 1,2s de diagrama completo parado para leitura = 6,0s.
- **Produção:** GSAP como arquivo local junto do projeto; renderizador HTML-para-vídeo gerou os frames e o FFmpeg montou o arquivo final.
- **Conferência de frames:** frames dos instantes 0,6s, 1,8s, 3,0s, 4,2s e 5,5s foram abertos e olhados: nenhum rótulo sobreposto, nenhum texto fora da zona segura, diagrama final completo e parado no último trecho. Um rótulo ("tubo de subida") encostava na borda direita no frame de 3,0s e foi recuado antes da entrega.
- **Entrega:** arquivo final entregue para aprovação do dono sobre o arquivo exato.

## Limites honestos

- Esta skill não instala GSAP nem renderizador. Sem os dois no ambiente, ela não executa — e a IA deve declarar isso em vez de entregar código não renderizado como se fosse a peça.
- Fluidez final depende do ambiente de render; confira o arquivo exportado, não só a prévia. Caso concreto: a prévia no navegador roda lisa, mas o render quadro a quadro com máquina sobrecarregada pode pular o instante exato da ênfase — só o arquivo final mostra.
- Animação não conserta diagrama confuso: se a ordem dos elementos não faz sentido parada, em movimento faz menos ainda.
- Peça longa com muitos focos cansa: esta skill é para animação curta; sequência longa pede direção de motion completa, não uma linha do tempo gigante.

## Critério de pronto e evidência

Pronto quando: cada elemento tem entrada, ênfase e saída definidos, com um foco por vez; o easing é consistente; o GSAP em produção é arquivo local; os frames dos momentos-chave foram conferidos sem sobreposição nem texto fora da zona segura; o arquivo final foi aprovado pelo dono. Evidência: o arquivo final entregue junto da linha do tempo (elementos, durações e focos) e dos frames conferidos.

## Erros comuns

- Dois textos animando ao mesmo tempo disputando leitura.
- Movimento decorativo contínuo que nunca deixa o olho pousar e ler.
- CDN em produção: o render falha ou sai incompleto quando a rede falha.
- Conferir só a prévia no navegador e nunca o arquivo exportado.
- Easing diferente em cada elemento, com a peça parecendo feita por três pessoas.

## Privacidade

A animação carrega só o conteúdo da peça: nenhum dado pessoal em texto, diagrama ou nome de arquivo. Se a peça mostrar tela de sistema real, capture com dados fictícios ou com decisão do dono sobre o que aparece. O arquivo local da biblioteca é código público da biblioteca; nenhuma credencial entra no projeto da animação.
