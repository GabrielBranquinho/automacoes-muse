# Ficha de especificação — modelo

Este arquivo é um **modelo para copiar e preencher** antes de delegar, escrever externamente ou abrir múltiplas frentes. Ele serve para qualquer pessoa que coordene um agente de IA: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve esta ficha, em linguagem simples

O Agente de Especificação não é um agente permanente: é um **papel** que o coordenador exerce antes da execução, transformando uma ordem curta ("resolve isso aí, deixa perfeito") numa ficha de 6 campos que dá para executar e conferir. O problema que ele resolve não é falta de capacidade de execução — é coordenação: critério de aceite difuso, frentes paralelas disputando o mesmo recurso, escopo crescendo durante a validação e ordem sem prioridade nem condição de parada.

A ficha é curta de propósito. Ela custa minutos antes e economiza o retrabalho de descobrir no fim que "pronto" significava coisas diferentes para quem pediu, quem fez e quem conferiu. E ela tem limite declarado: não se aplica a pergunta simples nem a tarefa única reversível — portão em tudo vira burocracia, e burocracia é abandonada.

## Como preencher, campo a campo

Copie o bloco abaixo para cada tarefa que disparar o portão: delegação, escrita externa, múltiplas frentes, critério vago ou escopo novo durante validação.

```markdown
# Ficha de especificação — <TAREFA> — <DATA>

1. Resultado: <o que existe no fim, em uma frase conferível>
2. Fora do escopo: <o que esta tarefa NÃO faz>
3. Pronto quando: <critério mensurável, item a item>
4. Ordem: <sequência; mesmo recurso = sequencial, nunca paralelo>
5. Limite: <custo, tempo, tentativas, o que não pode ser tocado>
6. Se bloquear: <parada declarada, sem retry nem rota alternativa improvisada>

Risco: <baixo | médio | alto>
Riscos relevantes:
- <falha> — causa: <...>; prevenção: <...>; detecção: <...>; plano A: <...>; plano B: <...>; parada: <...>

Fechamento:
- Implementador: <papel/agente>
- Verificador (papel diferente): <papel/agente>
- Relatório contra "pronto quando": <confirmado / divergente / não verificável, item a item>
- Ciclos de revisão usados: <nº, até o limite prévio>
```

- **Resultado**: o que existe no fim, dito de um jeito conferível. Se não dá para imaginar como conferir, o resultado ainda está vago e a ficha não está pronta.
- **Fora do escopo**: o que a tarefa não faz, escrito antes. Escopo novo que surgir durante a validação entra na fila; exceção só consciente e declarada nesta ficha, nunca absorvida em silêncio.
- **Pronto quando**: critério mensurável, item a item. É contra este campo que o fechamento classifica confirmado, divergente ou não verificável. "Perfeito" sem itens é o critério vago que dispara o portão — não pode ser a resposta dele.
- **Ordem**: a sequência de execução. Mesmo recurso (repositório, conta, arquivo, provedor) é sempre sequencial: frentes paralelas no mesmo recurso movem o estado uma da outra e invalidam a verificação.
- **Limite**: custo, tempo, tentativas e fronteiras permanentes. Risco alto (dinheiro, publicação, exclusão, credenciais, dado pessoal) exige análise completa e verificador antes do passo irreversível, qualquer que seja o limite combinado.
- **Se bloquear**: a parada combinada antes de bloquear. Aprovação negada, limite de taxa (429), bloqueio de acesso (403) e login são parada declarada: reporta-se o estado exato e para-se aquele item. Retry em loop e rota alternativa para contornar o bloqueio são violações, não iniciativa.
- **Risco**: baixo executa direto; médio lista de 3 a 5 riscos; alto faz análise completa com verificador. Cada risco relevante carrega falha, causa, prevenção, detecção, plano A, plano B e parada — os sete, porque risco sem detecção é surpresa e risco sem parada é aposta.
- **Fechamento**: quem implementou, quem verificou (papel diferente — quem faz não verifica) e o relatório item a item contra o "pronto quando". O loop de revisão tem limite prévio (padrão: até 3 ciclos); atingido o critério ou o limite, entrega-se com o estado declarado, sem revisar para sempre nem declarar pronto o que não foi conferido.

## O mecanismo por trás da ficha (técnico)

