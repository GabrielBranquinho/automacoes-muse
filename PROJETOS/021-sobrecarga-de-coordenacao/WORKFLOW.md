# WORKFLOW — Sobrecarga de coordenação: escada de correção

Este arquivo descreve o fluxo completo do método, etapa a etapa, com entrada e saída de cada uma: da detecção do sinal à avaliação que decide se a escada para ou sobe. Serve para quem vai operar o método no dia a dia — humano, agente de IA ou os dois — sem precisar reler a [`SKILL.md`](SKILL.md) inteira a cada ocorrência. A skill é a fonte do método; este fluxo é a ordem de execução dele. Se os dois divergirem, a skill vence e este arquivo é corrigido.

## Visão do fluxo

```text
sinal observado
      │
      ▼
1. Confirmar o sinal como fato ── não confirmou ──► registrar e seguir observando
      │ confirmou
      ▼
2. Degrau 1: externalizar o estado e contar na fonte ──► avisar o dono
      │
      ▼
3. Avaliar depois da janela: sinais remedidos na fonte
      │ resolveu                    │ não resolveu
      ▼                             ▼
   registrar e parar          4. Subir um degrau (2, depois 3, 4, 5, 6)
      ▲                             │ aplicar, avisar o dono
      └─────────────────────────────┘ voltar à avaliação (etapa 3)
```

Três regras atravessam o fluxo inteiro. Primeira: ao primeiro sinal confirmado, volte ao degrau 1 antes de seguir executando — continuar produzindo item "pronto" durante a sobrecarga é fabricar retrabalho. Segunda: um degrau por vez, com avaliação entre degraus; a avaliação remede os mesmos sinais que dispararam a correção, na mesma fonte, depois da janela declarada na configuração. Terceira: toda correção é avisada ao dono e registrada; correção silenciosa é defeito do fluxo, não discrição de quem coordena.

## Etapa 1 — Confirmar o sinal como fato

Entrada: uma suspeita de sobrecarga — critério que parece ter afrouxado, número que não bate, frente demais no mesmo recurso. Ação: transforme a suspeita em fato conferível usando a conferência de cada sinal. Critério afrouxando: compare os últimos itens marcados prontos com o critério escrito, item a item. "Passou" sem leitura de volta: exija apontar a evidência de conferência de cada item recente; item sem evidência apontável confirma o sinal. Número copiado: conte agora na fonte de verdade e compare com o relatado. Frentes demais: liste as frentes ativas e o recurso de cada uma e compare com o limite da configuração. Saída: sinal confirmado, nomeado com o fato ("5 fichas prontas sem leitura de volta"), ou suspeita não confirmada, registrada com a conferência feita — registrar a não-confirmação importa, porque suspeita repetida sem fato também é informação sobre o processo. Sem fato confirmado, não há degrau para subir; com fato, a etapa 2 é imediata.

## Etapa 2 — Degrau 1: externalizar o estado e contar na fonte

Entrada: sinal confirmado. Ação: ponha ordem, progresso e fonte de verdade num artefato legível — quadro, checklist ou registro que outra pessoa lê sem perguntar ao coordenador. Conte os números na fonte neste momento; não copie do relato anterior nem da memória. Reaplique o critério de pronto escrito aos itens marcados prontos sem evidência: quem não passa volta para em andamento, registrado como retorno, sem esconder nem dramatizar. Confira o fechamento aritmético do estado: prontos conferidos + em andamento + na fila = total, e explique qualquer diferença entre o número relatado antes e o contado agora — a explicação costuma nomear a causa (em andamento contado como pronto, item removido ainda na soma). Saída: estado externo legível e atualizado, números da fonte fechando, e aviso ao dono com sinal detectado, degrau aplicado, número corrigido se houve e efeito esperado. O aviso sai nesta etapa, não depois da avaliação: o dono precisa saber que o critério tinha afrouxado enquanto a correção ainda está em curso.

## Etapa 3 — Avaliar depois da janela

Entrada: um degrau aplicado e avisado. Ação: espere a janela de avaliação declarada na configuração — um dia de trabalho, uma leva de itens, uma rodada de conferência, conforme o seu caso — e remede os mesmos sinais que dispararam a correção, na mesma fonte e com o mesmo denominador. Critério: os últimos itens prontos passam no critério escrito, com evidência? Número relatado é o número contado agora? Frentes ativas no recurso estão dentro do limite? Saída, uma de duas, sempre registrada: resolveu — sinais ausentes na remedida, escada para aqui, com o motivo de não subir registrado; ou não resolveu — qual sinal persiste, com o fato que prova, e a etapa 4 sobe exatamente um degrau. Avaliação sem remedida não é avaliação: "apliquei e parece melhor" é o sinal do número copiado disfarçado de conclusão. Janela curta demais não dá tempo de o degrau agir; longa demais deixa a sobrecarga publicar erro enquanto você espera — se a janela se mostrar errada, ajuste a configuração com registro, não a avaliação em curso.

## Etapa 4 — Subir um degrau de cada vez

