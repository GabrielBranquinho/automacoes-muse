---
name: engenharia-reversa-video
description: Analisar um vídeo ou Reel de referência com dados mensuráveis, timeline, frames e regras de edição aplicáveis, diferenciando medido, estimativa, interpretação e não verificado, sem copiar o criador.
---

# Engenharia Reversa de Vídeo

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## O que é, em linguagem simples

É desmontar um vídeo que funcionou para entender por quê — medindo, não achando. Em vez de "esse vídeo é dinâmico", a análise diz quantos cortes ele tem por segundo, em que instante a legenda troca, onde o gancho termina e o payoff (a entrega da promessa) começa. No fim, você sai com regras de edição concretas para aplicar no seu próprio conteúdo, com a sua cara e o seu roteiro.

A regra de ouro: separa-se o tempo todo o que foi **medido** (saiu de ferramenta), o que é **estimativa** (calculado a partir do medido), o que é **interpretação** (leitura sua do porquê) e o que ficou **não verificado** (não deu para saber). Misturar essas quatro coisas é como nasce a análise que parece precisa e não é.

## Quando usar

- Analisar vídeo, Reel ou concorrente para extrair regras de edição aplicáveis ao seu próprio conteúdo.

## Quando não usar

- Para copiar roteiro, identidade, falas ou promessas do criador analisado: leva-se o formato e a técnica, nunca o conteúdo.
- Para afirmar retenção, alcance ou resultado que você não mediu.

## Perguntas de adaptação

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. Você tem o arquivo do vídeo ou só o link? Sem arquivo, parte da análise fica limitada e isso é declarado.
2. O que você quer aprender com ele (ritmo, gancho, legenda, estrutura, visual)?
3. Quais ferramentas estão disponíveis (FFmpeg/ffprobe, transcrição, extração de frames)?
4. Onde ficam o registro da análise e os frames amostrados?

## Configuração de exemplo (placeholders)

```yaml
analise:
  fonte: "<arquivo local | so link (limitacao declarada)>"
  objetivo: "<ritmo, gancho, legenda, estrutura, visual>"
  ferramentas: "<FFmpeg/ffprobe, transcricao, extracao de frames>"
  onde_registro_e_frames: "<pasta do registro estruturado, resumo e frames>"
```

## Passo a passo

1. **Diga as ferramentas antes.** Declare o que vai usar para medir; análise sem ferramenta declarada vira opinião com roupa de dado.
2. **Meça com o arquivo local.** Rode a análise técnica e gere registro estruturado (JSON ou equivalente), resumo em Markdown e frames amostrados (imagens paradas tiradas em instantes escolhidos do vídeo, para olhar composição e legenda sem assistir de novo).
3. **Transcreva só com rota verificável.** Transcrição apenas se houver ferramenta real de transcrição; nunca invente transcrição, timeline ou retenção.
4. **Analise as camadas.** Visual, áudio, edição, narrativa, cinematografia, gráficos, retenção potencial, técnica e timeline segundo a segundo quando mensurável.
5. **Rotule cada afirmação.** Medido, estimativa, interpretação ou não verificado — explicitamente, afirmação por afirmação nos pontos que importam.
6. **Termine em regras aplicáveis.** Regras concretas de edição para o seu conteúdo, sem copiar roteiro, identidade ou promessas do criador.

## Mecanismo técnico

A medição parte do arquivo: o ffprobe lê duração, resolução, codec e faixas de áudio; a detecção de cortes conta as trocas de cena e os instantes delas, o que permite calcular cortes por segundo e o tamanho de cada cena; a extração de frames amostra o visual em instantes definidos; a transcrição com timestamps ancora cada fala no tempo, permitindo medir onde o gancho termina e quanto dura cada legenda. Desses números brutos derivam as estimativas (ritmo médio, velocidade de fala) e só depois vem a interpretação (por que esse ritmo segura atenção neste tema).

