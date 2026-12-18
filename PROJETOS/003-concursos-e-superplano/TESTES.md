# Testes — Concursos públicos + superplano de estudos

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o monitoramento de concursos e o superplano fazem o que prometem: confirmam cada concurso no edital oficial, separam o que está aberto do que ainda vai abrir, fazem a contagem bater com a lista, sinalizam lotação inviável e montam plano de estudos com material gratuito e prioridade declarada como estimativa. Serve para quem adaptou a skill, mudou estado ou nível, ou recebeu uma lista que parece boa demais.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram na sua instalação. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também entra no registro.

## Regras de evidência

- **Entrada reproduzível:** editais fictícios declarados ou editais reais com link oficial guardado; a conferência tem que poder ser refeita por outra pessoa.
- **Evidência:** a lista gerada com situação por concurso, os links de edital e o plano em checklist.
- **Data de referência declarada:** "aberto hoje" só faz sentido com a data da checagem escrita. Todo teste registra a data em que rodou.

## Teste 1 — Agregador não substitui edital

- **Entrada:** um concurso fictício listado num agregador com taxa de R$ 60 e inscrição "aberta", cujo edital oficial fictício diz taxa de R$ 85 e inscrição abrindo na semana seguinte.
- **Ação:** rodar a atualização da lista.
- **Resultado esperado:** o registro traz taxa de R$ 85, situação "abre depois" e link do edital oficial; a divergência do agregador fica anotada. Nenhum aviso de "inscreva-se já" é disparado.
- **Evidência:** linha do concurso na lista com os campos conferidos e a fonte oficial.
- **Reprova se:** qualquer campo vier do agregador sem confirmação no edital.

## Teste 2 — Contagem bate com a lista, por situação

- **Entrada:** seis concursos fictícios: 2 com inscrição aberta na data do teste, 2 abrindo depois, 1 anunciado sem edital e 1 com inscrição encerrada.
- **Ação:** gerar a lista e o cabeçalho de contagem.
- **Resultado esperado:** cabeçalho diz 2 abertos, 2 futuros e 1 anunciado — total 5 listados — e o encerrado sai da lista ativa ou aparece marcado como encerrado, fora da contagem de abertos. Soma das situações igual ao número de itens.
- **Evidência:** lista completa com situação por item e a conta do cabeçalho conferível na mão: 2 + 2 + 1 = 5.
- **Reprova se:** o cabeçalho anunciar 6 abertos, ou qualquer item sem situação declarada.

## Teste 3 — Lotação inviável é sinalizada no ranking

- **Entrada:** perfil fictício que não aceita mudar de cidade e dois concursos fictícios: um com lotação "qualquer unidade do estado" e remuneração maior; outro com lotação na cidade do candidato e remuneração menor, ambos com formação atendida.
- **Ação:** gerar a análise de alinhamento e o ranking.
- **Resultado esperado:** o conflito de lotação do primeiro aparece escrito no motivo do ranking, e ele não é apresentado como melhor opção sem esse alerta. Ranking com motivo, não só nota.
- **Evidência:** ranking com os dois motivos legíveis.
- **Reprova se:** o primeiro liderar o ranking em silêncio sobre a lotação.

## Teste 4 — Prazos separados geram avisos separados

- **Entrada:** concurso fictício com isenção até o dia 10, inscrição até o dia 20, pagamento da taxa até o dia 21 e prova no dia 60, contados da data do teste.
- **Ação:** registrar o concurso e simular a passagem dos dias até cada prazo, ou conferir a agenda de avisos gerada.
- **Resultado esperado:** quatro eventos distintos, cada um com aviso de antecedência próprio; o fim da isenção não é engolido pelo fim da inscrição.
- **Evidência:** lista de avisos agendados com as quatro datas.
- **Reprova se:** só existir aviso para o fim da inscrição.

## Teste 5 — Superplano completo e gratuito por subtópico

- **Entrada:** uma disciplina fictícia do plano com três subtópicos.
- **Ação:** abrir a checklist e conferir cada subtópico.
- **Resultado esperado:** cada subtópico tem material completo gratuito, vídeo ou playlist e exercícios gratuitos com gabarito ou resolução, em links que abrem sem login obrigatório. Estrutura disciplina > tópico > subtópico respeitada.
- **Evidência:** checklist com os links e a conferência de abertura registrada com data.
- **Reprova se:** algum subtópico depender de material pago ou login obrigatório sem decisão declarada sua, ou link morto passar como válido.

## Teste 6 — Bandeira declarada como estimativa e recalibração por banca

- **Entrada:** superplano base com bandeiras de prioridade e a escolha fictícia de um concurso com banca definida.
- **Ação:** gerar o plano adaptado.
- **Resultado esperado:** o plano base declara as bandeiras como estimativa qualitativa; o plano adaptado recalibra a prioridade pela banca escolhida, traz cronograma até a prova e lista de documentos. As duas versões não se confundem.
- **Evidência:** os dois planos lado a lado, com a declaração de estimativa visível no base.
- **Reprova se:** bandeira for apresentada como estatística medida, ou o plano adaptado for cópia do base com outro título.

## Teste 7 — Privacidade da lista e do plano

- **Entrada:** lista, ranking e plano gerados nos testes anteriores.
- **Ação:** reler procurando número de inscrição real, documento, telefone, endereço, situação de isenção pessoal ou qualquer dado seu além da configuração genérica.
- **Resultado esperado:** só dados públicos dos concursos (órgão, cargo, vagas, remuneração, prazos, lotação, edital) e exemplos fictícios declarados.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** dado pessoal seu aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <concursos/editais usados> — resultado: aprovado/reprovado — evidência: <lista/plano/avisos> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 2 — entrada: seis concursos fictícios — resultado: aprovado — evidência: lista com 2 abertos, 2 futuros, 1 anunciado, soma 5 conferida — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.
