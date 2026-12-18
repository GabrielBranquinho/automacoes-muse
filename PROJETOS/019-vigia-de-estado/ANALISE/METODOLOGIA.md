# Metodologia de medição — Vigia de estado (o vidro no vértice do L)

## Para que serve este arquivo, em linguagem simples

Este arquivo diz **como medir se o vigia está funcionando bem** — e como decidir, com número observado, se o intervalo de observação e o cooldown (tempo mínimo entre despertares) estão certos. O vigia é o script local que observa os arquivos de estado de uma tela ou painel por assinatura hash e acorda o agente quando algo muda, sem a pessoa precisar mandar mensagem avisando.

Sem medição, o ajuste vira impressão: "parece rápido", "acorda demais". Com medição, cada decisão tem dado: latência típica e pior caso, quantos despertares foram vazios, quanto custou acordar e quantos gestos não acordaram ninguém. A regra de ouro deste arquivo: **número só medido**. Sem observação registrada, escreve-se "não medido" — nunca se completa com o valor plausível.

## O que se mede: as quatro quantidades

### 1. Latência — quanto o gesto esperou

**Definição:** horário em que a execução começou (a progressão saiu do zero) menos o horário do gesto da pessoa. Registra-se por ocorrência, no registro de cada despertar ([`../TEMPLATES/registro.md`](../TEMPLATES/registro.md)), com os dois horários e o fuso.

**Como resumir:** mediana e pior caso do período, nunca só a média — a média esconde o gesto que esperou muito atrás de vários rápidos. Mediana é o valor do meio com as latências ordenadas; com quantidade par de observações, é a média dos dois valores centrais. Pior caso é a maior latência observada, declarada como pior **observado**, não como teto garantido.

**Separar antes de resumir:** latência de gesto fora do cooldown e latência de gesto que caiu dentro do cooldown são populações diferentes. Fora do cooldown, o esperado pelo desenho é entre um e dois intervalos de observação — a primeira passagem detecta a assinatura nova, o debounce de estabilidade confirma o hash igual na segunda — mais o tempo de o comando entregar a instrução e o agente começar. Dentro do cooldown, soma-se o restante da janela até o despertar pendente disparar. Misturar as duas no mesmo resumo produz um número que não descreve nenhuma das duas.

**Armadilhas:** relógio do gesto e relógio da execução precisam ser o mesmo relógio, ou a diferença entre eles entra na medição como se fosse latência. Gesto sem horário registrado não entra na conta de latência — entra na contagem de registros incompletos, que também é dado.

### 2. Despertares — quantos, e quantos foram vazios

**Definição:** total de despertares no período, separados em **úteis** (havia item autorizado ou alterado para executar) e **vazios** (o agente acordou, leu o estado pela via oficial e não havia item pendente — em geral porque a própria progressão dele mudou o estado). A taxa de vazios é vazios dividido pelo total, com os dois números sempre exibidos ao lado da taxa: taxa sem denominador esconde amostra pequena.

**Leitura do dado:** despertar vazio frequente pede cooldown maior ou assinatura mais estreita (observar só os arquivos que o gesto realmente muda, não a pasta inteira com arquivos que mudam sozinhos). Despertar vazio ocasional é esperado pelo desenho e não é defeito: a progressão do agente muda o estado que o vigia observa. O que se cobra é o custo dele ser pequeno e mudo — encerrar em silêncio, sem executar nada e sem avisar à toa.

### 3. Custo — quanto custou acordar

**Definição:** token (ou tempo de sessão, se token não for observável) gasto nos despertares do período, somando úteis e vazios, e também o custo por despertar útil: custo total dividido pelos despertares úteis. O script parado custa zero — não chama modelo nenhum; custo só existe quando o agente acorda.

**Comparação honesta:** comparar com a coleta agendada que o vigia substitui ou complementa exige o mesmo período e a mesma cobertura: quantas passagens a coleta faria no período, multiplicadas pelo custo médio medido de cada passagem dela. Comparar o custo medido do vigia com o custo imaginado da alternativa é propaganda, não medição. Se a alternativa não foi medida, declara-se "alternativa não medida" e compara-se só o que existe.

### 4. Falhas — gesto que não acordou ninguém

**Definição:** gesto da pessoa que deveria ter acordado o agente e não acordou, contado sobre o total de gestos do período, com a causa classificada. As causas conhecidas do desenho:

- **Gesto que não gravou no estado observado:** a tela registrou em outro lugar, ou o gesto ficou incompleto (autorizou mas não confirmou). O vigia enxerga estado gravado, não intenção — essa falha é do mapeamento da superfície, não da assinatura.
- **Mudança fora da assinatura:** o arquivo que mudou não estava na pasta observada, ou a assinatura foi estreitada demais.
- **Falha de leitura ou de comando:** o script não conseguiu assinar os arquivos, ou o comando que acorda o agente falhou. Falha de leitura nunca pode virar "sem mudança" por omissão: erro ao assinar é novidade que acorda ou alerta, não silêncio.
- **Mudança percebida e perdida:** pendente que não disparou na janela seguinte — defeito do mecanismo, o mais grave dos quatro.

