---
name: script-na-frente-agente-supervisiona
description: Desenho de monitoramento em que um script local coleta e compara superfícies por regra fixa e fica em silêncio sem novidade (zero tokens de modelo), acordando o agente só com novidade, divergência ou falha de leitura — o script nunca decide significado, o julgamento continua do agente.
---

# Script na frente, agente supervisiona

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA (Muse, Claude Code ou outra) e peça para executar. A IA deve fazer a entrevista de adaptação abaixo antes de começar e nunca presumir os dados do autor original. Genérico aqui significa **adaptável por placeholders**, nunca raso: o método vem completo, com mecanismo, exemplo preenchido e limites; os valores são os seus.

## O que é, em linguagem simples

Imagine um vigia noturno que passa de hora em hora conferindo portas e janelas de um prédio. Ele não decide nada sobre o prédio: só confere uma lista fixa — porta fechada, janela fechada, luz apagada. Se está tudo como a lista manda, ele não telefona para ninguém. Se uma porta está aberta, ou se ele não conseguiu chegar até uma porta para conferir, aí sim ele liga para o responsável e diz exatamente o que viu: "porta dos fundos aberta" ou "não consegui verificar a porta dos fundos".

Com agente de IA é igual, e o desperdício que este desenho corta é concreto: muita automação acorda o agente de tempos em tempos para ele **ler tudo de novo e concluir que nada mudou**. Cada leitura dessas custa tokens, tempo e atenção, e a conclusão quase sempre é "tudo igual". A conferência "mudou ou não mudou?" é regra fixa — contar, comparar número, procurar um texto, conferir se a página responde. Regra fixa não precisa de modelo de linguagem: precisa de um script.

O desenho é este: **o script fica na frente**, coletando e comparando por regra fixa, em silêncio quando não há novidade — silêncio significa zero tokens de modelo gastos naquela passagem. **O agente supervisiona**: ele só acorda quando o script encontra novidade, divergência ou falha de leitura, e acorda recebendo o fato já coletado ("o preço na página é R$ 195, a fonte de verdade diz R$ 180"), não um pedido genérico de "dá uma olhada". Decidir o que o fato significa — corrigir a página, atualizar a fonte, ignorar com registro, perguntar ao dono — é julgamento, e julgamento continua do agente e do dono. O script nunca decide significado.

Três regras sustentam o desenho inteiro:

1. **Script coleta e compara; sem novidade, silêncio e zero tokens.** Se o script "avisa" todo dia que está tudo bem, ele virou só um mensageiro caro do mesmo desperdício.
2. **Falha de leitura é novidade, nunca "tudo bem" por omissão.** Página que não respondeu, arquivo que sumiu, formato que mudou: o script acorda o agente dizendo o que não conseguiu ler. O erro mais perigoso de monitoramento é o silêncio que parece saúde.
3. **Superfície nova entra na coleta no mesmo ciclo em que é criada.** Criou uma página, um perfil, um formulário novo? Ele entra na lista do script no mesmo ciclo — regra de contagem grava linha de base em silêncio na primeira coleta; regra contra valor esperado já confere desde a estreia, e divergência nela acorda com o fato. Senão o monitoramento fica cego justamente para o que acabou de nascer, que é onde o erro aparece primeiro.

## Quando usar / quando não usar

**Use quando:**

- Você tem uma rotina de monitoramento ou conferência periódica em que a pergunta de cada passagem é mecânica: o número bate com a fonte de verdade? O texto esperado continua lá? A contagem mudou desde a última passagem? A superfície está no ar?
- O agente hoje gasta leitura completa (e tokens) em passagens que quase sempre concluem "nada mudou".
- As superfícies observadas são legíveis por script de forma legítima: página pública, arquivo local, planilha ou API que você tem direito de consultar, exportação agendada.
- Você consegue escrever a regra de comparação sem ambiguidade: valor esperado, tolerância, o que conta como divergência e o que conta como falha.

**Não use quando:**

