# Metodologia de análise — Organização dos salvos do Instagram

## Para que serve, em linguagem simples

Este arquivo diz **como medir se a organização dos salvos está completa e útil** — e como decidir, com número observado, se vale coletar o restante, ajustar coleções ou revisar os ambíguos. O projeto conta os salvos, classifica o que a API oficial retorna em coleções temáticas sem remover nada dos salvos e declara o restante inacessível. Sem medição, "organizei" pode significar qualquer coisa entre 40% e 100% dos posts.

A regra de ouro: **toda contagem com denominador, fonte e data, e as parcelas somando o total**. Número que não fecha a conta não entra na análise — volta para conferência. E nenhuma métrica daqui afirma que a API alcança todos os salvos: o restante é medido e declarado, não estimado para fechar bonito.

## O que se mede: as quatro quantidades

### 1. Cobertura — retornados, classificados e restante

**Definição:** total de salvos contado, quantos a API retornou, quantos foram classificados em coleções temáticas, quantos ficaram em "revisar" e quantos são inacessíveis pela API. As contas que precisam fechar: coleções temáticas somam os classificados; classificados mais "revisar" igualam os retornados; retornados mais inacessíveis igualam o total contado. Se uma não fecha, há vazamento no registro e a análise para até fechar.

### 2. Qualidade da classificação — ambíguo e erro

**Definição:** tamanho da coleção "revisar" sobre os retornados e, numa amostragem declarada relida pela pessoa, quantos posts estão na coleção errada. "Revisar" grande indica taxonomia fraca ou critério vago; "revisar" zero com amostragem mostrando erro indica chute disfarçado de certeza — o segundo é pior.

### 3. Utilidade — a coleção é encontrada e usada

**Definição:** buscas ou aberturas por coleção quando observável, posts recuperados para uso real e coleções nunca abertas. Coleção temática que ninguém abre pode ser tema morto ou nome ruim; distinguir os dois é conversa com a pessoa, não decisão automática de apagar — nada é removido sem ordem expressa.

### 4. Custo e falhas do processo

**Definição:** tempo e token da coleta e classificação, posts que sumiram por terem sido apagados pelos autores, divergências entre registro e leitura de volta. Falha conta: post removido dos salvos sem ordem, classificação afirmada sem leitura de volta e restante escondido do relatório entram com causa, mesmo num ciclo bom.

## Como decidir o ajuste com esses números

- **Restante inacessível grande:** decidir com a pessoa se a coleta via navegador logado vale o esforço dela, com o número na mesa — esforço de login é dela, a decisão também.
- **"Revisar" crescendo:** critério de tema vago ou tema novo emergindo dos ambíguos; revisar a taxonomia a partir dos posts reais de "revisar", não inventar coleção no abstrato.
- **Erro de classificação na amostragem:** apertar critério e reclassificar o afetado; erro concentrado entre duas coleções indica fronteira mal desenhada entre elas.
- **Coleção nunca aberta:** renomear, fundir ou aposentar só com decisão da pessoa; o dado propõe, ela dispõe — e nada sai dos salvos nesse processo sem ordem expressa.

Limiares ("revisar acima de X% pede revisão de taxonomia") são escolha de quem opera, registrada antes do ciclo. Limiar inventado depois é justificativa, não critério.

## Exemplo preenchido (fictício)

Conta e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Ciclo fictício:** conta fictícia de receitas e jardinagem, classificação completa do que a API retornou.

**Cobertura:** total contado 512 salvos; API retornou 430; inacessíveis 82 (430+82=512). Classificados em 8 coleções temáticas: 398; em "revisar": 32 (398+32=430). Cobertura classificada: 398 de 512 do total, cerca de 78% — declarado assim, com denominador, nunca como "quase tudo".

**Qualidade:** "revisar" é 32 de 430 retornados, cerca de 7%. Amostragem declarada de 40 posts relidos pela pessoa: 2 na coleção errada, ambos na fronteira entre duas coleções de culinária — fronteira nomeada para ajuste de critério.

**Utilidade:** em 30 dias, 6 das 8 coleções foram abertas; 2 nunca abertas, propostas para conversa de renomear ou fundir, sem remoção automática.

**Custo e falhas:** coleta e classificação com custo registrado; 3 posts sumiram entre a contagem e a leitura de volta por terem sido apagados pelos autores, registrados como perda da fonte, não erro de classificação; nenhum post removido dos salvos.

**Decisão registrada do exemplo:** ajustar o critério da fronteira entre as duas coleções de culinária e reclassificar os 32 de "revisar" com o critério novo; apresentar o restante de 82 para a pessoa decidir sobre a coleta logada; remedir no próximo ciclo.

## Registro histórico (rotulado)

A operação original tem registro histórico próprio (contagem de salvos, coleções planejadas e restante inacessível no ambiente do autor). Números da época são registro histórico de uma conta específica, não cobertura esperada para outra conta — a API alcança frações diferentes conforme a conta e o momento. Por isso não são copiados para cá como meta: quem instala conta o próprio total, mede os próprios retornados e declara o próprio restante.

## Limites desta metodologia

- **Cobertura medida é a da data da contagem.** Salvo novo, post apagado e mudança da API movem todos os números; análise velha apresentada como atual é defeito.
- **Amostragem de qualidade é declarada como amostragem**, com tamanho e método; erro zero em 40 relidos não prova erro zero nos 398.
- **O que não foi registrado não entra.** A qualidade da análise é a qualidade das contagens que a alimentam.
