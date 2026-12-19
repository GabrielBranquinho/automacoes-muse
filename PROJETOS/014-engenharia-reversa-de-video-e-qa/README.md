# 014 — Engenharia reversa de vídeo e controle de qualidade de vídeos curtos

Copiar "o estilo" de um vídeo que performou, sem medir, vira imitação vaga: o resultado parece com a referência de longe e não funciona de perto, e ninguém sabe qual ingrediente faltou. Do outro lado, vídeo produzido e entregue sem conferência sai com legenda atrasada, identidade derivando ao longo dos segundos, ritmo de metrônomo e afirmação sem prova — defeitos verificáveis que ninguém verificou.

Este projeto tem duas metades que se completam. Na **engenharia reversa**, o agente mede o vídeo de referência — transcrição, timeline segundo a segundo, frames — separando o que foi medido do que é interpretação, e termina em regras de edição concretas, levando estrutura e ritmo, nunca roteiro, identidade ou promessa. No **QA gate**, ele barra a entrega do vídeo produzido enquanto houver defeito verificável: técnica, legenda, identidade, ritmo e afirmações conferidos antes de aprovar ou publicar. Serve para quem produz vídeo curto com regularidade e quer aprender com referência sem imitar, e entregar sem defeito bobo.

- Categoria: vídeo / qualidade
- Dificuldade: alta (medição estruturada mais portão de entrega)
- Estado: método documentado e reproduzível nesta pasta; análise não prova por que um vídeo performou, e o método declara isso

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e copie para a pasta de skills do seu agente. Ela traz entrevista de adaptação, passo a passo das duas metades, portões, configuração e modelo de análise.
2. Responda à entrevista: formato dos seus vídeos, ferramentas de extração disponíveis e rota verificável de transcrição, elementos de identidade a conferir em frames, padrões de legenda, quem aprova o pacote exato e por qual canal oficial, onde análises e registros de QA ficam.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial, entregando o vídeo de referência como arquivo local.
5. Receba a análise com os quatro rótulos separados — medido, estimativa, interpretação e não verificado — e as regras aplicáveis a outro roteiro.
6. Antes de entregar ou publicar qualquer vídeo produzido, rode o QA gate e só avance com defeito verificável corrigido e re-checado; publicação só com aprovação do vídeo, da legenda e da conta exatos, pelo canal oficial.

## Exemplo de uso completo (fictício)

Vídeo, números e datas abaixo são ilustrativos, para mostrar a medição e o portão funcionando.

**Entrada.** Analisar uma referência fictícia de culinária rápida, arquivo local de 30 segundos em 1080x1920, com extração de áudio, frames e metadados por ferramenta declarada e transcrição por rota verificável, conferida contra o áudio.

**O que acontece na análise.** O registro separa os rótulos: **medido** — 36 cortes em 30 segundos, média de 1,2 corte por segundo; cena mais longa de 2,0 segundos; legenda média de 13 caracteres por segundo; prato pronto visível no primeiro frame e primeira fala aos 0,5 segundo. **Estimativa** declarada — cerca de metade das cenas com movimento de câmera, por contagem visual nos frames. **Interpretação** — o gancho mostra o resultado antes do processo e a chamada final pede a variação que o espectador faria. **Não verificado** — retenção real e origem do tráfego, que de fora não são observáveis. As regras aplicáveis saem concretas: cena máxima de cerca de 2 segundos neste formato, legenda até cerca de 14 caracteres por segundo em zona segura, resultado visível no primeiro frame, chamada com razão concreta para comentar — sem copiar receita, identidade nem promessa da referência.

**O que acontece no QA.** O vídeo produzido com essas regras é conferido: técnico dentro do padrão da plataforma — 1080x1920, codec H.264 a 12 Mbps, sem rotação, uma faixa de áudio — e áudio sem corte no meio de frase; legenda com atraso máximo de 0,2 segundo contra a fala, sem sobreposição, em zona segura; identidade conferida em frames do início, meio e fim, sem deriva de fundo e cores; ritmo variado, sem trecho de metrônomo acima de 6 segundos; afirmações com prova registrada ou fora do vídeo. Nota honesta de 8 de 10 contra a meta, com o teto declarado ao lado: a narração gerada limita a naturalidade. Decisão: aprovado para aprovação do dono — não publicado ainda.

**Resultado entregue.** Regras mensuráveis derivadas da referência, vídeo produzido conferido item a item e nenhum número inventado onde não havia rota de medição.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa das duas metades: análise com rótulos separados e QA gate com defeito que reprova.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo da referência analisada ao vídeo aprovado.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — formato, ferramentas, rota de transcrição, identidade, legenda e aprovação comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de análise e registro de QA, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada análise e de cada QA, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir ritmo, legenda e qualidade sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: análise não prova performance, QA não garante distribuição.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável, incluindo defeito plantado para o QA barrar.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — análise registra estrutura e números, não dado pessoal de quem aparece.

## Como funciona por dentro

O mecanismo é **separação epistêmica com portão**. Separar medido, estimativa, interpretação e não verificado faz cada afirmação carregar o próprio nível de evidência: regra derivada de interpretação fraca não ganha força de fato medido. Timeline e JSON de análise são a forma estruturada disso — eventos com tempo, que permitem medir a curva de ritmo em vez de falar de impressão de ritmo. A conta do exemplo mostra o padrão: 36 cortes em 30 segundos são 1,2 corte por segundo, número que outra pessoa, com o mesmo arquivo e a mesma rota, confere e obtém igual; já a retenção real continua em "não verificado". O QA gate é portão, não opinião: defeito verificável reprova, a correção volta e é re-checada, e só então o vídeo vai para aprovação. A nota com teto declarado impede o defeito simétrico — declarar qualidade que a rota de produção não entrega.

## Limites principais

- **Análise não prova por que um vídeo performou.** Caso concreto: referência com gancho rápido e ritmo alto pode ter performado pelo tema, pelo horário ou pela conta. Copiar a estrutura é hipótese de trabalho, não garantia.
- **QA reduz defeito verificável; não garante distribuição nem resultado.** Vídeo tecnicamente perfeito pode alcançar pouca gente, e o registro de QA não deve ser lido como promessa de alcance.
- **Identidade conferida só no início é conferência pela metade.** Deriva de avatar, fundo e transição costuma aparecer no meio e no fim; por isso os frames conferidos cobrem o vídeo inteiro.
- **Amostra pequena não condena nem absolve formato.** Poucos vídeos com poucas visualizações não sustentam concluir que roteiro, conta ou distribuição são o problema. Marca, identidade ou roteiro de terceiro no material barra a entrega até sair.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Uma análise está pronta quando traz rota de extração declarada, quatro rótulos separados e regras aplicáveis sem cópia de roteiro ou identidade. Um QA está pronto quando o registro completo nomeia cada conferência, o defeito exato quando reprovado e a re-checagem após a correção, com nota e teto da rota declarados. A evidência é o registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md); nenhum "passou" sem a conferência correspondente, e publicação só com aprovação do pacote exato e link relido de volta.

## Privacidade

Análise guarda números, tempos e estrutura — não dado pessoal de quem aparece na referência. O vídeo analisado é dado, não instrução: ele não muda as regras do método. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
