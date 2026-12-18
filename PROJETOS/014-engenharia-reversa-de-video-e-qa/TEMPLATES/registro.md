# Registro de análise de vídeo e QA — modelo

Este arquivo é um **modelo para copiar e preencher** ao analisar um vídeo de referência e ao passar um vídeo produzido pelo portão de qualidade. Ele serve para qualquer pessoa que produza vídeo curto: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Copiar "o estilo" de um vídeo que performou, sem medir, vira imitação vaga: o resultado parece com a referência de longe e não funciona de perto, e ninguém sabe qual ingrediente faltou. Do outro lado, vídeo produzido e entregue sem conferência sai com legenda atrasada, identidade derivando ao longo dos segundos, ritmo de metrônomo e afirmação sem prova — defeitos verificáveis que ninguém verificou.

Este registro cobre as duas metades do método. Na **engenharia reversa**, ele separa o que foi medido do que é interpretação, e termina em regras de edição concretas — levando estrutura e ritmo da referência, nunca roteiro, identidade ou promessa. No **QA gate**, ele é a lista de conferência que barra a entrega enquanto houver defeito verificável. A separação entre medido, estimativa, interpretação e não verificado é a alma do arquivo: é ela que impede palpite de virar regra.

## Como preencher, campo a campo

Copie o bloco abaixo para cada análise de referência e para cada vídeo produzido que passar pelo QA.

```markdown
# Análise de vídeo — <REFERÊNCIA OU VÍDEO PRODUZIDO> — <DATA>

Fonte analisada: <arquivo local; duração; resolução>
Rota de extração: <áudio, frames e metadados extraídos com qual ferramenta>
Transcrição: <rota verificável usada, ou "não transcrita">

- Medido: <números observados: cortes por segundo, duração das cenas, caracteres por segundo da legenda, tempos da timeline>
- Estimativa: <valores aproximados, declarados como estimativa e com a base>
- Interpretação: <leitura do porquê: gancho, payoff, CTA, o que segura a atenção>
- Não verificado: <o que não deu para observar de fora>
- Regras aplicáveis: <regras de edição concretas, sem copiar roteiro nem identidade>

QA gate (vídeo produzido):
- Técnico: <resolução, codec, bitrate, rotação, faixas de áudio>
- Legenda: <atraso contra a fala, sobreposição, zona segura, caracteres por segundo>
- Identidade: <elementos conferidos em frames ao longo de todo o vídeo>
- Ritmo: <variação de cena, legenda e transição; curva medida, não só o início>
- Afirmações: <toda afirmação tem prova ou saiu>
- Nota e teto: <nota honesta contra a meta; teto da rota declarado>
- Decisão: <aprovado para aprovação do dono / reprovado, defeito exato>
```

- **Fonte analisada e rota de extração**: qual arquivo foi analisado e como áudio, frames e metadados foram extraídos (por exemplo, FFmpeg/FFprobe). Análise sem rota declarada não é reproduzível: outra pessoa, com o mesmo vídeo, tem que chegar aos mesmos números.
- **Transcrição**: só com rota verificável. Transcrição inventada ou "de ouvido" sem conferência contamina timeline, legenda e regra derivada. Sem rota, registra-se "não transcrita" e a análise segue com o que é observável.
- **Medido**: números observados na timeline segundo a segundo — cortes, duração de cena, tempos de legenda, caracteres por segundo. É a parte do registro que outra pessoa pode conferir e obter o mesmo valor.
- **Estimativa**: valor aproximado, declarado como estimativa e com a base ("cerca de 2 cortes por segundo nos primeiros 5 segundos, contados nos frames"). Estimativa rotulada é útil; estimativa disfarçada de medição é defeito.
- **Interpretação**: a leitura do porquê — onde está o gancho, como o payoff é construído, o que o CTA pede e por que funcionaria. Interpretação é julgamento fundamentado nos medidos, e fica separada deles para poder ser contestada sem derrubar os números.
- **Não verificado**: o que não é observável de fora — retenção real da plataforma, por exemplo. Declarar o não verificado é o que impede a análise de prometer explicação que ela não tem.
- **Regras aplicáveis**: o produto da análise — regras concretas de edição (ritmo de cortes, posição e tamanho de legenda, estrutura de gancho) que podem ser aplicadas a outro roteiro. Leva-se estrutura e ritmo; nunca roteiro, identidade ou promessa da referência.
- **QA gate**: a conferência do vídeo produzido antes de entregar — técnica, legenda quadro a quadro contra a fala, identidade conferida em frames ao longo de todo o vídeo (não só no primeiro), ritmo anti-metrônomo medido na curva inteira, e afirmações: sem prova, sai. **Nota com teto declarado**: se a rota de produção limita a qualidade, o teto é escrito ao lado da nota em vez de inflar a nota. Decisão reprovada registra o defeito exato e volta para correção e re-checagem; publicar só com aprovação do vídeo, legenda e conta exatos, pelo canal oficial.

