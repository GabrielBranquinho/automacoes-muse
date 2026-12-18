# Metodologia de análise — Inventário de skills, ferramentas e plugins

## Para que serve, em linguagem simples

Este arquivo diz **como medir se o inventário está servindo** — e como decidir, com número observado, se fontes, frequência de refresh ou organização precisam de ajuste. O inventário lista skills, ferramentas e plugins com origem, permissão e detalhe, e registra o que entrou, saiu ou mudou a cada ciclo. Sem medição, ninguém sabe se o catálogo está completo, se item fantasma continua sendo recomendado, nem se a busca encontra o que a pessoa procura.

A regra de ouro: **número só medido, com fonte e data**. E o limite de fundo: o inventário lista o que existe nas fontes consultadas; ferramenta externa pode sumir amanhã, e a análise mede a fidelidade do espelho, não a permanência do mundo.

## O que se mede: as quatro quantidades

### 1. Completude — catálogo contra fontes

**Definição:** itens no catálogo por origem, com a soma fechando no total, comparados à contagem de cada fonte no mesmo ciclo. Diferença entre catálogo e fonte é defeito nomeado: item na fonte e fora do catálogo é invisível para quem procura; item no catálogo e fora da fonte é fantasma.

**Armadilha:** contar o catálogo contra ele mesmo. Completude só existe contra a fonte relida no ciclo, nunca contra a memória do ciclo anterior.

### 2. Mudança entre ciclos — entrou, saiu, mudou

**Definição:** por refresh, itens novos, removidos e alterados (descrição, permissão, caminho), registrados como diferença. Mudança de permissão merece destaque próprio: item que virou somente leitura ou ganhou edição muda o que a pessoa pode fazer com ele.

**Leitura do dado:** churn alto numa fonte pode ser ecossistema vivo ou coleta instável capturando ruído; distingue-se olhando se os mesmos itens entram e saem repetidamente — vai-e-vem do mesmo item aponta coleta, não ecossistema.

### 3. Uso e encontro — a busca acha o que se procura

**Definição:** consultas feitas, quantas encontraram item útil e quantas voltaram vazias, com o termo buscado registrado sem dado pessoal. Busca vazia repetida pelo mesmo conceito indica descrição pobre ou ferramenta ausente de verdade — duas correções diferentes: melhorar a descrição ou avaliar criar/adotar a ferramenta, com inspeção se for de terceiros.

### 4. Custo e falhas do processo

**Definição:** tempo e token por refresh, edições que não gravaram no arquivo real, itens fantasma encontrados, resumos que prometeram além do declarado. Falha conta: edição perdida em item somente leitura sem aviso e fantasma recomendado entram no relatório com causa, mesmo num ciclo limpo no geral.

## Como decidir o ajuste com esses números

- **Fantasma recorrente:** o refresh não está removendo ou a fonte mantém resíduo; corrige-se a coleta, não se aceita catálogo com mortos.
- **Busca vazia concentrada num conceito:** primeiro conferir se a ferramenta existe com outro nome (descrição), depois se falta de verdade. Criar skill nova para o que já existe com nome ruim é retrabalho.
- **Churn de vai-e-vem:** estabilizar a coleta (mesma fonte, mesmo critério) antes de interpretar mudança como tendência.
- **Refresh caro para pouca mudança:** espaçar o ciclo ou coletar só a diferença, declarando a troca: catálogo mais velho contra custo menor.

Limiares ("busca vazia acima de X no mês pede revisão de descrições") são escolha de quem opera, registrada antes do período. Limiar inventado depois é justificativa, não critério.

## Exemplo preenchido (fictício)

Período e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Período fictício:** 30 dias, refresh diário, três fontes fictícias.

**Completude:** no fechamento, 42 itens: 14 próprios editáveis, 21 do sistema somente leitura e 7 cópias editáveis (14+21+7=42), batendo com a contagem relida das três fontes no mesmo ciclo. Nenhum fantasma, nenhum item de fonte fora do catálogo.

**Mudança:** no período, 5 itens entraram, 3 saíram marcados como removidos e 4 mudaram de descrição; nenhuma mudança de permissão. Saldo: começou com 40, terminou com 42 (40+5−3=42). Nenhum item entrou e saiu repetidamente.

**Uso e encontro:** 58 buscas registradas, 51 encontraram item útil e 7 voltaram vazias (51+7=58). Das 7 vazias, 5 eram o mesmo conceito com nomes diferentes; a ferramenta existia com descrição pobre, que foi reescrita — busca vazia virou correção de descrição, não skill nova.

**Custo e falhas:** refresh diário com custo registrado por ciclo; 1 edição em item somente leitura foi bloqueada com aviso claro em vez de fingir salvamento, registrada como conduta correta, não falha; nenhum fantasma recomendado.

**Decisão registrada do exemplo:** manter fontes e frequência; revisar descrições dos itens mais buscados sem encontro; remedir em 30 dias.

## Registro histórico (rotulado)

A operação original tem registro histórico próprio (página de inventário com atualização diária e detalhe completo no ambiente do autor). Contagens e horários da época são registro histórico, não tamanho esperado para outro ambiente — por isso não são copiados para cá como meta. Quem instala mede a própria completude, mudança, uso e custo a partir das próprias fontes.

## Limites desta metodologia

- **Catálogo completo não é catálogo usado.** Listar tudo não prova que as ferramentas certas são encontradas na hora da tarefa; é a métrica de encontro que fala disso.
- **Amostra pequena não sustenta tendência.** Poucas buscas ou poucos ciclos descrevem o período, não o futuro.
- **O que não foi registrado não entra.** A qualidade da análise é a qualidade do registro de cada ciclo.
