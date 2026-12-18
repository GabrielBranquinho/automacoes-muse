# 020 — Script na frente, agente supervisiona

Um vigia noturno confere portas e janelas por uma lista fixa. Se está tudo como a lista manda, ele não telefona para ninguém. Se uma porta está aberta — ou se ele não conseguiu chegar até uma porta para conferir — aí sim ele liga para o responsável e diz exatamente o que viu.

Este projeto aplica o mesmo desenho a monitoramento com agente de IA. Em vez de o agente acordar de tempos em tempos, ler todas as superfícies de novo e concluir "nada mudou" (pagando tokens por cada leitura dessas), um **script local** fica na frente: coleta e compara por regra fixa — contar, comparar número com a fonte de verdade, procurar um texto, conferir se a página responde — e fica em **silêncio quando não há novidade, com zero tokens de modelo** naquela passagem. Novidade, divergência ou falha de leitura acordam o agente com o fato já coletado. O script nunca decide significado; decidir o que o fato quer dizer continua sendo trabalho do agente e do dono.

- Categoria: governança / método
- Dificuldade: média (script simples e agendamento; o trabalho real é escrever a regra fixa de cada superfície e manter a fonte de verdade única)
- Estado: método documentado e reproduzível nesta pasta, com script modelo comentado, modo seco e autoteste sobre dados fictícios

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e copie para a pasta de skills do seu agente. Ela traz o desenho completo: as três regras (silêncio sem novidade; falha de leitura é novidade; superfície nova entra na coleta no mesmo ciclo), a entrevista de adaptação e os portões.
2. Liste as superfícies que hoje o agente lê em rotina (páginas, arquivos, planilhas, formulários, perfis) e escreva, para cada uma, a pergunta mecânica exata e onde mora a fonte de verdade do valor esperado. O que for julgamento continua leitura do agente, declarado.
3. Copie [`TEMPLATES/coleta-modelo.py`](TEMPLATES/coleta-modelo.py) e crie a sua configuração JSON a partir de [`CONFIG.example.yaml`](CONFIG.example.yaml): o script lê a mesma estrutura documentada lá (`coleta.*` com arquivo de estado, arquivo de registro e tempo limite, e `superficies` no topo), convertida para JSON — o CONFIG traz um exemplo JSON preenchido fictício com o formato exato aceito. Quem acorda o agente não é o script: é o hook ou agendador que o executa, lendo o código de saída e a saída impressa; o campo `como_acorda_agente` só documenta qual é esse hook no seu ambiente, e o script nunca executa esse comando.
4. Teste em modo seco antes de agendar: o autoteste embutido prova silêncio sem mudança (com linha de registro gravada), despertar com fato na divergência — inclusive divergência já na estreia — e falha de leitura tratada como novidade, tudo sobre dados fictícios. Modo seco não grava estado nem registro, mas imprime os fatos e devolve o código da passagem: ele só não acorda ninguém rodando fora do hook/agendador.
5. Agende o script na cadência escolhida e ligue a saída ao despertar do agente: saída vazia não acorda ninguém; saída com fato acorda com o fato anexado. Na primeira passagem, superfície de contagem (`contagem-mudou`) grava a linha de base em silêncio, porque ainda não há passagem anterior com que comparar; superfície com valor esperado (`numero-igual`, `texto-contem`, `no-ar`) já confere desde a estreia, e divergência ou falha nela acorda com o fato.
6. Feche com [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) e meça com [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md): passagens, silêncios, despertares e falhas com denominador, sem inventar economia.

## Exemplo de uso completo (fictício)

Loja, valores e tempos abaixo são inventados para mostrar o caminho inteiro.

**Entrada.** Uma loja fictícia de bicicletas monitorava quatro superfícies todo dia com o agente lendo tudo: página de preços do site, planilha de estoque, formulário de pedidos e página de status do fornecedor. Quase sempre, a conclusão era "nada mudou" — depois de pagar a leitura completa.