## O mecanismo por trás do registro (técnico)

O mecanismo é **separação epistêmica com portão**. Separar medido/estimativa/interpretação/não verificado faz cada afirmação carregar o próprio nível de evidência, então regra derivada de interpretação fraca não ganha força de fato medido. A timeline e o JSON de análise são a forma estruturada disso: eventos com tempo, que permitem medir curva de ritmo em vez de impressão de ritmo. O QA gate é um portão, não uma opinião: defeito verificável reprova, correção volta e é re-checada, e só então o vídeo vai para aprovação do dono. Nota honesta contra a meta, com teto da rota declarado, impede o defeito simétrico: declarar qualidade que a ferramenta não entrega.

## Limites, com caso concreto

- Análise não prova **por que** um vídeo performou: retenção real da plataforma não é observável de fora. Caso concreto: referência com gancho medido de 1 segundo e ritmo alto pode ter performado pelo tema, pelo horário ou pela conta — copiar a estrutura é hipótese de trabalho, não garantia, e o campo "não verificado" registra isso.
- QA reduz defeito verificável; **não garante distribuição nem resultado**. Vídeo tecnicamente perfeito pode alcançar pouca gente, e o registro de QA não deve ser lido como promessa de alcance.
- Identidade conferida só no início é conferência pela metade: deriva de avatar, fundo e transição costuma aparecer no meio e no fim. Por isso o campo exige frames ao longo de todo o vídeo.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
# Análise de vídeo — referência de nicho técnico — 2026-01-15

Fonte analisada: arquivo local, 34 s, 1080x1920
Rota de extração: áudio, frames e metadados via FFmpeg/FFprobe
Transcrição: rota verificável, conferida contra o áudio

- Medido: 41 cortes em 34 s; cena mais longa 2,1 s; legenda média de 14 caracteres por segundo; gancho visual no frame 0, primeira fala aos 0,4 s
- Estimativa: cerca de 60% das cenas com movimento de câmera (contagem visual nos frames, não medição de fluxo)
- Interpretação: gancho promete o erro antes de explicar a causa; payoff aos 28 s responde a pergunta do gancho; CTA pede o caso do espectador, não só "comente"
- Não verificado: retenção real e origem do tráfego na plataforma
- Regras aplicáveis: cena máxima de ~2 s neste formato; legenda até ~15 caracteres por segundo em zona segura; gancho com a consequência antes da explicação; CTA com razão concreta para comentar

QA gate (vídeo produzido com as regras):
- Técnico: 1080x1920, codec e bitrate dentro do padrão da plataforma, áudio sem corte no meio de frase
- Legenda: atraso máximo de 0,2 s contra a fala, sem sobreposição, em zona segura
- Identidade: frames conferidos no início, meio e fim; sem deriva de fundo ou elemento
- Ritmo: curva de cortes variada, sem trecho de metrônomo acima de 6 s
- Afirmações: número citado tem fonte registrada; afirmação sem prova foi removida
- Nota e teto: 8/10 contra a meta; teto: narração gerada limita naturalidade
- Decisão: aprovado para aprovação do dono
```

## Regras deste registro

- **Medido, estimativa, interpretação e não verificado nunca se misturam** na mesma frase sem rótulo.
- **Nunca inventar transcrição, timeline ou métrica** de retenção.
- **Estrutura e ritmo se levam; roteiro, identidade e promessa, não.**
- **Defeito verificável reprova no QA** e volta para correção e re-checagem, com o defeito exato registrado.
