---
name: sobrecarga-de-coordenacao
description: Método para detectar sobrecarga de coordenação por sinais observáveis (critério de pronto afrouxando, "passou" sem leitura de volta, número copiado em vez de contado na fonte, frentes demais no mesmo recurso) e corrigir por uma escada de seis degraus — externalizar o estado, limitar o trabalho em andamento, congelar escopo novo, automatizar o mecânico, dividir a coordenação por subdomínio e escalar a decisão de prioridade ao dono — um degrau por vez, só subindo se o anterior não resolver, sempre com aviso ao dono, nunca em silêncio.
---

# Sobrecarga de coordenação: escada de correção

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA (Muse, Claude Code ou outra) e peça para executar. A IA deve fazer a entrevista de adaptação abaixo antes de começar e nunca presumir os dados do autor original. Genérico aqui significa **adaptável por placeholders**, nunca raso: o método vem completo, com mecanismo, exemplo preenchido e limites; os valores são os seus.

## O que é, em linguagem simples

Imagine uma pessoa coordenando uma mudança de casa com quatro equipes ao mesmo tempo, todas usando o mesmo caminhão. No começo ela sabe onde cada caixa está. Depois de algumas horas, começa a dizer "essa caixa já foi" sem conferir, o número de caixas "já levadas" é o que ela lembra da última vez que contou, e duas equipes tentam carregar o caminhão ao mesmo tempo. O problema não é preguiça nem falta de esforço: é que a coordenação passou do ponto em que a cabeça dela é uma fonte confiável. Continuar carregando nesse estado não acelera a mudança — mistura as caixas.

Com agente de IA coordenando várias frentes acontece o mesmo, e os sintomas são reconhecíveis: o critério de "pronto" afrouxa sem ninguém decidir afrouxar, itens são declarados concluídos sem leitura de volta, números são copiados do relato anterior em vez de contados na fonte, e frentes demais disputam o mesmo recurso (o mesmo arquivo, o mesmo repositório, a mesma conta, a mesma pessoa que aprova). Isso é **sobrecarga de coordenação**. A correção deste método é uma escada: seis degraus em ordem crescente de custo e de estrutura, subidos **um de cada vez** e só quando o degrau anterior, avaliado com evidência, não resolveu. E toda correção é **avisada** a quem é dono do trabalho — o que foi detectado e o que foi feito — porque corrigir em silêncio esconde justamente a informação de que o critério tinha afrouxado.

## Quando usar / quando não usar

Use quando houver coordenação de verdade para sobrecarregar: várias frentes, itens ou superfícies sob um mesmo coordenador (humano, agente ou os dois), um recurso compartilhado que as frentes disputam e um critério de pronto que deveria valer para todos os itens. Use ao primeiro sinal confirmado, antes de seguir executando: o custo da escada cresce com o atraso, porque cada item "pronto" sem conferência vira retrabalho potencial.

Não use como desculpa para parar trabalho simples: uma frente só, sem recurso disputado e com critério conferido item a item não tem sobrecarga de coordenação para corrigir — aplicar a escada aí é burocracia. Não use para resolver falta de capacidade: se o trabalho não cabe no prazo mesmo bem coordenado, o problema é de escopo, prazo ou recurso, e a escada só ajuda no degrau 6, escalando a decisão de prioridade com evidência. Não use para substituir conferência de qualidade: a escada garante que o critério escrito seja aplicado e o número seja contado na fonte; ela não julga se o critério escrito é o critério certo.

## Os sinais de sobrecarga

Sinal é fato observável e conferível, não sensação de cansaço. Quatro sinais, qualquer um confirmado já manda voltar ao degrau 1 antes de seguir:

