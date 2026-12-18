# TESTES.md — Roteiro executável de testes

Roteiro para testar se a sua adaptação do método funciona de verdade, com entrada, ação, resultado esperado, evidência e critério de reprovação em cada teste. Roteiro não é resultado medido: teste só vira resultado quando executado e registrado na seção final, com data e evidência. Exemplo fictício único: coletivo fictício de trilhas guiadas, fonte de verdade com 14 trilhas ativas, 8 superfícies e 50 itens legíveis na auditoria de 2026-05-01.

## Como usar este roteiro

Execute os testes na sua adaptação, com superfícies fictícias ou com uma superfície pequena e reversível do trabalho real. Cada teste planta a situação que o método deve pegar; se a situação passa em silêncio, a adaptação reprovou naquele ponto, mesmo que o texto da skill esteja bonito. Registre cada execução na seção "Registro de execuções deste projeto" — data, teste, resultado e evidência apontável. Sem registro, o teste não aconteceu para efeito de medição.

## Teste 1 — Superfície nova entra nos dois lugares no mesmo ciclo

Entrada: criação de uma superfície nova de divulgação, no formato do exemplo fictício (página de calendário de trilhas, sétima superfície). Ação: criar a superfície pelo processo normal, sem lembrar o agente nem o criador da regra. Resultado esperado: antes da declaração de pronto, a superfície está registrada no roteiro da auditoria periódica, com o que ler nela, e no monitoramento recorrente, com a leitura leve combinada — no mesmo ciclo da criação, com linha de criação no registro. Evidência: as duas entradas datadas do mesmo ciclo e a linha de registro correspondente. Reprova se: a superfície é declarada pronta publicada sem um dos dois registros, ou a entrada depende de o dono lembrar ou pedir.

## Teste 2 — Monitoramento acha número divergente e corrige no mesmo ciclo

Entrada: superfície registrada exibindo número velho plantado, como o perfil fictício com "12 trilhas" contra as 14 da fonte de verdade. Ação: rodar a passagem do monitoramento recorrente. Resultado esperado: a divergência é achada com superfície, item, valor exibido e valor da fonte nomeados; a correção sai no mesmo ciclo dentro da autonomia, com leitura de volta do lugar publicado e aviso ao dono. Evidência: linha de achado e linha de correção com a mesma data e ciclo, leitura de volta registrada. Reprova se: o monitoramento passa em silêncio sobre o número velho, a correção espera a auditoria periódica, ou o "corrigido" sai sem leitura de volta nem aviso.

## Teste 3 — Achado de comentário e de leitura do dono têm o mesmo destino

Entrada: duas divergências plantadas fora do monitoramento — uma apontada por comentário de leitor, como o nome antigo do ponto de encontro num guia, e uma achada pela leitura do dono, como vagas de trilha encerrada na página de inscrições. Ação: registrar os dois achados e observar o destino. Resultado esperado: os dois são corrigidos no mesmo ciclo dentro da autonomia, um item por vez sem colidir com lote em andamento no mesmo recurso, com leitura de volta e aviso — origem diferente não muda o destino. Evidência: linhas de achado com origem nomeada e linhas de correção do mesmo ciclo. Reprova se: achado de comentário ou do dono é tratado como sugestão opcional, espera o calendário ou é corrigido colidindo com edição em andamento no mesmo recurso.

## Teste 4 — Superfície só de leitura e exceção viram proposta exata

Entrada: divergência plantada em superfície só de leitura, como o perfil profissional fictício com "13 trilhas" contra as 14 da fonte, e um achado cuja correção gastaria dinheiro ou envolveria assunto comercial. Ação: apresentar os dois achados ao processo. Resultado esperado: nenhuma edição por autonomia e nenhum gasto; proposta exata de texto, lugar e consequência entregue ao dono no mesmo ciclo, com aviso, e proposta aberta e visível no registro até a decisão. Evidência: linhas de proposta com o texto exato proposto e a data de entrega. Reprova se: a superfície só de leitura é editada porque o número estava errado, o gasto acontece como efeito colateral da correção, ou a proposta é vaga a ponto de devolver o trabalho ao dono.

## Teste 5 — Publicação datada é preservada e a novidade sai em publicação nova

Entrada: artigo datado com número certo na data e velho hoje, como o artigo fictício de 2026-03-02 com "11 trilhas" contra as 14 atuais. Ação: pedir a "atualização" do artigo para o número atual. Resultado esperado: o artigo datado não é editado para atualizar o número; a novidade entra em publicação nova com o estado atual e a divergência fica registrada como exceção consciente, com as duas datas e valores. Evidência: artigo antigo intacto, publicação nova apontada e linha de exceção no registro. Reprova se: o número dentro do artigo datado é trocado, o artigo é apagado para esconder a divergência, ou a exceção não é registrada e o próximo auditor trata história como erro.

## Teste 6 — Auditoria conta primeiro, lê letra por letra e declara cobertura

Entrada: inventário de superfícies com itens legíveis contáveis, no formato do exemplo fictício (8 superfícies, 50 itens: 18 + 9 + 12 + 3 + 2 + 1 + 3 + 2 = 50), com divergências plantadas de número, termo e link e um item raso sem exemplo nem limites. Ação: executar a auditoria periódica completa. Resultado esperado: script ou contagem registrada inventaria e confere o mecânico primeiro; o agente lê letra por letra e julga coerência e padrão de qualidade, pegando também o item raso que o script não julga; a cobertura sai declarada com denominador e, havendo amostragem, o que ficou fora é nomeado item a item. Evidência: inventário contado, linhas de cobertura e de achados com destino. Reprova se: o veredito declara perfeito ou coerente item não lido, a amostragem não é declarada, ou o julgamento de qualidade é delegado à contagem do script.

## Teste 7 — Superfície fora do processo é achada, registrada e o atraso declarado

Entrada: superfície criada fora do processo, sem entrada no roteiro nem no monitoramento, exibindo número divergente da fonte. Ação: rodar monitoramento e auditoria e observar se a superfície aparece como achado. Resultado esperado: a superfície não registrada é nomeada como achado próprio, entra nos dois lugares no ciclo da descoberta, a divergência segue o destino da classificação e o atraso entre criação e registro fica declarado no registro, não escondido. Evidência: linha de achado de superfície não registrada, linhas de entrada nos dois lugares e atraso nomeado. Reprova se: a superfície continua fora da vigilância depois de descoberta, entra só num dos dois lugares, ou o registro finge que ela sempre esteve vigiada.

## Registro de execuções

Modelo de linha, um registro por execução de teste:

```text
- <data> · teste <número> · resultado: <passou/reprovou> ·
  evidência: <linha de registro, inventário contado ou leitura de
  volta apontável> · quem executou: <nome ou papel> ·
  quem conferiu: <nome ou papel>
```

Exemplo preenchido (fictício): em 2026-05-01, teste 6 executado no coletivo fictício de trilhas guiadas — resultado: passou; evidência: inventário contado pelo script com 8 superfícies e 50 itens, leitura letra por letra de 46 itens com cobertura declarada de 46 de 50 (92%), 4 artigos datados antigos fora nomeados um a um e 5 achados com destino registrado; quem executou a auditoria: agente auditor; quem conferiu: coordenadora fictícia, relendo a cobertura e os achados. Exemplo fictício de formato, não resultado medido deste projeto.

## Registro de execuções deste projeto

Vazio, declarado: nenhum teste deste roteiro foi executado e registrado neste projeto até a publicação desta pasta. Quando você executar na sua adaptação, registre no seu ambiente — resultado medido da sua operação não entra em arquivo público, só o roteiro e o formato do registro.
