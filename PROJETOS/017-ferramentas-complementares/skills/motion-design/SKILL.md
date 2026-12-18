---
name: motion-design
description: Direção de motion para vídeo curto: storyboard antes do render, grade fixa de zonas e revisão por frames.
---

# Motion Design (skill individual do projeto agregador)

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente de quem escreveu o arquivo. Genérico aqui significa **adaptável** por placeholders, nunca raso: o texto explica em linguagem simples o que dirigir movimento significa e, em linguagem técnica, por que storyboard, folha de estilo e grade fixa sustentam a peça.

## Relação com a biblioteca de skills (projeto 008) — duplicidade declarada

Esta é a mesma ferramenta que vive na biblioteca de skills do projeto 008, em `PROJETOS/008-biblioteca-de-skills/SKILLS/motion_design/SKILL.md`, com o mesmo `name: motion-design` no frontmatter. A cópia aqui existe porque o projeto 017 é um agregador: a skill roteadora dele escolhe a ferramenta pelo tipo de saída e carrega a skill individual guardada ao lado dela, na pasta `skills/`. Quem baixar só o projeto 017 leva esta skill completa; quem baixar só a biblioteca leva a outra.

As duas versões têm de dizer a mesma coisa sobre método, portões e limites — storyboard antes do render, folha de estilo única, grade fixa de zonas e revisão por frames sem sobreposição são a mesma regra nas duas. Se um dia divergirem, isso é defeito a corrigir no texto divergente, nunca escolher uma em silêncio e deixar a outra velha. Apagar ou renomear uma das cópias é decisão de quem mantém o repositório, não desta skill.

## O que é, em linguagem simples

Motion design é a direção do movimento numa peça visual: o que entra, o que sai, onde cada coisa mora na tela e qual é o foco de cada momento. Esta skill é o método de dirigir isso antes de renderizar — storyboard cena a cena, folha de estilo única para a série e grade fixa separando onde vai o gráfico e onde vai a legenda.

A ideia central: movimento sem direção vira enfeite que compete com o conteúdo. Com direção, cada animação aponta para a informação da vez, a série inteira tem a mesma cara e nada fica escondido atrás de botão de plataforma ou embaixo da legenda.

## Quando usar

- Vídeo dinâmico, animação ou identidade em movimento que precisa de direção visual consistente.

## Quando não usar

- Para renderizar sem storyboard quando a peça tem várias cenas: direção vem antes do render.
- Para copiar identidade em movimento de terceiros.

## Perguntas de adaptação (entrevista)

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Formato, duração e onde a peça será publicada?
2. Existe folha de estilo (paleta, tipografia, grade) ou ela nasce nesta peça?
3. Quais ferramentas de animação e render estão disponíveis no seu ambiente?
4. Existem regras de edição já combinadas com você que devo seguir? Quais?
5. Quem aprova vídeo, legenda e conta exatos antes de publicar, e onde fica o registro de uso?

## Configuração de exemplo (placeholders)

```yaml
motion:
  formato_duracao_destino: "<formato, duracao alvo e onde publica>"
  folha_de_estilo: "<paleta, tipografia e grade existentes, ou nascer nesta peca>"
  ferramentas: "<animacao e render disponiveis no ambiente>"
  regras_de_edicao_do_dono: "<regras ja combinadas, ou nenhuma>"
  quem_aprova: "<quem aprova video, legenda e conta exatos>"
  onde_registro_de_uso: "<arquivo ou espaco do registro de uso>"
```

## Passo a passo

1. **Anuncie as ferramentas antes de começar** (regra comum do projeto agregador): declare animação e render antes de rodar qualquer coisa.
2. **Storyboard antes do render.** Cena a cena, com o que entra, o que sai e qual é o foco. Storyboard é o desenho barato da peça: errar nele custa minutos; errar no render custa o render inteiro.
3. **Folha de estilo única.** Paleta e tipografia únicas para a série inteira. É a repetição que cria reconhecimento; cada peça nova herda a folha, não reinventa.
4. **Grade fixa de zonas.** Zonas separadas para gráfico e legenda; legenda nunca sobre o elemento principal; zero sobreposição de caixas de texto. A grade também respeita a zona segura: a área que a plataforma não cobre com botões, nome da conta e legenda automática.
5. **Revisão por frames renderizados.** Não só pela prévia: zero sobreposição de caixas de texto, nada fora da zona segura. Frame renderizado é o que o público vê; prévia é aproximação. Conferir só o código ou a prévia não basta — a conferência é no artefato final.
6. **Regras do dono mandam.** Siga as regras de edição que o dono já tiver definido para o projeto, quando existirem; sem regra definida, proponha e confirme antes de renderizar a versão final. Nada publicado sem aprovação específica de vídeo, legenda e conta exatos.

