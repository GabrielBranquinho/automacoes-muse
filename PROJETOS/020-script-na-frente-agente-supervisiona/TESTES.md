# TESTES.md — Roteiro executável de testes

Este arquivo é o roteiro de testes da implantação do desenho "script na frente, agente supervisiona": cada teste tem entrada, ação, resultado esperado, evidência e o que reprova. Serve para provar, antes de confiar no silêncio, que as três saídas funcionam — silêncio sem novidade, despertar com fato e falha de leitura como novidade — e que superfície nova e auditoria têm caminho. Roteiro não é resultado medido: teste só vira fato quando executado e registrado com data, no seu ambiente, sobre os seus dados ou dados fictícios declarados.

## Como usar este roteiro

Execute os testes na implantação e repita os de número 1 a 4 a cada mudança relevante de script ou configuração. Use dados fictícios ou superfícies de teste controladas por você; nunca quebre superfície real de produção para "testar a falha" — crie uma cópia de teste e quebre a cópia. Registre cada execução no seu registro privado, no formato da linha-modelo no fim deste arquivo.

## Teste 1 — Linha de base de contagem em silêncio

- **Entrada:** script adaptado e configuração com pelo menos uma superfície de contagem, sem arquivo de estado anterior.
- **Ação:** rodar a primeira passagem real (não modo seco).
- **Resultado esperado:** nenhuma saída, código de saída 0, nenhum despertar do agente e arquivo de estado criado com os valores encontrados. O silêncio da estreia é só da regra de contagem (`contagem-mudou`), que ainda não tem passagem anterior: se a configuração também tiver regra com valor esperado (`numero-igual`/`texto-contem`) ou `no-ar`, ela já confere na primeira passagem — batendo, continua o silêncio; divergindo ou falhando, acorda com o fato, e isso é conferência funcionando, não falso alarme.
- **Evidência:** saída vazia da execução, código de saída e conteúdo do arquivo de estado.
- **Reprova se:** a primeira passagem acordar o agente com "tudo é novidade" pela contagem sem passagem anterior, ou não gravar a linha de base. Divergência contra valor esperado já na estreia acordando não reprova: é o comportamento da regra com esperado.

## Teste 2 — Silêncio sem mudança (zero tokens)

- **Entrada:** linha de base registrada e nenhuma superfície alterada desde a passagem anterior.
- **Ação:** rodar a passagem de novo, do mesmo jeito que o agendamento roda.
- **Resultado esperado:** nenhuma saída, código 0, agente não acordado e registro de passagem silenciosa gravado.
- **Evidência:** saída vazia, código de saída e linha de registro da passagem.
- **Reprova se:** o script imprimir "tudo bem", acordar o agente ou não registrar a passagem silenciosa.

## Teste 3 — Divergência acorda com fato

- **Entrada:** superfície de teste controlada com valor igual ao esperado (exemplo fictício: página de preços de teste exibindo R$ 180, fonte de verdade em R$ 180).
- **Ação:** alterar só a superfície de teste para um valor divergente (R$ 195) e rodar a passagem.
- **Resultado esperado:** saída com o fato e os dois lados ("esperado 180, encontrado 195"), código de saída 10 e agente acordado com esse fato anexado, sem interpretação do script.
- **Evidência:** saída da execução, código de saída e o despertar recebido pelo agente.
- **Reprova se:** o script ficar em silêncio, acordar sem o fato, ou entregar interpretação ("preço subiu, atualize a fonte") em vez dos dois lados da comparação.

## Teste 4 — Falha de leitura é novidade, nunca silêncio

- **Entrada:** superfície de teste legível na passagem anterior.
- **Ação:** tornar a cópia de teste ilegível (apagar o arquivo de teste, apontar para endereço que não responde ou mudar o formato para o padrão de extração não casar) e rodar a passagem.
- **Resultado esperado:** saída de falha dizendo o que não foi possível ler, código de saída 20 e agente acordado com a falha — mesmo que as outras superfícies estejam iguais.
- **Evidência:** saída da execução, código de saída e o despertar de falha.
- **Reprova se:** a passagem sair em silêncio, registrar "sem mudança" ou transformar a falha em valor zero/inventado.

## Teste 5 — Mudança de contagem entregue uma vez

- **Entrada:** superfície de contagem com linha de base registrada (exemplo fictício: formulário com 12 respostas).
- **Ação:** mudar a contagem de teste para 16 e rodar duas passagens seguidas, sem mudar mais nada.
- **Resultado esperado:** primeira passagem acorda com "passagem anterior 12, encontrado 16" e atualiza a linha de base; segunda passagem volta ao silêncio.
- **Evidência:** saídas e códigos das duas passagens e o arquivo de estado depois de cada uma.
- **Reprova se:** a mesma mudança acordar o agente nas duas passagens (ruído repetido) ou nenhuma das duas acordar.

## Teste 6 — Superfície nova entra no mesmo ciclo

- **Entrada:** superfície nova fictícia criada para o teste (arquivo ou página de teste) ainda fora da configuração.
- **Ação:** seguir o caminho escrito de entrada: adicionar à configuração com regra fixa, rodar a passagem e conferir o registro.
- **Resultado esperado:** primeira coleta da superfície nova sem falso alarme conforme o tipo de regra — contagem (`contagem-mudou`) registra a linha de base em silêncio; regra com valor esperado (`numero-igual`/`texto-contem`) ou `no-ar` já confere na estreia, e divergência ou falha acorda com o fato — e a superfície aparece nas passagens seguintes e na conta de cobertura (coleta + fora declaradas = inventário).
- **Evidência:** configuração atualizada, registro da passagem com a superfície nova conferida e a conta de cobertura fechando.
- **Reprova se:** a superfície nova ficar fora da coleta sem declaração, ou a estreia de uma contagem acordar o agente como se tudo fosse novidade. Estreia de regra com esperado divergindo e acordando com o fato não reprova.

## Teste 7 — Auditoria encontra regra quebrada

- **Entrada:** regra de extração propositalmente desatualizada numa cópia de teste (padrão que casa no campo errado ou não casa mais) e registro do período.
- **Ação:** executar a auditoria periódica: reler cada regra contra a superfície real, comparar valor extraído com valor visto e conferir a conta de passagens (silêncios + passagens com fato = total).
- **Resultado esperado:** a auditoria aponta a regra quebrada, corrige o padrão ou declara a superfície fora da coleta com razão, e registra o que foi conferido e o que mudou.
- **Evidência:** registro de auditoria com a regra corrigida/declarada e as contas do período fechando.
- **Reprova se:** a auditoria só olhar os números da coleta sem reler a regra contra a superfície, ou a conta de passagens não fechar e ninguém explicar a diferença.

## Registro de execuções

Modelo de linha para o seu registro privado (não preencha neste arquivo público):

```text
<AAAA-MM-DD> | teste <número> | resultado: <passou | reprovou> | evidência: <saída/código/registro conferido> | observação: <o que foi corrigido, se algo>
```

Exemplo fictício de linha preenchida:

```text
2026-02-01 | teste 4 | resultado: passou | evidência: arquivo de status de teste removido, saída de falha com código 20 e despertar recebido | observação: nenhuma correção necessária
```

## Registro de execuções deste projeto

Vazio na publicação: nenhum teste é declarado executado ou aprovado neste arquivo. O autoteste embutido no script modelo (`python3 TEMPLATES/coleta-modelo.py --check`) roda sobre dados fictícios e prova as três saídas do modelo; ele não substitui os testes acima na sua implantação, com as suas superfícies e o seu mecanismo de despertar.
