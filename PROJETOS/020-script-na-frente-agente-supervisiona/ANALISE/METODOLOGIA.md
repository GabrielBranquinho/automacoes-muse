# ANALISE/METODOLOGIA.md — O que medir e como

Esta metodologia diz o que medir para saber se o desenho "script na frente, agente supervisiona" está cumprindo o papel — cortar leitura completa do agente nos dias sem fato, sem criar silêncio falso — e como fazer as contas fecharem. Serve para trocar "acho que economizei" por número contado com denominador, e para a auditoria periódica dos scripts ter critério em vez de impressão. Medição real é do registro privado de quem opera; aqui só há método e exemplo fictício declarado.

## Perguntas que a medição responde

1. **A coleta está viva?** Passagens registradas no período contra passagens esperadas pela cadência. Coleta agendada que não registra passagem é coleta morta, mesmo com script "instalado".
2. **Quanto silêncio houve?** Passagens em silêncio sobre o total de passagens: é a fração de dias em que o agente não gastou leitura nenhuma — a economia observável do desenho.
3. **Quantos despertares, e de que tipo?** Novidades e falhas separadas: novidade é o desenho funcionando; falha repetida na mesma superfície é coleta quebrada ou superfície fora do ar, e pede desfecho.
4. **Todo despertar teve desfecho?** Despertares com decisão registrada sobre o total de despertares. Despertar sem desfecho é trabalho que volta amanhã.
5. **A cobertura está completa?** Superfícies na coleta + superfícies fora declaradas contra o inventário de superfícies que importam. Superfície que nasceu e não entrou em nenhuma das duas listas é o furo que a auditoria procura.

## Definições e denominadores

- **Passagem:** uma execução completa do script na cadência combinada, registrada com horário e superfícies conferidas. Passagem esperada que não aparece no registro conta como ausência a explicar, não some do denominador.
- **Passagem em silêncio:** nenhuma divergência, nenhuma mudança de contagem e nenhuma falha de leitura. Silêncio prova "a regra não detectou mudança" — nunca "está tudo bem" em sentido amplo.
- **Despertar por novidade:** passagem com pelo menos uma divergência ou mudança de contagem entregue ao agente com o fato.
- **Despertar por falha:** passagem com pelo menos uma leitura impossível (arquivo ausente, página que não respondeu, padrão que não casou, tempo limite estourado). Passagem com novidade e falha conta nos dois tipos de fato, e o total de passagens continua fechando: silêncios + passagens com fato = total de passagens.
- **Leitura completa evitada:** passagem em silêncio em que, no desenho anterior, o agente teria lido as superfícies. É a unidade honesta de economia quando não há medição de tokens do ambiente.
- **Token economizado:** só se afirma com medição antes/depois no mesmo ambiente e janela comparável (mesmas superfícies, mesma cadência). Sem essa medição, declare leituras evitadas e taxa de silêncio — não converta impressão em número de tokens.

## Contas que precisam fechar

```text
passagens registradas = passagens em silêncio + passagens com novidade e/ou falha
taxa de silêncio = passagens em silêncio / passagens registradas
despertares com desfecho + despertares pendentes = total de despertares
superfícies na coleta + fora declaradas = superfícies do inventário
```

Se alguma conta não fecha, o defeito está no registro ou na cobertura — e é isso que a auditoria corrige, nunca um ajuste silencioso do número.

## Exemplo de medição preenchido (fictício)

Loja e números inventados, coerentes com o exemplo da [`SKILL.md`](../SKILL.md): coleta diária, 4 superfícies no início do mês e uma 5ª (perfil novo da loja) entrando no mesmo ciclo da criação, no meio do mês.

- Passagens esperadas no mês fictício: 30 (1 por dia). Passagens registradas: 30. Coleta viva, sem ausência a explicar.
- Passagens em silêncio: 26. Passagens com fato: 4 (3 novidades e 1 falha). Conta: 26 + 4 = 30. Taxa de silêncio: 26/30, cerca de 87%.
- Despertares: 4, todos com desfecho registrado (preço corrigido via fonte de verdade atualizada com aprovação; lista de reposição entregue, compra aguardando aprovação do dono; pedidos novos resumidos; indisponibilidade do fornecedor registrada). Despertares pendentes de decisão do agente: 0 — a compra aguardando o dono é pendência declarada do dono, não do desenho.
- Leituras completas evitadas: 26 (uma por passagem silenciosa). Leituras dirigidas do agente: 4. No desenho anterior seriam 30 leituras completas; a redução observável é de 30 para 4 leituras do agente. Token exato economizado: não afirmado, porque o exemplo fictício não tem medição de tokens antes/depois — e na operação real ele só entra com essa medição.
- Cobertura no fim do mês: 5 superfícies na coleta + 1 fora declarada (caixa de mensagens com login interativo, leitura do dono 2 vezes por semana) = 6 superfícies do inventário. Nenhuma superfície fora das duas listas.

Leitura honesta do exemplo: a taxa de silêncio alta diz que a regra fixa está absorvendo o caso comum; a falha única tratada como despertar diz que o silêncio não é falso por omissão de leitura; e a cobertura fechando diz que a superfície nova não ficou cega. Nenhum dos três números, sozinho, prova que "está tudo bem" com a loja — eles provam que o monitoramento está vivo, barato nos dias sem fato e sem furo conhecido de cobertura.

## Auditoria com critério

Na cadência combinada, o agente usa esta medição para auditar os scripts:

- **Taxa de silêncio de 100% por período longo** não é troféu: pode ser regra morta (padrão que não casa mais e a falha está sendo engolida) ou superfície que parou de mudar porque morreu. Conferir regra a regra contra a superfície real.
- **Falha repetida na mesma superfície** exige desfecho: corrigir extração/endereço ou declarar a superfície fora da coleta com caminho alternativo. Falha que vira paisagem treina o agente a ignorar despertar.
- **Novidade repetida sem desfecho** (mesma divergência acordando toda passagem) é decisão que não aconteceu: corrigir a superfície, atualizar a fonte de verdade com registro ou aceitar a divergência declarando nova regra — apagar o registro não é opção.
- **Superfície nova fora das listas** entra na coleta ou na lista de fora declaradas no mesmo ciclo da descoberta, com linha de base.

## Limites da medição

- Medição conta o que a regra enxerga: mudança real fora da regra fixa não aparece em nenhum número acima. Taxa de silêncio alta com regra mal escrita é silêncio falso bem medido — por isso a auditoria relê a regra contra a superfície, não só os números.
- Comparar taxa de silêncio entre períodos só vale com inventário e cadência comparáveis: superfície nova ou cadência nova muda o denominador, e a comparação precisa declarar isso.
- Número de operação real (preço, contagem, pedido) fica no registro privado; para arquivo público, no máximo medição agregada e datada, sem o dado específico — e exemplo fictício sempre declarado como fictício.
