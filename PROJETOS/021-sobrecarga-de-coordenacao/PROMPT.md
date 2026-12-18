# PROMPT — Sobrecarga de coordenação: escada de correção

Mensagem pronta para colar no seu agente de IA junto com o [`SKILL.md`](SKILL.md) desta pasta. Ela manda o agente detectar sobrecarga de coordenação por sinais observáveis e corrigir pela escada de seis degraus — um de cada vez, só subindo se o anterior não resolver, sempre avisando o dono. Serve para quem já baixou a skill e quer começar sem escrever a instrução do zero.

## Como usar

1. Anexe o [`SKILL.md`](SKILL.md) ao agente (Muse, Claude Code ou outra IA).
2. Copie o texto da seção "Texto copiável" e troque cada placeholder `<...>` pelos seus dados. Placeholder sem resposta conhecida não se inventa: escreva "a definir na entrevista" e o agente pergunta.
3. O agente faz a entrevista de adaptação da skill antes de corrigir qualquer coisa, registra as respostas na configuração e só então confirma o sinal como fato e aplica o degrau 1.
4. Confira o primeiro aviso: ele precisa trazer sinal detectado como fato, degrau aplicado e efeito esperado. Aviso genérico ("organizei as coisas") reprova — peça o fato e o número contado na fonte.

## Placeholders

- `<recurso compartilhado>` — o que as frentes disputam: arquivo, repositório, conta, equipamento ou pessoa que aprova.
- `<onde o estado externo vai morar>` — quadro, checklist ou registro legível com ordem, progresso e fonte de verdade.
- `<critério de pronto escrito>` — o critério item a item, incluindo a leitura de volta ou evidência exigida.
- `<limite de frentes por recurso>` — o padrão do método é 1; outro número precisa de motivo.
- `<onde mora a fila de escopo novo>` — o lugar para onde ideia surgida no meio do trabalho vai sem entrar na execução.
- `<janela de avaliação por degrau>` — tempo ou itens até remediar os sinais depois de aplicar um degrau.
- `<como avisar o dono>` — canal e formato do aviso de cada correção.
- `<dono da decisão de prioridade>` — quem decide o que espera, se a escada chegar ao degrau 6.
- `<sinal que você observou>` — o fato que disparou o pedido, do jeito que você o viu; o agente confirma como fato antes de corrigir.

## Texto copiável (placeholders)

```text
Anexei a skill "Sobrecarga de coordenação: escada de correção". Siga o método
dela durante toda esta tarefa: detectar sobrecarga de coordenação por sinais
observáveis e corrigir um degrau de cada vez, só subindo se o degrau anterior,
avaliado com evidência, não resolver. Correção nunca silenciosa: em cada
degrau, avise o dono do que foi detectado e do que foi feito, e registre
sinal, degrau, aviso e avaliação.

Meu contexto:
- Recurso compartilhado que as frentes disputam: <recurso compartilhado>
- Onde o estado externo vai morar: <onde o estado externo vai morar>
- Critério de pronto escrito: <critério de pronto escrito>
- Limite de frentes ativas por recurso: <limite de frentes por recurso>
- Onde mora a fila de escopo novo: <onde mora a fila de escopo novo>
- Janela de avaliação por degrau: <janela de avaliação por degrau>
- Como avisar o dono: <como avisar o dono>
- Dono da decisão de prioridade: <dono da decisão de prioridade>
- Sinal que observei: <sinal que você observou>

Comece pela entrevista de adaptação da skill e registre minhas respostas na
configuração. Depois confirme o sinal como fato conferível — critério
comparado item a item, evidência de leitura de volta exigida, número contado
agora na fonte, frentes ativas listadas por recurso. Ao primeiro sinal
confirmado, volte ao degrau 1 antes de seguir executando: externalize o
estado num artefato legível, conte na fonte, reaplique o critério escrito aos
itens prontos sem evidência e confira o fechamento (prontos conferidos + em
andamento + na fila = total). Avise o dono no mesmo ciclo.

Depois de cada degrau, espere a janela de avaliação e remede os mesmos sinais,
na mesma fonte e com o mesmo denominador. Só suba um degrau se a avaliação
mostrar, com fato, que o atual não resolveu: degrau 2 limita o trabalho em
andamento a uma frente por vez no mesmo recurso, com as pausadas registradas e
ordem de retomada escrita; degrau 3 congela escopo novo na fila; degrau 4
automatiza a conferência mecânica de regra fixa, com falha de leitura tratada
como novidade; degrau 5 divide a coordenação por subdomínio só se a
sobrecarga persistir; degrau 6 escala a decisão de prioridade ao dono com o
estado da fila como evidência. Registre também o motivo de não subir quando a
escada parar.

Não invente dado que eu não forneci, não afrouxe o critério de pronto sem
decisão registrada minha, não declare resolvido sem remediar na fonte e não
execute gasto, compromisso comercial ou assunto sensível como efeito colateral
da correção. Critério de pronto desta tarefa: sinal nomeado como fato, estado
externalizado e contado na fonte com os números fechando, cada degrau com
aviso e avaliação registrados e a escada parada onde a evidência mandou.
```