Três travas mecânicas fazem a ficha funcionar além do papel. **Sequência no mesmo recurso** elimina a classe de erro em que duas frentes se invalidam. **Separação implementador/verificador** elimina a classe em que quem fez lê o próprio trabalho com os olhos da intenção, não do resultado — a verificação é leitura de volta na fonte, não releitura do relatório. **Baseline congelado** protege medição em andamento: não se troca a linha de base no meio sem registrar motivo e efeito, senão qualquer resultado pode ser maquiado trocando o ponto de comparação. A ficha é preenchida pelo coordenador a partir do contexto disponível; ela não é um questionário para o usuário responder tudo de novo — o usuário corrige o que estiver errado.

## Limites, com caso concreto

- A ficha custa uma ficha por tarefa que dispara o portão. Se, na janela de medição, ela não reduzir retrabalho, bloqueios e perguntas tardias, a decisão é simplificar ou aposentar: a skill tem data de revisão, não é dogma.
- Caso concreto de mau uso: aplicar a ficha a "que horas são?" ou a uma leitura simples. O portão existe para delegação, escrita externa, múltiplas frentes e critério vago; fora disso, ele só atrasa e treina todo mundo a ignorá-lo quando importa.
- Ficha não substitui aprovação onde ela é exigida. Especificar bem uma publicação não autoriza publicar: a aprovação do conteúdo exato continua sendo do dono.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
# Ficha de especificação — publicar o artigo de atualização — 2026-01-15

1. Resultado: artigo publicado na plataforma X, com link conferido por leitura de volta.
2. Fora do escopo: responder comentários comerciais; publicar em outra plataforma; gastar com impulsionamento.
3. Pronto quando: (a) texto aprovado pelo dono na versão exata; (b) publicação feita pela rota oficial; (c) link relido e registrado; (d) nenhum dado pessoal no texto.
4. Ordem: aprovar texto → publicar → reler de volta → registrar link. Uma plataforma por vez.
5. Limite: gasto zero; uma tentativa de publicação; sem alterar texto após aprovação sem nova aprovação.
6. Se bloquear: plataforma recusar ou pedir verificação — parar, registrar o estado exato e reportar; sem tentar rota alternativa.

Risco: médio
Riscos relevantes:
- Publicar versão diferente da aprovada — causa: arquivo editado depois da aprovação; prevenção: registrar a versão aprovada; detecção: leitura de volta comparando título e abertura; plano A: corrigir na plataforma se ela permitir edição; plano B: despublicar e republicar com nova aprovação; parada: qualquer divergência de conteúdo.
- Dado pessoal escapar no texto do artigo — causa: exemplo tirado da ficha real do dono em vez de exemplo fictício; prevenção: varredura de nome, local, código e biografia antes de aprovar; detecção: leitura do verificador independente contra o item (d); plano A: corrigir o texto e pedir nova aprovação antes de publicar; plano B: se já publicado, editar ou despublicar no mesmo ciclo e registrar; parada: qualquer traço pessoal encontrado.
- Link publicado quebrado ou apontando para o artigo errado — causa: link copiado de rascunho ou de publicação anterior; prevenção: copiar o link da página publicada, nunca de memória; detecção: leitura de volta abrindo o link registrado; plano A: corrigir o registro com o link certo; plano B: se o artigo não estiver no ar, tratar como não publicado e reportar; parada: link que não abre o artigo aprovado.

Fechamento:
- Implementador: agente executor
- Verificador (papel diferente): verificador independente
- Relatório contra "pronto quando": (a) confirmado; (b) confirmado; (c) confirmado com link; (d) confirmado
- Ciclos de revisão usados: 1 de até 3
```

## Regras desta ficha

- **Critério vago não passa pelo portão** — ele é o motivo do portão existir.
- **Bloqueio é parada declarada**, com estado exato registrado; nunca contorno silencioso.
- **Quem faz não verifica.** Fechamento sem verificador diferente está incompleto.
- **Evidência de conclusão:** relatório contra o "pronto quando", item a item, com a leitura de volta na fonte citada. Item sem evidência é "não verificável", nunca "confirmado".
- **Limite de revisão prévio.** Atingiu o critério ou o limite de ciclos, entrega com estado declarado.