- A pergunta da passagem é de julgamento disfarçada de conferência: "o texto continua bom?", "o comentário é ofensivo?", "a oferta vale a pena?". Isso é leitura do agente; script pode coletar o material, mas não pode concluir por ele.
- A superfície só é legível com login interativo, captcha ou contorno de proteção. Script de coleta não é ferramenta para furar barreira de acesso: superfície assim fica declarada fora da coleta, com conferência do agente ou do dono na cadência que couber.
- Não existe fonte de verdade para comparar. Sem valor esperado ou passagem anterior registrada, o script só consegue dizer "li um número", e número solto não é conferência.
- A ação diante da novidade é automática e irreversível (gastar, publicar, apagar, enviar em nome de alguém). O script acorda; quem decide e quem aprova continuam sendo agente e dono, com os portões de sempre.

## Entrevista de adaptação

Antes de escrever qualquer script, o agente pergunta e registra as respostas na configuração abaixo:

1. Quais superfícies você quer vigiar (páginas, arquivos, planilhas, formulários, perfis, endpoints) e qual é a regra fixa de cada uma: valor esperado, contagem, texto que precisa existir, ou mudança desde a passagem anterior?
2. Onde mora a fonte de verdade de cada valor esperado, e quem pode alterá-la? (Se a fonte muda sem registro, toda divergência vira discussão em vez de fato.)
3. Qual é a cadência de cada coleta e o custo aceitável de atraso entre a mudança acontecer e o agente saber?
4. Como o agente é acordado no seu ambiente (comando, hook, agendamento que lê a saída do script) e onde a saída com a novidade fica registrada?
5. O que o agente pode fazer sozinho ao acordar com cada tipo de novidade, e o que exige aprovação do dono antes (gastar, publicar, responder alguém, corrigir superfície pública)?
6. Com que frequência o agente audita os scripts de coleta (formato da superfície mudou, regra ficou velha, superfície nova fora da lista) e onde essa auditoria fica registrada?

## Configuração de exemplo (placeholders)

A estrutura abaixo é a mesma do [`CONFIG.example.yaml`](CONFIG.example.yaml) deste projeto, e é ela que o script modelo lê convertida para JSON (`coleta.*` e `superficies` no topo; o CONFIG traz exemplo JSON preenchido fictício com o formato exato aceito):

```yaml
coleta:
  cadencia: "<ex.: 1x/dia às 08:00, ou a cada 6 horas>"
  onde_registro: "<arquivo privado onde o script grava a linha de cada passagem, inclusive a silenciosa>"
  arquivo_estado: "<caminho privado do estado da coleta (linhas de base)>"
  como_acorda_agente: "<hook/agendador do seu ambiente que executa o script e acorda o agente; vazio = ninguém acorda automaticamente, só registra e imprime>"
  tempo_limite_segundos: 15
superficies:
  - nome: "<nome curto da superfície>"
    tipo: "<texto-contem | numero-igual | contagem-mudou | no-ar>"
    fonte: "<URL pública ou caminho de arquivo que você pode ler>"
    padrao: "<padrão que captura o número, para numero-igual e contagem-mudou>"
    esperado: "<valor/texto da fonte de verdade; em contagem-mudou, a passagem anterior>"
    fonte_de_verdade: "<onde o valor esperado mora e quem altera>"
fora_da_coleta:
  - nome: "<superfície que o script não lê>"
    motivo: "<julgamento, login interativo, captcha, só imagem...>"
    caminho_alternativo: "<leitura do agente, conferência do dono...>"
    cadencia: "<ex.: semanal>"
ao_acordar:
  agente_pode_sozinho: "<ex.: ler a superfície, comparar, registrar, preparar correção>"
  exige_aprovacao_do_dono: "<gastar, publicar, responder terceiros, apagar — sempre>"
auditoria_dos_scripts:
  cadencia: "<ex.: mensal, ou junto da revisão geral do sistema>"
  onde_registra: "<registro privado da auditoria>"
```

