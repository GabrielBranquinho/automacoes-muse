---
name: gsap-motion
description: Animação com GSAP/HyperFrames: um foco por vez, easing consistente e biblioteca local em produção.
---

# Motion com GSAP (skill individual do projeto agregador)

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente de quem escreveu o arquivo. Genérico aqui significa **adaptável** por placeholders, nunca raso: o texto explica em linguagem simples para que o movimento serve e, em linguagem técnica, por que linha do tempo, easing e arquivo local decidem se o render sai certo.

## Relação com a biblioteca de skills (projeto 008) — duplicidade declarada

Esta é a mesma ferramenta que vive na biblioteca de skills do projeto 008, em `PROJETOS/008-biblioteca-de-skills/SKILLS/gsap_motion/SKILL.md`, com o mesmo `name: gsap-motion` no frontmatter. A cópia aqui existe porque o projeto 017 é um agregador: a skill roteadora dele escolhe a ferramenta pelo tipo de saída e carrega a skill individual guardada ao lado dela, na pasta `skills/`. Quem baixar só o projeto 017 leva esta skill completa; quem baixar só a biblioteca leva a outra.

As duas versões têm de dizer a mesma coisa sobre método, portões e limites — um foco por vez, easing consistente, GSAP como arquivo local em produção e conferência de frames renderizados são a mesma regra nas duas. Esta versão nomeia o HyperFrames como renderizador HTML-para-vídeo; a da biblioteca fala do renderizador em geral. Nomear um renderizador é exemplo de ferramenta, não regra diferente: qualquer renderizador equivalente segue as mesmas exigências. Se um dia divergirem de verdade, isso é defeito a corrigir no texto divergente, nunca escolher uma em silêncio. Apagar ou renomear uma das cópias é decisão de quem mantém o repositório, não desta skill.

## O que é, em linguagem simples

GSAP é uma biblioteca de animação para páginas e vídeos feitos a partir de HTML: ela move, amplia, apaga e revela textos e desenhos com controle fino de tempo e suavidade. Esta skill é o método para usar isso sem virar bagunça: animação curta e legível, um foco por vez, cada elemento com entrada, ênfase e saída definidos — como um apresentador que aponta para uma coisa de cada vez em vez de acenar para a tela inteira.

Serve para texto que entra com intenção, diagrama que se monta passo a passo e interface que mostra onde olhar. Não serve para personagem animado nem cena longa: aqui o movimento explica, não interpreta.

## Quando usar

- Animações curtas de texto, diagrama ou interface para vídeo ou página, quando o dono pedir movimento fluido e controlado.

## Quando não usar

- Para animação longa ou complexa de personagem: esta skill cobre entrada, ênfase e saída de elementos.
- Carregando GSAP de CDN em produção quando o ambiente exige arquivo local. CDN é o servidor externo que entrega a biblioteca pela rede: em produção, depender dele é depender de rede e da disponibilidade de terceiros no meio do render.

## Perguntas de adaptação (entrevista)

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Onde a animação roda (vídeo renderizado, página, apresentação) e em qual formato/duração?
2. Quais elementos animam e qual é o foco de cada momento?
3. O GSAP já está disponível localmente no seu ambiente? Qual ferramenta renderiza (por exemplo, HyperFrames ou outro renderizador HTML-para-vídeo, com FFmpeg)?
4. Quem aprova o arquivo exato antes de publicar, e onde fica o registro de uso?

## Configuração de exemplo (placeholders)

```yaml
gsap:
  destino_e_formato: "<video renderizado, pagina ou apresentacao; formato e duracao>"
  elementos_e_focos: "<lista de elementos e o foco de cada momento>"
  gsap_local: "<caminho do arquivo local da biblioteca>"
  renderizador: "<HyperFrames ou equivalente HTML-para-video, e FFmpeg>"
  quem_aprova: "<quem aprova o arquivo exato antes de publicar>"
  onde_registro_de_uso: "<arquivo ou espaco do registro de uso>"
```

## Passo a passo

1. **Anuncie as ferramentas antes de começar** (regra comum do projeto agregador): declare GSAP local e renderizador antes de rodar qualquer coisa.
2. **Um foco por vez.** Cada elemento tem entrada, ênfase e saída definidos; sem sobreposição de textos disputando a leitura. Se dois elementos precisam de atenção ao mesmo tempo, a sequência está errada, não o espectador.
3. **Easing consistente.** Easing é a curva de aceleração do movimento (começa rápido e pousa suave, por exemplo). Use a mesma família de easing na peça inteira; durações curtas e legíveis, sem movimento decorativo que roube a leitura.
4. **GSAP como arquivo local em produção.** Não CDN, para o render não depender de rede. O arquivo da biblioteca mora junto do projeto, na versão registrada.
5. **Renderize e confira frames.** Nos momentos-chave, olhe os frames renderizados: sobreposição, texto fora da zona segura (a área da tela que a plataforma não cobre com botões e legenda) e elemento parado sem intenção. Conferir só o código não basta; quem se entrega é o artefato final.
6. **Entregue com estado declarado.** Nada publicado sem aprovação específica do arquivo exato.

