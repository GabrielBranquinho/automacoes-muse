# Registro do sistema operacional do agente — modelo

Este arquivo é um **modelo para copiar e preencher** a cada tarefa que dispara o portão de especificação. Ele serve para qualquer pessoa que coordene um agente de IA: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Agente capaz executando ordem vaga produz retrabalho: critério de aceite difuso ("deixa perfeito"), frentes paralelas disputando o mesmo arquivo, escopo crescendo no meio da validação e nenhuma condição de parada combinada. O defeito não é execução — é coordenação.

Este registro é a **ficha que transforma ordem curta em trabalho conferível**, antes de delegar, escrever fora ou abrir várias frentes. Ele fixa o resultado, o que está fora, como se sabe que ficou pronto, em que ordem, com que limite e o que fazer se bloquear. Depois da execução, o mesmo registro guarda a conferência item a item e a medição de se o método está ajudando ou virando burocracia. Pergunta simples e leitura não disparam ficha: portão em tudo é o defeito oposto, e também está registrado como limite abaixo.

## Como preencher, campo a campo

Copie o bloco abaixo para cada tarefa que disparar o portão (delegação, escrita externa, múltiplas frentes ou critério vago).

```markdown
# Ficha — <TAREFA> — <DATA>

1. Resultado: <o que existe no fim, em uma frase conferível>
2. Fora do escopo: <o que esta tarefa NÃO faz, mesmo se parecer perto>
3. Pronto quando: <critério mensurável, item a item>
4. Ordem: <sequência das frentes; mesmo recurso = sequencial>
5. Limite: <custo, tempo, tentativas, o que não pode ser gasto/tocado>
6. Se bloquear: <parada declarada e o que é reportado, sem retry nem contorno>

Risco: <baixo | médio | alto>
Riscos relevantes (médio: 3–5; alto: análise completa):
- <falha> — prevenção: <...>; detecção: <...>; plano A: <...>; plano B: <...>; parada: <...>

Execução e verificação:
- Quem executou: <papel/agente>
- Quem verificou (papel diferente): <papel/agente>
- Conferência contra "pronto quando": <confirmado / divergente / não verificável, item a item, com evidência>
- Escopo novo surgido no meio: <foi para a fila de ideias / exceção consciente declarada>

Medição do método (janela definida):
- Retrabalho, bloqueios e perguntas tardias na janela: <números medidos>
- Revisão em: <data> — manter / simplificar / aposentar
```

- **Resultado**: o que existe no fim, dito de um jeito que dê para conferir. "Melhorar o repositório" não é resultado; "18 arquivos reescritos, publicados num commit e relidos de volta" é.
- **Fora do escopo**: o que a tarefa não faz, escrito antes de começar. É o campo que impede o escopo de crescer durante a validação: ideia nova surgida no meio entra na fila de ideias com ficha própria, não nesta execução.
- **Pronto quando**: o critério de aceite mensurável, item a item. "Perfeito" e "completo" sem itens conferíveis são proibidos neste campo — é deles que nasce o "passou" sem leitura de volta.
- **Ordem**: a sequência das frentes. Mesmo recurso (repositório, conta, arquivo, provedor) nunca recebe frentes paralelas: paralelismo no mesmo recurso move o estado durante a verificação e invalida a conferência.
- **Limite**: custo, tempo, número de tentativas e o que não pode ser tocado. Autonomia ampla não cobre gasto, falar pelo dono com terceiros, excluir/cancelar, tornar público nem reescrever histórico — isso é limite permanente, não negociável por ficha.
- **Se bloquear**: a parada combinada. Bloqueio declarado, não contornado: aprovação negada ou expirada, limite de taxa e login param aquele item e o estado exato é reportado. Retry em loop e rota alternativa improvisada são violações da ficha, não iniciativa.
- **Risco**: baixo sem lista formal; médio com 3 a 5 riscos; alto com análise completa e verificador independente antes do passo irreversível. Cada risco relevante carrega prevenção, detecção, plano A, plano B e condição de parada — risco sem parada definida é só preocupação escrita.
- **Quem executou / quem verificou**: papéis diferentes, em sequência, com leitura de volta na fonte. Quem faz não verifica o próprio trabalho: a conferência contra o "pronto quando" classifica cada item como confirmado, divergente ou não verificável, com evidência. Pendência não vira "passou".
- **Medição do método**: o sistema operacional também é medido, numa janela definida — retrabalho, bloqueios, perguntas tardias — e revisado na data marcada: manter, simplificar ou aposentar. Método sem data de revisão vira dogma.