Entrada: avaliação registrada de que o degrau atual não resolveu, com o sinal persistente nomeado. Ação: aplique o próximo degrau da escada, e só ele. Degrau 2, limitar o trabalho em andamento: uma frente por vez no mesmo recurso, as demais pausadas com estado registrado e ordem de retomada escrita. Degrau 3, congelar o escopo novo: ideia surgida no meio vai para a fila de escopo novo, com contexto, e só descongela por decisão registrada. Degrau 4, automatizar o mecânico: conferência de regra fixa vira script ou validador que coleta e compara, silêncio sem novidade, fato com novidade, divergência ou falha de leitura — falha nunca vira "tudo bem" por omissão, e julgamento continua com quem julga. Degrau 5, dividir a coordenação por subdomínio: só com os degraus 1 a 4 avaliados e a sobrecarga persistindo; cada subdomínio ganha estado externo, critério e coordenador próprios, e recurso compartilhado entre subdomínios volta a ter limite de frentes. Degrau 6, escalar a decisão de prioridade: leve ao dono o estado da fila como evidência — números da fonte, opções e custo de cada uma —, registre a decisão dele e execute na ordem decidida. Saída de cada aplicação: degrau aplicado, aviso ao dono com sinal persistente, degrau e efeito esperado, registro atualizado — e retorno à etapa 3 para avaliar este degrau antes de qualquer outro. Pular degrau só com justificativa registrada de por que a avaliação intermediária era impossível; pressa não é justificativa, é o sintoma.

## Etapa 5 — Manter o estado externo vivo

Entrada: escada parada, em qualquer degrau, com sinais ausentes na última remedida. Ação: o estado externo continua sendo atualizado no mesmo ciclo em que algo muda — item que fica pronto entra com a evidência, frente que pausa entra com o estado, ideia nova entra na fila de escopo. Quem executa atualiza; paralelismo sem estado externo comum atualizado é proibido, porque é exatamente a condição que gerou a sobrecarga. A conferência dos sinais vira rotina leve: a cada ciclo de trabalho, o número relatado é contado na fonte, não copiado, e item pronto sem evidência não é aceito como pronto. Saída: operação normal com sensor ligado. Se um sinal reaparecer, o fluxo volta à etapa 1 — e ao degrau 1, mesmo que da vez anterior a escada tenha subido até o 3: estado externo conferido é sempre o primeiro passo, porque sem ele nenhuma avaliação seguinte tem evidência.

## Exemplo do fluxo inteiro (fictício)

Feira de artesanato fictícia, catálogo digital único, 60 fichas de produtos fictícios, 4 frentes abertas sobre o mesmo catálogo (cerâmica, tecido, madeira e papel) e relato de 48 fichas prontas. Etapa 1, em 2026-03-02: os quatro sinais confirmados como fato — critério virado "a descrição parece boa", 5 fichas prontas sem leitura de volta, número 48 copiado do relato anterior, 4 frentes no mesmo catálogo. Etapa 2, no mesmo dia: estado externalizado num quadro e contado na fonte — 38 marcadas prontas, 10 em andamento, 12 na fila, fechando 38 + 10 + 12 = 60, com o 48 explicado como 38 + 10; conferidas as 5 sem leitura, 3 certas e 2 de volta para em andamento; estado real de 36 prontas conferidas, 12 em andamento e 12 na fila; dono fictício avisado com o número corrigido. Etapa 3, em 2026-03-03, depois da janela de 1 dia: número e critério batendo, mas as 4 frentes ainda se sobrescrevendo no catálogo — degrau 1 não resolveu a disputa pelo recurso. Etapa 4: degrau 2 aplicado e avisado, cerâmica ativa e as outras três pausadas com estado e ordem de retomada escritos; em 2026-03-04, a ideia de vídeos das peças tentou entrar como quinta frente, a avaliação registrou que limitar frentes existentes não fecha a porta ao escopo novo, e o degrau 3 congelou a ideia na fila de ideias, fora das 60 fichas. Etapa 3 de novo, em 2026-03-06: 45 prontas conferidas, 6 em andamento, 9 na fila — 45 + 6 + 9 = 60 —, leitura de volta em 9 de 9 fichas novas, número relatado igual ao da fonte e 1 frente ativa; sinais ausentes, escada parada no degrau 3, com os motivos de não subir aos degraus 4, 5 e 6 registrados. Etapa 5: quadro atualizado a cada mudança, contagem diária na fonte e ideia dos vídeos aguardando revisão na fila, com condição de descongelamento escrita.

## Limites do fluxo

O fluxo corrige coordenação, não capacidade: se o trabalho não cabe no prazo mesmo organizado, a etapa 4 chega ao degrau 6 e a decisão de prioridade é do dono, com a fila como evidência — nenhum degrau cria tempo. Sinal confirmado tarde pode já ter item errado publicado; o fluxo impede o próximo e manda conferir o que saiu durante a sobrecarga, item a item, mas não desfaz publicação sozinho. A avaliação depende de janela e denominador honestos: remedida em fonte diferente da detecção, ou com total mudado sem registro, produz conclusão falsa com aparência de método. E o fluxo inteiro pressupõe estado externo atualizado no mesmo ciclo: quadro abandonado depois da crise transforma a etapa 5 em fotografia velha, e o próximo sinal vai ser detectado tarde de novo. Detalhe em [`LIMITACOES.md`](LIMITACOES.md) e medição em [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md).