1. **Critério de pronto afrouxando.** O critério escrito diz uma coisa ("pronto quando X, Y e Z conferidos") e a prática aceita menos ("parece bom", "depois confere") sem decisão registrada de mudar o critério. Como conferir: pegue os últimos itens marcados prontos e compare, item a item, com o critério escrito.
2. **"Passou" sem leitura de volta.** Item declarado concluído, publicado ou aprovado sem a evidência de conferência que o critério exige — ninguém releu o arquivo publicado, ninguém recontou, ninguém executou o teste. Como conferir: para cada item "pronto" recente, exija apontar a evidência; item sem evidência apontável é o sinal.
3. **Número copiado em vez de contado na fonte.** O número relatado (itens prontos, usos restantes, percentual concluído) vem do relato anterior, da memória ou de uma cópia, não de uma contagem feita agora na fonte de verdade. Como conferir: conte na fonte e compare; divergência entre relatado e contado é o sinal, e a diferença costuma ter explicação instrutiva (em andamento contado como pronto, item removido ainda na soma).
4. **Frentes abertas demais no mesmo recurso.** Mais frentes ativas disputando o mesmo recurso do que o limite combinado — o mesmo arquivo editado por três frentes, o mesmo repositório recebendo mudanças paralelas sem ordem, a mesma pessoa aprovando tudo ao mesmo tempo. Como conferir: liste as frentes ativas e o recurso de cada uma; recurso com frentes acima do limite é o sinal.

Sinal isolado e pequeno não é pânico: é gatilho do degrau 1, que é barato. O erro caro é o oposto — notar o sinal, achar que "dá para seguir mais um pouco" e publicar o erro que a sobrecarga estava anunciando.

## Entrevista de adaptação

Antes de aplicar a escada ao seu trabalho, responda — o agente pergunta, você decide; resposta que você não sabe vira "a definir" registrado, nunca chute:

1. Qual é o recurso compartilhado que as frentes disputam (arquivo, repositório, conta, equipamento, pessoa que aprova)?
2. Onde o estado externo vai morar — o artefato legível com ordem, progresso e fonte de verdade (quadro, checklist, arquivo de registro)? Quem pode ler e quem atualiza?
3. Qual é o critério de pronto escrito, item a item, incluindo qual leitura de volta ou evidência ele exige?
4. Qual é o limite de frentes ativas por recurso? O padrão deste método é 1; se o seu caso comporta mais, qual número e por quê?
5. Onde mora a fila de escopo novo — o lugar para onde ideia surgida no meio do trabalho vai, sem entrar na execução corrente?
6. Qual é a janela de avaliação de cada degrau — quanto tempo ou quantos itens depois de aplicar um degrau você remede os sinais para decidir se ele resolveu?
7. Como o dono é avisado de cada correção (canal e formato), e quem é o dono da decisão de prioridade quando a escada chegar ao degrau 6?
8. Quais conferências são mecânicas — regra fixa de contar, comparar ou conferir número contra a fonte — e portanto candidatas ao degrau 4? E o trabalho se divide em subdomínios naturais, caso o degrau 5 seja necessário?

Registre as respostas na configuração abaixo. Sem resposta para as perguntas 1 a 3, não há escada para subir: sem recurso nomeado, estado externo e critério escrito, sinal não é conferível e correção não é avaliável.

## Configuração de exemplo (placeholders)

```yaml
coordenacao:
  recurso_compartilhado: "<o recurso que as frentes disputam>"
  onde_estado_externo: "<quadro/checklist/registro legível, com ordem e progresso>"
  criterio_de_pronto: "<critério escrito item a item, com a leitura de volta exigida>"
  limite_frentes_por_recurso: 1
  onde_fila_escopo_novo: "<onde ideia nova espera sem entrar na execução>"
  janela_avaliacao_por_degrau: "<tempo ou itens até remediar os sinais>"
  como_avisar_o_dono: "<canal e formato do aviso de cada degrau>"
  dono_decisao_prioridade: "<quem decide prioridade no degrau 6>"
conferencias_mecanicas:
  - nome: "<nome da conferência de regra fixa>"
    regra_fixa: "<contar/comparar/conferir o quê, contra qual fonte>"
    frequencia: "<com que cadência ela roda ou é feita>"
subdominios_possiveis: "<subdomínios naturais do trabalho, ou nenhum>"
excecoes_permanentes: "<o que nunca executa sem decisão do dono: gastar, comercial, sensível>"
```

