# 020 — Script na frente, agente supervisiona

Um vigia noturno confere portas e janelas por uma lista fixa. Se está tudo como a lista manda, ele não telefona para ninguém. Se uma porta está aberta — ou se ele não conseguiu chegar até uma porta para conferir — aí sim ele liga para o responsável e diz exatamente o que viu.

Este projeto aplica o mesmo desenho a monitoramento com agente de IA. Em vez de o agente acordar de tempos em tempos, ler todas as superfícies de novo e concluir "nada mudou" (pagando tokens por cada leitura dessas), um **script local** fica na frente: coleta e compara por regra fixa — contar, comparar número com a fonte de verdade, procurar um texto, conferir se a página responde — e fica em **silêncio quando não há novidade, com zero tokens de modelo** naquela passagem. Novidade, divergência ou falha de leitura acordam o agente com o fato já coletado. O script nunca decide significado; decidir o que o fato quer dizer continua sendo trabalho do agente e do dono.

- Categoria: governança / método
- Dificuldade: média (script simples e agendamento; o trabalho real é escrever a regra fixa de cada superfície e manter a fonte de verdade única)
- Estado: método documentado e reproduzível nesta pasta, com script modelo comentado, modo seco e autoteste sobre dados fictícios

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e copie para a pasta de skills do seu agente. Ela traz o desenho completo: as três regras (silêncio sem novidade; falha de leitura é novidade; superfície nova entra na coleta no mesmo ciclo), a entrevista de adaptação e os portões.
2. Liste as superfícies que hoje o agente lê em rotina (páginas, arquivos, planilhas, formulários, perfis) e escreva, para cada uma, a pergunta mecânica exata e onde mora a fonte de verdade do valor esperado. O que for julgamento continua leitura do agente, declarado.
3. Copie [`TEMPLATES/coleta-modelo.py`](TEMPLATES/coleta-modelo.py) e troque os placeholders: superfícies, regras, valores esperados, arquivo de estado e, se o seu ambiente tiver, o comando que acorda o agente. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) à sua cadência, autonomia e auditoria.
4. Teste em modo seco antes de agendar: o autoteste embutido prova silêncio sem mudança, despertar com fato na divergência e falha de leitura tratada como novidade, tudo sobre dados fictícios.
5. Agende o script na cadência escolhida e ligue a saída ao despertar do agente: saída vazia não acorda ninguém; saída com fato acorda com o fato anexado. A primeira passagem registra a linha de base em silêncio.
6. Feche com [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) e meça com [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md): passagens, silêncios, despertares e falhas com denominador, sem inventar economia.

## Exemplo de uso completo (fictício)

Loja, valores e tempos abaixo são inventados para mostrar o caminho inteiro.

**Entrada.** Uma loja fictícia de bicicletas monitorava quatro superfícies todo dia com o agente lendo tudo: página de preços do site, planilha de estoque, formulário de pedidos e página de status do fornecedor. Quase sempre, a conclusão era "nada mudou" — depois de pagar a leitura completa.

**O que acontece.** Cada superfície vira regra fixa do script: preço do item "revisão completa" igual ao da fonte de verdade local (R$ 180); contagem de itens abaixo do estoque mínimo igual a 0; total de respostas do formulário comparado com a passagem anterior; página de status contendo o texto "operacional". O script roda uma vez por dia às 8h e a primeira passagem grava a linha de base sem acordar ninguém. Num mês fictício de 30 passagens, 26 ficam em silêncio com zero tokens de modelo. Três divergências acordam o agente com o fato coletado: preço na página em R$ 195 contra R$ 180 da fonte (o agente confere na página e pede aprovação do dono antes de corrigir, porque preço público é decisão comercial), estoque com 2 itens abaixo do mínimo (lista de reposição preparada e registrada) e 4 pedidos novos desde a passagem anterior (pedidos lidos e resumidos). Uma falha de leitura — a página de status não respondeu no tempo limite — também acorda o agente, dizendo "não consegui ler", em vez de virar silêncio falso. A conta fecha: 26 + 3 + 1 = 30 passagens; o agente fez 4 leituras dirigidas em vez de 30 leituras completas. No meio do mês, a loja cria um perfil numa rede social e ele entra na configuração do script no mesmo ciclo, com linha de base registrada.

**Resultado entregue.** Monitoramento diário mantido, custo de modelo só nos dias com fato para julgar, e o dia em que a leitura falhou produziu um despertar — não um "tudo bem" por omissão.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — o desenho completo e autossuficiente: analogia, regras, entrevista, passo a passo, mecanismo técnico, exemplo, limites e privacidade.
- [`TEMPLATES/coleta-modelo.py`](TEMPLATES/coleta-modelo.py) — script modelo comentado em português, só com placeholders, modo seco e autoteste fictício (extra declarado além dos 11 arquivos do padrão).
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo da passagem silenciosa ao despertar com fato e ao desfecho registrado.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — superfícies, regras, cadência, autonomia e auditoria comentados, só com placeholders.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de registro de passagens e desfechos, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — critério de pronto verificável item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — o que medir (silêncio, despertares, falhas) com denominador e contas que fecham.
- [`TESTES.md`](TESTES.md) — roteiro executável de testes, distinto de resultado medido.
- [`LIMITACOES.md`](LIMITACOES.md) — o que o método não promete, com caso concreto e mitigação.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em arquivo público e o que fazer se vazar.

## Como funciona por dentro (técnico)

O script é um programa comum, sem modelo de linguagem: lê cada superfície da configuração (arquivo local ou requisição HTTP simples com tempo limite), extrai o valor pela regra declarada e compara com o esperado ou com a passagem anterior guardada num arquivo de estado. Cada superfície cai numa de três classes — igual, diferente, ilegível — e a passagem só produz saída se houver "diferente" ou "ilegível", com código de saída distinto por classe para o agendador decidir acordar o agente sem interpretar texto. O script imprime fato com os dois lados da comparação ("encontrado 195; esperado 180"), nunca interpretação. Exceção, tempo limite estourado e padrão de extração que não casa são falha de leitura e acordam o agente — nunca viram "sem mudança". O agente, ao acordar, confere o fato na superfície pela via oficial antes de concluir, decide o significado, age dentro da autonomia combinada ou pede aprovação, e registra o desfecho. Periodicamente, o agente audita os scripts contra as superfícies reais: formato mudou, script corrige; superfície nova, entra na coleta.

## Limites honestos

- Silêncio prova "a regra não detectou mudança", não prova "está tudo bem": mudança real fora da regra fixa passa despercebida, e por isso auditoria periódica e leitura completa ocasional continuam existindo onde couber.
- Nem toda superfície aceita coleta por script: login interativo, captcha, conteúdo só em imagem ou aplicativo fechado ficam fora da lista, declarados, com caminho alternativo de conferência — o desenho não finge cobertura total nem contorna barreira de acesso.
- Economia depende da taxa real de novidade: superfície que muda todo dia acorda o agente todo dia. O desenho para de cobrar leitura nos dias sem fato; ele não cria economia onde há fato diário para julgar.
- Extração de página pública é frágil: layout muda sem aviso. A defesa é a quebra aparecer como falha que acorda o agente e a auditoria corrigir o padrão, com o intervalo sem conferência válida registrado.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md). Gastar qualquer valor e decisão comercial ou sensível continuam sempre do dono, mesmo com novidade urgente na mão.
