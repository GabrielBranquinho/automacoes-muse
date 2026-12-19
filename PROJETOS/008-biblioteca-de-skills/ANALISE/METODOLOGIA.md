# Metodologia de análise — Biblioteca e inventário de skills, ferramentas e plugins

## Para que serve, em linguagem simples

Este arquivo diz **como medir se a biblioteca está servindo** — e como decidir, com número observado, quais skills elevar, aposentar ou criar. A biblioteca publica arquivos individuais baixáveis e autossuficientes, sanitizados, com catálogo único. Sem medição, ela cresce por acúmulo: skill rasa ao lado de skill forte, catálogo divergindo das pastas, e ninguém sabe quais arquivos realmente passam no padrão completo.

A regra de ouro: **número só medido, com fonte e data, arquivo por arquivo**. Contagem de skills sem leitura de cada uma é inventário de nomes, não análise. E nenhuma métrica daqui promete que baixar a skill instala conector ou concede permissão no ambiente de quem baixou.

## O que se mede: as quatro quantidades

### 1. Padrão completo — quantas skills passam em todos os itens

**Definição:** por skill, conferência item a item do padrão: linguagem fácil e técnica, entrevista coberta por configuração com placeholders, passo a passo, portões, exemplo preenchido fictício sem placeholder, limites com caso concreto, critério de pronto com evidência, erros comuns e privacidade. Skill que falha num item é contada como abaixo do padrão naquele item nomeado — não como "quase pronta" genérica.

**Leitura do dado:** falha concentrada no mesmo item em várias skills (por exemplo, exemplo preenchido ausente nas mais antigas) indica lote de elevação daquele item, não reescrita aleatória arquivo a arquivo.

### 2. Coerência do conjunto — catálogo, pastas e status

**Definição:** linhas do catálogo contra pastas existentes, total declarado somando as parcelas, status (em uso, experimental, aposentada) coerente com o uso real e links abrindo o arquivo certo. Divergência entre catálogo e pasta é defeito contado, com as duas versões registradas.

### 3. Sanitização — o que a varredura encontra

**Definição:** varredura ampliada por arquivo publicado: nome, local, código, formação, instituições, funções, restrições, plataformas pessoais e credencial. Achado é falha grave contada com arquivo e trecho, corrigida e reverificada — nunca média diluída no conjunto. Varredura que procura só nome é declarada insuficiente, porque biografia identifica sem nome.

### 4. Uso e custo — quais skills trabalham e quanto custa manter

**Definição:** skills acionadas no período, correções que cada uma precisou depois de usada, tempo e token de elevação por arquivo. Skill nunca usada e abaixo do padrão é candidata a aposentar declarada, não a elevar por completismo; skill muito usada e abaixo do padrão é prioridade de elevação.

## Como decidir o ajuste com esses números

- **Falha concentrada num item:** lote de elevação só daquele item nas skills afetadas, com verificador independente depois — quem eleva não declara o próprio lote aprovado.
- **Catálogo divergindo das pastas:** corrigir no mesmo ciclo em que a divergência aparece; catálogo é a porta de entrada de quem baixa, divergência ali quebra a confiança no resto.
- **Skill forte sem exemplo ou configuração:** elevar os itens que faltam sem reescrever o método que já funciona; força do método não compensa arquivo que quem baixa não consegue adaptar.
- **Terceiro bloqueado por trava de segurança:** registrar a recusa e escrever equivalente próprio quando a necessidade for real; nunca instalar contornando a trava.

Limiares ("skill sem uso por X meses vira candidata a aposentar") são escolha de quem opera, registrada antes do período. Limiar inventado depois é justificativa, não critério.

## Exemplo preenchido (fictício)

Biblioteca e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Período fictício:** auditoria completa de uma biblioteca fictícia com 12 skills.

**Padrão completo:** 7 skills passam em todos os itens; 5 abaixo do padrão: 3 sem exemplo preenchido, 1 sem bloco de configuração cobrindo a entrevista e 1 sem seção de privacidade (3+1+1=5; 7+5=12). As 5 são justamente as mais antigas — falha concentrada por idade, não por tema.

**Coerência:** catálogo com 12 linhas batendo com 12 pastas; status 10 em uso e 2 experimentais (10+2=12); 1 link apontando para arquivo renomeado, corrigido e relido.

**Sanitização:** varredura ampliada limpa nas 12 depois de 1 achado inicial — um exemplo antigo reproduzia trajetória real com nome trocado; exemplo substituído por pessoa fictícia de outra área e reverificado. Achado contado como falha grave corrigida, não escondido na média.

**Uso e custo:** 9 skills acionadas no trimestre; das 5 abaixo do padrão, 4 estão entre as mais usadas — prioridade de elevação; 1 sem uso no período e abaixo do padrão vira candidata a aposentar declarada, aguardando decisão de quem mantém.

**Decisão registrada do exemplo:** lote de elevação das 4 usadas abaixo do padrão, item a item, com verificador independente; decisão sobre aposentar a quinta registrada como pendente de quem mantém, não executada em silêncio.

## Registro histórico (rotulado)

A biblioteca original tem registro histórico próprio (skills reais em uso no ambiente do autor, com elevações por lote e verificação independente registradas na fila do repositório). Contagens da época são registro histórico, não tamanho esperado para outra biblioteca — por isso não são copiadas para cá como meta. Quem mantém mede o próprio padrão, coerência, sanitização e uso arquivo por arquivo.

## Limites desta metodologia

- **Passar no padrão não prova uso bom.** Arquivo completo pode ser acionado errado; correção depois do uso é a métrica que fala disso.
- **Amostra de uso pequena não aposenta skill.** Pouco uso num trimestre pode ser sazonalidade do tema; declara-se e espera-se janela maior.
- **O que não foi lido não foi conferido.** Auditoria por amostragem é declarada como amostragem, com o que ficou fora nomeado — nunca "biblioteca perfeita" a partir de três arquivos lidos.

## Inventário (absorvido do antigo projeto 006 em 18/12/2026)

Este arquivo também cobre o inventário de skills, ferramentas e plugins: fontes configuradas (próprias, sistema, conectores, ferramentas), origem e permissão de edição por item (próprio editável, sistema somente leitura, cópia editável quando criada), refresh periódico com diferença (entrou/saiu/mudou, total batendo com a soma das origens), item removido marcado ou fora do catálogo — nunca fantasma — e a regra de que listar não autoriza instalar, conceder credencial ou ampliar permissão. Descrição é declaração do item, não prova de funcionamento.
