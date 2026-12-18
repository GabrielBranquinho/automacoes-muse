# 021 — Sobrecarga de coordenação: escada de correção

Método para perceber quando a coordenação de um trabalho — humano, agente de IA ou os dois — passou do ponto em que dá para confiar na própria cabeça, e corrigir um degrau de cada vez, sem parar tudo nem fingir que está tudo bem. Sobrecarga de coordenação não é "muito trabalho": é o estado em que quem coordena começa a afrouxar o critério de pronto, declarar "passou" sem ler de volta, copiar número em vez de contar na fonte e abrir frentes demais disputando o mesmo recurso. Continuar executando nesse estado é o que transforma atraso em erro publicado.

A correção é uma escada de seis degraus, subidos um de cada vez e só quando o anterior não resolveu: (1) externalizar o estado num artefato legível; (2) limitar o trabalho em andamento, uma frente por vez no mesmo recurso; (3) congelar escopo novo na fila; (4) automatizar o mecânico com script ou validador; (5) dividir a coordenação por subdomínio, só se a sobrecarga persistir; (6) escalar para a decisão de prioridade do dono, com o estado da fila como evidência. Em qualquer degrau, a correção é **avisada** — o que foi detectado e o que foi feito — porque correção silenciosa não cumpre a garantia: quem depende do trabalho precisa saber que o critério tinha afrouxado.

## Como usar

1. Baixe o [`SKILL.md`](SKILL.md) desta pasta e anexe ao seu agente de IA (Muse, Claude Code ou outra). Ele é autossuficiente: traz os sinais, a escada, a entrevista de adaptação, o exemplo preenchido e os limites.
2. Cole a mensagem do [`PROMPT.md`](PROMPT.md) ao lado, trocando cada placeholder `<...>` pelos seus dados: qual é o recurso disputado, onde o estado externo vai morar, qual é o critério de pronto e quem decide prioridade.
3. O agente faz a entrevista de adaptação antes de corrigir qualquer coisa e registra as respostas na configuração (modelo comentado em [`CONFIG.example.yaml`](CONFIG.example.yaml)).
4. Ao primeiro sinal confirmado de sobrecarga, volte ao degrau 1 antes de seguir executando: externalize o estado e conte na fonte. Suba um degrau por vez, avaliando com evidência se o anterior resolveu, e avise o dono em cada degrau.
5. Registre sinal, degrau, aviso e avaliação no modelo de [`TEMPLATES/registro.md`](TEMPLATES/registro.md). Sem registro, não há como provar depois que a correção aconteceu — nem que ela era necessária.

Os arquivos ao lado detalham o mesmo método por ângulo: [`WORKFLOW.md`](WORKFLOW.md) (fluxo com entrada e saída por etapa), [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) (critério verificável item a item), [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) (o que medir, com denominador), [`TESTES.md`](TESTES.md) (roteiro executável, distinto de resultado medido), [`LIMITACOES.md`](LIMITACOES.md) (o que o método não promete, com caso concreto) e [`PRIVACIDADE.md`](PRIVACIDADE.md) (o que nunca entra em arquivo público).

## Exemplo de uso completo (fictício)

Uma feira de artesanato fictícia monta o catálogo digital das peças: 60 fichas de produtos fictícios, um único arquivo de catálogo como recurso compartilhado e 4 frentes abertas ao mesmo tempo sobre ele — cerâmica, tecido, madeira e papel. O relato de cabeça dizia "48 fichas prontas". Os sinais apareceram juntos: o critério de pronto tinha virado "a descrição parece boa", 5 fichas estavam marcadas prontas sem leitura de volta e o número 48 era copiado do relato anterior, não contado.

Degrau 1, no mesmo dia: o estado foi externalizado num quadro legível e contado na fonte. O catálogo tinha 38 fichas marcadas prontas, 10 em andamento e 12 na fila — 38 + 10 + 12 = 60, e o 48 relatado era exatamente 38 + 10, ou seja, as em andamento contadas como prontas. Na conferência das 5 sem leitura de volta, 3 estavam certas e 2 erradas voltaram para em andamento: estado real de 36 prontas conferidas, 12 em andamento e 12 na fila. O dono fictício da feira foi avisado do sinal, do número corrigido e do degrau aplicado.

O estado externo sozinho não resolveu: as 4 frentes continuavam editando o mesmo catálogo e se sobrescrevendo. Degrau 2: uma frente por vez no catálogo — cerâmica ativa, tecido, madeira e papel pausadas com o estado registrado e ordem de retomada escrita. No dia seguinte, surgiu a ideia de adicionar vídeos das peças, que viraria uma quinta frente: o degrau 2 limita as frentes existentes, mas não impede escopo novo de tentar entrar, então subiu-se um degrau. Degrau 3: a ideia dos vídeos foi para a fila de ideias, sem entrar na execução corrente nem nas 60 fichas.

