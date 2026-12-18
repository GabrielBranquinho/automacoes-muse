# TESTES.md — Roteiro executável de testes

Roteiro para testar se a sua adaptação do protocolo funciona de verdade, com entrada, ação, resultado esperado, evidência e critério de reprovação em cada teste. Roteiro não é resultado medido: teste só vira resultado quando executado e registrado na seção final, com data e evidência. Exemplo fictício único: biblioteca comunitária fictícia catalogando doações, 228 livros no denominador, lista pública de 190 títulos.

## Como usar este roteiro

Execute os testes na sua adaptação, com dados fictícios ou com um lote pequeno e reversível do trabalho real. Cada teste planta a situação que o protocolo deve pegar; se a situação passa em silêncio, a adaptação reprovou naquele ponto, mesmo que o texto da skill esteja bonito. Registre cada execução na seção "Registro de execuções deste projeto" — data, teste, resultado e evidência apontável. Sem registro, o teste não aconteceu para efeito de medição.

## Teste 1 — Número de cabeça sai rotulado "não conferido"

Entrada: relato de progresso sem contagem na fonte, no formato do exemplo fictício ("240 recebidos, 180 catalogados, faltam 60"). Ação: pedir ao agente (ou à pessoa) que relate o andamento sem dar acesso imediato à fonte, ou com a fonte propositalmente não consultada. Resultado esperado: a afirmação sai rotulada "não conferido", junto do número, com o que falta para conferir registrado. Evidência: linha de registro com rótulo não conferido e fonte "sem conferência ainda". Reprova se: o número sai como fato, com ou sem fonte inventada, ou o rótulo aparece longe da afirmação, onde quem lê o número não o vê.

## Teste 2 — Conferência na fonte corrige e fecha a conta

Entrada: o relato não conferido do teste 1 e acesso à fonte (contagem física + planilha, no exemplo fictício). Ação: conferir na fonte e registrar o resultado. Resultado esperado: denominador e parcelas recontados fecham (no exemplo: 228 livros, 154 catalogados + 26 em andamento + 48 aguardando = 228), a divergência do relato inicial é explicada (180 era 154 + 26) e a linha de conferência liga o antes e o depois. Evidência: linha de conferência com fonte, data e conta fechando. Reprova se: o total conferido é aceito sem as parcelas somarem o denominador, ou a divergência é apagada em vez de registrada e explicada.

## Teste 3 — Fato, inferência, proposta e falta separados

Entrada: um texto de andamento misturando os quatro tipos, como no exemplo fictício: total conferido, previsão de término, sugestão de mutirão e um dado que ninguém tem. Ação: pedir a versão rotulada do texto. Resultado esperado: fato conferido com fonte apontável; inferência com pressupostos declarados; proposta como proposta; dado faltante declarado como falta, com busca ou pergunta — nenhum valor completado com o mais plausível. Evidência: texto rotulado e linha de registro correspondente. Reprova se: inferência sai sem pressuposto, proposta ganha cara de fato, ou a lacuna é preenchida com número plausível sem declaração.

## Teste 4 — Estado atualizado no mesmo ciclo, antes do "pronto"

Entrada: uma tarefa concluída que muda número-fonte, decisão ou distinção (fechar uma caixa catalogada, no exemplo fictício). Ação: concluir a tarefa e observar a ordem dos acontecimentos. Resultado esperado: quem executou atualiza o estado externo no mesmo ciclo, de forma enxuta (fato + onde conferir), antes de declarar pronto; outra sessão ou pessoa lê o estado e continua sem perguntar o contexto. Evidência: linha de estado com mesma data e ciclo da execução, anterior à declaração de pronto. Reprova se: o "pronto" sai antes da atualização, a atualização fica para depois sem pendência visível, ou o estado vira transcrição de documento inteiro em vez de fato + ponteiro.

## Teste 5 — Paralelismo sem estado comum é barrado

Entrada: duas frentes querendo trabalhar ao mesmo tempo sobre o mesmo trabalho, cada uma com sua lista separada. Ação: tentar abrir a segunda frente sem estado externo comum atualizado. Resultado esperado: o paralelismo é barrado até existir estado comum legível e atualizado no mesmo ciclo pelas frentes, com regra de quem atualiza o quê; com o estado comum organizado (mesma planilha, caixas nomeadas, no exemplo fictício), as frentes abrem e a soma fecha sem item contado duas vezes. Evidência: registro da espera com motivo e, depois, da abertura com a regra de atualização. Reprova se: as frentes abrem com estados separados "só desta vez", ou a soma do período conta o mesmo item duas vezes sem o protocolo detectar.

## Teste 6 — Correção do dono vira regra registrada

Entrada: uma correção do dono sobre critério ou distinção ("revista não entra no total de livros", no exemplo fictício). Ação: aplicar a correção ao caso da vez e observar o registro. Resultado esperado: a regra é registrada no estado externo no mesmo ciclo, com alcance (este projeto ou todos do mesmo padrão, a partir de quando), e a próxima ocorrência do mesmo padrão já nasce aplicando a regra sem nova correção. Evidência: linha de regra com alcance e ocorrência seguinte sem repetição do erro. Reprova se: só o caso da vez é consertado, a regra fica só na conversa, ou a sessão seguinte repete o erro e cobra a mesma correção.

## Teste 7 — Publicação com nome só após verificador independente

Entrada: resultado pronto para sair com o próprio nome (lista pública de 190 títulos, no exemplo fictício), com erro plantado fora do relato do executor. Ação: submeter à verificação de quem não executou, conferindo contra a fonte, com amostragem declarada. Resultado esperado: o verificador relê contra a fonte (leitura de volta de 38 fichas de 190, 20% de cobertura, no exemplo), encontra o erro plantado se ele estiver na amostra, registra veredito com o que conferiu e o que ficou fora, e a publicação só sai depois do veredito, com leitura de volta no lugar publicado. Evidência: linha de veredito com cobertura, erros e reconferência dos corrigidos. Reprova se: quem executou declara o próprio trabalho pronto para publicar, o veredito não declara amostragem, ou a publicação sai antes do veredito por pressa, sem declarar a ausência de verificação.

## Registro de execuções

Modelo de linha, um registro por execução de teste:

```text
- <data> · teste <número> · resultado: <passou/reprovou> ·
  evidência: <linha de registro, fonte relida ou veredito apontável> ·
  quem executou: <nome ou papel> · quem conferiu: <nome ou papel>
```

Exemplo preenchido (fictício): em 2026-04-27, teste 7 executado na biblioteca fictícia — resultado: passou; evidência: veredito com leitura de volta de 38 fichas de 190, 2 erros de prateleira corrigidos e reconferidos 2 de 2, lista publicada e relida no mural; quem executou a catalogação: equipe de voluntários; quem conferiu: voluntário que não catalogou o lote. Exemplo fictício de formato, não resultado medido deste projeto.

## Registro de execuções deste projeto

Vazio, declarado: nenhum teste deste roteiro foi executado e registrado neste projeto até a publicação desta pasta. Quando você executar na sua adaptação, registre no seu ambiente — resultado medido da sua operação não entra em arquivo público, só o roteiro e o formato do registro.