## Mecanismo técnico

Uma animação GSAP é uma linha do tempo de tweens: cada tween leva uma propriedade (posição, opacidade, escala) de um valor a outro, numa duração, com um easing. A legibilidade mora em três números: duração (curta o bastante para não arrastar, longa o bastante para o olho acompanhar), atraso entre elementos (o escalonamento que guia o olhar em ordem) e o tempo de permanência parado no fim de cada entrada (é nele que a leitura acontece). Movimento contínuo sem pausa de leitura é o erro clássico: tudo se mexe, nada se lê.

O render HTML-para-vídeo (HyperFrames ou equivalente) fotografa a página quadro a quadro num relógio controlado; por isso a animação precisa ser determinística — mesmo código, mesmos frames. Dependência de rede (CDN) ou de relógio real quebra esse determinismo: um frame atrasa, a biblioteca não carregou, e o vídeo sai com elemento faltando sem erro visível no código. Arquivo local e linha do tempo controlada são a proteção.

## Portões de aprovação

- Publicar o vídeo ou a página: aprovação do dono sobre o arquivo exato.
- Trocar a versão da biblioteca no meio de uma série: decisão do dono, porque muda o movimento de todas as peças seguintes.

## Exemplo preenchido (fictício, completo)

Situação fictícia: animação de 6,5 segundos para um vídeo fictício que explica, num diagrama, como a água circula pelo filtro de um aquário doméstico.

- **Elementos e focos:** bomba que puxa a água (foco 1), esponja do filtro mecânico (foco 2), camada de carvão (foco 3), cerâmica porosa (foco 4), retorno da água limpa ao aquário (foco 5). Um de cada vez, nessa ordem.
- **Linha do tempo:** cada elemento entra em 0,35s com easing de pouso suave e fica em ênfase por 0,75s (contorno aceso e rótulo legível), totalizando 1,1s por elemento; o elemento anterior apaga para 40% de opacidade, sem sair da tela, para o diagrama se montar inteiro. Total: 5 elementos × 1,1s = 5,5s de montagem, mais 1,0s de diagrama completo parado para leitura = 6,5s.
- **Produção:** GSAP como arquivo local junto do projeto; HyperFrames gerou os frames a partir da página e o FFmpeg montou o arquivo final.
- **Conferência de frames:** frames dos instantes 0,6s, 1,7s, 2,8s, 3,9s, 5,0s e 6,2s foram abertos e olhados: nenhum rótulo sobreposto, nenhum texto fora da zona segura, diagrama final completo e parado no último trecho. Um rótulo ("cerâmica porosa") encostava na borda inferior no frame de 3,9s e foi recuado antes da entrega.
- **Entrega:** arquivo final entregue para aprovação do dono sobre o arquivo exato, com a linha do tempo registrada.

## Limites honestos

- Esta skill não instala GSAP, HyperFrames nem renderizador equivalente. Sem os dois no ambiente, ela não executa — e a IA deve declarar isso em vez de entregar código não renderizado como se fosse a peça.
- Fluidez final depende do ambiente de render; confira o arquivo exportado, não só a prévia. Caso concreto: a prévia no navegador roda lisa, mas o render quadro a quadro com máquina sobrecarregada pode pular o instante exato da ênfase — só o arquivo final mostra.
- Animação não conserta diagrama confuso: se a ordem dos elementos não faz sentido parada, em movimento faz menos ainda.
- Peça longa com muitos focos cansa: esta skill é para animação curta; sequência longa pede direção de motion completa, não uma linha do tempo gigante.

## Critério de pronto e evidência

Pronto quando: cada elemento tem entrada, ênfase e saída definidos, com um foco por vez; o easing é consistente; o GSAP em produção é arquivo local; os frames dos momentos-chave foram conferidos sem sobreposição nem texto fora da zona segura; o arquivo final foi aprovado pelo dono. Evidência: o arquivo final entregue junto da linha do tempo (elementos, durações e focos), dos frames conferidos e do registro de uso.

## Erros comuns

- Dois textos animando ao mesmo tempo disputando leitura.
- Movimento decorativo contínuo que nunca deixa o olho pousar e ler.
- CDN em produção: o render falha ou sai incompleto quando a rede falha.
- Conferir só a prévia no navegador e nunca o arquivo exportado.
- Easing diferente em cada elemento, com a peça parecendo feita por três pessoas.

## Privacidade

A animação carrega só o conteúdo da peça: nenhum dado pessoal em texto, diagrama ou nome de arquivo. Se a peça mostrar tela de sistema real, capture com dados fictícios ou com decisão do dono sobre o que aparece. O arquivo local da biblioteca é código público da biblioteca; nenhuma credencial entra no projeto da animação.
