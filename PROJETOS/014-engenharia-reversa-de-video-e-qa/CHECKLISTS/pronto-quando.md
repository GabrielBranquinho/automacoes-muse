# Pronto quando — Engenharia reversa de vídeo + QA gate

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** do método de duas metades: medir um vídeo de referência — transcrição, timeline segundo a segundo, frames — separando o que foi medido do que é interpretação, até terminar em regras de edição concretas; e barrar a entrega do vídeo produzido enquanto houver defeito verificável, no portão de QA técnico, legenda, identidade, ritmo e afirmações. Cada item só pode ser marcado com evidência observada: análise com os quatro rótulos separados, defeito plantado reprovado no portão, identidade conferida em frames do início, meio e fim. Item marcado por impressão ("ficou parecido com a referência") não fecha a instalação; imitação vaga parece de longe e não funciona de perto.

Use assim: copie a lista para o registro da sua instalação, marque item a item conforme a evidência aparece e anote ao lado onde ela está (JSON e timeline da análise, registro de QA, frames conferidos). Item que não puder ser marcado não é pulado: o motivo exato fica registrado e vira a próxima tarefa. O fluxo completo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes detalhados em [`../TESTES.md`](../TESTES.md).

## A lista

### Análise da referência (medir antes de imitar)

- [ ] **Formato, ferramentas de extração e rota de transcrição declarados na configuração.**
  Evidência: formato dos vídeos (por exemplo, vertical 9:16, duração alvo, plataforma), ferramenta de extração de áudio, frames e metadados nomeada, e rota de transcrição declarada — inclusive "nenhuma", quando não há. Reprova se: a análise presumir ferramenta ou transcrição que o ambiente não tem, porque aí o medido nasce inventado.
- [ ] **Referência recebida como arquivo local, com duração e resolução registradas.**
  Evidência: fonte analisada nomeada com duração e resolução, e extração feita pela rota declarada. Reprova se: a análise for feita de memória ou de descrição de terceiro, sem o arquivo — timeline de ouvido não é timeline.
- [ ] **Transcrição só com rota verificável, conferida contra o áudio; sem rota, "não transcrita".**
  Evidência: transcrição com a rota nomeada e conferência registrada, ou o campo marcado como não transcrita e a análise seguindo com o observável. Reprova se: fala, legenda ou tempo de entrada forem inventados onde não havia rota — transcrição inventada contamina regra, QA e roteiro.
- [ ] **Timeline segundo a segundo e JSON com os eventos medidos.**
  Evidência: eventos com tempo registrados de forma estruturada, permitindo medir curva de ritmo em vez de impressão de ritmo, com a conta ao lado (cortes divididos pela duração, caracteres por segundo). Reprova se: o "medido" for adjetivo ("ritmo rápido") sem número que outra pessoa, com o mesmo arquivo e a mesma rota, confira e obtenha igual.
- [ ] **Quatro rótulos separados e nunca misturados sem marca: medido, estimativa, interpretação, não verificado.**
  Evidência: cada afirmação da análise carregando o próprio nível de evidência; estimativa declarada com a base; retenção real e origem de tráfego em "não verificado", porque de fora não são observáveis. Reprova se: interpretação ganhar força de fato medido ou estimativa se disfarçar de medição.
- [ ] **Regras aplicáveis concretas, sem copiar roteiro, identidade ou promessa.**
  Evidência: regras de ritmo de cortes, legenda, estrutura de gancho e chamada para ação que servem a outro roteiro, com o que não se copia declarado. Reprova se: a "regra" for o conteúdo da referência com outro nome, ou marca e identidade de terceiro entrarem no material.

### QA gate do vídeo produzido

- [ ] **Padrões de legenda e elementos de identidade escritos antes do QA.**
  Evidência: zona segura, caracteres por segundo e atraso máximo registrados; elementos conferidos em frames nomeados (fundo, cores, logo, transições e o que o seu formato tiver). Reprova se: o padrão for decidido depois de ver o defeito, para o defeito caber no padrão.
- [ ] **Técnico conferido: resolução, codec, bitrate, rotação e faixas de áudio no padrão da plataforma.**
  Evidência: valores registrados no QA, com áudio sem corte no meio de frase que mude a fala. Reprova se: o técnico for declarado "ok" sem os valores — portão sem número é opinião.
- [ ] **Legenda conferida contra a fala no vídeo inteiro: atraso, sobreposição, zona segura, caracteres por segundo.**
  Evidência: atraso máximo medido contra a fala, sem sobreposição e dentro da zona segura, conferido também no meio e no fim, não só no início. Reprova se: legenda atrasada ou fora da zona segura passar — é defeito verificável e reprova no portão.