Falha conta no relatório e vira ajuste de mapeamento, de assinatura ou de rede de segurança — nunca some do relatório porque o período "foi bom no geral". A linguagem antiga de "mudança sem metadado observável" não descreve mais o mecanismo: a assinatura vigente é hash sha256 do conteúdo com debounce de estabilidade, que percebe qualquer byte mudado, inclusive troca de mesmo tamanho no mesmo segundo (um campo mudando de "fazer" para "feito"), invisível para data de modificação e tamanho. Se a sua instalação usa só metadados porque nem ler os bytes localmente é aceitável na superfície, essa classe de perda volta a existir e precisa ser contada como falha própria, com o furo declarado.

## Como decidir o ajuste com esses números

Intervalo de observação e cooldown se decidem juntos, com o dado do período:

- **Latência fora do cooldown acima do esperado** (mais de dois intervalos com frequência): o gargalo não é o intervalo — é entrega do comando, início do agente ou relógio. Encurtar o intervalo não corrige gargalo que está depois dele.
- **Taxa de vazios alta com custo relevante:** cooldown maior ou assinatura mais estreita. Antes de mexer, separar vazio por eco de progressão (esperado) de vazio por arquivo que muda sozinho (assinatura larga demais).
- **Gesto legítimo esperando no cooldown com frequência:** cooldown menor, aceitando mais despertares — a troca é declarada: espera menor contra mais token em despertar vazio. Não existe ajuste que melhore os dois ao mesmo tempo; existe escolha com número dos dois lados.
- **Falha por gesto que não grava:** nenhum ajuste de intervalo resolve; corrige-se o mapeamento da superfície ou mantém-se a rede de segurança (conferência a cada turno, coleta periódica) como caminho desse gesto.

Ponto de partida do método, antes de qualquer dado: observação de 15 a 30 segundos e cooldown de 600 segundos (10 minutos). Depois do primeiro período medido, quem manda é o dado da sua superfície. Limiares de decisão ("taxa de vazios acima de X pede ajuste") são escolha de quem opera, registrada antes de olhar o período — limiar inventado depois de ver o número é justificativa, não critério.

## Exemplo preenchido (fictício)

Painel, período e números abaixo são inventados para mostrar as contas fechando; não são dados de ninguém nem medição de instalação real.

**Período fictício:** 7 dias, observação a cada 15 segundos, cooldown de 600 segundos.

**Latência fora do cooldown** — 5 gestos com os dois horários registrados, em segundos: 18, 24, 31, 42, 27. Ordenadas: 18, 24, 27, 31, 42. Mediana: 27 segundos. Pior caso observado: 42 segundos. Leitura: a mediana está dentro do esperado para intervalo de 15 segundos com confirmação em duas passagens (entre 15 e 30 segundos, mais a entrega); o pior caso de 42 segundos pede olhar a entrega do comando naquele despertar, não encurtar o intervalo. Um sexto gesto caiu dentro do cooldown e esperou 8 minutos até a janela vencer: registrado separado, fora deste resumo.

**Despertares:** 14 no período, 9 úteis e 5 vazios. Taxa de vazios: 5 de 14, cerca de 36%. Dos 5 vazios, 4 foram eco da progressão do agente e 1 foi arquivo de rascunho que muda sozinho dentro da pasta observada. Leitura: estreitar a assinatura para fora do arquivo de rascunho ataca 1 vazio sem tocar no cooldown; os 4 de eco são o custo esperado do desenho.

**Custo:** 18.200 tokens medidos nos 14 despertares do período. Custo por despertar útil: 18.200 dividido por 9, cerca de 2.022 tokens. Alternativa medida no mesmo período fictício: coleta agendada de hora em hora faria 24 passagens por dia, 168 na semana, a custo médio medido de 130 tokens por passagem sem novidade: 21.840 tokens. Leitura honesta: o vigia custou menos que a coleta horária **e** percebeu o gesto em dezenas de segundos em vez de até uma hora; as duas frases andam juntas, porque custo sem latência não compara o mesmo serviço.

**Falhas:** 10 gestos no período, 1 não acordou ninguém: a pessoa autorizou numa tela que grava em pasta diferente da observada. Taxa: 1 de 10, 10%. Causa classificada como mapeamento, correção registrada: incluir a segunda pasta na assinatura ou declarar que aquele gesto depende da rede de segurança. Nenhuma falha de pendente perdido.

**Decisão registrada do exemplo:** manter observação de 15 segundos e cooldown de 600 segundos; estreitar a assinatura retirando o arquivo de rascunho; corrigir o mapeamento da segunda pasta; remedir no período seguinte e comparar mediana, taxa de vazios e falhas com estes números — não com a impressão de que melhorou.

## Limites desta metodologia

- **Amostra pequena não sustenta percentil fino.** Com 5 latências, mediana e pior caso observado são honestos; "percentil 95" com 5 pontos é precisão fingida.
- **Medição não prova causa sozinha.** Latência caiu depois do ajuste pode ser o ajuste ou pode ser semana mais leve; a comparação declara o que mudou junto.
- **Custo de token depende do ambiente.** Se o seu agente não expõe token por despertar, meça tempo de sessão e declare a unidade; não converta uma unidade na outra com fator inventado.
- **O que não foi registrado não entra.** Registro de despertar incompleto é dado sobre a disciplina de registro, não buraco para preencher com estimativa. A qualidade da medição é a qualidade do registro que a alimenta.
