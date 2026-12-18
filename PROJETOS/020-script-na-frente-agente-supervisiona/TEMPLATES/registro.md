# TEMPLATES/registro.md — Registro de passagens e desfechos

Este é o modelo de registro da coleta mecânica: onde cada passagem do script e cada desfecho de despertar ficam anotados, para o desenho ter evidência em vez de impressão. Ele serve para responder, com número contado, "o monitoramento está vivo? quantas passagens ficaram em silêncio, quantas acordaram o agente, quantas falharam — e o que aconteceu em cada despertar?". Registro preenchido com as suas superfícies e valores reais é operação sua e fica fora de repositório público; aqui só há o modelo e um exemplo fictício declarado.

## O que registrar

Duas coisas, sempre:

1. **Toda passagem**, inclusive a silenciosa: horário, superfícies conferidas e resultado (silêncio, novidade ou falha). Passagem silenciosa sem registro é indistinguível de coleta que não rodou — e é exatamente essa dúvida que o registro existe para matar.
2. **Todo desfecho de despertar**: o fato coletado, a conferência do agente na via oficial, a decisão (corrigir superfície, atualizar fonte de verdade, registrar e seguir, pedir aprovação) e o estado final. Despertar sem desfecho é novidade repetida esperando acontecer.

E, na cadência combinada, **cada auditoria dos scripts**: o que foi conferido regra a regra, o que mudou no script ou na configuração e o que ficou pendente.

## Modelo de linha de passagem

```text
<AAAA-MM-DD HH:MM> | passagem | superfícies: <N conferidas> | resultado: <silêncio | novidade | falha | falha+novidade> | detalhe: <fato coletado ou "nada mudou">
```

Quem grava a linha de passagem é o próprio script de coleta, a cada passagem real — inclusive a silenciosa — no arquivo de `coleta.onde_registro` da configuração, neste formato. Modo seco não grava linha. Linha de desfecho e de auditoria quem grava é o agente, ao acordar e ao auditar.

## Modelo de desfecho de despertar

```text
<AAAA-MM-DD HH:MM> | despertar | superfície: <nome> | fato: <esperado × encontrado, ou falha de leitura> | conferência: <o que o agente viu na via oficial> | decisão: <o que foi feito ou aprovado> | estado: <resolvido | aguardando aprovação | superfície fora da coleta>
```

## Definição dos campos

- **superfícies conferidas:** quantas superfícies a passagem leu de fato. Se a configuração tem 5 superfícies e a passagem conferiu 4, a quinta é falha ou defeito — o número precisa fechar com a configuração.
- **resultado:** `silêncio` quando nenhuma regra detectou mudança e nenhuma leitura falhou; `novidade` quando houve divergência ou mudança de contagem; `falha` quando alguma leitura não foi possível; `falha+novidade` quando os dois aconteceram na mesma passagem — os dois fatos entram no detalhe, o resultado não esconde um atrás do outro, e o código de saída da passagem é o da falha (precedência declarada). Na contagem do período, essa passagem conta uma vez no total e uma vez em cada tipo de fato.
- **fato:** os dois lados da comparação, sem interpretação — "esperado 180, encontrado 195", "passagem anterior 12, encontrado 16", "não consegui ler: tempo limite estourado". Interpretação mora no campo decisão, depois da conferência.
- **conferência:** o que o agente viu ao olhar a superfície pela via oficial. É este campo que separa fato confirmado de extração errada do script.
- **decisão e estado:** o que foi feito, por quem (agente na autonomia combinada ou dono aprovando) e se o assunto fechou. Divergência contra valor esperado só sai do registro como resolvida quando a superfície foi corrigida ou a fonte de verdade foi atualizada com registro — apagar a linha não resolve nada.

## Exemplo preenchido (fictício)

Loja, valores e horários inventados, coerentes com o exemplo da [`SKILL.md`](../SKILL.md): quatro superfícies no início (página de preços, planilha de estoque, formulário de pedidos, página de status do fornecedor), coleta diária às 8h, no período declarado de 2026-04-01 a 2026-04-30 — 30 dias, 30 passagens.

