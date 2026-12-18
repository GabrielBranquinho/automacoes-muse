# CHECKLISTS/pronto-quando.md — Critério de pronto

Este checklist é o critério verificável de implantação do desenho "script na frente, agente supervisiona": cada item se confere olhando um fato (configuração, saída de teste, registro), não uma impressão de que "parece funcionando". Serve para o dono e para o agente fecharem a instalação sem buraco — principalmente os buracos clássicos: falha de leitura virando silêncio, superfície nova fora da coleta e script que ninguém audita. Item não conferido se declara "não conferido", nunca se marca por otimismo.

## Inventário e regras

- [ ] Toda superfície lida em rotina está inventariada, com a pergunta que a passagem responde escrita em uma frase.
- [ ] Cada superfície está classificada: regra fixa (entra na coleta) ou julgamento/login/captcha (fora da coleta, declarada, com caminho alternativo e cadência).
- [ ] Cada superfície da coleta tem regra fixa sem ambiguidade: tipo de comparação, valor esperado ou passagem anterior, tolerância declarada com número quando existir.
- [ ] Cada valor esperado tem fonte de verdade única, com dono e regra de alteração registrados. Nenhum número esperado mora em dois lugares.
- [ ] Nenhuma superfície da coleta exige contorno de login, captcha ou limite de uso da plataforma.

## Script e modo seco

- [ ] O script adaptado não tem placeholder `<...>` restante nem credencial embutida; segredo, se existir, mora no cofre/variável de ambiente.
- [ ] Modo seco/autoteste sobre dados fictícios provou as três saídas: silêncio sem mudança (código 0, nenhuma saída), novidade com fato na divergência (código 10) e falha de leitura como novidade (código 20).
- [ ] Passagem sem novidade não imprime "tudo bem" nem acorda ninguém: silêncio é silêncio, com zero tokens de modelo.
- [ ] Falha de leitura (arquivo ausente, página que não responde, padrão de extração que não casa, tempo limite estourado) produz saída de falha — conferido removendo/quebrando uma fonte de teste, não só lendo o código.
- [ ] A saída de novidade traz os dois lados da comparação (esperado × encontrado, ou passagem anterior × encontrado), sem interpretação do script.

## Linha de base, agendamento e despertar

- [ ] A primeira passagem real registrou a linha de base das superfícies de contagem (`contagem-mudou`) em silêncio, sem falso alarme completo; regras com valor esperado (`numero-igual`/`texto-contem`) e `no-ar` já conferiram na estreia — divergência ou falha nelas acorda com o fato desde a primeira passagem.
- [ ] A coleta está agendada na cadência combinada e o registro mostra passagens acontecendo no horário (inclusive as silenciosas).
- [ ] Saída vazia não acorda o agente; saída com fato acorda com o fato anexado — provado com uma mudança controlada (alterar um valor de teste, ver o despertar com o fato certo, desfazer e ver o silêncio voltar).
- [ ] A instrução de despertar do agente está escrita: conferir o fato na via oficial antes de concluir, julgar, agir na autonomia combinada ou pedir aprovação, registrar o desfecho.
- [ ] As exceções permanentes estão explícitas na instrução: gastar qualquer valor e decisão comercial ou sensível exigem aprovação específica do dono, mesmo com fato urgente.

## Superfície nova e auditoria

- [ ] Existe caminho escrito para superfície nova entrar na coleta no mesmo ciclo da criação, com linha de base quando a regra é de contagem (regra com valor esperado confere desde a estreia) — e quem cria a superfície sabe que a responsabilidade é de quem cria.
- [ ] A auditoria periódica dos scripts está agendada (cadência combinada) e tem onde registrar: regras relidas contra as superfícies reais, correções de formato, valores esperados conferidos, superfícies novas incluídas.
- [ ] Falha repetida na mesma superfície tem desfecho definido: corrigir a coleta ou declarar a superfície fora, com razão — nunca treinar o agente a ignorar o despertar.

## Registro e medição

- [ ] Toda passagem é registrada (horário, superfícies conferidas, resultado), inclusive a silenciosa; o número de superfícies conferidas fecha com a configuração.
- [ ] Todo despertar tem desfecho registrado (fato, conferência, decisão, estado) ou aparece como pendente explícito.
- [ ] A medição do período fecha com denominador: passagens = silêncios + passagens com fato; no desdobramento por tipo, novidades + falhas desconta as passagens `falha+novidade`, que contam uma vez no total e uma vez em cada tipo de fato — sem esse desconto a soma passa do total. Sem número solto de "economia" sem base (ver [`../ANALISE/METODOLOGIA.md`](../ANALISE/METODOLOGIA.md)).

## Exemplo de conferência preenchido (fictício)

Loja e valores inventados, coerentes com o exemplo da [`SKILL.md`](../SKILL.md). A loja fictícia de bicicletas fecha a implantação conferindo: inventário com 4 superfícies de regra fixa e 1 fora da coleta declarada (caixa de mensagens de clientes, que exige login interativo — caminho alternativo: leitura do dono 2 vezes por semana); fonte de verdade do preço num arquivo local único; autoteste fictício passando nas três saídas e falha provada removendo o arquivo de status de teste; linha de base da contagem do formulário registrada em silêncio na primeira passagem das 8h, com preço e status já conferindo contra o esperado e batendo; despertar provado mudando o preço de teste de R$ 180 para R$ 195 e vendo o agente acordar com "esperado 180, encontrado 195", depois desfazendo e vendo o silêncio voltar; instrução de despertar com aprovação do dono para preço público; perfil novo da loja entrando na coleta no mesmo ciclo da criação como 5ª superfície; auditoria mensal agendada; registro com passagens silenciosas incluídas. Item que ficou "não conferido" na implantação fictícia: comportamento quando duas superfícies falham na mesma passagem — declarado para testar na primeira auditoria, em vez de marcado como pronto sem prova.

## Limites deste checklist

- Checklist prova implantação, não operação contínua: coleta que funcionava na estreia pode apodrecer com mudança de formato — é a auditoria periódica e o registro de passagens que provam vida, não este arquivo marcado uma vez.
- Item marcado sem evidência (saída de teste, linha de registro, configuração conferida) é marcação falsa: quem confere aponta a evidência de cada item ou declara "não conferido".
