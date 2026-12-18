# Limitações — Engenharia reversa de vídeo e QA gate

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que analisar vídeo de referência com timeline, frames e JSON — e barrar entrega com portão de QA — **não** faz, mesmo com medição cuidadosa. Ele serve para você não confundir "estrutura medida da referência" com "explicação do sucesso dela", nem "vídeo aprovado no QA" com "vídeo que vai distribuir", e para reconhecer as armadilhas clássicas: estimativa disfarçada de medição, transcrição inventada e identidade conferida só no primeiro frame.

## O que este projeto não promete

O método promete duas coisas conferíveis. Na engenharia reversa: medir a referência separando medido, estimativa, interpretação e não verificado, e terminar em regras de edição aplicáveis a outro roteiro, levando estrutura e ritmo — nunca roteiro, identidade ou promessa de terceiro. No QA gate: barrar a entrega enquanto houver defeito verificável de técnica, legenda, identidade, ritmo ou afirmação, com o defeito exato registrado e re-checagem após a correção. Ele não prova por que um vídeo performou, não garante distribuição nem resultado e não publica sem aprovação do vídeo, da legenda e da conta exatos.

## Limite 1 — Análise não prova por que um vídeo performou

**Caso concreto (fictício):** uma referência fictícia de jardinagem tem gancho medido de meio segundo, 28 cortes em 20 segundos e legenda enxuta — e performou muito. A análise copia a estrutura para o vídeo produzido, que alcança pouca gente. A referência pode ter performado pelo tema da semana, pelo horário, pela conta ou por tráfego que de fora não se vê. A estrutura era hipótese de trabalho, não a causa provada.

**Por que acontece:** retenção real da plataforma não é observável de fora. Quem analisa vê o arquivo — cortes, tempos, frames —, não o comportamento da audiência nem a origem do tráfego. Correlação entre estrutura e desempenho não vira explicação causal sem os dados que a plataforma não mostra.

**Mitigação e rede de segurança:** os quatro rótulos nunca se misturam sem marca: medido, estimativa declarada com a base, interpretação fundamentada nos medidos e não verificado. Retenção e origem de tráfego ficam em "não verificado", escritos, em vez de a análise prometer explicação que não tem. Regra derivada de interpretação fraca não ganha força de fato medido.

## Limite 2 — QA reduz defeito verificável; não garante distribuição

**Caso concreto (fictício):** o vídeo produzido fictício passa no QA completo: resolução e codec no padrão, legenda sincronizada em zona segura, identidade sem deriva, ritmo variado, afirmações com prova. Publicado com aprovação do pacote exato, alcança poucas dezenas de pessoas. Nenhum defeito verificável existia — e mesmo assim não distribuiu. Ler o registro de QA como promessa de alcance seria cobrar do portão o que ele nunca vendeu.

**Por que acontece:** distribuição depende de plataforma, tema, conta, horário e audiência — variáveis fora do arquivo. QA confere o que está no vídeo; ele não controla o que acontece depois da publicação.

**Mitigação e rede de segurança:** a decisão do QA é "aprovado para aprovação do dono", nunca "vai performar". Amostra pequena também não condena nem absolve formato: poucos vídeos com poucas visualizações não sustentam concluir que roteiro, conta ou distribuição são o problema. Medição de resultado, quando houver, é por plataforma e com janela declarada, separada do registro de QA.

## Limite 3 — Transcrição inventada contamina análise e regra

**Caso concreto (fictício):** sem rota verificável de transcrição, a fala da referência fictícia é preenchida "pelo contexto": o gancho transcrito diz uma frase que o vídeo não diz. A regra de edição derivada — "abrir com pergunta direta" — nasce de uma fala inventada, e o vídeo produzido imita um gancho que nunca existiu.

**Por que acontece:** timeline e JSON dão forma estruturada ao que foi extraído; se a extração inventou, a estrutura empresta credibilidade ao invento. Número com casa decimal e evento com tempo parecem medição mesmo quando nasceram de chute.

