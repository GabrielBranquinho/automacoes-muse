# Modelo de testes — roteiro que vira evidência

Teste, neste repositório, é roteiro executável com resultado registrado: entrada conhecida, ação, resultado esperado, resultado obtido, data e evidência. Roteiro sem execução é plano; execução sem registro é lembrança. A tabela abaixo separa as duas coisas para ninguém declarar "testado" o que só foi imaginado.

## Cenários mínimos

Todo fluxo novo passa, no mínimo, por estes cenários com dado fictício declarado:

- Caminho normal: entrada típica produz o resultado esperado.
- Entrada vazia ou inválida: o fluxo declara o problema em vez de inventar saída.
- Execução duplicada: o mesmo evento duas vezes não duplica registro, envio nem cobrança.
- Permissão negada: a ação para com registro do motivo, sem contorno silencioso.
- Conector indisponível: a parte dependente pausa, o erro é registrado e nada é presumido.
- Reversão: desfazer o que o fluxo fez funciona e é conferido na fonte.

## Tabela de registro (placeholders)

| Cenário | Entrada | Esperado | Obtido | Resultado | Data | Evidência |
|---|---|---|---|---|---|---|
| `<cenario>` | `<entrada_ficticia>` | `<resultado_esperado>` | `<resultado_obtido>` | `<passou_ou_reprovou>` | `<data>` | `<onde_conferir>` |

Resultado só é registrado após a execução real do teste, e "passou" exige evidência relida na fonte: o registro criado, a linha na planilha, a página publicada, o arquivo relido no commit. Amostra pequena declara o tamanho: 3 cenários passando provam aqueles 3 cenários, não o fluxo inteiro em produção.

## Exemplo preenchido (fictício)

Fluxo fictício de aviso de encomenda vencida, testado em 2026-02-10 com planilha de teste de 6 encomendas:

| Cenário | Entrada | Esperado | Obtido | Resultado | Data | Evidência |
|---|---|---|---|---|---|---|
| Caminho normal | 2 encomendas com 3 dias, 4 com 1 dia | Aviso listando as 2 vencidas | Aviso com as 2 vencidas | Passou | 2026-02-10 | Mensagem interna de teste relida |
| Entrada vazia | Planilha sem encomendas | Silêncio, sem aviso | Nenhum aviso enviado | Passou | 2026-02-10 | Registro de execução do ciclo |
| Execução duplicada | Mesmo ciclo rodado duas vezes | Um aviso só | Um aviso só, segunda vez segurada pela chave do dia | Passou | 2026-02-10 | Registro com a chave deduplicada |
| Permissão negada | Conta de teste sem permissão de envio do aviso interno | Ação para, motivo registrado, nenhum aviso enviado por outro caminho | Envio recusado, motivo registrado, aviso nenhum | Passou | 2026-02-10 | Registro da recusa relido |
| Conector indisponível | Planilha inacessível no teste | Erro registrado, nenhum aviso inventado | Erro registrado, aviso nenhum | Passou | 2026-02-10 | Linha de erro no registro |
| Reversão | Aviso gerado para encomenda já retirada, marcado para desfazer | Aviso anulado no registro e encomenda fora da lista do ciclo seguinte | Aviso anulado e ausente no ciclo seguinte | Passou | 2026-02-10 | Registro anulado relido e lista do ciclo seguinte |

A conta do caminho normal fecha: 2 vencidas + 4 dentro do prazo = 6 encomendas da entrada, e os 6 cenários mínimos definidos acima aparecem todos na tabela — exemplo abaixo do mínimo que o próprio modelo exige é defeito do exemplo, não do fluxo. Cenário que reprova não some da tabela: fica registrado com o obtido, a correção e a nova execução, porque histórico de reprovação é o que prova que o teste enxerga defeito.

## Limites

- Teste com dado fictício prova o fluxo, não a operação: conta real, volume real e dado real sujo aparecem depois, e o registro de produção é quem conta essa parte.
- Cenário mínimo não é teto: fluxo com ação externa, dinheiro ou dado pessoal ganha cenário próprio para cada portão de aprovação.
