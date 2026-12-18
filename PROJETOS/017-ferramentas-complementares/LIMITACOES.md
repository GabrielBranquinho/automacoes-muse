# Limitações — Ferramentas complementares (projeto agregador com roteadora)

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que o projeto agregador — uma skill roteadora que escolhe a ferramenta complementar certa pelo tipo de saída, com regras comuns num lugar só e cada skill individual em arquivo próprio baixável — **não** faz, mesmo roteando direito. Ele serve para você não confundir "ferramenta bem escolhida" com "ferramenta boa", nem "registro de uso completo" com "artefato conferido", e para reconhecer as armadilhas clássicas: saída ambígua roteada no chute, ferramenta ausente fingida como instalada e código conferido com render quebrado.

## O que este projeto não promete

A roteadora promete classificação e disciplina comum: pedido identificado pelo tipo de saída, uma ferramenta escolhida e anunciada antes de começar com o porquê registrado, só a skill individual daquela ferramenta carregada, regras comuns aplicadas a todas e entrega com estado declarado após conferência do artefato final. Ela não aprofunda cada ferramenta, não garante que a ferramenta exista no ambiente de quem reproduz e não publica saída nenhuma sem aprovação específica do item exato. O detalhe de cada ferramenta vive na skill individual dela; a roteadora escolhe e aplica as regras comuns, não substitui o manual de cada uma.

## Limite 1 — Agregador não aprofunda cada ferramenta

**Caso concreto (fictício):** o registro de uso de um infográfico fictício está impecável — pedido, ferramenta escolhida e por quê, skill carregada, conferência, estado. Mas a skill individual de infográfico não declara resolução, ritmo nem conferência próprios, e a peça sai ilegível em miniatura. O registro bem preenchido só tornou o defeito visível; ele não compensou a skill rasa.

**Por que acontece:** agregador organiza acesso e regras comuns; profundidade é propriedade de cada skill individual. Roteamento perfeito para uma ferramenta mal especificada entrega, com eficiência, o resultado da especificação fraca.

**Mitigação e rede de segurança:** cada skill individual continua sendo a fonte do detalhe da sua ferramenta, com frontmatter válido e baixável sozinha, declarando o que precisa. Defeito de profundidade se corrige elevando a skill individual — outro trabalho, não efeito colateral do roteamento. O registro de uso ajuda justamente a apontar onde a skill individual falhou, em vez de esconder a falha atrás da escolha certa.

## Limite 2 — Ferramenta instalada localmente pode não existir no ambiente de quem reproduz

**Caso concreto (fictício):** uma pessoa fictícia baixa o projeto e pede um fluxo de automação local. A roteadora escolhe a ferramenta certa e anuncia — mas ela não está instalada no ambiente dela. Se a ausência for fingida como disponibilidade, a execução quebra no meio, depois de gastar tempo e contexto, em vez de parar na escolha com o problema nomeado.

**Por que acontece:** ferramenta complementar costuma depender de programa local, biblioteca ou serviço do ambiente de quem montou o agregador. Quem reproduz em outro ambiente herda as skills, não as instalações.

**Mitigação e rede de segurança:** a configuração declara ferramentas instaladas e ausentes, e cada skill individual declara o que precisa. Ferramenta ausente é declarada ausente, não fingida como disponível: quem reproduz sabe o que instalar ou substituir antes de começar. Credencial só com aprovação, e ferramenta local ou isolada quando a skill individual pede.

## Limite 3 — Saída ambígua roteada no chute cai na ferramenta errada

**Caso concreto (fictício):** o pedido chega como "faz um negócio bonito aí para a capa fictícia". Sem esclarecer, a roteadora escolhe motion e anima uma peça que devia ficar parada na capa. O trabalho é refeito do zero — não porque a ferramenta era ruim, mas porque o tipo de saída nunca foi identificado.

**Por que acontece:** a roteadora classifica pelo tipo de saída esperada: imagem estática, vídeo animado, conto narrado, página testada, fluxo automatizado. Pedido que não diz a saída não tem classificação honesta; chutar transforma ambiguidade em retrabalho.