**Mitigação e rede de segurança:** transcrever só com rota verificável, conferindo contra o áudio; sem rota, registrar "não transcrita" e seguir com o observável — frames, cortes, metadados. O mesmo vale para métrica: o que não foi medido não entra como medido. Estimativa é permitida declarada, com a base escrita; estimativa disfarçada de medição reprova a análise.

## Limite 4 — Identidade conferida só no início é conferência pela metade

**Caso concreto (fictício):** o primeiro frame do vídeo produzido fictício está perfeito: fundo, cores e logo no lugar. No meio, o fundo muda de tom; no fim, a transição troca o padrão visual. Quem conferiu só o começo aprovou um vídeo cuja identidade deriva ao longo dos segundos — justamente o defeito que o QA existe para barrar.

**Por que acontece:** deriva de avatar, fundo, cores e transições costuma aparecer no meio e no fim, quando a produção troca de cena ou de ferramenta. Conferência pontual mede o ponto, não o vídeo.

**Mitigação e rede de segurança:** identidade é conferida em frames ao longo de todo o vídeo — início, meio e fim, no mínimo — contra os elementos declarados na configuração. Deriva encontrada é apontada com os frames exatos, reprova a entrega e volta para correção e re-checagem. Marca, identidade ou roteiro de terceiro detectado no material barra a entrega até sair.

## Limite 5 — Legenda e ritmo aprovados no começo podem quebrar no meio

**Caso concreto (fictício):** os primeiros 5 segundos do vídeo fictício têm legenda sincronizada e cortes variados. Depois, a legenda atrasa quase um segundo em relação à fala, sai da zona segura e os cortes viram metrônomo: cena, legenda e transição sempre no mesmo intervalo até o fim. QA que só olha o início aprova; quem assiste sente o defeito onde ninguém conferiu.

**Por que acontece:** atraso de legenda acumula, e ritmo é propriedade da curva inteira, não do primeiro trecho. Impressão de ritmo não substitui medição da timeline completa.

**Mitigação e rede de segurança:** legenda é conferida contra a fala no vídeo inteiro: atraso, sobreposição, zona segura e caracteres por segundo dentro do padrão declarado. Ritmo anti-metrônomo é medido na curva de cortes completa, variando cena, legenda e transição. Áudio sem corte no meio de frase que mude a fala entra no item técnico, junto de resolução, codec, bitrate, rotação e faixas de áudio.

## Limite 6 — Nota inflada esconde o teto da rota de produção

**Caso concreto (fictício):** o vídeo fictício recebe "9/10" no registro, mas a narração gerada limita a naturalidade e a imagem tem teto visível da ferramenta. A nota alta sem teto declarado faz o dono aprovar esperando qualidade que a rota não entrega — e a próxima produção repete a rota achando que ela rende 9.

**Por que acontece:** nota sem referência é opinião com número. Sem declarar contra qual meta ela foi dada e qual é o limite da ferramenta, a nota maquia a distância entre o produzido e o pretendido.

**Mitigação e rede de segurança:** nota honesta contra a meta, com o teto da rota de produção declarado ao lado, em vez de inflar a nota. Afirmação sem prova sai do vídeo — dado decorativo não finge ser evidência — e defeito verificável conhecido nunca é entregue sem declaração: ou corrige e re-checa, ou o defeito exato vai registrado para a decisão do dono.

## Como usar estes limites na prática

1. **Ao analisar:** rotule cada afirmação — medido, estimativa, interpretação, não verificado. Sem rota de transcrição, "não transcrita" escrito.
2. **Ao derivar regra:** leve estrutura e ritmo; roteiro, identidade e promessa da referência ficam fora.
3. **No QA:** confira o vídeo inteiro — legenda, identidade em frames e curva de ritmo —, não só o começo.
4. **Ao aprovar:** nota com teto declarado e publicação só com aprovação do vídeo, legenda e conta exatos, pelo canal oficial.

## Resumo em uma frase

O método garante referência medida com rótulos de evidência separados, regras aplicáveis sem cópia e entrega barrada enquanto houver defeito verificável; ele não prova por que um vídeo performou, não garante distribuição e não inventa transcrição, métrica nem nota.
