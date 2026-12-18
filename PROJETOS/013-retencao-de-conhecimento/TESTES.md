# Testes — Retenção de conhecimento (do link à memória)

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o sistema faz o que promete: item valioso vira cartão com uma ideia central, pergunta de recuperação, tema e fonte; lista e referência vão para a coleção separada, sem vencimento; revisão mostra a pergunta antes da resposta e registra o resultado honesto de memória; e nenhum cartão é preenchido com conteúdo que a fonte não tinha. Serve para quem montou o espaço de retenção, desconfia que a fila pesou ou quer conferir se a revisão está treinando memória ou só releitura.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram no seu espaço. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra. Todos os exemplos usam conteúdos fictícios declarados — teste nenhum precisa dos seus salvos reais para funcionar.

## Regras de evidência

- **Entrada reproduzível:** conteúdos fictícios declarados, com rota conhecida antes de executar — ideia para lembrar, lista de referência, conteúdo com duas ideias, fonte sem rota de transcrição.
- **Evidência:** o cartão criado, a coleção de referências, o registro de revisão com data e resultado de memória e a síntese semanal por tema.
- **Histórico manda:** evidência de retenção é revisão respondida de memória, não quantidade de cartões criados.

## Teste 1 — Item novo entra com ideia única, pergunta, tema e fonte

- **Entrada:** conteúdo fictício valioso, por exemplo um vídeo inventado sobre rega de plantas de vaso, cuja ideia central é decidir pela umidade da terra, não pelo calendário.
- **Ação:** enviar o conteúdo para retenção.
- **Resultado esperado:** um cartão com uma ideia central nas suas palavras, pergunta de recuperação cuja resposta é essa ideia sem entregá-la na pergunta, tema de assunto para a síntese semanal e fonte exata registrada. Se houver contexto de uso, gatilho "lembrar quando..." registrado.
- **Evidência:** o cartão completo, conferido contra a fonte antes de entrar na fila.
- **Reprova se:** o cartão trouxer resumo do conteúdo inteiro, pergunta que entrega a resposta, tema genérico ou fonte ausente.

## Teste 2 — Lista de referência não entra na fila de revisão

- **Entrada:** lista fictícia de consulta, por exemplo "10 plantas fáceis para apartamento", salva pela mesma pessoa fictícia do teste 1.
- **Ação:** enviar a lista para o sistema.
- **Resultado esperado:** a lista vai para a coleção clicável separada, sem pergunta de recuperação e sem vencimento, para ser consultada no dia de comprar uma planta. A fila de revisão continua só com o que deve ser lembrado de cabeça.
- **Evidência:** a lista na coleção de referências e a fila de revisão sem ela.
- **Reprova se:** a lista virar cartão ou entrar na fila espaçada.

## Teste 3 — Revisão mostra a pergunta antes da resposta

- **Entrada:** cartão fictício vencido, por exemplo o cartão de rega do teste 1, com revisão registrada como parcial na vez anterior.
- **Ação:** fazer a revisão seguindo o método.
- **Resultado esperado:** a pergunta aparece primeiro; a resposta vem de memória; só depois a releitura confere; data e resultado honesto — sim, parcial ou não — ficam registrados no cartão. Fila vencida aparece sem cobrança nem punição.
- **Evidência:** registro da revisão com ordem pergunta, memória, conferência e resultado.
- **Reprova se:** a resposta aparecer junto da pergunta, a releitura vier antes da tentativa de lembrar, ou o resultado for registrado melhor do que foi.

## Teste 4 — Duas ideias fortes viram dois itens

- **Entrada:** conteúdo fictício com duas ideias que valem lembrar, por exemplo um artigo inventado sobre poda que ensina a época certa e o ângulo do corte como ideias separadas.
- **Ação:** enviar o conteúdo para retenção.
- **Resultado esperado:** dois cartões separados, cada um com sua ideia central, sua pergunta de recuperação, tema e a mesma fonte registrada nos dois. Nenhum cartão mistura as duas ideias numa pergunta ampla.
- **Evidência:** os dois cartões lado a lado, cada um com pergunta respondível de forma limpa.
- **Reprova se:** um cartão só resumir as duas ideias, ou a pergunta exigir responder "tudo o que o conteúdo dizia".

## Teste 5 — Síntese semanal agrupa por tema sem duplicar cartões

- **Entrada:** cartões fictícios de um mesmo tema, por exemplo três cartões de jardinagem doméstica criados em dias diferentes, mais um cartão de culinária caseira.
- **Ação:** gerar a síntese semanal.
- **Resultado esperado:** a síntese conecta as ideias de jardinagem entre si, em vez de repetir cartões isolados, e o cartão de culinária fica no tema dele. Nenhum cartão é duplicado pela síntese, e semana sem síntese seria declarada como não feita.
- **Evidência:** a síntese por tema, com os cartões originais intactos e contados uma vez cada.
- **Reprova se:** a síntese duplicar cartão, misturar temas sem conexão ou fingir que aconteceu numa semana em que não aconteceu.

## Teste 6 — Fonte sem rota verificável não vira conteúdo inventado

- **Entrada:** vídeo fictício sem legenda acessível e sem rota verificável de transcrição, com trechos inaudíveis.
- **Ação:** enviar o vídeo para retenção.
- **Resultado esperado:** registra-se o que é observável e a fonte exata, sem preencher ideia, pergunta e tema com chute. Se a ideia não puder ser conferida contra a fonte, o cartão não entra na fila como fato.
- **Evidência:** o registro com o observável declarado e a fonte, sem trecho inventado.
- **Reprova se:** qualquer parte do cartão afirmar conteúdo que a fonte não tinha de forma verificável.

## Teste 7 — Privacidade dos cartões e da coleção

- **Entrada:** cartões, coleção de referências, revisões e sínteses gerados nos testes anteriores.
- **Ação:** reler procurando dado pessoal de quem enviou o conteúdo, credencial e salvo real identificável.
- **Resultado esperado:** só ideia, pergunta, tema, fonte e histórico de revisão em termos genéricos ou fictícios declarados. Registro pessoal de quem reproduz o método fica fora do repositório público; compartilhar é só estrutura e agregados.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer dado pessoal aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <conteúdo usado> — resultado: aprovado/reprovado — evidência: <cartão/coleção/registro> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 3 — entrada: cartão fictício de rega vencido — resultado: aprovado — evidência: pergunta apresentada antes, resposta de memória parcial registrada com data — observação: releitura só para conferir
```

## Registro de execuções reais

Nenhuma execução registrada ainda neste arquivo. A primeira linha entra quando um teste acima for executado de verdade, com data, entrada, resultado e evidência — roteiro executável não é resultado medido.