O limite estrutural: o arquivo mostra o vídeo, não a audiência. Retenção, alcance e conversão vivem nas métricas da plataforma, que só o dono da conta enxerga. Sem essas métricas, qualquer frase sobre "o que segurou o público" é interpretação a partir da técnica — legítima, desde que rotulada como interpretação.

## Portões de aprovação

- Baixar ou republicar material de terceiros: respeite direitos e termos da plataforma; análise não é licença de reuso.
- Publicar a análise nomeando o criador: decisão do dono, com os rótulos de medido/estimativa/interpretação mantidos.

## Exemplo preenchido (fictício, completo)

Situação fictícia: analisar um vídeo fictício de 35 segundos de uma conta de jardinagem doméstica, para aprender ritmo e legenda. O dono forneceu o arquivo.

- **Medido (ferramenta):** duração 35,0s; 42 cortes detectados; primeira fala começa em 0,2s; legenda troca 58 vezes; resolução 1080×1920; áudio estéreo.
- **Estimativa (calculada do medido):** ritmo médio de 42 ÷ 35 = 1,2 corte por segundo; cena média de cerca de 0,83s; legenda média de 35 ÷ 58 ≈ 0,6s por troca, ou seja, legenda curta de poucas palavras.
- **Interpretação (leitura):** o gancho mostra a planta murcha já no primeiro frame e promete a causa nos primeiros 3s; os microganchos ("mas o erro não é a água") aparecem a cada 7–8s e provavelmente renovam a atenção de quem ia sair.
- **Não verificado:** retenção real, alcance e salvamentos — sem acesso às métricas da conta analisada, nada disso foi afirmado.
- **Regras levadas para o conteúdo próprio:** prova visual no frame 0; cenas em torno de 0,8–1,2s no trecho de explicação; legenda de 2–4 palavras trocando com a fala; um microgancho a cada 7–8s; payoff antes dos últimos 3s, com CTA único no fechamento. Nenhuma fala, planta ou promessa do vídeo analisado foi copiada.

## Limites honestos

- Sem arquivo e sem métricas da plataforma, retenção e desempenho são estimativa ou não verificados. Caso concreto: com só o link, dá para assistir e interpretar, mas contagem de cortes e tempos de legenda viram chute — e a análise precisa declarar isso em vez de apresentar número inventado.
- Esta skill não instala ferramentas de análise nem garante que aplicar as regras reproduza o resultado do vídeo de referência: tema, conta, distribuição e momento também contam, e nenhum deles está no arquivo.
- Detecção automática de cortes erra em transição suave e em movimento rápido de câmera; número de cortes é medido com margem, não verdade absoluta — confira os frames amostrados nos trechos duvidosos.
- Um vídeo é uma amostra de um: regra extraída de um único exemplo é hipótese de trabalho, não lei do formato.

## Critério de pronto e evidência

Pronto quando: as ferramentas usadas estão declaradas; existe registro estruturado e resumo; os frames amostrados estão guardados; cada afirmação relevante está rotulada (medido, estimativa, interpretação, não verificado); as regras finais são aplicáveis ao conteúdo próprio sem copiar o criador. Evidência: o registro da análise com os números medidos e os rótulos — quem lê depois distingue dado de opinião sem precisar confiar na memória de quem analisou.

## Erros comuns

- Apresentar interpretação como medição ("a retenção cai aos 10s") sem ter métrica nenhuma.
- Inventar transcrição ou timeline quando não há ferramenta: o resumo fica bonito e falso.
- Copiar a fala e a promessa do criador em vez da técnica.
- Analisar só o ritmo e ignorar legenda, áudio e estrutura: o vídeo funciona pelo conjunto.
- Tirar regra definitiva de um único vídeo.

## Privacidade

O arquivo analisado é material de terceiro: fica no ambiente de análise, não é republicado, e frames amostrados servem ao estudo interno. Se o vídeo mostrar pessoas, placas ou documentos, a análise descreve a técnica sem reproduzir dado pessoal. Registro e frames ficam onde a configuração define, com acesso de quem trabalha no conteúdo — não em pasta pública.
