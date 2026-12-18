# Workflow — Organização dos salvos do Instagram

## Para que serve este arquivo, em linguagem simples

Este arquivo é o **roteiro de execução** da organização dos posts salvos do Instagram: o agente conta quantos salvos existem, define coleções temáticas com critério escrito, classifica o que a API oficial retorna, adiciona cada post à coleção certa sem remover nada dos salvos e declara exatamente o que a API não alcançou — com o caminho para concluir o restante. É a diferença entre "organizei tudo" dito no chute e uma organização com conta fechando: classificados, ambíguos aguardando decisão e inacessíveis nomeados.

A regra completa, com a entrevista de adaptação, está em [`SKILL.md`](SKILL.md). Aqui está a sequência: o que cada etapa recebe, o que ela entrega e onde ela para. O defeito clássico deste trabalho é a API retornar só parte dos salvos e o relatório fingir cem por cento; este roteiro existe para esse fingimento não acontecer.

## Antes de começar: o que precisa existir

- **Taxonomia de coleções definida na entrevista de adaptação:** quantas coleções, quais temas fazem sentido para a pessoa e o critério escrito de cada uma, incluindo a coleção "revisar" para ambíguos — ou a decisão de decidir ambíguo caso a caso.
- **Regra de remoção registrada:** pode remover dos salvos depois de classificar ou nunca remover. Sem decisão expressa contrária, a regra é nunca remover: classificar adiciona à coleção, não apaga a origem.
- **Conta identificada e rota de acesso:** conta pessoal ou de marca; coleta pela API oficial primeiro e, para o que ela não alcançar, acesso logado feito pelo dono — login é dele, pelo cofre ou digitado por ele, nunca credencial em registro.
- **Destino do registro** da organização, no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com contagens por coleção e data de conferência.

Sem critério escrito por coleção, classificação vira gosto do momento — e post ambíguo entra em qualquer lugar, menos no lugar certo.

## Fluxo passo a passo

### Etapa 1 — Contar os salvos e definir a taxonomia

**Entrada:** respostas da entrevista e acesso de leitura à conta. **Ação:** contar o total de posts salvos e registrar esse número como linha de base; definir as coleções temáticas com critério escrito de entrada para cada uma e o destino do ambíguo. **Saída:** total de salvos registrado e taxonomia escrita antes de mover qualquer item. **Portão:** sem total contado na fonte, nenhuma porcentagem de conclusão pode ser afirmada depois — denominador inventado produz relatório bonito e falso.

### Etapa 2 — Coletar pela API oficial e registrar o alcance

**Entrada:** conta e rota oficial de coleta. **Ação:** coletar o que a API retorna e registrar quantos itens vieram e quantos faltam em relação ao total da etapa 1. **Saída:** conjunto coletado com contagem declarada e restante calculado. **Portão:** a API pode não retornar todos os salvos — limite conhecido deste trabalho, declarado no registro desde a coleta, não descoberto no relatório final como desculpa. Item que a API não retornou não é item inexistente nem item organizado.

### Etapa 3 — Classificar por tema, com critério escrito

**Entrada:** itens coletados e taxonomia da etapa 1. **Ação:** classificar cada post pela coleção cujo critério ele atende, registrando o motivo quando a decisão não for óbvia. Post ambíguo — que atende a dois critérios ou a nenhum com clareza — vai para a coleção "revisar" com o motivo, para a pessoa decidir, ou aguarda decisão caso a caso, conforme o combinado. **Saída:** classificação completa do conjunto coletado, com ambíguos separados e nomeados. **Reprova se:** ambíguo entrar em coleção temática no chute para a conta fechar mais bonita; chute classificado é erro escondido dentro da coleção certa.

### Etapa 4 — Adicionar às coleções sem remover dos salvos

**Entrada:** classificação da etapa 3. **Ação:** adicionar cada post à sua coleção, mantendo todos nos salvos. **Saída:** coleções criadas ou atualizadas na conta, com os itens dentro. **Portão:** nada é removido dos salvos sem ordem expressa da pessoa, registrada. Remoção é ação destrutiva sobre a curadoria dela — anos de posts guardados — e nunca é efeito colateral de organizar. Se a pessoa decidir remover depois de classificar, a remoção é etapa separada, com confirmação sobre o conjunto exato.

### Etapa 5 — Conferir por leitura de volta e fechar a conta

**Entrada:** coleções atualizadas. **Ação:** reler a contagem de cada coleção na conta e fechar a aritmética do relatório: a soma das coleções temáticas é o total classificado; classificados mais "revisar" é o total retornado pela API; retornados mais inacessíveis é o total de salvos da etapa 1. **Saída:** contagens conferidas e conta exibida no registro. **Reprova se:** qualquer soma não fechar e o relatório sair assim mesmo, ou a conferência ser feita sobre a lista de intenção em vez de reler o que ficou gravado na conta.

### Etapa 6 — Declarar o restante inacessível e o caminho para concluir