Quem lê o quê, sem ambiguidade: o script lê `coleta.arquivo_estado`, `coleta.onde_registro`, `coleta.tempo_limite_segundos` e `superficies` (nome, tipo, fonte, padrão, esperado). `coleta.cadencia` é do agendador; `coleta.como_acorda_agente` documenta qual hook/agendador acorda o agente — o script nunca executa esse comando; `fonte_de_verdade`, `fora_da_coleta`, `ao_acordar` e `auditoria_dos_scripts` são do agente e do dono.

## O desenho, passo a passo

1. **Separe regra fixa de julgamento, superfície por superfície.** Para cada item que hoje o agente lê, escreva a pergunta mecânica exata: "o preço exibido é igual ao da fonte de verdade?", "a contagem aumentou desde ontem?", "o texto 'operacional' está na página?". O que não couber numa pergunta assim continua leitura do agente — e fica declarado, não escondido dentro do script.
2. **Defina a fonte de verdade de cada comparação.** Valor esperado mora num lugar só (arquivo de configuração, planilha-mestra, registro), com dono e regra de alteração. Divergência é sempre "superfície diz X, fonte diz Y": sem os dois lados, não há fato para acordar ninguém.
3. **Escreva o script de coleta com três saídas possíveis, e só três.** Silêncio (nada mudou: nenhuma saída impressa, nenhum despertar, custo de modelo zero — mas a linha de registro da passagem é gravada); novidade ou divergência (saída com o fato coletado: superfície, esperado, encontrado, horário); falha de leitura (saída dizendo o que não foi possível ler e por quê — incluindo configuração ou estado ilegíveis, que são falha tratada, nunca erro solto fora das três saídas). Havendo novidade e falha na mesma passagem, os dois fatos saem e o código é o da falha: precedência declarada, nenhum fato escondido. Qualquer quarta saída — principalmente "tudo bem" diário — quebra o desenho.
4. **Estreia: linha de base silenciosa só para contagem.** Na primeira passagem, superfície `contagem-mudou` grava o valor encontrado como linha de base e fica em silêncio — ainda não há passagem anterior com que comparar, e sem isso a estreia "descobriria" tudo de uma vez. Superfície com valor esperado (`numero-igual`, `texto-contem`, `no-ar`) já confere desde a primeira passagem: divergência ou falha na estreia acorda com o fato, e isso é conferência funcionando, não falso alarme.
5. **Agende o script na cadência escolhida e ligue a saída ao despertar do agente.** Quem acorda o agente é o hook ou agendador que executa o script, lendo o código de saída e a saída impressa; o script nunca executa comando de despertar. O mecanismo varia por ambiente (hook, cron, agendador da plataforma): o que importa é que saída vazia não acorde ninguém e saída com fato acorde com o fato anexado, não com um aviso genérico. Teste em modo seco roda fora do hook: modo seco imprime fatos e devolve o código da passagem sem gravar estado nem registro, e dentro do hook acordaria do mesmo jeito.
6. **Escreva a instrução de despertar do agente.** Ao acordar, o agente: lê o fato coletado; confere na superfície pela via oficial antes de concluir (o script coletou, quem confirma é o agente); decide o significado; age dentro da autonomia combinada ou pede aprovação; registra o desfecho. Novidade repetida sem desfecho é defeito de processo, não do script.
7. **Superfície nova entra na coleta no mesmo ciclo.** Criou página, perfil, formulário ou arquivo que importa? No mesmo ciclo da criação: adicionar à configuração do script e anotar no registro. Na primeira coleta dela vale a semântica da estreia do passo 4: contagem grava linha de base em silêncio; valor esperado já confere, e divergência acorda com o fato. Quem cria a superfície é responsável por colocá-la sob vigilância — não o dono, lembrando depois.
8. **Agente audita os scripts periodicamente.** Na cadência combinada, o agente relê cada regra contra a superfície real: formato mudou (o script passou a falhar ou a ler o campo errado), valor esperado ficou velho, superfície saiu do ar ou nasceu outra fora da lista. Formato mudou, script corrige — e a correção fica registrada. Script sem auditoria apodrece em silêncio, que é exatamente o defeito que o desenho existe para evitar.

