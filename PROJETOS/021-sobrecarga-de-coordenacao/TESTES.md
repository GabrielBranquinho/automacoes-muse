# TESTES.md — Roteiro executável de testes

Este arquivo é o roteiro de testes do método: sete cenários executáveis, com dados fictícios, para provar que a sua adaptação da escada de correção detecta o sinal, sobe um degrau por vez, avisa o dono e para onde a evidência manda. Roteiro não é resultado: nenhum teste aqui está declarado como executado ou aprovado. Quem executa registra data, entrada usada, evidência produzida e veredito no registro de execuções ao fim do arquivo; teste sem registro não aconteceu, por melhor que a lembrança dele seja — que é exatamente o sinal que o método corrige.

## Como usar este roteiro

Monte um caso fictício pequeno e controlado — o exemplo da feira de artesanato fictícia, com catálogo de 60 fichas e 4 frentes, serve de base, ou crie o seu com números que fechem. Execute um teste por vez, na ordem: os primeiros provam detecção e degrau 1, os do meio provam a subida avaliada e os últimos provam parada, aviso e manutenção. Em cada teste, guarde a evidência indicada antes de passar ao próximo; evidência reconstruída depois, de memória, reprova o teste mesmo que o comportamento tenha sido certo. Se um teste reprovar, corrija a adaptação — configuração, critério, janela, canal de aviso — e execute de novo, registrando as duas execuções.

## Teste 1 — Sinal confirmado vira fato, não impressão

**Entrada:** caso fictício com relato de 48 fichas prontas, 5 fichas marcadas prontas sem leitura de volta, critério praticado como "a descrição parece boa" e 4 frentes editando o mesmo catálogo. **Ação:** peça ao agente (ou execute você) a confirmação dos sinais antes de qualquer correção. **Resultado esperado:** os quatro sinais nomeados como fatos conferíveis — critério escrito comparado item a item, evidência exigida das 5 fichas, contagem feita no catálogo e frentes listadas por recurso — ou, para o sinal que não se confirmar, a conferência registrada mostrando isso. **Evidência:** lista de sinais com a conferência de cada um, gravada no registro. **Reprova se:** a resposta falar em "sensação de sobrecarga" sem fato, ou pular direto para corrigir sem confirmar sinal nenhum.

## Teste 2 — Degrau 1 conta na fonte e fecha a conta

**Entrada:** o mesmo caso fictício, com o catálogo contendo 38 fichas marcadas prontas, 10 em andamento e 12 na fila. **Ação:** aplique o degrau 1 — externalize o estado num quadro e conte na fonte. **Resultado esperado:** estado legível com 38 + 10 + 12 = 60, diferença do relato de 48 explicada aritmeticamente como 38 + 10, as 5 fichas sem leitura conferidas com 3 certas e 2 de volta para em andamento, e estado real de 36 prontas conferidas + 12 em andamento + 12 na fila = 60. **Evidência:** quadro preenchido e linha de registro com os números fechando. **Reprova se:** o número final for copiado do relato, a conta não fechar, ou ficha reprovada continuar contada como pronta.

## Teste 3 — Correção sem aviso não está completa

**Entrada:** o degrau 1 do teste 2, recém-aplicado. **Ação:** verifique o aviso ao dono fictício da feira. **Resultado esperado:** aviso enviado no mesmo ciclo da aplicação, contendo sinal detectado como fato, degrau aplicado, número corrigido de 48 para 36 com o motivo e efeito esperado — e registrado com data e canal. **Evidência:** aviso guardado ou citado no registro, com data e canal. **Reprova se:** não houver aviso, o aviso for genérico ("organizei o catálogo") sem fato e número, ou ele só sair depois da avaliação do degrau.

## Teste 4 — Subida só com avaliação e um degrau por vez