**Entrada:** conta fechada da etapa 5. **Ação:** declarar quantos salvos a API não retornou, que eles continuam não organizados e qual é o caminho para concluir — coleta com acesso logado pelo dono, em sessão dele, sem credencial compartilhada com o agente. **Saída:** relatório final honesto: organizado, aguardando decisão e pendente, cada um com número. **Portão:** nunca anunciar organização completa com restante inacessível escondido; conclusão parcial declarada vale mais que totalidade fingida, porque a pessoa sabe exatamente o que falta e como terminar.

## Portões de aprovação (resumo)

- Nada é removido dos salvos sem ordem expressa da pessoa, registrada e sobre o conjunto exato.
- Login é do dono, pelo cofre ou digitado por ele; credencial nunca entra em registro, arquivo ou conversa.
- Post ambíguo não se classifica no chute: vai para "revisar" com motivo ou aguarda decisão.
- Relatório só afirma o que a conta fecha: classificados, revisar e inacessíveis somando o total contado.

## Exemplo preenchido (fictício)

Contagens, temas e posts abaixo são inventados para mostrar o roteiro inteiro, com as contas fechando; não são dados de nenhuma conta real.

**Etapa 1 — total e taxonomia.** Uma pessoa fictícia tem 286 posts salvos, contados na fonte, e define 4 coleções temáticas — receitas, treino em casa, fotografia e ideias de presente — mais a coleção "revisar" para ambíguos, cada uma com critério escrito. Regra dela, registrada: nunca remover dos salvos.

**Etapa 2 — coleta pela API.** A API oficial retorna 231 dos 286 salvos. O registro declara na hora: coletados 231, restantes 55 que a API não retornou. Nenhuma porcentagem de conclusão é anunciada ainda, porque a classificação nem começou.

**Etapa 3 — classificação com critério.** Os 231 coletados são classificados assim: receitas 58, treino em casa 44, fotografia 71, ideias de presente 39 e revisar 19. Um post fictício de bolo de cenoura com foto de treino na capa — ambíguo entre receitas e treino — vai para "revisar" com o motivo escrito, para a dona decidir, em vez de entrar numa coleção no chute.

**Etapas 4 e 5 — adicionar, reler e fechar a conta.** Cada post é adicionado à sua coleção, sem remover nenhum dos salvos. A leitura de volta confere as contagens na conta e a aritmética fecha: as coleções temáticas somam 58 + 44 + 71 + 39 = 212 classificados; 212 + 19 em "revisar" = 231 retornados pela API; 231 + 55 inacessíveis = 286, o total contado na etapa 1.

**Etapa 6 — restante declarado.** O relatório final diz, com números: 212 organizados em coleções temáticas, 19 aguardando decisão em "revisar" e 55 pendentes que a API não retornou, com o caminho para concluir — coleta com acesso logado pela própria dona, em sessão dela. Zero item removido dos salvos.

**Resultado do exemplo:** coleções criadas e conferidas por leitura de volta, ambíguos esperando decisão com motivo, restante inacessível declarado com caminho de conclusão e nenhuma conclusão total fingida.

## Limites, com caso concreto

- **A API pode não retornar todos os salvos.** Caso concreto: dos 286 do exemplo, 55 não vieram pela API; sem a declaração do restante, a pessoa acreditaria ter organizado tudo e nunca procuraria os 55 que faltam.
- **Post salvo pode sumir na origem.** Autor que apaga ou arquiva o post faz o item deixar de existir entre a coleta e a conferência; a divergência de contagem é registrada com data, não maquiada para a conta fechar.
- **Critério escrito não elimina ambiguidade.** Post que mistura dois temas de verdade continua ambíguo; a coleção "revisar" existe porque decisão da pessoa vale mais que chute do agente.
- **Coleção organiza, não resume.** Agrupar por tema não extrai o conteúdo dos posts nem garante que a pessoa volte a eles; retenção de conhecimento é outro trabalho, com outro método.

Limites completos, com mitigação de cada um, em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns neste roteiro

- **Relatório fingindo cem por cento** com a API tendo retornado só parte dos salvos.
- **Classificar ambíguo no chute** para a coleção temática fechar com número redondo.
- **Remover dos salvos como efeito colateral** de organizar, sem ordem expressa.
- **Contar conclusão sem denominador:** porcentagem sem total contado na fonte antes de começar.
- **Conferir pela lista de intenção** em vez de reler as coleções gravadas na conta.
- **Pedir a senha da conta** para "agilizar" a coleta do restante, em vez de acesso logado pelo dono.

## Critério de pronto e evidência

A organização está pronta — no alcance declarado — quando: o total de salvos foi contado na fonte antes de classificar; a taxonomia tem critério escrito por coleção e destino para ambíguo; a coleta declara quantos a API retornou e quantos faltam; cada item coletado está numa coleção temática ou em "revisar" com motivo; nenhum item foi removido dos salvos sem ordem expressa; a leitura de volta confere as contagens e a conta fecha — temáticas mais revisar igual a retornados, retornados mais inacessíveis igual ao total; e o relatório declara o restante com o caminho para concluir. A evidência é o registro com as contagens por coleção e a aritmética exibida.

## Privacidade

Posts salvos revelam gosto, interesse e momento de vida da pessoa: a lista, as coleções e as contagens ficam no ambiente dela, e neste projeto público só entra o método, com contagens e temas fictícios declarados. Credencial da conta nunca entra em registro, arquivo ou conversa. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
