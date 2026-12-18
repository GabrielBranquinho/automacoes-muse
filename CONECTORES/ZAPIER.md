# Conector: Zapier

## O que é e para que serve

O Zapier liga aplicativos entre si por fluxos automáticos: quando algo acontece num serviço, uma ação roda em outro, sem o agente estar acordado. Como conector, o papel dele é integração sem conector direto e fluxo que precisa rodar sozinho. A regra de escolha é simples: conector direto primeiro, porque é mais fácil de conferir e de desfazer; ferramenta de integração entra para o que não tem conector ou para o gatilho que precisa disparar sem ninguém chamar.

## Ficha modelo (preencha com os seus dados)

- Aplicativos ligados: `<aplicativos>` e o que cada fluxo faz, em uma frase por fluxo.
- Capacidades a verificar na sua conta: gatilhos e ações de cada aplicativo, armazenamento auxiliar para deduplicação e estado, e registro de execuções do fluxo.
- Indisponível até prova contrária: aplicativo sem integração direta pode exigir webhook ou código auxiliar — a ficha declara a rota real, não a desejada.
- Papel na fonte única: integração. O julgamento (decidir, aprovar, enviar em nome de alguém) continua com o agente e com o dono, nunca com o fluxo sozinho.

## Exemplo preenchido (fictício)

Uma livraria fictícia recebe pedidos por formulário e quer cada pedido novo numa planilha e num aviso interno. O fluxo registra o pedido na planilha com identificador único do formulário e só avisa se aquele identificador ainda não existir, para o mesmo pedido não virar dois. Em uma semana de teste com 14 pedidos, 3 eram reenvios do mesmo formulário: 14 − 3 = 11 pedidos reais para a equipe decidir. O fluxo coletou e deduplicou; quem decide aceitar, cobrar e entregar continua sendo a equipe.

## Mecanismo e limites

- Fluxo autônomo erra sozinho e em silêncio se ninguém olhar o registro de execuções. Caso concreto: um campo renomeado no formulário faz o fluxo gravar vazio por dias; a defesa é conferência periódica do resultado e alerta quando a execução falha, não quando ela "parece" ter rodado.
- Deduplicação precisa de chave declarada: sem identificador único do evento, reenvio vira duplicata e contagem vira ficção.
- Cada aplicativo ligado é uma permissão a mais na conta: ligar só o que o fluxo usa, e desligar o que aposentou.
- Custo e limite de tarefas do plano fazem parte do desenho: fluxo que estoura o limite para no meio do mês, e a ficha registra o limite e o comportamento ao atingir.

## Segurança e testes

- Credencial de cada aplicativo fica na conexão autorizada da ferramenta; nunca chave colada em passo de fluxo, arquivo ou conversa.
- Teste mínimo ao ligar: disparar o evento de teste, conferir o registro criado no destino, repetir o mesmo evento e provar que a deduplicação segurou a segunda vez.
- Falha repetida pausa o fluxo e avisa o dono; fluxo pausado com aviso é melhor que fluxo rodando errado com confiança.

## Erros comuns

- Ligar fluxo sem chave de deduplicação e descobrir a duplicata pelo cliente.
- Usar integração onde havia conector direto conferível, trocando evidência por conveniência.