## Mecanismo técnico

Três peças sustentam a direção. O storyboard fixa a sequência de focos: cada cena tem um elemento principal, e a transição entre cenas é a passagem do foco, não um efeito solto. A folha de estilo fixa as constantes (cores, fontes, pesos, raios, tempos de entrada) para a variação ficar só no conteúdo — é o que separa série de peças avulsas. A grade fixa os territórios: gráfico numa faixa, legenda noutra, margens seguras nas bordas; com território fixo, sobreposição deixa de ser acidente e vira violação detectável na revisão de frames.

A revisão por frames fecha o ciclo: amostrar o render nos momentos de troca de cena e de entrada de texto pega o defeito que a prévia esconde — texto que entra por cima do anterior por dois quadros, legenda que sobe para cima do gráfico, elemento que sai da zona segura no auge do movimento.

## Portões de aprovação

- Publicar: aprovação do dono sobre vídeo, legenda e conta exatos.
- Mudar folha de estilo no meio de uma série: decisão do dono, porque muda a cara de todas as peças seguintes.

## Exemplo preenchido (fictício, completo)

Situação fictícia: abertura animada de 9 segundos para uma série fictícia de vídeos de astronomia amadora, "Céu de Quintal", em vídeo vertical.

- **Folha de estilo:** paleta azul-noite, branco-gelo e amarelo-estrela; tipografia única da série; entradas sempre com subida curta e o mesmo easing; grade com gráfico na faixa central e legenda na faixa inferior, margens seguras nas laterais.
- **Storyboard:** cena 1 (0–3s) — uma estrela risca a tela e pousa no centro, foco nela; cena 2 (3–6s) — o rastro da estrela desenha o contorno de um telhado e de uma antena, foco no desenho se formando; cena 3 (6–9s) — o nome da série entra palavra por palavra abaixo do telhado, foco no nome, e tudo assenta com a estrela piscando uma vez no canto seguro.
- **Regra do dono seguida:** nenhuma legenda sobre o elemento principal; o nome da série fica fora da faixa onde a plataforma mostra o nome da conta.
- **Revisão por frames:** frames de 1,5s, 4,5s, 7,5s e 8,6s abertos e conferidos: zero sobreposição de texto, nada fora da zona segura. No frame de 7,5s, a segunda palavra do nome encostava no telhado durante a entrada; o deslocamento foi reduzido e o frame reconferido limpo.
- **Entrega:** abertura renderizada entregue para aprovação do dono sobre vídeo, legenda e conta exatos; folha de estilo registrada para as próximas peças da série.

## Limites honestos

- Direção de motion não compensa roteiro fraco nem garante retenção. Caso concreto: abertura linda de 9 segundos antes de um vídeo sem promessa só atrasa o momento em que o espectador decide sair.
- Esta skill não instala ferramentas de animação ou render. Sem elas, entrega storyboard e folha de estilo — e declara que o render não foi feito.
- Folha de estilo engessa de propósito: peça fora da série pode precisar de outra folha, e forçar a mesma cara em tudo apaga a diferença entre projetos.
- Revisão por frames amostra momentos; defeito de dois quadros entre amostras pode escapar. Amostrar nas trocas de cena reduz, não elimina.

## Critério de pronto e evidência

Pronto quando: existe storyboard cena a cena com foco definido; folha de estilo única registrada; grade de zonas respeitada com legenda fora do elemento principal; frames renderizados revisados sem sobreposição nem saída da zona segura; regras do dono seguidas ou propostas e confirmadas; aprovação sobre vídeo, legenda e conta exatos. Evidência: storyboard, folha de estilo, frames revisados e registro de uso junto do arquivo final.

## Erros comuns

- Renderizar direto, sem storyboard, e descobrir a sequência errada no arquivo final.
- Cada peça da série com paleta e fonte novas.
- Legenda sobre o gráfico ou sobre o rosto, porque a grade não foi fixada.
- Revisar só a prévia e nunca os frames do render.
- Efeito de transição chamando mais atenção que o conteúdo da cena.
- Copiar a identidade em movimento de outra conta.

## Privacidade

A peça carrega só o conteúdo dela: nenhum dado pessoal em texto, imagem ou nome de arquivo sem decisão do dono. Se a animação mostrar tela de sistema real, use dados fictícios ou decisão registrada sobre o que aparece. Credencial de ferramenta de animação ou render nunca vai em arquivo do projeto — só referência ao cofre do ambiente.