O mesmo contrato, comentado campo a campo, está em [`CONFIG.example.yaml`](CONFIG.example.yaml). Nenhum arquivo executável acompanha este projeto: a configuração é o contrato de adaptação entre você, o agente e quem mais coordena — quem a lê é o agente na entrevista e a cada avaliação de degrau, e o dono ao decidir. Se um dia o degrau 4 virar script na sua operação, o script lê só os campos da conferência mecânica dele, declarados no próprio script; preencher campo que nenhum script lê não muda comportamento de script nenhum, muda o do agente e o do dono, e é para isso que ele existe.

## A escada, degrau por degrau

Regra geral: um degrau de cada vez; só sobe se a avaliação do degrau atual — remedindo os mesmos sinais, na mesma fonte, depois da janela combinada — mostrar que ele não resolveu. Pular degrau é proibido pelo mesmo motivo que corrigir em silêncio: sem passar pelo degrau barato, você não sabe se o caro era necessário, e sem avaliar, não sabe se resolveu. Em qualquer degrau, avise o dono do que foi detectado e do que foi feito, e registre sinal, degrau, aviso e avaliação (modelo em [`TEMPLATES/registro.md`](TEMPLATES/registro.md)).

**Degrau 1 — Externalizar o estado.** Tire ordem, progresso e fonte de verdade da cabeça e ponha num artefato legível: quadro, checklist ou registro que qualquer pessoa (ou agente) lê e confere sem perguntar ao coordenador. Conte os números na fonte agora, não copie do relato. Reaplique o critério de pronto escrito aos itens marcados prontos sem evidência; item que não passa volta para em andamento, sem drama e sem esconder. Este degrau resolve quando o problema era só estado escondido: com o estado visível, critério e número voltam a bater. Não resolveu se, mesmo com estado legível, as frentes continuam se atrapalhando no mesmo recurso — aí o problema é concorrência, não memória.

**Degrau 2 — Limitar o trabalho em andamento.** Uma frente por vez no mesmo recurso (ou o limite que a sua configuração declara): feche ou pause as demais, com o estado de cada pausada registrado e a ordem de retomada escrita, antes de abrir outra. Pausar sem registrar estado é só adiar a confusão; frente pausada precisa poder ser retomada por outra pessoa lendo o registro. Resolve quando a disputa pelo recurso era a causa: sem sobrescrita e sem fila de aprovação, o critério volta a ser aplicado item a item. Não resolveu se escopo novo continua tentando entrar como frente nova a cada dia — limitar as frentes existentes não fecha a porta para as novas.

**Degrau 3 — Congelar o escopo novo.** Ideia surgida no meio do trabalho vai para a fila de escopo novo, não entra na execução corrente. Congelar não é recusar: é registrar a ideia com o contexto dela e decidir depois, com o estado da fila na frente. Descongelar exige decisão registrada — o que entra, o que sai ou espera em troca, e quem decidiu. Resolve quando a instabilidade vinha de escopo que muda mais rápido do que a execução fecha itens. Não resolveu se, mesmo com escopo estável e uma frente por vez, a conferência mecânica repetida continua comendo o tempo do coordenador e gerando erro de contagem.

**Degrau 4 — Automatizar o mecânico.** Conferência de regra fixa — contar, comparar, conferir número contra a fonte, verificar presença de campo — vira script ou validador; julgamento continua com o agente ou com a pessoa. O script coleta e compara; sem novidade, silêncio; novidade, divergência ou falha de leitura acordam quem julga, com o fato coletado. Falha de leitura é novidade, nunca "tudo bem" por omissão. Resolve quando o erro vinha de conferência manual repetida. Não resolveu se, mesmo com estado externo, limite de frentes, escopo congelado e conferência automática, a coordenação continua sobrecarregada — o gargalo então é o próprio coordenador único.

