# WORKFLOW — Protocolo de verificação e estado externo

Fluxo de trabalho do método: da afirmação que alguém quer fazer até a verificação independente do que sai com o próprio nome. Serve para quem já leu a [`SKILL.md`](SKILL.md) e quer a ordem das etapas com entrada e saída de cada uma, sem reler o método inteiro. Exemplo fictício único, o mesmo dos outros arquivos: biblioteca comunitária fictícia catalogando doações, 228 livros no denominador corrigido, lista pública de 190 títulos ao final.

## Visão do fluxo

```text
afirmação a fazer (número/contagem/status/"pronto")
  -> dá para conferir na fonte agora?
       sim -> leitura real da fonte -> fato conferido (fonte apontável)
       não -> rótulo "não conferido" viaja com a afirmação
  -> rotular: fato conferido / inferência (pressupostos) / proposta
  -> dado faltante? declarar a falta, buscar ou perguntar (nunca completar)
  -> executou ou mudou algo? atualizar o estado externo no mesmo ciclo
  -> correção do dono? registrar como regra na hora, com alcance
  -> frente paralela? só com estado externo comum atualizado
  -> sai com o próprio nome? verificador independente confere na fonte
  -> veredito registrado (o que conferiu, o que ficou fora) -> pronto
```

## Etapa 1 — Adaptar antes de afirmar

Entrada: o trabalho concreto e quem é dono dele. Ação: responder à entrevista de adaptação da SKILL e registrar as respostas na configuração — onde o estado externo mora e quem atualiza, quais são as fontes de verdade, quais rótulos são obrigatórios, qual é a regra de paralelismo, onde correção vira regra, o que exige verificador independente e quem pode verificar. Saída: configuração registrada e estado externo nomeado. Sem estado externo e fonte de verdade apontável, o fluxo não começa: "conferir" não teria onde acontecer.

## Etapa 2 — Conferir na fonte ou rotular "não conferido"

Entrada: qualquer número, contagem, status ou "está feito" prestes a ser afirmado. Ação: ler a fonte agora — recontar na lista, reler o publicado, consultar o sistema — e afirmar a partir dessa leitura, com a fonte apontável. Se a conferência não é possível ou é desproporcional ao risco da afirmação, afirmar com o rótulo explícito "não conferido" e registrar o que falta para conferir. Memória, contexto da conversa e relato anterior não são fonte. Saída: afirmação com rótulo e, quando conferida, fonte e data da conferência.

## Etapa 3 — Rotular fato, inferência e proposta; declarar falta

Entrada: a afirmação já conferida ou rotulada. Ação: separar o que é fato conferido do que é inferência (conclusão com pressupostos declarados) e do que é proposta (sugestão de ação), com confiança proporcional à evidência — amostra pequena e fonte única pedem linguagem proporcional. Dado que falta é declarado como falta e buscado ou perguntado; nunca completado com o valor mais plausível. Saída: texto em que cada afirmação relevante carrega o seu tipo, e nenhuma lacuna está disfarçada de dado.

## Etapa 4 — Atualizar o estado externo no mesmo ciclo

Entrada: algo executado, concluído ou mudado. Ação: quem executou atualiza o estado externo antes de declarar pronto — número-fonte novo com onde conferir, decisão tomada, distinção que muda a conta, coerência que precisa fechar — de forma enxuta, fato + ponteiro para a fonte, sem transcrever documento inteiro. Saída: estado externo que uma sessão futura ou outra frente pode ler e continuar sem reconstruir contexto. Declarar pronto com estado desatualizado é defeito do fluxo, não economia de tempo.

## Etapa 5 — Correção do dono vira regra registrada

Entrada: qualquer correção de quem é dono do trabalho. Ação: registrar a regra no estado externo no mesmo ciclo, com o alcance dela — este projeto ou todos os do mesmo padrão, a partir de quando — e aplicar ao caso da vez. Saída: regra escrita que a próxima sessão encontra antes de repetir o erro. Correção que fica só na conversa conserta o caso e garante a repetição.

## Etapa 6 — Paralelismo só com estado comum vivo

Entrada: vontade ou necessidade de abrir frente paralela sobre o mesmo trabalho. Ação: conferir se existe estado externo comum, legível pelas frentes e atualizado no mesmo ciclo por todas, com regra clara de quem atualiza o quê. Se existe, o paralelismo abre; se não existe, uma frente por vez até o estado comum existir. Saída: frentes paralelas que somam sem contar o mesmo item duas vezes — ou a espera registrada, com o motivo.

## Etapa 7 — Verificação independente do que leva o nome

Entrada: resultado prestes a ser publicado, enviado ou declarado pronto com o próprio nome. Ação: quem não executou confere contra a fonte — relê o publicado, reconta o total, testa o declarado — e registra o veredito dizendo o que foi conferido e o que ficou fora, com amostragem declarada quando houver. Erro encontrado volta para correção e reconferência do ponto corrigido. Saída: veredito registrado; só depois dele o "pronto" com nome é declarado. Sem verificador disponível, publica-se declarando que não houve verificação independente, ou não se publica.

## Exemplo do fluxo inteiro (fictício)

Biblioteca comunitária fictícia, 2026-04-06: o relato "240 recebidos, 180 catalogados, faltam 60" nasceu rotulado **não conferido** (etapa 2) e foi conferido no mesmo dia na contagem física e na planilha: 240 itens, 12 revistas fora do acervo por correção da coordenadora registrada como regra (etapa 5), denominador de 228 livros com 154 catalogados conferidos, 26 em andamento e 48 aguardando — 154 + 26 + 48 = 228, e o 180 era 154 + 26. A segunda correção, "catalogado exige etiqueta e prateleira", também virou regra registrada. O estado externo (planilha por livro + caderno de regras + números-fonte datados) passou a ser atualizado ao fechar cada caixa, antes de relatar progresso (etapa 4). "Terminamos em três semanas" saiu como inferência com pressuposto de ritmo declarado, e "mutirão no sábado" como proposta (etapa 3). No sábado, duas voluntárias catalogaram em paralelo só depois de passarem a registrar na mesma planilha com caixas nomeadas (etapa 6). Em 2026-04-27, contagem na fonte: 190 catalogados, 14 em andamento, 24 aguardando (190 + 14 + 24 = 228). Antes da lista pública dos 190 títulos com o nome da biblioteca, voluntário que não catalogou fez leitura de volta de 38 fichas (20% de 190), achou 2 erros de prateleira, corrigidos e reconferidos 2 de 2; veredito registrado e lista publicada (etapa 7). Medição agregada fictícia do período: 96 afirmações registradas (71 fato conferido + 17 inferência + 8 proposta), 9 "não conferido" conferidos depois com 4 divergências (dentro dos 71 fatos conferidos: 62 + 9 = 71), 57 de 60 atualizações de estado no mesmo ciclo, 3 correções virando 3 regras.

## Limites do fluxo

O fluxo garante conferência, rotulagem e registro; não garante fonte certa, critério certo nem decisão boa com o número conferido. Etapa pulada por pressa não desaparece: ela vira rótulo ("não conferido", "sem verificação independente") ou defeito registrado — o que o fluxo proíbe é a etapa pulada em silêncio, com a afirmação saindo com cara de conferida. Detalhe em [`LIMITACOES.md`](LIMITACOES.md) e critério item a item em [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md).