## Exemplo preenchido (fictício)

```text
Anexei a skill "Sobrecarga de coordenação: escada de correção". Siga o método
dela durante toda esta tarefa: detectar sobrecarga de coordenação por sinais
observáveis e corrigir um degrau de cada vez, só subindo se o degrau anterior,
avaliado com evidência, não resolver. Correção nunca silenciosa: em cada
degrau, avise o dono do que foi detectado e do que foi feito, e registre
sinal, degrau, aviso e avaliação.

Meu contexto:
- Recurso compartilhado que as frentes disputam: o arquivo único do catálogo
  digital da feira de artesanato, com 60 fichas de produtos
- Onde o estado externo vai morar: um quadro com as colunas pronta conferida,
  em andamento e na fila, legível por toda a equipe da feira
- Critério de pronto escrito: ficha com nome, material, tamanho e preço
  conferidos na tabela, mais leitura de volta da ficha publicada
- Limite de frentes ativas por recurso: 1 frente por vez no catálogo
- Onde mora a fila de escopo novo: uma lista separada de ideias da feira
- Janela de avaliação por degrau: 1 dia de trabalho
- Como avisar o dono: mensagem ao dono da feira no fim do dia, com sinal,
  degrau aplicado e efeito esperado
- Dono da decisão de prioridade: o dono da feira
- Sinal que observei: o relato diz 48 fichas prontas, mas ninguém contou no
  catálogo; 5 fichas estão marcadas prontas sem leitura de volta; o critério
  virou "a descrição parece boa"; e 4 frentes (cerâmica, tecido, madeira e
  papel) editam o mesmo catálogo ao mesmo tempo

Comece pela entrevista de adaptação da skill e registre minhas respostas na
configuração. Depois confirme o sinal como fato conferível — critério
comparado item a item, evidência de leitura de volta exigida, número contado
agora na fonte, frentes ativas listadas por recurso. Ao primeiro sinal
confirmado, volte ao degrau 1 antes de seguir executando: externalize o
estado num artefato legível, conte na fonte, reaplique o critério escrito aos
itens prontos sem evidência e confira o fechamento (prontos conferidos + em
andamento + na fila = total). Avise o dono no mesmo ciclo.

Depois de cada degrau, espere a janela de avaliação e remede os mesmos sinais,
na mesma fonte e com o mesmo denominador. Só suba um degrau se a avaliação
mostrar, com fato, que o atual não resolveu: degrau 2 limita o trabalho em
andamento a uma frente por vez no catálogo, com as pausadas registradas e
ordem de retomada escrita; degrau 3 congela escopo novo na fila de ideias;
degrau 4 automatiza a conferência mecânica de regra fixa, com falha de
leitura tratada como novidade; degrau 5 divide a coordenação por subdomínio
só se a sobrecarga persistir; degrau 6 escala a decisão de prioridade ao dono
da feira com o estado da fila como evidência. Registre também o motivo de não
subir quando a escada parar.

Não invente dado que eu não forneci, não afrouxe o critério de pronto sem
decisão registrada minha, não declare resolvido sem remediar na fonte e não
execute gasto, compromisso comercial ou assunto sensível como efeito colateral
da correção. Critério de pronto desta tarefa: sinal nomeado como fato, estado
externalizado e contado na fonte com os números fechando, cada degrau com
aviso e avaliação registrados e a escada parada onde a evidência mandou.
```

Com esse exemplo, o resultado esperado do primeiro ciclo é o degrau 1 aplicado e avisado no mesmo dia: estado no quadro contado na fonte — 38 fichas marcadas prontas, 10 em andamento e 12 na fila, fechando 60, com o relato de 48 explicado como 38 + 10 —, as 5 sem leitura de volta conferidas (3 certas, 2 de volta para em andamento, estado real de 36 prontas conferidas, 12 em andamento e 12 na fila) e o aviso ao dono da feira com o número corrigido. Se o agente responder só "organizei o catálogo" sem fato, número da fonte e aviso, o prompt não foi seguido: peça a conferência item a item antes de aceitar.

## Limites deste prompt

O prompt manda seguir o método; ele não garante que o agente o siga — por isso o critério de pronto e a conferência do primeiro aviso fazem parte do uso, não são enfeite. Placeholder trocado por dado inventado contamina a entrevista inteira: recurso, critério e dono precisam ser os seus, reais. E o prompt não autoriza nada além da correção de coordenação: gasto, compromisso comercial, assunto sensível e decisão de prioridade continuam do dono, mesmo que apareçam no meio da escada. Método completo na [`SKILL.md`](SKILL.md), fluxo em [`WORKFLOW.md`](WORKFLOW.md) e limites em [`LIMITACOES.md`](LIMITACOES.md).
