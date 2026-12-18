# Registro da Central de Monitoramento — modelo

Este arquivo é um **modelo para copiar e preencher** a cada item acompanhado pela central. Ele serve para qualquer pessoa, com qualquer conjunto de automações: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Quem tem várias automações — agentes, tarefas agendadas, conexões, monitores — perde o fio: qual rodou por último, qual falhou em silêncio, qual está esperando aprovação. Olhar cada uma no seu lugar é o trabalho que a central elimina: um painel único mostrando o estado de tudo.

Este registro é a **fonte das linhas do painel**: uma linha por item monitorado, com frequência, última execução, resultado e divergências abertas. O painel é a vista; este registro é o dado. A regra que sustenta os dois é simples e rígida: item sem evidência recente aparece como **"não verificado"**, nunca como "ok". Painel que afirma estado sem leitura recente é pior que painel nenhum, porque transforma desconhecimento em confiança falsa.

## Como preencher, campo a campo

Copie a tabela abaixo e acrescente uma linha por item. Abaixo dela, a explicação de cada coluna.

```markdown
| item | tipo | dono | frequência | última execução | resultado | divergências | próximo disparo | verificado em |
|---|---|---|---|---|---|---|---|---|
| <nome da automação/agendamento/conexão> | <agente / agendamento / conexão / tarefa> | <quem responde por ele> | <intervalo> | <data e hora, ou "nunca"> | <ok / falhou / aguardando / não verificado> | <divergência aberta ou "nenhuma"> | <data e hora previstas> | <data e hora da leitura> |
```

- **item** e **tipo**: o que está sendo monitorado e de que natureza ele é. Automação, agendamento, conexão e tarefa falham de jeitos diferentes; o tipo diz onde procurar quando algo quebra.
- **dono**: quem responde pelo item — a pessoa ou o papel que decide quando ele falha. Item sem dono é item que ninguém conserta.
- **frequência**: de quanto em quanto tempo o item roda ou deveria rodar. É esta coluna que alimenta a regra de refresh do painel (abaixo).
- **última execução**: data e hora da última vez que o item rodou de verdade, lidas da fonte dele — não a hora em que o painel foi atualizado. Item que nunca rodou registra "nunca", não uma data inventada.
- **resultado**: ok, falhou, aguardando (aprovação, janela, dependência) ou **não verificado**. "Não verificado" é resultado legítimo e obrigatório quando não há evidência recente; ele nunca é promovido a "ok" por otimismo.
- **divergências**: o que as fontes dizem de diferente sobre o mesmo item — por exemplo, o repositório mostra uma contagem e as notas mostram outra. Divergência é registrada com as duas versões e a data, sem corrigir por conta própria no modo sombra: quem corrige é o dono do item, com a divergência na frente.
- **próximo disparo**: quando o item roda de novo, se houver agendamento. É o que separa "parado porque falhou" de "parado porque ainda não é a hora".
- **verificado em**: quando esta linha foi conferida na fonte. É a coluna que dá idade ao dado: resultado "ok" verificado há três dias vale menos que "não verificado" de agora, e o painel deve mostrar isso.

## O mecanismo por trás do registro (técnico)

**Refresh no menor intervalo.** O painel atualiza no menor intervalo entre os itens monitorados: se a automação mais frequente roda a cada 15 minutos, o painel não pode atualizar de hora em hora, senão mostra estado vencido como se fosse atual. Ao criar, pausar ou remover item, o mínimo é recalculado — intervalo desatualizado é defeito clássico: surge uma automação mais frequente e o painel continua no ritmo antigo. **Refresh só lê**: atualizar o painel nunca executa a automação monitorada; ele lê estado e exibe. **Papéis separados**: quem analisa o sistema e quem audita a análise são papéis diferentes, e os auditores por destino (repositório, notas, arquivos) comparam fontes e registram divergência sem corrigir no modo sombra. O painel é gerado sempre pelo template/script a partir deste registro — editar o painel à mão quebra a geração automática e a próxima atualização apaga a edição ou, pior, diverge dela em silêncio.

## Limites, com caso concreto

- O painel mostra o estado **registrado nas fontes**; não prova que uma automação externa executou se a fonte não registrou. Caso concreto: um serviço externo pode ter rodado e falhado sem deixar registro acessível — a linha correta é "não verificado", e fingir "ok" esconderia exatamente a falha que a central existe para revelar.
- Item monitorado com frequência longa (semanal, mensal) fica "ok" por dias sem evidência nova. Isso é esperado e declarado pela coluna "verificado em"; o limite é do desenho, não um defeito a maquiar.
- Painel público não mostra dado pessoal, credencial, documento nem valor privado. Se o painel for visível para outras pessoas, este registro é filtrado antes de virar vista — o que não pode aparecer nunca entra na linha.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
| item | tipo | dono | frequência | última execução | resultado | divergências | próximo disparo | verificado em |
|---|---|---|---|---|---|---|---|---|
| triagem de vagas | agendamento | agente | 6 h | 2026-01-15 08:02 | ok | nenhuma | 2026-01-15 14:00 | 2026-01-15 08:05 |
| coleta de preços | automação | agente | 15 min | 2026-01-15 08:00 | falhou — fonte fora do ar, sem retry em loop | painel mostrava "ok" da leitura anterior; corrigido para falhou nesta verificação | 2026-01-15 08:15 | 2026-01-15 08:05 |
| conexão com planilha | conexão | dono | sob demanda | 2026-01-12 19:40 | não verificado — sem leitura desde 2026-01-12 | nenhuma conhecida | — | 2026-01-15 08:05 |
```

Neste exemplo, o refresh do painel é de 15 minutos, porque esse é o menor intervalo entre os itens. Se a coleta de preços for pausada, o mínimo passa a ser 6 horas e o refresh é recalculado.

## Regras deste registro

- **"Não verificado" nunca vira "ok"** sem leitura nova na fonte. Estado presumido e fato verificado são colunas diferentes na prática, mesmo dividindo a mesma célula de resultado.
- **Divergência se registra, não se maquia.** As duas versões, com fonte e data; a correção é decisão do dono do item.
- **Falha crítica e incidente de segurança são aviso imediato**; rotina sem novidade é resumo curto no ciclo combinado. Silêncio que parece execução é proibido: se nada rodou, o registro diz que nada rodou.
- **Credencial nunca entra** neste registro nem no painel, em nenhuma coluna.