## O mecanismo por trás do registro (técnico)

A ficha é um **portão**, não um formulário: ela só existe para tarefas que disparam os critérios (delegação, escrita externa, múltiplas frentes, critério vago), e o custo dela é pago antes da execução para economizar retrabalho depois. Três travas mecânicas sustentam o desenho: sequência obrigatória no mesmo recurso, separação implementador/verificador e fonte única por tipo de registro (código num lugar, arquivos em outro, gestão em outro, planilhas em outro) — ideia nova é capturada na hora na fonte única da fila, para não se perder, sem virar implementação imediata. A ficha preenchida a partir do contexto não é burocracia de perguntar tudo de novo: o coordenador preenche, o dono corrige o que estiver errado.

## Limites, com caso concreto

- O método reduz retrabalho de coordenação; **não garante resultado externo** nem substitui aprovação onde ela é exigida. Caso concreto: ficha perfeita para uma candidatura não faz o recrutador responder — ela garante que a candidatura certa foi feita e conferida.
- Portão em tudo vira burocracia e o dono para de usar. Pergunta simples, leitura e tarefa única reversível executam direto, sem ficha. Se a medição da janela mostrar que o portão não reduz retrabalho, a decisão registrada é simplificar ou aposentar, não insistir.
- Ficha não congela a realidade: fato novo relevante durante a execução pode exigir exceção consciente e declarada ao escopo — declarada neste registro, com motivo, nunca absorvida em silêncio.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
# Ficha — reescrever os modelos de registro do repositório — 2026-01-15

1. Resultado: 18 arquivos de modelo reescritos no padrão completo, publicados num único commit e relidos de volta no repositório.
2. Fora do escopo: qualquer outro arquivo; redes sociais; apagar ou reescrever histórico.
3. Pronto quando: (a) cada arquivo tem linguagem fácil, técnica, exemplo preenchido e limites; (b) contagem de palavras antes/depois registrada; (c) leitura de volta dos 18 confere; (d) nenhum dado pessoal nos textos.
4. Ordem: ler fonte de todos → escrever em área de preparo → conferir estado remoto → publicar uma vez → reler de volta. Mesmo repositório: um lote por vez.
5. Limite: gasto zero; um commit; sem tocar arquivos fora da lista.
6. Se bloquear: divergência entre fonte local e remoto para o lote e é reportada; sem retry em loop.

Risco: médio
Riscos relevantes:
- Publicar sobre estado remoto mudado — prevenção: conferir o topo do ramo antes; detecção: comparação de conteúdo; plano A: parar e reportar; plano B: reconciliar com decisão do dono; parada: qualquer divergência.
- Dado pessoal entrar num texto público — prevenção: exemplo fictício de verdade e varredura de nome, local, código e biografia antes de publicar; detecção: varredura por script mais leitura do verificador independente; plano A: corrigir o arquivo e republicar; plano B: se já publicado, corrigir no mesmo ciclo e registrar o ocorrido; parada: qualquer traço pessoal encontrado antes do commit.
- Exemplo preenchido ficar com placeholder ou número sem sustentação — prevenção: conferir cada exemplo contra a regra do próprio arquivo; detecção: leitura integral do verificador, item a item contra o "pronto quando"; plano A: lote de correção só dos arquivos reprovados; plano B: reduzir o exemplo ao que se sustenta, declarando o limite; parada: exemplo que o verificador não consegue conferir não é declarado pronto.

Execução e verificação:
- Quem executou: agente executor do lote
- Quem verificou (papel diferente): verificador independente, depois
- Conferência contra "pronto quando": itens (a)–(d) com evidência registrada no relatório do lote
- Escopo novo surgido no meio: ideias fora da lista foram para a fila, não entraram no lote

Medição do método (janela definida):
- Retrabalho, bloqueios e perguntas tardias na janela: retrabalho 1 lote de correção; bloqueios 0; perguntas tardias 2 (números ilustrativos)
- Revisão em: 2026-02-15 — decidir manter, simplificar ou aposentar conforme a medição da janela
```

## Regras deste registro

- **Critério conferível ou não é critério.** "Pronto quando" sem item mensurável devolve a ficha para reescrita antes de executar.
- **Bloqueio se declara, não se contorna.** O estado exato do bloqueio entra neste registro no mesmo ciclo.
- **Credencial nunca entra** em ficha, arquivo ou memória.
- **Quem faz não verifica.** A conferência final é de outro papel, com leitura de volta na fonte.