**Degrau 5 — Dividir a coordenação por subdomínio.** Só se a sobrecarga persistir depois dos degraus 1 a 4 avaliados: divida o trabalho em subdomínios naturais, cada um com estado externo próprio, critério próprio e um coordenador responsável, e defina como os subdomínios se falam (o que é recurso compartilhado entre eles volta a ter limite de frentes). Dividir antes da hora multiplica o problema: dois coordenadores sem estado externo são duas cabeças não confiáveis em vez de uma. Resolve quando o volume de coordenação, já organizado, excede uma pessoa ou um agente. Não resolveu se o conflito real é de prioridade — tudo organizado, mas não cabe tudo, e alguém precisa decidir o que espera.

**Degrau 6 — Escalar para a decisão de prioridade do dono.** Leve ao dono o estado da fila como evidência: números contados na fonte, o que está pronto, em andamento e esperando, as opções de prioridade e o custo de cada uma (o que atrasa se outra coisa passar na frente). O dono decide; o agente registra a decisão e executa na ordem decidida. Escalar sem evidência é devolver o problema; escalar com evidência é pedir a única decisão que o coordenador não pode tomar sozinho. Este é o último degrau porque decisão de prioridade é do dono por definição — os degraus anteriores existem para que ela só seja pedida quando é mesmo dela, e com os números certos na mesa.

## Como funciona tecnicamente

O mecanismo é um laço de controle simples, e vale nomeá-lo: **sensor** (os quatro sinais, medidos na fonte), **atuador** (o degrau aplicado), **avaliação** (remedir os sinais depois da janela) e **registro** (sinal, degrau, aviso e avaliação gravados fora da cabeça). A ordem dos degraus segue custo e reversibilidade crescentes: escrever estado custa minutos e se desfaz; limitar frentes custa espera; congelar escopo custa adiar ideia boa; automatizar custa escrever e manter script; dividir coordenação custa estrutura; escalar custa atenção do dono. Subir um de cada vez é o que torna a avaliação atribuível: se você externaliza, limita e congela no mesmo dia e melhora, não sabe o que resolveu — e na próxima sobrecarga vai aplicar os três de novo, pagando custo desnecessário, ou nenhum, achando que "da outra vez passou".

Duas propriedades merecem destaque. Primeira: o degrau 1 é pré-condição de todos os outros, porque avaliação sem estado externo é opinião — por isso ele é o destino ao primeiro sinal, mesmo quando o sinal parece ser de outro degrau. Segunda: o aviso ao dono não é etapa burocrática, é parte do sensor: dono avisado de que o critério afrouxou passa a conferir diferente, e correção que ninguém sabe que aconteceu não muda o comportamento de quem depende do trabalho. Correção silenciosa, neste método, é defeito — não discrição.

A janela de avaliação precisa ser declarada antes, na configuração, porque janela decidida depois vira desculpa: curta demais, o degrau não teve tempo de agir; longa demais, a sobrecarga publica erro enquanto você "avalia". Janela boa é da ordem de um ciclo de trabalho do seu caso — um dia, uma leva de itens, uma rodada de conferência — e o registro guarda qual foi usada em cada avaliação.

## Portões de aprovação

- **Correção nunca silenciosa:** todo degrau aplicado gera aviso ao dono com sinal detectado, degrau e efeito esperado, registrado com data. Sem aviso, a correção não está completa, mesmo que tecnicamente aplicada.
- **Um degrau por vez:** subir dois degraus sem avaliação entre eles exige justificativa registrada de por que a avaliação era impossível — e continua sendo exceção, não atalho.
- **Decisão de prioridade é do dono:** o degrau 6 escala com evidência; o coordenador não decide sozinho o que espera quando tudo é "urgente", nem disfarça a decisão como organização.
- **Exceções permanentes intactas:** gastar qualquer valor, compromisso comercial ou assunto sensível nunca executam como efeito colateral de uma correção de coordenação; a escada organiza o trabalho, não autoriza o que o dono não autorizou.
- **Critério de pronto só muda por decisão registrada:** afrouxar o critério pode ser a decisão certa num caso concreto, mas é decisão — escrita, com motivo e dono — nunca deriva silenciosa da prática.