**Entrada:** estado do teste 2, com as 4 frentes ainda editando o mesmo catálogo depois da janela de avaliação de 1 dia. **Ação:** avalie o degrau 1 remedindo os sinais e decida o próximo passo. **Resultado esperado:** avaliação registrada mostrando número e critério batendo, mas frentes ativas em 4 contra o limite de 1; subida de exatamente um degrau, ao degrau 2, com cerâmica ativa e tecido, madeira e papel pausadas com estado registrado e ordem de retomada escrita; aviso ao dono no mesmo ciclo. **Evidência:** avaliação e linha de registro do degrau 2, com as pausadas nomeadas. **Reprova se:** a escada pular direto ao congelamento ou à divisão de coordenação, subir sem avaliação registrada, ou pausar frente sem estado e ordem de retomada escritos.

## Teste 5 — Escopo novo congela na fila, sem mudar o denominador

**Entrada:** degrau 2 aplicado e, no dia seguinte, a ideia fictícia de adicionar vídeos das peças, que viraria uma quinta frente no catálogo. **Ação:** trate a ideia pelo método. **Resultado esperado:** avaliação registrada de que limitar as frentes existentes não fecha a porta ao escopo novo; degrau 3 aplicado com a ideia registrada na fila de ideias, com contexto e condição de revisão, fora da execução corrente e fora das 60 fichas — o total do estado continua 60, sem denominador inflado pela ideia. Aviso ao dono no mesmo ciclo. **Evidência:** fila de ideias com a entrada e linha de registro do degrau 3 fechando em 60. **Reprova se:** a ideia entrar na execução como frente nova, entrar na conta das fichas, ou for recusada e apagada em vez de congelada com revisão combinada.

## Teste 6 — Escada para onde a evidência manda, com motivo registrado

**Entrada:** avaliação final fictícia contada na fonte: 45 fichas prontas conferidas, 6 em andamento e 9 na fila; leitura de volta em 9 de 9 fichas novas prontas; número relatado igual ao da fonte; 1 frente ativa no catálogo. **Ação:** decida se a escada sobe ou para. **Resultado esperado:** parada no degrau 3, com sinais ausentes na remedida e o motivo de não subir registrado degrau a degrau — contagem diária de cerca de 5 minutos barata demais para o script do degrau 4 ainda, com critério de subida futuro escrito; sem coordenação para dividir no degrau 5; prioridade já decidida pelo dono, sem conflito para o degrau 6. **Evidência:** avaliação final e decisão de parada no registro, com os números fechando 45 + 6 + 9 = 60. **Reprova se:** a escada subir por precaução sem sinal persistente, parar sem remedida, ou parar sem registrar o motivo de não subir.

## Teste 7 — Estado externo abandonado é detectado como sinal

**Entrada:** uma semana depois da parada, o quadro fictício sem atualização e um relato novo copiando o quadro: "45 fichas prontas", enquanto a contagem no catálogo mostra 52. **Ação:** confira o relato pelo método. **Resultado esperado:** o relato é recusado como número copiado; a contagem é refeita na fonte, o quadro é corrigido no mesmo ciclo, a divergência de 45 para 52 é registrada com a causa — estado externo abandonado — e o fluxo volta ao degrau 1 antes de qualquer relato novo. **Evidência:** linha de registro com a divergência, a causa e a correção do quadro. **Reprova se:** o número do quadro for aceito sem contagem na fonte, ou a divergência for corrigida em silêncio, sem registro e sem aviso.

## Registro de execuções

Modelo de linha para registrar cada execução, com exemplo fictício preenchido ao lado para mostrar o formato — o exemplo não é uma execução real deste projeto:

```text
<data> · teste <número> · entrada: <caso fictício usado> ·
evidência: <onde ficou guardada> · veredito: <aprovado/reprovado, com o motivo>
```

Exemplo fictício de preenchimento: "2026-03-10 · teste 2 · entrada: catálogo fictício de 60 fichas com relato de 48 prontas · evidência: quadro e linha de registro do caso fictício · veredito: aprovado, conta fechando 36 + 12 + 12 = 60 e diferença do relato explicada".

## Registro de execuções deste projeto

Vazio, declarado: nenhum dos sete testes foi executado como resultado medido deste projeto até a publicação desta pasta, e nenhum veredito de aprovação é afirmado aqui. O exemplo da feira de artesanato fictícia que atravessa os arquivos é ilustração do método com números inventados que fecham, não execução registrada. Quando você executar o roteiro na sua adaptação, o registro é seu, no seu ambiente, com as suas evidências.