Avaliação três dias depois da detecção, contada na fonte: 45 fichas prontas conferidas, 6 em andamento e 9 na fila — 45 + 6 + 9 = 60. As 9 fichas novas prontas tinham leitura de volta registrada em 9 de 9, o número relatado era o número da fonte (45) e havia 1 frente ativa no catálogo. Os degraus 4, 5 e 6 não foram subidos, com o motivo registrado: contar 60 fichas uma vez por dia levava cerca de 5 minutos, barato demais para pagar um script ainda; com 1 frente ativa não havia coordenação para dividir; e a prioridade (cerâmica primeiro) já estava decidida pelo dono, sem conflito para escalar. A escada para onde a evidência manda parar — subir por precaução também é custo.

## O que tem dentro desta pasta

| Arquivo | Para que serve |
|---|---|
| [`SKILL.md`](SKILL.md) | O método autossuficiente: sinais, escada, entrevista, configuração, exemplo, portões e limites |
| [`WORKFLOW.md`](WORKFLOW.md) | O fluxo etapa a etapa, da detecção do sinal à avaliação de cada degrau |
| [`PROMPT.md`](PROMPT.md) | Mensagem pronta para colar no agente, com placeholders e exemplo preenchido |
| [`CONFIG.example.yaml`](CONFIG.example.yaml) | Configuração comentada, só com placeholders e padrões seguros |
| [`TEMPLATES/registro.md`](TEMPLATES/registro.md) | Modelo de registro de sinal, degrau, aviso e avaliação, com exemplo preenchido |
| [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) | Critério de pronto verificável, item a item |
| [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) | O que medir para saber se a correção resolveu, com denominadores |
| [`LIMITACOES.md`](LIMITACOES.md) | O que o método não promete: 6 limites com caso concreto, mecanismo e mitigação |
| [`TESTES.md`](TESTES.md) | Roteiro de 7 testes executáveis, com registro de execuções declarado vazio |
| [`PRIVACIDADE.md`](PRIVACIDADE.md) | A fronteira entre método público e operação privada |

São os 11 arquivos do padrão desta biblioteca (os 10 da tabela mais este README), sem extra: o método é de coordenação, não traz script — quando o degrau 4 chega, o script é da sua operação, escrito contra a sua conferência mecânica concreta.

## Como funciona por dentro (técnico)

O mecanismo tem três peças. **Detecção por sinal observável, não por sensação:** cada sinal é um fato conferível — critério de pronto diferente do escrito, item marcado pronto sem evidência de leitura de volta, número relatado diferente do número contado na fonte, contagem de frentes ativas sobre o mesmo recurso acima do limite. Sinal é fato; "estou sobrecarregado" é impressão, e impressão não dispara nem dispensa correção. **Escada com avaliação entre degraus:** cada degrau tem ação, custo crescente e critério de saída — a avaliação remede os mesmos sinais que dispararam a correção, na mesma fonte, depois de uma janela declarada; só sobe quem não resolveu. Isso evita os dois erros simétricos: corrigir de menos (externalizar o estado e continuar com 4 frentes se sobrescrevendo) e corrigir demais (dividir a coordenação por subdomínio quando bastava contar na fonte). **Aviso como parte da correção:** cada degrau gera um aviso ao dono com sinal detectado, degrau aplicado e efeito esperado, registrado com data. O aviso não é cortesia: é o que impede a correção de virar outro estado escondido na cabeça de quem coordena — exatamente a doença que o degrau 1 trata.

A ordem dos degraus não é arbitrária: ela vai do mais barato e reversível (escrever o estado) ao mais caro e estrutural (dividir coordenação, escalar decisão). Externalizar vem primeiro porque sem estado legível nenhum degrau seguinte tem evidência para avaliar — limitar frentes sem saber quantas estão abertas é chute, e escalar prioridade sem o estado da fila é opinião. Automatizar (degrau 4) vem depois de congelar escopo (degrau 3) porque script sobre processo que ainda muda de escopo toda semana vira retrabalho: primeiro estabiliza o que entra, depois automatiza a conferência do que ficou.

## Limites honestos

A escada corrige sobrecarga de coordenação, não falta de capacidade, de prazo ou de recurso: se o trabalho simplesmente não cabe no tempo, o degrau 6 escala a decisão de prioridade, mas nenhum degrau cria hora no dia. Sinal detectado tarde já pode ter publicado erro — a correção impede o próximo, não desfaz o anterior, que precisa de conferência própria. E o método depende de o estado externo ser atualizado no mesmo ciclo em que algo muda: quadro desatualizado é só uma cabeça externa igualmente errada, com aparência de verdade. Detalhe de cada limite, com caso concreto e mitigação, em [`LIMITACOES.md`](LIMITACOES.md); roteiro para testar a sua adaptação em [`TESTES.md`](TESTES.md).
