# Metodologia de análise — Eficiência de token e validação

## Para que serve, em linguagem simples

Este arquivo diz **como medir se a economia é real** — e como decidir, com número observado, se a regra enxuta e a skill condicional devem ser mantidas, afrouxadas ou aposentadas. O método tem duas camadas: regra permanente enxuta para tudo e skill só em tarefa média/grande. Sem medição, qualquer ajuste vira impressão: "parece mais curto", "acho que gastou menos". Impressão não distingue economia de corte do essencial.

A regra de ouro: **número só medido, com fonte, data e denominador**. Token exato nem sempre é visível ao usuário; quando não é, mede-se por proxy declarado (palavras por resposta, acordadas de rotina, bytes de contexto fixo) e o proxy nunca é apresentado como token. E nenhuma métrica daqui promete economia de custo na fatura: ela mede tamanho, retrabalho e prova de validação — o processo, não a conta.

## O que se mede: as quatro quantidades

### 1. Tamanho médio de resposta — quanto texto cada tarefa do mesmo tipo gera

**Definição:** média de palavras (ou da unidade declarada) das respostas de um tipo de tarefa declarado, numa janela datada, com o número de respostas ao lado: "média de 350 palavras em 22 respostas de tarefas médias/grandes", nunca "respostas encurtaram" sem os dois números. Pergunta simples fica fora desta medição ou entra em janela própria: misturar os tipos torna a média incomparável entre janelas.

**Armadilha:** média esconde distribuição. Uma resposta gigante e legítima (documento longo pedido) puxa a média da janela inteira; a observação registra o caso nomeado em vez de deixar a média falar sozinha. Janela de perguntas simples terá respostas curtas mesmo sem regra nenhuma — compará-la com janela de tarefas grandes e concluir que "a regra piorou" é erro de desenho, não resultado.

### 2. Retrabalho — quantas correções o dono precisou pedir

**Definição:** correções e repetições pedidas na janela, sempre com denominador: correções por janela e por número de respostas do mesmo tipo (por exemplo, "3 correções em 22 respostas"). É a métrica pareada do tamanho: eficiência real derruba os dois, ou derruba o tamanho sem subir o retrabalho.

**Leitura do dado:** tamanho caindo e retrabalho subindo significa que o essencial está sendo cortado — resposta curta que gera três correções custa mais que a completa de primeira. Nesse caso a decisão correta é afrouxar a regra e registrar, não apertar mais para o número de tamanho melhorar.

### 3. Prova de validação em código e entrega — quanto do entregue foi conferido de verdade

**Definição:** das entregas com código ou documento na janela, quantas trouxeram prova executável (saída ou exit code, antes/depois, leitura de volta) e quantas foram descartadas por não provar ganho, com o total ao lado: entregas com prova + descartadas = tentativas registradas. Código entregue sem prova conta como falha do método, mesmo num período "econômico".

**Armadilha:** contar só o que foi entregue esconde o descartado e infla a taxa de prova. O denominador é tudo o que foi tentado e registrado; o que não foi registrado não entra — e essa ausência é declarada, não preenchida com chute.

### 4. Custo fixo por proxy — acordadas de rotina e bytes de contexto

**Definição:** quando há rotinas agendadas e arquivos de instrução que entram em todo turno, dois proxies verificáveis: acordadas de agente por dia (cada execução agendada lê contexto antes de fazer qualquer coisa, mesmo voltando vazia) e bytes de contexto fixo por turno, medidos com ferramenta de contagem antes e depois. Economia em token é proporcional a esses proxies, não igual a eles: acordada que encontra novidade e executa trabalho real custa mais que a que volta vazia.

**Falha conta:** rotina cortada que deixa de pegar um evento real invalida o item correspondente da economia, não o pacote inteiro — e entra no relatório com o evento nomeado. Economia que perde novidade é perda, não economia.

## Como decidir o ajuste com esses números

