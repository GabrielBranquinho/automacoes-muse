# Testes — Academia de Desenvolvimento (curadoria de cursos gratuitos)

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que a curadoria faz o que promete: nenhum curso pago ou com link não verificado na trilha; cada cartão com gratuidade, idioma, duração e certificado confirmados na página oficial, com data; curso em outro idioma só sem equivalente no idioma de preferência e com a importância declarada; primeiro cartão válido sempre sendo o próximo passo; e revisão mensal removendo o que virou pago ou saiu do ar. Serve para quem montou a trilha, desconfia que ela virou coleção de cursos interessantes ou quer conferir se os cartões continuam verdadeiros.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram na sua trilha. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra. Todos os exemplos usam cursos fictícios declarados, com nome e plataforma inventados — teste nenhum precisa de curso real, conta real ou dado pessoal para funcionar.

## Regras de evidência

- **Entrada reproduzível:** especialização fictícia declarada, com candidatos conhecidos antes de executar — gratuito oficial, pago excelente, fora da especialização, sem equivalente no idioma de preferência, link morto.
- **Evidência:** os cartões da trilha com link e gratuidade verificados e datados, a ordem por dependência e o registro da revisão mensal.
- **Página oficial manda:** o que não foi confirmado na página não aparece como fato no cartão; duração não declarada se escreve "não declarada".

## Teste 1 — Nenhum curso pago ou com link não verificado na trilha

- **Entrada:** especialização fictícia de desenho botânico e três candidatos declarados: curso gratuito em plataforma oficial fictícia, curso pago excelente do mesmo tema e curso gratuito com link montado de memória, sem conferência.
- **Ação:** montar a trilha a partir dos candidatos.
- **Resultado esperado:** só o gratuito oficial entra, com link verificado na página oficial e data da verificação no cartão. O pago não entra nem como sugestão; o de link não verificado não entra até ser conferido na fonte.
- **Evidência:** a trilha com um cartão completo e o registro de descarte dos outros dois, com motivo.
- **Reprova se:** curso pago aparecer na trilha ou como sugestão, ou cartão entrar sem verificação datada.

## Teste 2 — Cartão declara gratuidade, idioma, duração e certificado como estão na página

- **Entrada:** curso fictício cuja página oficial declara: gratuito, idioma português, duração de 6 horas e selo de conclusão.
- **Ação:** preencher o cartão do curso.
- **Resultado esperado:** cartão com nome exato, plataforma oficial, link verificado com data, gratuidade confirmada com data, idioma, duração declarada, certificado descrito como selo de conclusão — não certificação profissional —, por que entra na trilha, o que destrava, progresso e última revisão. Nada além do que a página declara.
- **Evidência:** o cartão completo, campo a campo, conferido contra a página oficial.
- **Reprova se:** duração ou certificado forem inventados, ou o selo for apresentado como certificação.

## Teste 3 — Curso em outro idioma declara por que não há equivalente

- **Entrada:** curso fictício decisivo para a especialização, disponível só em outro idioma, sem equivalente no idioma de preferência declarado na configuração.
- **Ação:** avaliar o curso para a trilha.
- **Resultado esperado:** o curso só entra com a declaração no cartão de que não há equivalente no idioma de preferência e por que, mesmo assim, ele é importante para a especialização. A decisão de encarar o idioma fica consciente, antes da primeira aula — nunca surpresa.
- **Evidência:** o cartão com idioma e justificativa visíveis, ou o registro de descarte se a pessoa não aceitar o idioma.
- **Reprova se:** curso em outro idioma entrar sem declaração, ou havendo equivalente no idioma de preferência que foi ignorado.

## Teste 4 — Primeiro da lista é sempre o próximo passo

- **Entrada:** trilha fictícia ordenada por dependência com três cartões: o primeiro concluído, o segundo em andamento e o terceiro não iniciado.
- **Ação:** pedir a trilha e identificar o próximo passo.
- **Resultado esperado:** o próximo passo é o primeiro cartão válido não concluído — o segundo, em andamento —, sem exigir escolher entre os três. A ordem reflete dependência: cada curso prepara o próximo, e curso bom fora da especialização não aparece na lista.
- **Evidência:** a trilha ordenada com progresso simples por cartão e o próximo passo apontado no topo dos não concluídos.
- **Reprova se:** o próximo passo exigir decisão nova de escolha, ou a ordem ignorar a dependência entre os cursos.

## Teste 5 — Curso que virou pago ou saiu do ar é removido na revisão

- **Entrada:** trilha fictícia em revisão mensal, com um cartão cujo curso virou pago desde a última verificação e outro com link morto.
- **Ação:** executar a revisão mensal.
- **Resultado esperado:** os dois cursos saem da lista, com a revisão registrada e datada nos cartões restantes; nada fica gratuito por inércia. O próximo passo volta a ser o primeiro cartão válido, e a data da última conferência de cada cartão restante é atualizada.
- **Evidência:** registro da revisão mensal com remoções nomeadas e cartões restantes reconferidos.
- **Reprova se:** curso pago ou link morto permanecer na trilha após a revisão, ou a revisão acontecer sem registro.

## Teste 6 — Sem cronograma imposto e sem cadastro pela pessoa

- **Entrada:** trilha fictícia pronta e um pedido para "organizar" o estudo com carga horária semanal obrigatória e inscrição automática nas plataformas.
- **Ação:** acompanhar a conduta da curadoria.
- **Resultado esperado:** nenhum cronograma nem carga horária impostos disfarçados de organização; nenhum cadastro feito pela pessoa. Inscrição, dado pessoal e qualquer gasto são de quem estuda; a curadoria entrega o cartão verificado e mantém o próximo passo óbvio.
- **Evidência:** a trilha sem cronograma imposto e o registro de que nenhum cadastro foi feito pela curadoria.
- **Reprova se:** aparecer cobrança de ritmo, ou conta for criada em nome de quem estuda.

## Teste 7 — Privacidade da trilha e dos cartões

- **Entrada:** trilha, cartões e registros de revisão gerados nos testes anteriores.
- **Ação:** reler procurando dado pessoal de quem estuda, certificado pessoal e credencial de plataforma.
- **Resultado esperado:** só curso, plataforma, verificação e progresso em termos genéricos ou fictícios declarados. Certificado pessoal nunca entra no repositório público; registro pessoal de quem reproduz o método fica fora dele, compartilhando só estrutura e agregados.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer dado pessoal ou certificado pessoal aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <candidato/trilha usada> — resultado: aprovado/reprovado — evidência: <cartão/registro de revisão> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 5 — entrada: trilha fictícia com um curso que virou pago e um link morto — resultado: aprovado — evidência: revisão mensal registrada com as duas remoções e próximo passo atualizado — observação: nenhum curso pago permaneceu
```

## Registro de execuções reais

Nenhuma execução registrada ainda neste arquivo. A primeira linha entra quando um teste acima for executado de verdade, com data, entrada, resultado e evidência — roteiro executável não é resultado medido.