```text
2026-04-01 08:00 | passagem | superfícies: 4 conferidas | resultado: silêncio | detalhe: nada mudou (estreia: contagem do formulário gravou linha de base; preço, estoque e status já conferiram contra o esperado e bateram)
2026-04-03 08:00 | passagem | superfícies: 4 conferidas | resultado: novidade | detalhe: pagina-de-precos esperado 180, encontrado 195
2026-04-03 08:04 | despertar | superfície: pagina-de-precos | fato: esperado 180, encontrado 195 | conferência: agente abriu a página e confirmou R$ 195 exibido | decisão: dono aprovou o preço novo e atualizou a fonte de verdade para 195 | estado: resolvido
2026-04-05 08:00 | passagem | superfícies: 4 conferidas | resultado: novidade | detalhe: planilha-de-estoque itens abaixo do mínimo esperado 0, encontrado 2
2026-04-05 08:03 | despertar | superfície: planilha-de-estoque | fato: 2 itens abaixo do mínimo | conferência: agente conferiu a planilha e identificou os 2 itens | decisão: lista de reposição preparada e entregue ao dono; compra aguarda aprovação dele | estado: aguardando aprovação
2026-04-09 08:00 | passagem | superfícies: 4 conferidas | resultado: novidade | detalhe: formulario-de-pedidos passagem anterior 12, encontrado 16
2026-04-09 08:05 | despertar | superfície: formulario-de-pedidos | fato: 4 pedidos novos desde a passagem anterior | conferência: agente leu os 4 pedidos | decisão: resumo entregue ao dono, sem resposta a cliente sem aprovação | estado: resolvido
2026-04-12 08:00 | passagem | superfícies: 4 conferidas | resultado: falha | detalhe: status-do-fornecedor não consegui ler (tempo limite estourado)
2026-04-12 08:06 | despertar | superfície: status-do-fornecedor | fato: falha de leitura, tempo limite estourado | conferência: agente acessou pela via oficial e a página estava fora do ar | decisão: registrado como indisponibilidade do fornecedor, sem ação; próxima passagem confere de novo | estado: resolvido
2026-04-16 08:00 | passagem | superfícies: 5 conferidas | resultado: silêncio | detalhe: nada mudou (perfil novo da loja, criado em 2026-04-15, entrou na coleta no mesmo ciclo como 5ª superfície; regra de contagem de publicações gravou linha de base nesta primeira coleta)
2026-04-30 18:00 | auditoria | regras conferidas: 5 de 5 | resultado: extrações casando com o formato atual; fonte de verdade do preço atualizada em 2026-04-03 com registro; perfil novo sob vigilância desde 2026-04-16, contagem de publicações conferida na auditoria | pendente: nenhum
```

Leitura do exemplo: no período declarado (2026-04-01 a 2026-04-30, coleta diária) foram 30 passagens — 26 em silêncio, 3 com novidade e 1 com falha (26 + 3 + 1 = 30) — e o trecho acima mostra as linhas com fato, duas silenciosas de amostra (a estreia e a entrada do perfil novo) e a auditoria de 2026-04-30 conferindo as 5 regras vigentes no fim do período. Na operação real, as 26 silenciosas também estão registradas, uma linha por passagem, gravadas pelo próprio script: é a soma delas que prova a economia e a vida da coleta.

## Regras do registro

- **Registro é privado.** Superfície real, endereço, valor esperado, pedido de cliente e decisão comercial ficam no seu registro, nunca em arquivo público. O modelo público é este arquivo, com exemplo fictício.
- **Nunca reescrever linha antiga para "arrumar" o passado.** Correção entra como linha nova citando a anterior; o histórico é a evidência.
- **Despertar sem desfecho em aberto aparece na auditoria.** Se a mesma divergência acorda toda passagem, o problema é desfecho que não aconteceu — corrigir a superfície, atualizar a fonte ou declarar a superfície fora da coleta, com razão.
- **Contagem do período fecha com denominador.** Resumo de mês sem total de passagens ("acordou 4 vezes") não diz se foram 4 em 30 ou 4 em 4. Sempre: passagens, silêncios, novidades e falhas somando o total.