- [ ] **Identidade conferida em frames ao longo de todo o vídeo: início, meio e fim.**
  Evidência: frames dos três trechos conferidos, com deriva de fundo, cores ou transição apontada com os frames quando existir. Reprova se: só o primeiro frame for olhado — deriva costuma aparecer no meio e no fim, e conferência pela metade é defeito pela metade.
- [ ] **Ritmo anti-metrônomo medido na curva inteira.**
  Evidência: curva de cortes, cena, legenda e transição variando, sem trecho longo sempre no mesmo intervalo, medida na timeline e não na impressão. Reprova se: o ritmo for metrônomo do começo ao fim ou a variação existir só nos primeiros segundos.
- [ ] **Toda afirmação com prova registrada ou fora do vídeo.**
  Evidência: afirmações do roteiro conferidas uma a uma contra a prova; dado decorativo não finge ser evidência. Reprova se: afirmação sem prova entrar com ressalva escondida — sem prova, sai.
- [ ] **Nota honesta contra a meta, com o teto da rota de produção declarado ao lado.**
  Evidência: nota registrada com o teto nomeado (o que a ferramenta de produção não entrega), sem inflar. Reprova se: a nota declarar qualidade que a rota não entrega, escondendo o teto.
- [ ] **Defeito verificável reprova, volta para correção e é re-checado; publicação só com aprovação do pacote exato.**
  Evidência: defeito exato registrado na reprovação, correção re-checada antes de aprovar, e publicação — quando houver — com aprovação do dono sobre vídeo, legenda e conta exatos, pelo canal oficial, com link relido de volta. Reprova se: vídeo com falha verificável conhecida for entregue sem declaração, ou publicado sem aprovação do item exato.

## Exemplo preenchido (fictício)

Referência, vídeo e números inventados para mostrar a lista fechada com evidência; não são dados de ninguém.

- [x] Formato vertical 9:16 declarado; extração por FFmpeg/FFprobe; rota de transcrição verificável registrada.
- [x] Referência de culinária rápida recebida como arquivo local: 30 segundos, 1080x1920, duração e resolução no registro.
- [x] Transcrição feita pela rota declarada e conferida contra o áudio.
- [x] Timeline e JSON com 36 cortes em 30 segundos — média de 1,2 corte por segundo (36 dividido por 30) —, cena mais longa de 2,0 segundos e legenda média de 13 caracteres por segundo.
- [x] Rótulos separados: medido (cortes, tempos, caracteres), estimativa declarada (cerca de metade das cenas com movimento de câmera, por contagem visual nos frames), interpretação (gancho mostra o resultado antes do processo) e não verificado (retenção real e origem do tráfego).
- [x] Regras aplicáveis registradas: cena máxima de cerca de 2 segundos neste formato, legenda até cerca de 14 caracteres por segundo em zona segura, resultado visível no primeiro frame, chamada com razão concreta para comentar — sem copiar receita, identidade nem promessa da referência.
- [x] Padrões escritos antes do QA: atraso máximo de legenda, zona segura e elementos de identidade (fundo e cores) nomeados.
- [x] Técnico registrado: 1080x1920, codec e bitrate dentro do padrão da plataforma, áudio sem corte no meio de frase.
- [x] Legenda com atraso máximo de 0,2 segundo contra a fala, sem sobreposição, em zona segura, conferida no início, meio e fim.
- [x] Frames de início, meio e fim conferidos; fundo e cores sem deriva.
- [x] Curva de cortes variada, sem trecho de metrônomo acima de 6 segundos.
- [x] Tempo de preparo citado confere com o roteiro aprovado; nenhuma afirmação de saúde sem prova entrou no vídeo.
- [x] Nota 8 de 10 contra a meta, com teto declarado: a narração gerada limita a naturalidade.
- [x] Um defeito plantado de legenda atrasada reprovou no portão com o defeito exato registrado, foi corrigido e re-checado; o vídeo final aguardou aprovação do pacote exato antes de qualquer publicação.

## O que esta lista não prova

Lista fechada prova que a análise mediu e o portão barrou defeito verificável nos casos conferidos; não prova por que um vídeo performou nem garante distribuição ou resultado, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Referência com gancho medido e ritmo alto pode ter performado pelo tema, pelo horário ou pela conta: copiar a estrutura é hipótese de trabalho, registrada como interpretação, não garantia. E amostra pequena — poucos vídeos com poucas visualizações — não condena nem absolve formato, roteiro ou conta.