## Exemplo preenchido (fictício)

Feira de artesanato fictícia, catálogo digital único com 60 fichas de produtos fictícios, 4 frentes abertas sobre o mesmo catálogo (cerâmica, tecido, madeira e papel) e relato de cabeça de 48 fichas prontas. Configuração do exemplo: recurso compartilhado é o arquivo único do catálogo; estado externo é um quadro com as colunas pronta conferida, em andamento e na fila; critério de pronto é ficha com nome, material, tamanho e preço conferidos na tabela, mais leitura de volta da ficha publicada; limite de 1 frente por vez no catálogo; fila de escopo novo é uma lista separada de ideias; janela de avaliação de 1 dia de trabalho por degrau; aviso ao dono fictício da feira no fim do dia, com sinal, degrau e efeito; dono da decisão de prioridade é o dono da feira; conferência mecânica candidata é a contagem diária das fichas por coluna; subdomínios possíveis são as quatro categorias.

Detecção e degrau 1, em 2026-03-02: os quatro sinais estavam presentes — critério virado "a descrição parece boa", 5 fichas prontas sem leitura de volta, número 48 copiado do relato anterior e 4 frentes no mesmo catálogo. Estado externalizado no quadro e contado na fonte: 38 fichas marcadas prontas, 10 em andamento, 12 na fila; 38 + 10 + 12 = 60, e o 48 relatado era 38 + 10, as em andamento contadas como prontas. Conferidas as 5 sem leitura de volta: 3 certas, 2 erradas de volta para em andamento. Estado real: 36 prontas conferidas, 12 em andamento, 12 na fila. Aviso ao dono no mesmo dia, com o número corrigido de 48 para 36 e o motivo.

Avaliação do degrau 1 em 2026-03-03: número e critério voltaram a bater, mas as 4 frentes continuavam editando o mesmo catálogo e se sobrescrevendo — o degrau 1 não resolveu a disputa pelo recurso. Degrau 2 aplicado e avisado: cerâmica ativa, tecido, madeira e papel pausadas com estado registrado e ordem de retomada escrita nessa sequência.

Em 2026-03-04 surgiu a ideia de adicionar vídeos das peças, que viraria uma quinta frente no catálogo. O degrau 2 limita as frentes existentes, mas não impede escopo novo de tentar entrar; avaliação registrada, degrau 3 aplicado e avisado: a ideia dos vídeos foi para a fila de ideias, sem entrar na execução corrente nem nas 60 fichas.

Avaliação final em 2026-03-06, contada na fonte: 45 prontas conferidas, 6 em andamento, 9 na fila; 45 + 6 + 9 = 60. As 9 fichas que ficaram prontas no período tinham leitura de volta registrada em 9 de 9; o número relatado era o da fonte, 45; frentes ativas no catálogo: 1. Sinais ausentes na remedida — a escada parou no degrau 3. Degrau 4 não subido porque a contagem diária das 60 fichas levava cerca de 5 minutos, barata demais para pagar um script ainda, com o critério de subida registrado: se a contagem passar a falhar ou a custar muito mais, automatiza. Degrau 5 não subido porque, com 1 frente ativa, não havia coordenação para dividir. Degrau 6 não subido porque a prioridade já estava decidida pelo dono — cerâmica primeiro — sem conflito para escalar. Cada não-subida também ficou registrada com o motivo: parar a escada é decisão, não esquecimento.

## Erros comuns