**O que acontece.** Cada superfície vira regra fixa do script: preço do item "revisão completa" igual ao da fonte de verdade local (R$ 180); contagem de itens abaixo do estoque mínimo igual a 0; total de respostas do formulário comparado com a passagem anterior; página de status contendo o texto "operacional". O script roda uma vez por dia às 8h; na primeira passagem, o formulário (contagem) grava a linha de base em silêncio, e preço, estoque e status já conferem contra o esperado — e batem, então a estreia também fica em silêncio, com a linha de registro gravada. Num mês fictício de 30 passagens, 26 ficam em silêncio com zero tokens de modelo. Três divergências acordam o agente com o fato coletado: preço na página em R$ 195 contra R$ 180 da fonte (o agente confere na página e pede aprovação do dono antes de corrigir, porque preço público é decisão comercial), estoque com 2 itens abaixo do mínimo (lista de reposição preparada e registrada) e 4 pedidos novos desde a passagem anterior (pedidos lidos e resumidos). Uma falha de leitura — a página de status não respondeu no tempo limite — também acorda o agente, dizendo "não consegui ler", em vez de virar silêncio falso. A conta fecha: 26 + 3 + 1 = 30 passagens; o agente fez 4 leituras dirigidas em vez de 30 leituras completas. No meio do mês, a loja cria um perfil numa rede social e ele entra na configuração do script no mesmo ciclo, com regra de contagem de publicações: a primeira coleta dele grava a linha de base em silêncio (se a regra fosse contra valor esperado, divergência já na estreia acordaria com o fato).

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

O script é um programa comum, sem modelo de linguagem: lê a configuração JSON na estrutura documentada no [`CONFIG.example.yaml`](CONFIG.example.yaml) (`coleta.*` e `superficies` no topo), lê cada superfície (arquivo local ou requisição HTTP simples com o tempo limite de `coleta.tempo_limite_segundos`), extrai o valor pela regra declarada e compara com o esperado ou com a passagem anterior guardada num arquivo de estado. Cada superfície cai numa de três classes — igual, diferente, ilegível — e a passagem só produz saída se houver "diferente" ou "ilegível", com código de saída distinto por classe (0 silêncio, 10 novidade, 20 falha; havendo os dois, 20, com os dois fatos impressos) para o hook/agendador decidir acordar o agente sem interpretar texto. Toda passagem real grava uma linha no arquivo de registro (`coleta.onde_registro`), inclusive a silenciosa: é essa linha que prova que a coleta rodou. Configuração ou estado ilegíveis também são falha tratada com código 20, nunca silêncio nem erro solto. O script imprime fato com os dois lados da comparação ("encontrado 195; esperado 180"), nunca interpretação. Exceção, tempo limite estourado e padrão de extração que não casa são falha de leitura e acordam o agente — nunca viram "sem mudança". O agente, ao acordar, confere o fato na superfície pela via oficial antes de concluir, decide o significado, age dentro da autonomia combinada ou pede aprovação, e registra o desfecho. Periodicamente, o agente audita os scripts contra as superfícies reais: formato mudou, script corrige; superfície nova, entra na coleta.

## Limites honestos

- Silêncio prova "a regra não detectou mudança", não prova "está tudo bem": mudança real fora da regra fixa passa despercebida, e por isso auditoria periódica e leitura completa ocasional continuam existindo onde couber.
- Nem toda superfície aceita coleta por script: login interativo, captcha, conteúdo só em imagem ou aplicativo fechado ficam fora da lista, declarados, com caminho alternativo de conferência — o desenho não finge cobertura total nem contorna barreira de acesso.
- Economia depende da taxa real de novidade: superfície que muda todo dia acorda o agente todo dia. O desenho para de cobrar leitura nos dias sem fato; ele não cria economia onde há fato diário para julgar.
- Extração de página pública é frágil: layout muda sem aviso. A defesa é a quebra aparecer como falha que acorda o agente e a auditoria corrigir o padrão, com o intervalo sem conferência válida registrado.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md). Gastar qualquer valor e decisão comercial ou sensível continuam sempre do dono, mesmo com novidade urgente na mão.