## Como funciona tecnicamente

O script de coleta é um programa comum, sem modelo de linguagem: ele lê a configuração na estrutura documentada (`coleta.*` e `superficies` no topo, convertida para JSON) e, para cada superfície, lê a fonte (arquivo local ou requisição HTTP simples, com o tempo limite de `coleta.tempo_limite_segundos`), extrai o valor pela regra declarada (procurar um texto, ler um número, contar itens, conferir resposta) e compara com o esperado ou com a passagem anterior guardada num arquivo de estado. O resultado de cada superfície cai numa de três classes — igual, diferente, ilegível — e a passagem inteira só produz saída impressa se houver pelo menos um "diferente" ou "ilegível". Código de saída distinto por classe (0 silêncio, 10 novidade, 20 falha; havendo novidade e falha, 20 com os dois fatos) permite ao hook ou agendador que executou o script decidir acordar o agente sem interpretar texto — quem acorda é o hook/agendador, nunca o script executando comando da configuração. Toda passagem real grava uma linha no arquivo de registro (`coleta.onde_registro`), inclusive a silenciosa; modo seco não grava estado nem registro.

Detalhes que fazem diferença na prática:

- **Estado da passagem anterior é arquivo, não memória.** Contagem que "mudou desde ontem" exige o valor de ontem gravado, com horário. Sem estado persistente, cada passagem compara com o nada. Mudança de contagem já entregue atualiza a linha de base, para não acordar de novo pelo mesmo fato; já a divergência contra valor esperado persiste a cada passagem até o desfecho — corrigir a superfície ou atualizar a fonte de verdade com registro.
- **Tempo limite e erro de rede são falha, não ausência de novidade.** Requisição que estourou o tempo limite declarado na configuração, página que respondeu erro, arquivo que sumiu, configuração ou estado ilegíveis: tudo isso acorda o agente como falha, com código próprio. Tratar exceção como "sem mudança" é o furo clássico.
- **Extração frágil se declara.** Se o número é extraído de uma página por padrão de texto, mudança de layout quebra a extração — e a quebra aparece como falha (o padrão não casou), nunca como valor inventado. Padrão que não casa é novidade, não zero.
- **O script imprime fato, não interpretação.** "Preço encontrado: 195; esperado: 180" é fato. "Preço subiu, provavelmente promoção acabou" é interpretação — e interpretação errada do script contamina o julgamento do agente que acorda.
- **Coleta respeita a superfície.** Cadência razoável, identificação honesta quando a fonte pede, nada de contornar login, captcha ou limite de uso. Superfície que não pode ser lida por script fica fora da lista, declarada, com outro caminho de conferência.

Um modelo genérico comentado, com modo seco de teste e autoteste sobre dados fictícios, acompanha este projeto em [`TEMPLATES/coleta-modelo.py`](TEMPLATES/coleta-modelo.py); a configuração comentada está em [`CONFIG.example.yaml`](CONFIG.example.yaml).

## Custo e evidência

O ganho é medível sem chute: conte passagens, passagens em silêncio, despertares por novidade e por falha, e leituras completas que o agente deixou de fazer. A conta honesta tem denominador: "em 30 passagens, 26 em silêncio e 4 despertares" diz algo; "economizei muitos tokens" não diz nada. Token exato economizado só se afirma com medição do seu ambiente (antes e depois, mesma janela); sem medição, declare a redução em leituras evitadas, que é o fato observável. O método de medição completo está em [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md).

Evidência de que o desenho está vivo não é o script existir: é o registro acumulado de passagens e desfechos em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), mostrando silêncio onde nada mudou, despertar com fato onde mudou, falha tratada como novidade e auditoria periódica dos scripts em dia.

## Portões de aprovação