**Mitigação e rede de segurança:** pedido com saída ambígua é esclarecido antes, não roteado no chute. A ferramenta escolhida é anunciada antes de começar, com o porquê registrado — se a capa tivesse sido roteada para motion, o campo "por quê" mostraria o erro de classificação em vez de ele sumir dentro da entrega. Trocar de ferramenta no meio é nova escolha, anunciada de novo com o porquê.

## Limite 4 — Carregar todas as skills gasta contexto e mistura regras

**Caso concreto (fictício):** para "garantir", o agente carrega as oito skills individuais de uma vez antes de produzir uma peça visual fictícia. O contexto enche de regras de conto narrado, teste de página e automação local que nada têm a ver com a peça, e uma regra de outra ferramenta vaza para a entrega. A economia de escolher virou gasto de carregar tudo.

**Por que acontece:** cada skill carregada consome contexto e traz regras próprias. O agregador existe para a escolha ser uma; carregar todas anula o mecanismo e mistura instruções que foram separadas de propósito.

**Mitigação e rede de segurança:** carrega-se só a skill individual da ferramenta escolhida. Segunda ferramenta só quando a primeira limita e a segunda cobre a lacuna, com a lacuna nomeada no registro — combinação sem lacuna é complexidade gratuita. O registro declara skill carregada e combinação, para o excesso ser visível e contestável.

## Limite 5 — Código certo com render errado é entrega errada

**Caso concreto (fictício):** a página fictícia gerada pela ferramenta de design passa na leitura do código: estrutura limpa, sem erro. Renderizada, o título quebra sobre a imagem e o botão some fora da tela. Quem conferiu só o código declarou pronto; quem abre a página vê o defeito em dois segundos.

**Por que acontece:** saída de ferramenta complementar é artefato — frames de vídeo, página renderizada, fluxo executado, peça visual pronta. Código é meio; o que o dono recebe e o público vê é o render. Conferir o meio e não o fim aprova defeito verificável.

**Mitigação e rede de segurança:** a conferência é sempre do artefato final, registrada com o que foi conferido e como: imagem aberta em tamanho real e miniatura, frames do vídeo, página renderizada, fluxo executado. Entrega sem conferência do artefato final não é declarada pronta; estado parcial declara o que falta, em vez de fingir conclusão.

## Limite 6 — Regra comum duplicada envelhece em cópias diferentes

**Caso concreto (fictício):** a regra "não publicar sem aprovação do item exato" é corrigida na skill de design, mas as cópias nas outras sete skills continuam com a versão antiga, mais frouxa. Meses depois, uma saída de motion é publicada com aprovação genérica, seguindo a cópia velha — cada ferramenta obedecia à sua versão da regra.

**Por que acontece:** regra comum copiada em cada skill precisa ser corrigida em cada cópia, e alguma cópia sempre fica para trás. A divergência só aparece quando a cópia velha é a que roda.

**Mitigação e rede de segurança:** regras comuns aparecem uma vez, na roteadora, e valem para todas as ferramentas: anunciar a ferramenta, conferir o artefato final, não publicar sem aprovação específica do item exato. Corrigir a regra corrige todas de uma vez. E o critério de fronteira é mecânico: skill complementar entra no agregador; skill que ganha operação e métrica próprias vira projeto próprio, em vez de inflar o agregador até ele virar gargalo.

## Como usar estes limites na prática

1. **Ao receber o pedido:** identifique o tipo de saída; ambíguo se esclarece antes de rotear — limite 3.
2. **Ao escolher:** uma ferramenta, anunciada antes, com o porquê registrado; ausente se declara ausente — limites 2 e 4.
3. **Ao executar:** siga a skill individual da ferramenta; profundidade dela é o teto da entrega — limite 1.
4. **Ao entregar:** confira o artefato final, declare o estado e não publique sem aprovação do item exato — limites 5 e 6.

## Resumo em uma frase

A roteadora garante ferramenta escolhida pelo tipo de saída, anunciada com o porquê, regras comuns num lugar só e artefato final conferido; ela não aprofunda cada ferramenta, não finge ferramenta ausente como instalada e não publica nada sem aprovação específica do item exato.
