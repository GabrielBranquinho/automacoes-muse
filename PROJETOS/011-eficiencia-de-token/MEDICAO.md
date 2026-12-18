# Medição antes/depois — Eficiência de token

## Para que serve, em linguagem simples

Este arquivo é o **protocolo de medição** do método: o que medir, como amostrar antes e depois do mesmo jeito e qual critério declara sucesso ou falha. Sem protocolo escrito antes, a medição vira escolha de janela a dedo: compara-se a semana boa com a ruim e conclui-se o que já se queria concluir.

A regra de honestidade: token exato nem sempre é exposto ao usuário, então mede-se o que dá para medir com honestidade — tamanho de resposta, retrabalho e prova de validação — com unidade e denominador declarados. Número sem denominador não entra; janela sem registro escreve-se "não medido", nunca se completa com o valor plausível.

## O que medir: as três quantidades do protocolo

1. **Tamanho médio das respostas em pergunta simples**, na unidade declarada (palavras ou caracteres, uma só, a mesma nas duas janelas). Pergunta simples é o defeito original do método: é nela que a regra permanente precisa aparecer.
2. **Retrabalho:** número de correções e repetições pedidas por janela, sempre com denominador — correções em quantas respostas do mesmo tipo. É a métrica pareada: tamanho menor com retrabalho maior é economia falsa.
3. **Prova de validação em tarefa média/grande:** das entregas com código ou documento, quantas trouxeram saída ou exit code e antes/depois, e quantas foram descartadas por não provar ganho. Entregues com prova + descartadas = tentativas registradas.

Quando há rotinas agendadas e contexto fixo relevante, a estimativa por proxy de [`ANALISE/ESTIMATIVA_ECONOMIA.md`](ANALISE/ESTIMATIVA_ECONOMIA.md) complementa o protocolo com acordadas por dia e bytes por turno — declarada como proxy, nunca como token.

## Como amostrar: linha de base e janela depois

**Linha de base (antes).** Antes de adotar a regra — ou, se ela já foi adotada, a partir do histórico registrado — amostrar as respostas a perguntas simples de um período fechado e datado, contando quantas entraram e o tamanho médio delas, mais as correções pedidas no mesmo período. Amostra reconstruída de memória, sem registro, não é linha de base: é impressão com número.

**Janela depois.** Após um período de uso da regra (por exemplo, 7 dias), amostrar a **mesma quantidade** de respostas, do **mesmo tipo** de pergunta, com a mesma unidade e o mesmo critério de contagem. Tipo de tarefa diferente entre as janelas invalida a comparação: semana de perguntas simples contra semana de relatórios não mede a regra, mede a pauta.

**Registro mínimo de cada janela:** datas de início e fim, tipo de tarefa que entrou, número de respostas, tamanho médio, correções pedidas, entregas com prova e descartadas, e qualquer caso nomeado que distorça a média (resposta gigante legítima, trade-off mantido). Sem esse registro, a janela não é comparável e a análise para até fechar a conta.

## Critério de sucesso e de falha

**Sucesso:** resposta simples menor na janela depois, com retrabalho estável ou menor, e prova de validação presente nas entregas médias/grandes. Os três juntos; nenhum sozinho declara o método funcionando.

**Falha:** retrabalho subiu, mesmo com tamanho menor. Nesse caso a regra falhou — afrouxar a regra nos tipos de tarefa onde a correção nasceu, registrar o afrouxamento com data e remedir. Defender a regra contra a própria medição é o defeito que este protocolo existe para impedir.

**Inconclusivo:** janelas incomparáveis, amostra pequena demais para o tipo de tarefa ou registro incompleto. Declara-se inconclusivo e espera-se a próxima janela fechar; inconclusivo não é sucesso discreto.

Limiares numéricos (por exemplo, "correções acima de 2 a cada 10 respostas afrouxam a regra") são escolha de quem opera, registrada **antes** de olhar a janela depois. Limiar inventado depois de ver o número é justificativa, não critério.

## Exemplo preenchido (fictício)

Pessoa, perguntas e números inventados para mostrar o protocolo fechando; não são dados de ninguém nem medição real.

**Desenho:** unidade declarada, palavras por resposta; janelas de 7 dias; pergunta simples amostrada nas duas; limiar registrado antes: correções acima de 2 a cada 10 respostas afrouxam a regra.

**Linha de base fictícia:** 20 respostas a perguntas simples, média de 400 palavras; 5 correções pedidas em 20 respostas (2,5 a cada 10); entregas médias/grandes com código: 4 tentativas, 3 com prova mostrada, 1 sem prova entregue mesmo assim — falha registrada. Conta: 3+1 = 4 tentativas.

**Janela depois fictícia:** 20 respostas a perguntas simples do mesmo tipo, média de 300 palavras; queda de 100 palavras na média, 100 de 400 = 25%. Correções: 4 em 20 respostas (2 a cada 10), abaixo do limiar e abaixo da base. Entregas com código: 6 tentativas, 5 entregues com saída e antes/depois, 1 descartada por não provar ganho. Conta: 5+1 = 6 tentativas, nenhuma entrega sem prova.

**Leitura do exemplo:** tamanho caiu 25%, retrabalho caiu de 2,5 para 2 a cada 10 respostas e a prova de validação ficou completa. Critério de sucesso atendido nesta janela fictícia; decisão registrada: manter a regra e remedir em 7 dias com o mesmo desenho. Uma resposta longa mantida por conferência item a item foi registrada como trade-off declarado, fora da média de pergunta simples porque não era pergunta simples.

## Registro histórico (rotulado)

A medição original deste projeto tem janelas e números próprios, datados da época da adoção da regra no ambiente do autor. Esses números são registro histórico daquele ambiente, não meta para quem reproduz: quem instala define a própria linha de base, o próprio limiar e a própria janela, como no exemplo fictício acima. Percentual alheio sem o desenho da amostragem ao lado não é evidência de nada.

## Limites deste protocolo

- **Amostra pequena oscila.** Com poucas respostas, uma correção a mais muda a taxa brutalmente; declara-se a amostra insuficiente em vez de concluir.
- **Tamanho não é qualidade.** O protocolo mede tamanho pareado com retrabalho justamente porque encurtar cortando o essencial passa no tamanho e reprova no retrabalho.
- **Proxy continua proxy.** Palavra menor não é token contado; quando a plataforma expuser consumo exato, o protocolo ganha a unidade real e aposenta o proxy com registro da troca.