- **Tamanho caiu, retrabalho estável ou caiu:** manter a regra; remedir na próxima janela comparável antes de apertar qualquer coisa.
- **Tamanho caiu, retrabalho subiu:** afrouxar a regra enxuta nos tipos de tarefa onde a correção nasceu e registrar o afrouxamento com data. Insistir transforma economia em retrabalho com juros.
- **Nada mudou em janelas comparáveis:** a regra pode não estar sendo aplicada (pergunta simples lendo skill, contexto relido inteiro) ou o critério de tarefa média/grande está mal calibrado. Conferir a conduta antes de concluir que o método não funciona.
- **Custo fixo caiu mas novidade foi perdida:** restaurar o item cortado que perdeu o evento; os demais itens da economia continuam valendo se o retrabalho seguir estável.

Limiares de decisão ("correções acima de X, afrouxar") são escolha de quem opera, registrada antes de olhar a janela. Limiar inventado depois de ver o número é justificativa, não critério. Os arquivos [`ESTIMATIVA_ECONOMIA.md`](ESTIMATIVA_ECONOMIA.md), [`../ESTUDO_DE_CASO.md`](../ESTUDO_DE_CASO.md) e [`../MEDICAO.md`](../MEDICAO.md) detalham, respectivamente, a estimativa por proxy, as alternativas consideradas e o protocolo antes/depois.

## Exemplo preenchido (fictício)

Período, tarefas e números inventados para mostrar as contas fechando; não são dados de ninguém nem medição real.

**Desenho fictício:** duas janelas de 7 dias, só tarefas médias/grandes (relatório, código, documento longo), unidade declarada: palavras por resposta, porque o token não é visível na plataforma do exemplo.

**Tamanho:** linha de base com 24 respostas, média de 420 palavras; janela atual com 26 respostas do mesmo tipo, média de 310 palavras. Queda de 110 palavras na média; 110 de 420 são cerca de 26%.

**Retrabalho:** base com 6 correções em 24 respostas (2,5 correções a cada 10 respostas); janela atual com 3 correções em 26 respostas (cerca de 1,2 a cada 10). Tamanho e retrabalho caíram juntos — é isso que sustenta manter a regra, não o tamanho sozinho.

**Prova de validação:** 7 tentativas de código registradas na janela atual: 6 entregues com saída mostrada e antes/depois, 1 descartada por não provar ganho. Conta: 6+1=7. Nenhuma entrega sem prova.

**Custo fixo:** rotinas fictícias somavam 27,14 acordadas por dia e passaram a 9,28, queda de cerca de 66% (conta detalhada no exemplo de [`ESTIMATIVA_ECONOMIA.md`](ESTIMATIVA_ECONOMIA.md)); contexto fixo de 38.000 para 35.500 bytes por turno, queda de 2.500 bytes, cerca de 6,6%. Declarado como proxy, não como token.

**Decisão registrada do exemplo:** manter regra e critério; remedir em 7 dias com o mesmo desenho; se correções passarem de 2 a cada 10 respostas, afrouxar a regra nos relatórios e registrar.

## Registro histórico (rotulado)

A operação original deste projeto tem registro histórico próprio, com datas e números da época em que a regra e as configurações foram adotadas. Esses números são registro histórico do ambiente do autor, não medição reproduzível por quem baixa a skill, e por isso não são copiados para cá como se fossem resultado esperado: quem instala mede o próprio tamanho, retrabalho, prova e custo fixo a partir do próprio registro, como manda o método acima. Número histórico sem fonte e data ao lado não entra em análise nenhuma.

## Limites desta metodologia

- **Proxy não é token.** Palavra, acordada e byte medem direção e ordem de grandeza; converter proxy em "tokens economizados" sem consumo observável é invenção, por mais plausível que pareça.
- **Métrica pareada não prova causa.** Tamanho e retrabalho caíram depois da regra pode ser a regra ou pode ser semana com tarefas mais simples; a comparação declara o que mudou junto e mantém o tipo de tarefa fixo entre janelas.
- **O que não foi registrado não entra.** Janela sem registro de correções é dado sobre a disciplina de registro, não buraco para preencher com chute. A qualidade da análise é a qualidade do registro que a alimenta.
