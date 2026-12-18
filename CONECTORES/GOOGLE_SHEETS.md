# Conector: Google Sheets

## O que é e para que serve

A planilha é o registro operacional em linhas e colunas: cada execução, avaliação ou decisão vira uma linha com data, critério e resultado, que qualquer pessoa pode filtrar, somar e conferir. Como conector, o papel dela é registro — escrever a linha certa, na aba certa, e reler para provar que entrou. Planilha não é lugar de documento longo nem de dado sensível desnecessário; é o livro de ocorrências do sistema.

## Ficha modelo (preencha com os seus dados)

- Planilha: `<nome_da_planilha>` (identificador `<identificador>` guardado na configuração privada, nunca em arquivo público).
- Abas e papel de cada uma: `<aba_de_registros>`, `<aba_de_execucoes>` e o que cada coluna significa.
- Capacidades a verificar na sua conta: leitura de intervalo, escrita de linha nova, atualização de célula existente e leitura de volta do que foi escrito.
- Papel na fonte única: registros de execução, testes e métricas. Método mora no repositório; decisão de gestão mora na ferramenta de notas.

## Exemplo preenchido (fictício)

Uma horta comunitária fictícia registra entregas de mudas numa planilha com duas abas: ENTREGAS (data, canteiro, quantidade, quem recebeu) e EXECUÇÕES (data, tarefa, resultado, evidência). Ao fim de cada sábado, o agente escreve as linhas do dia e relê o intervalo para conferir se a soma das quantidades bate com a contagem feita no canteiro: 12 + 8 + 5 = 25 mudas. Se a soma não bater, a divergência é registrada como divergência, não ajustada em silêncio.

## Mecanismo e limites

- Escrita sem leitura de volta é intenção, não registro. Caso concreto: duas execuções ao mesmo tempo escrevendo na mesma aba podem sobrescrever a linha uma da outra; a defesa é uma frente por vez no mesmo recurso e conferência do intervalo depois de escrever.
- Coluna nova muda o significado das linhas antigas: ao acrescentar coluna, a ficha registra a data e o que as linhas anteriores significam sem ela, em vez de fingir que sempre existiu.
- Número em planilha precisa de denominador: total sem dizer de quê, em que janela e com que critério de entrada é enfeite. A aba de execuções guarda o critério junto do resultado.
- Falha de registro não apaga o fato: se a escrita falhar, mantém-se o registro mínimo no lugar combinado e declara-se que a planilha não foi atualizada, sem inventar que foi.

## Segurança e testes

- Compartilhamento mínimo: só quem precisa ler ou escrever tem acesso; link público de planilha operacional é vazamento esperando acontecer.
- Dado pessoal só entra se a operação exigir, e nunca credencial, documento ou endereço completo em aba de registro.
- Teste mínimo ao ligar: escrever uma linha de teste marcada como teste, reler, apagar a linha de teste e registrar data e resultado na ficha.

## Erros comuns

- Escrever por cima da linha de outra execução por não conferir o intervalo antes e depois.
- Guardar total sem critério: soma sem janela nem denominador não se confere depois.