- **O script nunca executa ação externa.** Ele lê, compara e, no máximo, acorda o agente. Gastar, publicar, enviar mensagem, apagar e corrigir superfície pública são decisões do agente dentro da autonomia combinada — e as exceções permanentes do dono (gastar qualquer valor; decisão comercial ou sensível) continuam exigindo aprovação específica, mesmo com novidade urgente na mão.
- **Regra nova ou valor esperado novo entram com registro.** Mudar o que o script considera divergência é mudar o critério de despertar: quem muda, registra o quê, quando e por quê. Script editado em silêncio é critério mudado sem dono.
- **Superfície fora da coleta é declaração, não esquecimento.** O que o script não lê (login interativo, imagem, julgamento) fica listado com o caminho alternativo de conferência e a cadência dele.
- **Falha repetida não vira ruído aceito.** Se a mesma superfície falha toda passagem, o desfecho é corrigir a coleta ou declarar a superfície fora — nunca treinar o agente a ignorar o despertar.

## Exemplo preenchido (fictício)

Loja, valores e tempos abaixo são inventados para mostrar o desenho inteiro funcionando.

**Situação.** Uma loja fictícia de bicicletas tinha um monitoramento diário em que o agente, toda manhã, lia quatro superfícies e quase sempre concluía "nada mudou": a página de preços do site, a planilha de estoque, o formulário de pedidos e a página de status do fornecedor. Trinta leituras completas por mês para, na maioria dos dias, não encontrar nada.

**Desenho aplicado.** Cada superfície virou regra fixa: página de preços — o preço do item "revisão completa" precisa ser igual ao da fonte de verdade local (R$ 180); planilha de estoque — contagem de itens abaixo do estoque mínimo precisa ser 0; formulário de pedidos — total de respostas comparado com a passagem anterior, aumento é novidade; página de status do fornecedor — precisa conter o texto "operacional". O script roda uma vez por dia às 8h; na primeira passagem, o formulário (contagem) registrou a linha de base em silêncio, e preço, estoque e status já conferiram contra o esperado e bateram — estreia em silêncio, com a linha de registro gravada.

**Um mês fictício de operação.** Em 30 passagens: 26 em silêncio, com zero tokens de modelo gastos nelas; 3 divergências acordaram o agente com o fato coletado — preço na página em R$ 195 contra R$ 180 da fonte (o agente conferiu na página, confirmou e pediu aprovação do dono antes de corrigir, porque preço público é decisão comercial); estoque com 2 itens abaixo do mínimo (o agente preparou a lista de reposição e registrou); formulário com 4 pedidos novos desde a passagem anterior (o agente leu os pedidos e resumiu para o dono). E 1 falha de leitura: a página de status do fornecedor não respondeu dentro do tempo limite — o script acordou o agente dizendo "não consegui ler", em vez de registrar silêncio; o agente conferiu pela via oficial, a página estava fora do ar, e o fato ficou registrado como indisponibilidade, não como "tudo bem". A conta fecha: 26 + 3 + 1 = 30 passagens, e o agente fez 4 leituras dirigidas em vez de 30 leituras completas.

**Superfície nova.** No meio do mês, a loja criou um perfil numa rede social. No mesmo ciclo da criação, o perfil entrou na configuração do script (regra: contagem de publicações comparada com a passagem anterior), com linha de base registrada em silêncio na primeira coleta — regra de contagem não tem passagem anterior na estreia; se a regra fosse contra valor esperado, divergência já na primeira coleta acordaria com o fato. Ninguém precisou lembrar depois.

**Resultado.** O monitoramento continuou diário, mas o custo de modelo caiu para os dias em que havia fato para julgar — e o dia em que a leitura falhou produziu um despertar, não um silêncio falso.

## Erros comuns

