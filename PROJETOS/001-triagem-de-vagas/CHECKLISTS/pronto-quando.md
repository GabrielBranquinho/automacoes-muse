# Pronto quando — Triagem agêntica de vagas

## Para que serve, em linguagem simples

Esta é a **conferência final da instalação** da triagem de vagas: o sistema que lê anúncios por completo, aplica portões binários de elegibilidade (passa ou não passa, sem meio-termo) e só se candidata quando todos passam. Cada item só pode ser marcado com evidência observada — ficha confirmada, registro gravado e relido, bloqueio simulado. Item marcado por impressão ("acho que está rodando") não fecha a instalação; fecha a ilusão dela, e o erro aparece depois como candidatura errada ou vaga boa perdida em silêncio.

Use assim: copie a lista para o registro da sua instalação, marque item a item conforme a evidência aparece e anote ao lado onde ela está (ficha, ledger, aviso recebido). Item que não puder ser marcado não é pulado: o motivo exato fica registrado e vira a próxima tarefa. O fluxo que produz essas evidências está em [`../WORKFLOW.md`](../WORKFLOW.md) e os testes detalhados em [`../TESTES.md`](../TESTES.md).

## A lista

### Ficha e portões (antes de buscar qualquer vaga)

- [ ] **Entrevista de adaptação respondida e ficha factual confirmada por quem procura emprego.**
  Evidência: ficha registrada com funções aceitas e recusadas, formação e credenciais reais, cidade e raio, disponibilidade para viajar/mudar declarada pela pessoa (nunca presumida), piso salarial e se salário não informado bloqueia. Reprova se: algum campo tiver sido preenchido por inferência — por exemplo, "aceita mudar: sim" sem a pessoa ter dito. Campo sem resposta fica vazio e vira pergunta exata quando a vaga exigir.
- [ ] **Desqualificadores absolutos escritos antes da primeira busca.**
  Evidência: lista explícita (diploma que a pessoa não tem, registro profissional ausente, carteira de habilitação exigida, estar cursando, anos de experiência acima do nível). Reprova se: desqualificador for descoberto no meio de uma candidatura, porque aí a decisão já foi contaminada pela vontade de enviar.
- [ ] **Portões binários definidos e nota separada da decisão.**
  Evidência: regra escrita de que função alinhada, requisitos obrigatórios atendidos de verdade, salário (quando informado) no piso ou acima, local e escala aceitáveis são portões; a nota de 0 a 100, se existir, é só prioridade de leitura. Reprova se: nota alta autorizar candidatura com requisito obrigatório não atendido — o portão manda, a nota não.
- [ ] **Fontes, ordem sequencial e permissões de perfil registrados.**
  Evidência: plataformas marcadas a partir da lista indicada apresentada na entrevista (Brasil ou internacional, conforme a busca — a pessoa escolhe, não inventa a lista do zero), lista ordenada de fontes (uma por vez, nunca duas ao mesmo tempo), quais perfis cadastrados a IA pode alterar e quais nunca, e qual versão de currículo serve para cada tipo de vaga. Reprova se: duas fontes rodarem em paralelo disputando o mesmo registro, ou currículo cadastrado for alterado sem confirmação.
- [ ] **Comunidade de talentos cadastrada registrada como fonte — ou ausência declarada.**
  Evidência: para cada empresa onde a pessoa é cadastrada e recebe alertas, empresa, site externo de carreiras, domínio oficial dos alertas, posição na ordem das fontes e se o perfil externo de candidato pode ser alterado; sem cadastro assim, a ausência está escrita na ficha, não presumida. Reprova se: alerta for clicado sem conferir o domínio oficial, decisão sair do resumo do alerta sem abrir o anúncio completo no site de carreiras, ou qualquer passo usar sistema interno de funcionário/ex-funcionário em vez do perfil externo de candidato.

### Primeira execução

- [ ] **Primeira execução completa registrada no ledger, portal a portal.**
  Evidência: linhas com portal, empresa, função, local, salário informado (ou "não informado"), requisitos conferidos um a um (atende / não atende / não informado), decisão e motivo, currículo usado e etapa. Reprova se: decisão existir sem leitura completa do anúncio — nota preliminar sem ler a descrição inteira é proibida neste método, porque requisito desqualificador costuma morar no fim do texto.
- [ ] **Deduplicação conferida entre portais.**
  Evidência: mesma vaga anunciada em duas fontes — inclusive por alerta de comunidade de talentos e por portal — aparece uma vez nas contagens, casada por identificador do anúncio ou por título+empresa+local, com todas as origens anotadas. Reprova se: total somar a mesma vaga duas vezes e inflar o relatório.