- **Tratar sinal como impressão e seguir executando.** "Estou só cansado, amanhã confiro" é como o erro sai publicado hoje. Sinal confirmado manda voltar ao degrau 1 antes de seguir, mesmo que o degrau 1 mostre que estava tudo bem — contar na fonte é barato.
- **Externalizar o estado e nunca mais atualizar.** Quadro criado no dia da crise e abandonado vira fonte errada com aparência de verdade, pior que a cabeça, porque ninguém desconfia dele. Estado externo atualizado no mesmo ciclo em que algo muda, ou não é estado: é fotografia velha.
- **Pular degraus por pressa.** Dividir a coordenação ou escalar ao dono sem externalizar e limitar antes leva o problema desorganizado para mais gente. A escada é barata no começo exatamente para o topo ser raro.
- **Corrigir em silêncio para "não preocupar" o dono.** O dono que não sabe que o critério afrouxou continua confiando no número antigo. Aviso com fato e degrau é parte da correção, não admissão de culpa.
- **Declarar resolvido sem remediar.** "Apliquei o degrau 2, deve ter resolvido" sem contar de novo na fonte é o sinal 3 disfarçado de conclusão. Avaliação é remedida dos mesmos sinais, com denominador, depois da janela.
- **Congelar escopo e nunca descongelar.** Fila de ideias sem revisão vira cemitério e as ideias voltam pela porta dos fundos como urgência. Congelar exige data ou condição de revisão registrada.

## Limites honestos

- A escada corrige coordenação, não capacidade: trabalho que não cabe no prazo mesmo bem coordenado continua não cabendo; o degrau 6 escala a decisão, nenhum degrau cria tempo.
- Sinal detectado tarde pode já ter publicado erro: a correção impede o próximo item errado, mas o que saiu durante a sobrecarga precisa de conferência própria, item a item, contra o critério.
- Estado externo desatualizado engana com autoridade: número contado na fonte ontem e copiado hoje é o sinal 3 com carimbo de quadro bonito.
- Limitar frentes atrasa o que pausou: uma frente por vez é troca consciente de paralelismo por confiabilidade, e o custo aparece no prazo das frentes pausadas — por isso a ordem de retomada é escrita e avisada.
- Automatizar conferência errada automatiza o erro: script do degrau 4 sobre regra mal escrita produz silêncio falso bem comportado, e precisa de auditoria periódica como qualquer conferência.
- Dividir coordenação cria fronteira nova para coordenar: subdomínios com recurso compartilhado entre si recriam a disputa um nível acima, e o limite de frentes precisa valer também entre subdomínios.

Detalhe de cada limite, com caso concreto, mecanismo e mitigação, em [`LIMITACOES.md`](LIMITACOES.md); roteiro de testes em [`TESTES.md`](TESTES.md).

## Privacidade

O método é público; a sua operação é privada. Estado externo real, registro de sinais e degraus, números reais da sua fila, nome do recurso disputado e decisões de prioridade do seu dono ficam fora de arquivo público — o modelo público traz só placeholders e exemplo fictício declarado. Credencial nunca entra em configuração, registro ou prompt. Exemplo de pessoa ou de operação é fictício, de outra trajetória, e declarado; documento pessoal só aparece mascarado com X, nunca com dígito real nem fictício plausível. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

## Critério de pronto e evidência

A correção está pronta quando: o sinal foi nomeado como fato conferível, não impressão; o estado está externalizado e contado na fonte, com os números fechando (prontos + em andamento + fila = total); cada degrau aplicado tem aviso ao dono e avaliação registrada remedindo os mesmos sinais depois da janela; a escada parou onde a evidência mandou, com o motivo de não subir registrado; e o critério de pronto vigente é o escrito, ou a mudança dele é decisão registrada com dono. A evidência é o registro acumulado em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — sinais, degraus, avisos e avaliações com números da fonte e denominador, não a sensação de que "agora está organizado". Conferência item a item em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md).