- **Script que avisa "tudo bem" todo dia.** Transforma silêncio barato em ruído diário e treina todo mundo a ignorar o canal — inclusive no dia da novidade de verdade. Sem novidade, nenhuma saída.
- **Exceção tratada como "sem mudança".** Página fora do ar, arquivo apagado ou padrão que não casou virando silêncio é o monitoramento mentindo por omissão. Falha de leitura acorda o agente.
- **Script decidindo significado.** "Preço mudou, então atualize a fonte" ou "contagem caiu, então está resolvido" são julgamentos. O script entrega o fato com os dois lados da comparação; quem conclui é o agente.
- **Fonte de verdade espalhada.** Valor esperado em três lugares diferentes garante divergência falsa e discussão sobre qual número vale. Um lugar só, com dono.
- **Superfície nova fora da coleta.** A página criada na sexta-feira passa o mês sem vigilância porque "depois a gente adiciona". Entra no mesmo ciclo ou fica declarada fora, com razão.
- **Nunca auditar o script.** Layout mudou, o padrão de extração passou a ler outro número, e o silêncio continua — agora falso. Auditoria periódica do agente sobre as regras é parte do desenho, não enfeite.
- **Coleta agressiva ou contorno de barreira.** Cadência abusiva, login automatizado contra as regras da plataforma ou contorno de captcha transformam monitoramento em risco para a conta. Superfície que não pode ser lida assim fica fora, declarada.

## Limites honestos

- O script só enxerga o que a regra fixa sabe perguntar. Mudança real fora da regra — texto reescrito mantendo o preço, comentário novo que importa, imagem trocada — passa em silêncio. Por isso a auditoria periódica e, onde couber, uma leitura completa ocasional do agente continuam existindo: o desenho corta a leitura repetida, não toda leitura.
- Silêncio prova "a regra não detectou mudança", não prova "está tudo bem". Declarar saúde a partir de silêncio é exatamente o erro que a regra da falha-como-novidade tenta evitar — e mesmo ela só cobre falha de leitura, não regra mal escrita.
- Extração de página pública é frágil por natureza: layout muda sem aviso. A defesa é a falha aparecer como novidade e a auditoria corrigir o padrão; entre a mudança de layout e a correção, aquela superfície está sem conferência válida, e isso fica registrado.
- Nem toda superfície aceita coleta por script: login interativo, captcha, conteúdo só em imagem ou em aplicativo fechado ficam fora. O desenho honesto declara essas superfícies e o caminho alternativo, em vez de fingir cobertura total.
- Economia de tokens depende do seu ambiente e da taxa real de novidade. Superfície que muda todo dia acorda o agente todo dia — o desenho não cria economia onde há fato diário para julgar; ele só para de cobrar leitura nos dias em que não há.

Detalhe de cada limite, com caso concreto e mitigação, em [`LIMITACOES.md`](LIMITACOES.md); roteiro de testes em [`TESTES.md`](TESTES.md).

## Privacidade

Configuração preenchida com as suas superfícies reais, valores esperados, endereços, registros de passagem e desfechos são operação sua e ficam fora de arquivo público; o modelo público traz só placeholders e exemplo fictício declarado. Credencial nunca entra em script, configuração ou registro — se uma fonte exige segredo, ele mora no cofre ou na variável de ambiente, e no arquivo fica no máximo a referência a onde o segredo mora. Dado pessoal coletado de superfície (nome de cliente, pedido, comentário) é tratado pelo agente no registro privado, nunca despejado em saída pública do script. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

## Critério de pronto e evidência

A instalação está pronta quando: cada superfície tem regra fixa escrita e fonte de verdade única; o script produz só as três saídas (silêncio, novidade com fato, falha como novidade) e o modo seco provou as três com dados fictícios; a estreia seguiu a semântica declarada (contagem grava linha de base em silêncio; valor esperado já confere desde a primeira passagem, e divergência nela acorda com o fato) e toda passagem real, inclusive a silenciosa, gravou linha de registro; o hook/agendador — não o script — acorda o agente: saída vazia não acorda ninguém e saída com fato acorda com o fato anexado; a instrução de despertar traz conferência pela via oficial, autonomia combinada e exceções permanentes; superfície nova tem caminho de entrada na coleta no mesmo ciclo; e a auditoria periódica dos scripts está agendada e registrada. A evidência é o registro acumulado em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — passagens, silêncios, despertares, falhas e desfechos contados do uso real, com denominador, não impressão de economia. Conferência item a item em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md).