- [ ] **Leitura de volta feita contra a fonte.**
  Evidência: o que foi gravado no ledger e, havendo candidatura, o que o portal mostra como enviado foram relidos e batem com a decisão registrada. Reprova se: "enviado" for afirmado só porque o botão foi clicado, sem a confirmação do portal.
- [ ] **Divergências e não verificáveis listados, sem virar "passou".**
  Evidência: descrição vazia, empresa confidencial sem detalhe verificável e requisito ambíguo aparecem como "a verificar", segurados sem candidatura. Reprova se: item não verificável for classificado como aprovado por conveniência.

### Portões na prática

- [ ] **Formulário só com dado factual conhecido; pergunta subjetiva vira pergunta exata.**
  Evidência: campo sem resposta conhecida, pergunta comportamental, teste ou pretensão não definida geraram pergunta à pessoa e a candidatura só concluiu após a resposta dela, reescrita e aprovada. Reprova se: resposta comportamental tiver sido inventada pela IA em nome da pessoa.
- [ ] **Paywall e bloqueio tratados sem gasto e sem fingimento.**
  Evidência: vaga atrás de assinatura ou teste pago registrada como bloqueada; login expirado, segundo fator ou limite de taxa pararam só aquele portal na rodada, sem repetição em loop, e os demais seguiram. Reprova se: envio for declarado sem ter acontecido, ou o sistema insistir num portal bloqueado até travar a conta.
- [ ] **Currículo cadastrado verificado antes de candidatar pelo portal.**
  Evidência: conferência registrada do currículo que o portal vai anexar, com confirmação da pessoa se ele puder ser atualizado, e pretensão/título realinhados à vaga. Reprova se: candidatura sair com currículo velho ou pretensão herdada de outra vaga.

### Avisos e privacidade

- [ ] **Avisos configurados e testados no canal e na frequência escolhidos.**
  Evidência: aviso de checagem recebido, separado por plataforma, com quebra por origem em todo total; mudança de etapa, aprovação e entrevista como aviso imediato com data e hora quando informadas. Reprova se: total vier sem dizer de qual portal veio cada parte.
- [ ] **Nenhum dado pessoal desnecessário registrado ou publicado.**
  Evidência: varredura do ledger e de qualquer página pública sem documento, telefone, endereço completo, data de nascimento nem credencial; senha só no cofre do ambiente ou digitada pela pessoa. Reprova se: credencial estiver em arquivo, registro ou conversa.

## Exemplo preenchido (fictício)

Pessoa, portais e números inventados para mostrar a lista fechada com evidência; não são dados de ninguém.

- [x] Ficha confirmada: pessoa fictícia que aceita funções de atendimento e estoque, recusa vendas externas, mora na cidade fictícia de Vale Claro e aceita bairros vizinhos, declarou que não muda de cidade, piso de R$ 2.200 e salário não informado não bloqueia.
- [x] Desqualificadores escritos: diploma de enfermagem (não tem), habilitação categoria D (não tem) e experiência acima de 5 anos.
- [x] Portões definidos; nota só ordena a leitura.
- [x] Dois portais fictícios e a comunidade de talentos fictícia da Empresa Exemplo Ômega em ordem fixa, uma fonte por vez, com domínio oficial dos alertas registrado; perfil do portal A pode ser atualizado, o do B nunca, e o perfil externo de candidato da Ômega só com aviso; currículo "atendimento" e currículo "estoque" mapeados.
- [x] Primeira execução: 14 anúncios lidos por completo, 3 duplicados entre portais removidos, 11 únicos no ledger; 4 passaram em todos os portões, 5 reprovados com motivo, 2 "a verificar" por descrição vazia. Conta: 4+5+2=11.
- [x] Leitura de volta: as 4 candidaturas aparecem como enviadas nos portais, com o currículo certo em cada uma.
- [x] Uma pergunta comportamental virou pergunta exata; a resposta da pessoa foi reescrita, aprovada e só então enviada.
- [x] Uma vaga atrás de paywall registrada como bloqueada, sem gasto; um login expirado parou só o portal B naquela rodada.
- [x] Avisos recebidos separados por portal; varredura sem dado pessoal desnecessário.

## O que esta lista não prova

Lista fechada prova que a instalação passou pelos portões na data da conferência; não prova que haverá entrevista, resposta ou emprego — cobertura é a das fontes configuradas e do que estiver acessível sem paywall, como declara [`../LIMITACOES.md`](../LIMITACOES.md). Mudança de ficha (nova formação, novo piso, nova cidade) reabre os itens afetados: confira de novo antes de confiar de novo. E candidatura ampla não é aceitação ampla: numa oferta real, deslocamento, escala, sono e trajetória voltam a ser pesados pela pessoa antes de aceitar.
