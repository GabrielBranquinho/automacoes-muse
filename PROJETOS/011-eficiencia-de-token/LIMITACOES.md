# Limitações — Eficiência de token e validação

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que o método de responder enxuto e validar antes de declarar pronto **não** faz, mesmo com regra permanente gravada e medição antes/depois. Ele serve para você não confundir "resposta mais curta" com "resposta melhor", nem "medição por palavras" com "economia exata de tokens", e para reconhecer as armadilhas clássicas: enxutar o essencial, comparar janelas incomparáveis e inventar número que a plataforma não mostra.

## O que este projeto não promete

O método promete disciplina de tamanho pareada com retrabalho: resposta enxuta por padrão, skill só em tarefa média/grande, código só com prova de resultado e medição honesta por proxy declarado quando o token exato não é visível. Ele não promete uma porcentagem de economia, não mede o que a plataforma não expõe e nunca coloca economia acima de qualidade, segurança ou correção. Se a economia atrapalhar qualquer um dos três, qualidade vence e o trade-off é declarado em uma linha.

## Limite 1 — Sem contador visível, não existe "economia de X tokens"

**Caso concreto (fictício):** uma pessoa que usa o agente para organizar a agenda de uma clínica fictícia percebe respostas mais curtas e registra no relatório: "economizamos 40 mil tokens no mês". A plataforma dela não mostra consumo por conversa. O número nasceu da sensação de respostas menores, não de um contador — e quem lê o relatório passa a decidir orçamento sobre um número inventado.

**Por que acontece:** token é a unidade interna de leitura e escrita do agente; nem toda plataforma expõe esse consumo ao usuário. Tamanho de resposta é observável, token exato nem sempre. Preencher o buraco com estimativa apresentada como medição é a falha que o método existe para impedir.

**Mitigação e rede de segurança:** mede-se por proxy declarado — palavras por resposta, correções pedidas, bytes de contexto — com método e unidade escritos no registro. A frase honesta é "média caiu de 640 para 470 palavras, com correções de 8 para 5 na janela", nunca um total de tokens que ninguém contou. Se a plataforma passar a expor o consumo, a unidade muda e a linha de base recomeça, registrada como troca de unidade.

## Limite 2 — Resposta curta que gera correção custa mais que a completa

**Caso concreto (fictício):** para "economizar", o agente resume um relatório fictício de estoque cortando justamente a tabela de divergências. A resposta ficou com metade do tamanho — e gerou três rodadas de correção: "cadê os itens divergentes?", "e os valores?", "refaz com a tabela". Somando as quatro respostas, gastou-se mais do que a versão completa de primeira, além do tempo de quem pediu.

**Por que acontece:** tamanho sozinho é métrica fácil de otimizar do jeito errado. Cortar o essencial encurta a resposta e transfere o custo para o retrabalho, que é mais caro porque inclui leitura, nova escrita e espera.

**Mitigação e rede de segurança:** tamanho anda sempre pareado com retrabalho na medição. Eficiência real derruba os dois, ou derruba o tamanho sem subir as correções. Se a janela mostrar correções subindo, a decisão correta é afrouxar a regra e registrar — nunca apertar mais para o número de tamanho melhorar. Tarefas declaradas "nunca enxutadas" na configuração ficam fora do corte mesmo custando mais.

## Limite 3 — Janela incomparável invalida a conclusão

**Caso concreto (fictício):** na primeira semana de medição, a pessoa fictícia só fez perguntas simples — respostas curtas, zero correção. Na segunda, pediu documentos longos e código. Comparando as médias, conclui que "a regra piorou tudo" e desliga a regra permanente. A comparação, porém, mediu o tipo de tarefa, não a regra.

**Por que acontece:** tamanho e correção dependem fortemente do tipo de pedido. Janela sem declarar o que entrou nela mistura pergunta simples com tarefa média/grande e produz conclusão sobre a mistura, não sobre o método.

