# Como implementar uma automação

Implementar, aqui, é transformar uma ideia repetitiva num fluxo que outra pessoa consegue entender, ligar, testar e desligar sem depender da memória de quem criou. O caminho tem cinco passos, sempre nesta ordem: ficha, autorização, construção com dado fictício, teste com evidência e registro nas vitrines. Pular a ficha para "ganhar tempo" é como a automação nasce sem critério de pronto e morre sem ninguém saber se funcionava.

## Passo a passo

1. **Apresente a ficha.** Objetivo em uma frase, gatilho (o que dispara), conectores e ações, dados que atravessam e onde ficam, permissões necessárias, custos envolvidos, falhas previstas, como reverter, testes que provam e critérios de aceite. Use o [modelo de automação](../MODELOS/MODELO_AUTOMAÇÃO.md) e preencha cada campo ou declare "não se aplica" com o motivo.
2. **Combine autorização e resumo.** Quem aprova ação externa, o que pode rodar sozinho, o que nunca roda sem aprovação específica (gastar, publicar, enviar em nome de alguém, apagar) e quando o resumo de execução chega: a cada ciclo, só com novidade ou em horário combinado. Silêncio combinado é desenho; silêncio por esquecimento é falha.
3. **Construa com dado fictício.** Monte o fluxo inteiro com exemplos inventados e declarados, incluindo os casos feios: entrada vazia, duplicada, fora do formato e conector indisponível. Credencial só pelo cofre e pela via oficial de cada serviço.
4. **Teste e registre o resultado real.** Rode os cenários do [modelo de testes](../MODELOS/MODELO_TESTES.md), confira o resultado na fonte por leitura de volta e registre data, entrada, esperado, obtido e evidência. Teste que não rodou não é teste aprovado.
5. **Atualize as vitrines por último.** Catálogo, dashboard e changelog só mudam depois de implementado e testado, com contagem conferida na fonte. Anunciar antes de provar é como a vitrine passa a mentir.

## Exemplo preenchido (fictício)

Uma clínica veterinária fictícia quer lembrete de vacina vencendo. Ficha: objetivo "avisar a recepção 7 dias antes do vencimento", gatilho "toda segunda às 8h", conectores "planilha de pacientes e e-mail interno", dados "nome do animal e data da vacina, só no registro privado", custo "nenhum além das contas existentes", falha prevista "planilha fora do ar: registrar e avisar a recepção manualmente", reversão "desligar o agendamento", aceite "lista da semana confere com a planilha em 3 segundas seguidas". O teste com 6 animais fictícios encontrou 2 vencendo na janela e 1 com data em formato trocado, que entrou como caso feio permanente. Só depois das 3 semanas conferidas a automação entrou no catálogo interno da clínica.

## Limites e erros comuns

- Automatizar processo que ninguém entende manual: o fluxo só acelera a confusão. Primeiro o procedimento escrito e executado à mão uma vez; depois o agente.
- Critério de aceite vago ("funcionar bem") não reprova nada. Aceite bom é contável: quantos itens, em que janela, conferidos contra qual fonte.
- Permissão ampla "para não travar" é risco sem benefício: cada conector entra com o mínimo que o fluxo usa, e a ficha declara o que ele não pode fazer.
- Implementação sem plano de parada: toda automação nasce sabendo como pausa, quem pausa e o que acontece com o que estava no meio.
