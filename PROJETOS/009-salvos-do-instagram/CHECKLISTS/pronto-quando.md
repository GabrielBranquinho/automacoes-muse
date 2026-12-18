# Pronto quando — Organização dos salvos do Instagram

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** da organização dos salvos: contar os posts salvos, definir coleções temáticas, classificar o que a API oficial retorna, adicionar às coleções **sem remover dos salvos** e declarar com número o restante que a API não alcança. Cada item só pode ser marcado com evidência observada — contagens que fecham, leitura de volta por coleção, restante inacessível nomeado. Item marcado por impressão vira "organizei tudo" com um terço dos posts fora das coleções e ninguém sabendo.

Use assim: copie a lista para o registro da sua instalação, marque conforme a evidência aparece e anote onde ela está. Item que não puder ser marcado vira tarefa com motivo exato. O fluxo está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes em [`../TESTES.md`](../TESTES.md).

## A lista

### Contagem e taxonomia (antes de mover qualquer item)

- [ ] **Entrevista de adaptação respondida e regra de não remover registrada.**
  Evidência: registro de que nada sai dos salvos sem ordem expressa, de quem faz login e por qual via oficial, e do que conta como coleção temática. Reprova se: organização começar removendo salvos "para limpar" sem ordem — remover é a ação irreversível que este método existe para evitar.
- [ ] **Total de salvos contado antes de classificar.**
  Evidência: contagem inicial registrada com data e fonte. Reprova se: classificação começar sem denominador — sem total, nenhum percentual ou restante pode ser afirmado depois.
- [ ] **Taxonomia de coleções definida com critério escrito por tema.**
  Evidência: lista de coleções com o critério de entrada de cada uma e a coleção "revisar" para o ambíguo. Reprova se: tema for decidido post a post sem critério, e o mesmo assunto cair em duas coleções conforme o humor do dia.

### Coleta e classificação

- [ ] **Coleta pela API oficial com retornados e faltantes registrados.**
  Evidência: quantos posts a API retornou e quantos faltam para o total contado, com a conta fechando. Reprova se: retornado for apresentado como total — API parcial tratada como completa é a mentira central que este projeto recusa.
- [ ] **Classificação por tema com ambíguo indo para "revisar", não para chute.**
  Evidência: cada post retornado numa coleção temática ou em "revisar", com a soma das coleções igualando os classificados e classificados mais "revisar" igualando os retornados. Reprova se: post ambíguo for empurrado para um tema para a conta "fechar bonita".
- [ ] **Adição às coleções sem remover dos salvos, conferida.**
  Evidência: posts presentes nas coleções e ainda presentes nos salvos, por amostragem declarada ou leitura completa. Reprova se: organizar tiver esvaziado os salvos no caminho.

### Leitura de volta e restante

- [ ] **Leitura de volta: contagem por coleção e total classificado relidos na fonte.**
  Evidência: números relidos depois da adição, batendo com o registro; divergência listada com as duas versões. Reprova se: "adicionei" for afirmado só pelo comando enviado, sem reler o que a plataforma mostra.
- [ ] **Restante inacessível declarado com número e caminho de conclusão.**
  Evidência: quantos salvos a API não retornou, por que isso acontece e qual é o caminho para concluir (coleta via navegador logado pela própria pessoa), sem fingir conclusão. Reprova se: restante sumir do relatório e o projeto se declarar 100% com denominador escondido.
- [ ] **Login só da pessoa, pela via oficial; credencial nunca em registro.**
  Evidência: acesso feito pela pessoa ou pelo cofre do ambiente; varredura dos registros sem senha ou token. Reprova se: credencial estiver em arquivo, registro ou conversa para "facilitar" a coleta.
- [ ] **Avisos configurados e testados.**
  Evidência: aviso recebido ao fim da classificação com as contagens que fecham e o restante declarado, distinguindo conclusão parcial de conclusão total. Reprova se: aviso disser "pronto" sem dizer quanto ficou fora.
- [ ] **Nenhum dado pessoal desnecessário registrado ou publicado.**
  Evidência: varredura sem lista de salvos de alguém publicada, sem credencial e sem dado de conta além do necessário. Reprova se: gosto pessoal virar vitrine pública sem a pessoa pedir.

## Exemplo preenchido (fictício)

Conta e números inventados para mostrar a lista fechada com as contas fechando; não são dados de ninguém.

- [x] Regra registrada: nada sai dos salvos sem ordem expressa; login pela própria pessoa fictícia.
- [x] Total contado antes: 512 posts salvos.
- [x] Taxonomia: 8 coleções temáticas com critério escrito, mais a coleção "revisar".
- [x] API retornou 430 posts; faltam 82 para o total (430+82=512), registrados como inacessíveis pela API.
- [x] Classificação: coleções temáticas somam 398 posts e "revisar" tem 32 (398+32=430, igual aos retornados).
- [x] Adição conferida: posts nas coleções e ainda nos salvos, por leitura de volta das contagens por coleção.
- [x] Restante declarado: 82 posts dependem de coleta via navegador logado pela pessoa; projeto declarado parcial, não concluído.
- [x] Aviso recebido com as contagens e o restante; varredura sem dado pessoal nem credencial.

## O que esta lista não prova

Lista fechada prova que a classificação foi feita e conferida na data da conferência; não prova que todos os salvos foram alcançados — a API pode não retornar todos, e o restante depende de acesso logado, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Post apagado pelo autor depois some da coleção sem aviso; coleção nova ou critério mudado reabrem a classificação dos ambíguos. Conclusão honesta aqui é parcial declarada com número, nunca total fingido.