**Mitigação e rede de segurança:** cada janela declara o tipo de tarefa que entrou, e pergunta simples fica fora da medição — ela nem carrega a skill. Linha de base e janela atual usam o mesmo critério de entrada e a mesma unidade; primeira janela sem base comparável é declarada como linha de base, sem fingir comparação. Média que esconde uma resposta gigante e legítima ganha observação registrada, em vez de deixar a média falar sozinha.

## Limite 4 — A skill lida em tarefa pequena é o desperdício que ela evita

**Caso concreto (fictício):** alguém pergunta "que dia cai o vencimento da fatura fictícia?" e o agente, zeloso, carrega a skill inteira de eficiência antes de responder uma frase. O custo de ler as regras superou em muito o custo da resposta — a ferramenta de economia virou o gasto.

**Por que acontece:** toda skill carregada consome contexto. O custo só se paga quando a tarefa é grande o bastante para as regras de validação evitarem retrabalho maior que esse custo. Abaixo disso, a condicionalidade é a economia.

**Mitigação e rede de segurança:** duas camadas separadas. A regra permanente enxuta — responder enxuto, resultado primeiro, profundidade só quando a tarefa exige ou é pedida — vale sempre, sem leitura extra. Esta skill só entra em tarefa média/grande: múltiplas frentes, delegação, código, automação, documento longo. Classificar errado para cima também é desperdício, e o teste de aceitação confere pergunta simples respondida sem carregamento.

## Limite 5 — Código sem prova de resultado não é economia, é risco

**Caso concreto (fictício):** para fechar rápido, o agente entrega um script fictício de conferência de somas sem rodar. O script tinha um erro de arredondamento; o relatório final saiu com total errado e precisou ser refeito inteiro. A "economia" de não executar custou a entrega inteira.

**Por que acontece:** código não executado é hipótese, não resultado. Declarar pronto sem evidência transfere a descoberta do erro para depois da entrega, quando corrigir é mais caro e a confiança já foi gasta.

**Mitigação e rede de segurança:** código só entra na entrega provando resultado: rodar, mostrar saída ou código de saída (exit code) e comparar antes/depois. Código que não prova ganho é descartado e contado como descartado. "Pronto" exige evidência — leitura de volta, teste executado ou contagem conferida na fonte; sem evidência, declara-se "não verificado", mesmo que isso alongue a resposta.

## Limite 6 — Reler contexto inteiro a cada turno anula o enxuto

**Caso concreto (fictício):** as respostas ficaram curtas, mas a cada pedido novo o agente relê todos os arquivos do projeto fictício "para garantir". O gasto de leitura cresce em silêncio, a medição de tamanho de resposta comemora, e o consumo total — invisível para a pessoa — piora.

**Por que acontece:** o custo não está só no que o agente escreve; está também no que ele lê e repete. Medir só a saída esconde a entrada, e regra de resposta enxuta não corrige leitura desnecessária.

**Mitigação e rede de segurança:** não reler arquivo ou contexto já em memória sem necessidade; buscar só o trecho que falta. O registro de medição anota também acordadas de rotina e bytes de contexto quando forem o proxy relevante, para a leitura entrar na conta. Resultado primeiro e sem recontar o pedido cortam a repetição na saída; busca pontual corta a repetição na entrada.

## Como usar estes limites na prática

1. **Ao registrar medição:** escreva unidade, método e tipo de tarefa da janela. Sem isso, os limites 1 e 3 transformam número em enfeite.
2. **Ao encurtar uma resposta:** pergunte se o corte gera correção. Se gera, não é economia — é o limite 2.
3. **Ao classificar o pedido:** pergunta simples responde direto, sem skill. Carregar regra para economizar é o limite 4.
4. **Ao declarar pronto:** evidência ou "não verificado". Atalho aqui é o limite 5 cobrando depois, com juros.

## Resumo em uma frase

O método garante resposta enxuta pareada com retrabalho, validação antes do "pronto" e medição honesta por proxy declarado; ele não promete porcentagem de economia, não inventa token que a plataforma não mostra e nunca economiza cortando qualidade, segurança ou correção.
