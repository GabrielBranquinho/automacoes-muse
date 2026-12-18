# Limitações — Central de Monitoramento

## Para que serve este arquivo, em linguagem simples

Este arquivo diz o que o painel da Central de Monitoramento **não** prova, mesmo atualizado no menor intervalo entre as automações monitoradas. Ele serve para você não confundir "painel verde" com "sistema saudável": o painel mostra o estado que as fontes registraram, e a distância entre estado registrado e realidade é exatamente onde moram os limites abaixo.

## O que este projeto não promete

Não prova que uma automação externa executou se a fonte não registrou a execução. Não executa nada por conta própria — refresh lê e exibe estado, nunca dispara a automação monitorada. E não substitui o registro de cada projeto: painel é leitura consolidada, não fonte de verdade nova.

## Limite 1 — Fonte silenciosa parece fonte saudável

**Caso concreto (fictício):** uma automação diária para de rodar na segunda porque o agendamento foi pausado sem querer. O painel continua mostrando "última execução: domingo, resultado ok" a semana inteira. Quem olha o verde conclui que está tudo bem; na verdade, nada roda há cinco dias.

**Por que acontece:** o painel exibe o último estado registrado. Ausência de registro novo é ambígua: pode ser "nada mudou" ou "nada rodou", e os dois têm a mesma cara se o painel não mostrar idade da informação.

**Mitigação e rede de segurança:** cada item mostra última execução, próximo disparo e resultado, e item sem evidência recente aparece como **"não verificado"**, nunca como "ok". Fato verificado e estado presumido são separados visualmente. A pergunta que o painel responde é "o que as fontes registraram e quando", e a data faz parte da resposta.

## Limite 2 — Refresh no menor intervalo ainda é foto, não filme

**Caso concreto (fictício):** suas automações rodam a cada 2 horas, 6 horas e 1 dia; o painel atualiza a cada 2 horas, o menor intervalo. Uma falha que acontece e se resolve entre duas atualizações — ou uma falha que começa um minuto depois da atualização — só aparece na foto seguinte. Quem trata o painel como tempo real toma decisão com informação de até 2 horas atrás achando que é de agora.

**Por que acontece:** atualizar mais rápido que a automação mais frequente não cria informação nova, só relê a mesma fonte. O menor intervalo é o ponto de equilíbrio entre frescor e ruído, não eliminação do atraso.

**Mitigação e rede de segurança:** a regra de refresh é explícita e recalculada ao criar, pausar ou remover automação — se surgir uma automação de 15 minutos, o painel passa a atualizar nesse ritmo ou declara por que não. Falha crítica e incidente de segurança não esperam o refresh: são alerta imediato, fora do ciclo do painel.

## Limite 3 — Editar o painel à mão quebra a geração automática

**Caso concreto (fictício):** você corrige um status direto no painel para "arrumar rápido". Na atualização seguinte, o gerador sobrescreve sua correção — ou pior, a edição manual quebra o formato que o script espera e o painel para de atualizar sem avisar, congelado numa foto antiga com cara de atual.

**Por que acontece:** painel gerado por template ou script tem um dono: o gerador. Edição manual cria duas fontes de verdade disputando o mesmo arquivo.

**Mitigação e rede de segurança:** painel só se gera pelo template/script; correção de estado se faz na fonte (o registro do projeto) e o painel reflete na atualização seguinte. Se a geração falhar, a falha aparece como divergência aberta no próprio painel ou como alerta — painel congelado em silêncio é o pior estado possível, porque parece monitoramento funcionando.

## Limite 4 — Divergência entre fontes não se resolve sozinha

**Caso concreto (fictício):** o repositório diz que um projeto tem 12 itens, as notas dizem 11 e a planilha diz 12. O painel mostra os três números. Sem regra, alguém escolhe o número mais conveniente e a divergência some do relatório sem ter sido resolvida na realidade.

**Por que acontece:** cada destino (repositório, notas, arquivos) é atualizado por rotinas diferentes, em momentos diferentes. Divergência é sintoma normal de sistema com várias fontes — e também o primeiro sinal de rotina quebrada.

**Mitigação e rede de segurança:** auditores por destino comparam o que cada fonte diz e registram a divergência sem corrigir por conta própria no modo sombra: primeiro enxergar, depois decidir. Divergência aberta é item visível do painel, com data de abertura, até ser resolvida na fonte e confirmada por leitura de volta.

## Limite 5 — Quem analisa não pode ser quem audita a análise

**Caso concreto (fictício):** a mesma rotina que produz a análise contínua do sistema também audita a própria análise e conclui, toda semana, que está tudo coerente. Um erro sistemático de contagem passa meses sem ser visto, porque o auditor compartilha o ponto cego do analisado.

**Por que acontece:** verificação feita pelo mesmo papel que produziu o trabalho tende a repetir as mesmas premissas. É o limite clássico de "quem faz não verifica".

**Mitigação e rede de segurança:** análise contínua e auditoria são papéis separados, em sequência: um produz, outro confere na fonte. O painel mostra os dois resultados sem fundir os papéis, e divergência entre análise e auditoria é registrada como divergência, não como derrota de um dos lados.

## Limite 6 — Painel público e painel útil disputam o mesmo espaço

**Caso concreto (fictício):** você publica o painel para mostrar seu sistema. Para ser útil para você, ele mostraria nomes de automações, horários, falhas e valores; para ser seguro em público, ele não pode mostrar dado pessoal, credencial, documento nem valor privado — e mesmo sem isso, revela sua rotina inteira para quem souber ler.

**Por que acontece:** monitoramento detalhado é, por natureza, um mapa da sua operação. Visibilidade e exposição são a mesma informação vista de lados opostos.

**Mitigação e rede de segurança:** visibilidade é decisão da entrevista de adaptação, com lista explícita do que nunca aparece. Painel público, se existir, é versão reduzida e gerada separadamente — nunca o painel privado com itens escondidos na pressa. Na dúvida, privado: painel que só você vê continua cumprindo a função.

## Como usar estes limites na prática

1. **Ao olhar o painel:** leia a data da última execução antes do status. Verde velho é "não verificado" com maquiagem.
2. **Ao criar ou pausar automação:** confira se o intervalo do painel foi recalculado. Limite 2 nasce de esquecer esse passo.
3. **Ao ver divergência:** trate como informação, não como sujeira. Divergência registrada e datada é o painel funcionando; divergência sumida sem correção na fonte é o painel falhando.

## Resumo em uma frase

A Central garante leitura consolidada e datada do que as fontes registraram, com divergência visível e papéis separados; ela não prova execução que a fonte não registrou, não roda em tempo real e não conserta a fonte por você.
