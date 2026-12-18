# Limitações — Organização dos salvos do Instagram

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que a organização dos posts salvos em coleções temáticas **não** consegue fazer, mesmo com taxonomia bem definida e leitura de volta. Ele serve para você não confundir "coleções criadas" com "todos os salvos organizados": a API oficial alcança uma parte dos salvos, e a distância entre o total e o alcançado é o limite central deste projeto — declarado, nunca maquiado.

## O que este projeto não promete

Não promete organizar 100% dos salvos pela API, nem que post salvo hoje continua existindo amanhã. A API pode não retornar todos os salvos; o restante depende de acesso logado pelo dono e pode mudar se posts forem apagados pelos autores. O método garante contagem honesta, classificação com critério escrito e nada removido sem ordem expressa.

## Limite 1 — A API retorna menos do que o total de salvos

**Caso concreto (fictício):** sua conta tem 412 posts salvos. A API oficial retorna 350. Se o relatório disser "organização concluída: 350 itens classificados" sem mencionar os 62 que faltam, você acredita que terminou — e 62 posts continuam fora das coleções, invisíveis justamente por terem sido esquecidos pelo relatório.

**Por que acontece:** a API oficial expõe uma janela dos salvos, não necessariamente todos, e o limite não é negociável pelo método. Fingir conclusão é escolha do relatório, não da API.

**Mitigação e rede de segurança:** a coleta registra quantos vieram e quantos faltam, e o relatório declara o restante inacessível com o caminho para concluir: acesso logado pelo dono, no navegador dele. As contas fecham em voz alta: coleções temáticas somam os classificados; classificados mais "revisar" somam os retornados pela API; retornados mais inacessíveis somam o total. Se a soma não fecha, o relatório está errado, não a aritmética.

## Limite 2 — Post ambíguo não tem coleção certa esperando

**Caso concreto (fictício):** um post mostra uma cozinha reformada com prateleiras de temperos e uma receita na legenda. É "casa", "culinária" ou "organização"? Qualquer resposta é defensável, e classificar por chute espalha posts parecidos em coleções diferentes, até a busca dentro das coleções deixar de funcionar.

**Por que acontece:** taxonomia é um recorte seu sobre conteúdo que foi feito sem pensar nas suas coleções. Ambiguidade é propriedade do post, não defeito de quem classifica.

**Mitigação e rede de segurança:** critério de cada coleção é escrito antes de mover qualquer item, e post ambíguo vai para a coleção **"revisar"**, não para chute — salvo se você preferir decidir caso a caso, o que a entrevista de adaptação pergunta. "Revisar" grande demais é sinal de taxonomia ruim, e o ajuste é na taxonomia, com critério novo declarado, não em chute mais rápido.

## Limite 3 — Nada é removido, então salvos continuam cheios

**Caso concreto (fictício):** depois da organização, as coleções estão arrumadas, mas a aba de salvos continua com os mesmos 412 posts, porque o método adiciona às coleções sem remover dos salvos. Quem esperava "limpar os salvos" acha que nada aconteceu.

**Por que acontece:** remover é destrutivo e irreversível na prática: post removido dos salvos pode não ser reencontrado. O padrão do método é preservar; limpeza é decisão separada, com ordem expressa.

**Mitigação e rede de segurança:** a entrevista pergunta se pode remover depois de classificar ou nunca remover, e o padrão é nunca. Se um dia você ordenar a remoção, ela acontece só sobre o que já está classificado e conferido por leitura de volta, nunca sobre o restante inacessível que ninguém viu.

## Limite 4 — Post apagado pelo autor some da coleção sem avisar

**Caso concreto (fictício):** um post de referência que você salvou é apagado pelo autor meses depois. A coleção que tinha 74 itens passa a ter 73, e a contagem registrada no relatório antigo não bate mais com a leitura nova. Sem contexto, parece erro da organização; é o conteúdo que deixou de existir.

**Por que acontece:** salvo é referência ao post de outra pessoa, não cópia sua. O autor pode apagar, arquivar ou tornar a conta privada a qualquer momento.

**Mitigação e rede de segurança:** cada conferência é datada, e divergência de contagem entre conferências é registrada com a data, sem reescrever o relatório antigo. Coleção é organização de referências vivas, não arquivo permanente; o que precisa ser permanente deve ser guardado por outro caminho, fora deste projeto.

## Limite 5 — Login é do dono, e isso limita a automação

**Caso concreto (fictício):** para alcançar o restante que a API não retorna, é preciso acesso logado. A automação não pode simplesmente "entrar na sua conta" com senha guardada em arquivo: credencial em registro é risco e, em muitas plataformas, violação dos termos de uso.

**Por que acontece:** conta pessoal é identidade, não recurso do método. Senha registrada vaza, sessão automatizada dispara bloqueio e a conta que você quer organizar é a que fica em risco.

**Mitigação e rede de segurança:** login é do dono, pelo cofre de senhas do ambiente ou digitado por ele mesmo; credencial nunca em registro. O trecho que depende de acesso logado é declarado como etapa sua, com o tamanho do restante conhecido — você decide se e quando faz, sabendo exatamente quantos itens faltam.

## Limite 6 — Taxonomia boa hoje envelhece com o seu interesse

**Caso concreto (fictício):** as coleções foram desenhadas para os temas de um ano atrás. Você passou a salvar outro tipo de post, que não cabe em nenhuma coleção e infla o "revisar" até ele virar a maior coleção da conta. A organização continua "correta" e deixou de ser útil.

**Por que acontece:** interesse muda mais rápido que estrutura. Coleção é fotografia do que você salvava quando a taxonomia foi escrita.

**Mitigação e rede de segurança:** quantas coleções e quais temas fazem sentido é pergunta da entrevista, refeita quando o "revisar" crescer sem explicação. Criar coleção nova ou fundir duas é ajuste declarado, com reclassificação conferida por leitura de volta — não remendo silencioso post a post.

## Como usar estes limites na prática

1. **Ao ler o relatório:** confira as três somas — coleções, classificados mais revisar, retornados mais inacessíveis. Relatório sem o restante declarado está incompleto.
2. **Ao ver "revisar" crescer:** o problema provavelmente é taxonomia, não preguiça de classificar. Ajuste o critério antes de forçar os posts.
3. **Antes de remover qualquer coisa:** só com ordem expressa, só sobre o classificado e conferido. O padrão é preservar.

## Resumo em uma frase

O método garante classificação com critério, contagem que fecha e nada removido sem ordem expressa; ele não alcança pela API o que a API não retorna, não adivinha coleção de post ambíguo e não arquiva post de terceiros para sempre.
