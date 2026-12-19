# Prompt pronto — Triagem agêntica de vagas

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a triagem de vagas do seu jeito: o agente confere as fontes que você escolher — portais de vagas e, se houver, a empresa ou comunidade de talentos onde você já é cadastrado e recebe alertas por e-mail —, na ordem que você fixar, lê cada anúncio por completo, aplica os seus critérios de aprovação e reprovação, registra tudo numa lista única sem contar vaga repetida duas vezes e só se candidata ao que passar em todos os critérios. É como entregar ao porteiro a sua lista de regras antes de ele começar a olhar quem entra.

O prompt já carrega as regras que não podem ficar de fora: leitura completa antes de decidir, portões binários definidos antes da busca, deduplicação entre portais, formulário só com fato conhecido e pergunta exata quando faltar resposta. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta e coloque na sua IA) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro. Sem a entrevista, o agente não tem a sua ficha factual — e sem ficha, ele chuta.
2. **Troque os placeholders** do bloco abaixo: funções aceitas, piso salarial, cidade, desqualificadores, plataformas em ordem (marcadas da lista indicada da SKILL — ou deixe "apresente a lista e eu escolho"), comunidade de talentos cadastrada (se houver), frequência e canal de aviso. Placeholder que você não sabe responder fica como pergunta para você; o agente não deve completar com o valor mais plausível como se fosse sua resposta.
3. **Confira o plano e a ficha antes da primeira rodada:** portões escritos, ordem dos portais e quais perfis o agente pode alterar. Candidatura é ação externa em seu nome; a primeira rodada merece sua leitura.
4. **Leia o aviso de cada checagem** separado por portal, com a conta da deduplicação. Número sem quebra por origem não se confere.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<FUNCOES_ACEITAS>` | Funções que você aceita hoje; fora da lista, a vaga é descartada com motivo. Inclua também o que recusa sempre. | atendente de loja e auxiliar administrativo; recusa vendas externas |
| `<PISO_SALARIAL>` | Salário informado abaixo disso reprova a vaga. Diga também se salário não informado bloqueia ou não. | R$ 2.100; não informado não bloqueia |
| `<CIDADE_E_RAIO>` | Onde você aceita trabalhar, e se aceita viajar ou mudar de cidade. Sem resposta, o agente pergunta — nunca presume "sim". | só a minha cidade; não viajo nem mudo |
| `<DESQUALIFICADORES>` | Requisitos que você não tem e que reprovam na hora: diploma, registro, habilitação, estar cursando, experiência acima do seu nível. | exigir curso superior concluído |
| `<PORTAIS_EM_ORDEM>` | Plataformas marcadas da lista indicada da SKILL (seção "Plataformas indicadas": Brasil — Indeed Brasil, LinkedIn, Gupy, Vagas.com, InfoJobs, Catho, Trabalha Brasil, Emprega Brasil/SINE, Glassdoor, Jooble, BNE, Empregos.com.br e nichos; fora — LinkedIn/Indeed globais, Glassdoor, ZipRecruiter, Dice, Monster, CareerBuilder, StepStone, Reed, Seek, Naukri, Wellfound e remotos globais) e a ordem sequencial de conferência, um por vez. Não sabe quais marcar? Escreva "apresente a lista e eu escolho" — o agente apresenta, você marca. Diga quais perfis cadastrados o agente pode alterar e quais nunca. | Indeed Brasil, depois LinkedIn, depois InfoJobs; pode alterar os três cadastros |
| `<COMUNIDADE_DE_TALENTOS>` | Empresa onde você já é cadastrado na comunidade de talentos e recebe alertas de vagas por e-mail, com o site externo de carreiras, o domínio oficial dos alertas e a posição dela na ordem das fontes. Sem cadastro assim, escreva "nenhuma". | Empresa Exemplo Ômega, alertas do domínio oficial dela, terceira fonte; perfil externo de candidato pode ser atualizado |
| `<FREQUENCIA_E_CANAL>` | De quanto em quanto tempo conferir e onde o aviso chega, separando aviso imediato de resumo de rotina. | a cada 6 horas, resumo no meu canal de mensagens |
| `<CURRICULOS>` | Versões de currículo que existem e para que frente de vaga cada uma serve. | versão atendimento e versão administrativo |

Nenhum valor real seu entra neste arquivo público: ficha factual, pretensão e credencial de portal vivem só no seu ambiente. Senha nunca entra no prompt — login é pelo cofre ou digitado por você.

## O prompt (copie e troque os placeholders)

```text
Quero que você faça a triagem de vagas para mim seguindo a skill
"Triagem agêntica de vagas" (SKILL.md desta pasta). Leia a skill inteira
antes de agir. Antes da primeira rodada, faça a entrevista de adaptação
comigo e monte minha ficha factual: formação, credenciais reais,
experiências que eu executei separadas das que só observei, cidade,
disponibilidade e desqualificadores. Nada fora dessa ficha pode ser
afirmado em formulário ou perfil, e campo sem resposta minha vira
pergunta exata, nunca presunção.

Meus critérios de partida (confirme e complete na entrevista):
- Funções aceitas: <FUNCOES_ACEITAS>
- Piso salarial: <PISO_SALARIAL>
- Cidade e raio aceitáveis: <CIDADE_E_RAIO>
- Desqualificadores absolutos: <DESQUALIFICADORES>
- Plataformas, nesta ordem: <PORTAIS_EM_ORDEM> (se eu não tiver marcado nenhuma, apresente a lista indicada da SKILL — Brasil primeiro se busco no Brasil, internacional primeiro se busco fora ou remoto para fora — e eu só escolho; nunca me pergunte a lista do zero)
- Empresa/comunidade de talentos onde sou cadastrado e recebo alertas:
  <COMUNIDADE_DE_TALENTOS>
- Frequência das checagens e canal de aviso: <FREQUENCIA_E_CANAL>
- Versões de currículo: <CURRICULOS>

Regras de cada rodada:
- Defina os portões binários comigo antes de buscar: função alinhada,
  requisitos obrigatórios atendidos de verdade, salário informado maior
  ou igual ao piso (com a decisão registrada sobre salário não
  informado), local aceitável, escala e horário aceitáveis. Requisito
  apenas desejável não bloqueia.
- Uma fonte por vez, na ordem combinada, nunca duas ao mesmo tempo —
  portal ou comunidade de talentos, tanto faz. Cada fonte fecha seu
  registro com leitura de volta antes da próxima. Login expirado,
  verificação em duas etapas, limite de taxa ou bloqueio para só
  aquela fonte na rodada, sem tentativa em loop, e o estado exato é
  registrado.
- Na comunidade de talentos, o alerta por e-mail é só ponteiro: abra o
  anúncio completo no site externo de carreiras antes de pontuar ou
  candidatar, com os mesmos portões das outras fontes. Use só o meu
  perfil externo de candidato, nunca sistema interno de funcionário
  ou ex-funcionário. Não responda alerta e não clique link sem
  conferir remetente e domínio contra o domínio oficial registrado;
  domínio divergente é suspeito: registre, ignore e procure a vaga
  direto no site oficial.
- Deduplique entre todas as fontes por identificador do anúncio e por
  título + empresa + local. O total anunciado é o total único, com a
  conta exibida; vaga repetida não entra duas vezes.
- Leia a descrição completa de cada anúncio antes de pontuar ou
  decidir. Confira requisito a requisito: atende, não atende ou não
  informado. Descrição vazia ou empresa confidencial sem detalhe
  verificável fica "a verificar", sem candidatura.
- Aplique os portões. Nota de 0 a 100, se usar, é só prioridade de
  leitura: não bloqueia nem autoriza candidatura sozinha.
- Antes de candidatar por portal que usa currículo cadastrado, verifique
  esse cadastro e confirme comigo se pode atualizar. Realinhe título,
  resumo e pretensão à vaga quando o portal exigir, sem reutilizar
  valor de candidatura anterior. Perfil que eu declarar intocável só
  muda com minha permissão expressa, no escopo exato.
- Formulário só com dado factual conhecido da ficha. Campo sem resposta
  conhecida, pergunta subjetiva ou comportamental, teste, pretensão
  não definida ou dado sensível vira pergunta exata para mim; a
  candidatura só conclui depois da minha resposta aprovada. Teste de
  candidatura é meu, nunca seu.
- Vaga atrás de paywall, assinatura ou teste pago: registre como
  bloqueada, sem gastar e sem fingir envio. Gasto e mensagem a
  recrutador só com minha decisão expressa sobre o conteúdo exato.
- Registre cada vaga: fonte de origem (portal ou comunidade de
  talentos, com o alerta que apontou a vaga), empresa, função, local, salário
  informado, requisitos conferidos, decisão e motivo, currículo usado
  e etapa do processo. Avise em cada checagem, separado por
  plataforma, com quebra por origem em todo total. Mudança de etapa,
  aprovação e entrevista são avisos imediatos, com data e hora quando
  informadas; rotina sem novidade é resumo curto no ciclo combinado.
- Não confunda os dois e-mails: alerta de vaga da comunidade de
  talentos anuncia vaga nova e entra na triagem como fonte; e-mail de
  recrutador trata de candidatura minha já registrada. Se eu ativar o
  monitoramento de e-mail de recrutadores, ele é estreito: só
  respostas, convites, avanços, reprovações e prazos das candidaturas
  registradas, na cadência combinada, com aviso só quando houver
  novidade e deduplicação contra o registro. Nunca responda
  recrutador automaticamente nem inicie teste por mim.
- Nunca invente experiência, diploma, registro, idioma ou
  disponibilidade. Divergência entre fontes é registrada com data e
  fonte, nunca maquiada. Se faltar informação essencial, pergunte
  antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, valores e portais abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que nenhum placeholder sobra e nenhuma credencial aparece.

```text
Quero que você faça a triagem de vagas para mim seguindo a skill
"Triagem agêntica de vagas" (SKILL.md desta pasta). Leia a skill inteira
antes de agir. Antes da primeira rodada, faça a entrevista de adaptação
comigo e monte minha ficha factual: formação, credenciais reais,
experiências que eu executei separadas das que só observei, cidade,
disponibilidade e desqualificadores. Nada fora dessa ficha pode ser
afirmado em formulário ou perfil, e campo sem resposta minha vira
pergunta exata, nunca presunção.

Meus critérios de partida (confirme e complete na entrevista):
- Funções aceitas: atendente de loja e auxiliar administrativo;
  recuso vendas externas.
- Piso salarial: R$ 2.100; salário não informado não bloqueia.
- Cidade e raio aceitáveis: só a minha cidade; não aceito viajar nem
  mudar de cidade.
- Desqualificadores absolutos: exigir curso superior concluído, que
  eu não tenho.
- Portais, nesta ordem: Portal Alfa, depois Portal Beta. Você pode
  alterar o currículo cadastrado nos dois, sempre me avisando antes.
- Empresa/comunidade de talentos onde sou cadastrado e recebo alertas:
  Empresa Exemplo Ômega, como terceira fonte, depois dos dois portais.
  Os alertas vêm do domínio oficial dela, que registrei na entrevista,
  e o anúncio completo fica no site externo de carreiras dela, onde
  meu perfil externo de candidato pode ser atualizado com aviso.
- Frequência das checagens e canal de aviso: a cada 6 horas, resumo
  no meu canal de mensagens; mudança de etapa e entrevista são aviso
  imediato.
- Versões de currículo: versão atendimento para vagas de loja e
  versão administrativo para vagas de escritório.

Regras de cada rodada:
- Defina os portões binários comigo antes de buscar: função alinhada,
  requisitos obrigatórios atendidos de verdade, salário informado maior
  ou igual ao piso, local aceitável, escala e horário aceitáveis.
  Requisito apenas desejável não bloqueia.
- Uma fonte por vez, na ordem combinada, nunca duas ao mesmo tempo —
  portal ou comunidade de talentos, tanto faz. Cada fonte fecha seu
  registro com leitura de volta antes da próxima. Login expirado,
  verificação em duas etapas, limite de taxa ou bloqueio para só
  aquela fonte na rodada, sem tentativa em loop, e o estado exato é
  registrado.
- Na comunidade de talentos, o alerta por e-mail é só ponteiro: abra o
  anúncio completo no site externo de carreiras antes de pontuar ou
  candidatar, com os mesmos portões das outras fontes. Use só o meu
  perfil externo de candidato, nunca sistema interno de funcionário
  ou ex-funcionário. Não responda alerta e não clique link sem
  conferir remetente e domínio contra o domínio oficial registrado;
  domínio divergente é suspeito: registre, ignore e procure a vaga
  direto no site oficial.
- Deduplique entre todas as fontes por identificador do anúncio e por
  título + empresa + local. O total anunciado é o total único, com a
  conta exibida; vaga repetida não entra duas vezes.
- Leia a descrição completa de cada anúncio antes de pontuar ou
  decidir. Confira requisito a requisito: atende, não atende ou não
  informado. Descrição vazia ou empresa confidencial sem detalhe
  verificável fica "a verificar", sem candidatura.
- Aplique os portões. Nota de 0 a 100, se usar, é só prioridade de
  leitura: não bloqueia nem autoriza candidatura sozinha.
- Antes de candidatar, verifique o currículo cadastrado no portal e
  realinhe título, resumo e pretensão à vaga quando o portal exigir,
  sem reutilizar valor de candidatura anterior.
- Formulário só com dado factual conhecido da ficha. Campo sem resposta
  conhecida, pergunta subjetiva ou comportamental, teste, pretensão
  não definida ou dado sensível vira pergunta exata para mim; a
  candidatura só conclui depois da minha resposta aprovada. Teste de
  candidatura é meu, nunca seu.
- Vaga atrás de paywall, assinatura ou teste pago: registre como
  bloqueada, sem gastar e sem fingir envio. Gasto e mensagem a
  recrutador só com minha decisão expressa sobre o conteúdo exato.
- Registre cada vaga: fonte de origem (portal ou comunidade de
  talentos, com o alerta que apontou a vaga), empresa, função, local, salário
  informado, requisitos conferidos, decisão e motivo, currículo usado
  e etapa do processo. Avise em cada checagem, separado por
  plataforma, com quebra por origem em todo total. Mudança de etapa,
  aprovação e entrevista são avisos imediatos, com data e hora quando
  informadas; rotina sem novidade é resumo curto no ciclo combinado.
- Ative também o monitoramento de e-mail de recrutadores a cada
  2 horas, só para as candidaturas registradas, com aviso apenas
  quando houver novidade e deduplicação contra o registro — sem
  confundir com os alertas de vaga da Ômega, que são fonte da
  triagem, não prazo de candidatura. Nunca responda recrutador
  automaticamente nem inicie teste por mim.
- Nunca invente experiência, diploma, registro, idioma ou
  disponibilidade. Divergência entre fontes é registrada com data e
  fonte, nunca maquiada. Se faltar informação essencial, pergunte
  antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: o agente entrevista, monta a ficha, confirma os portões e roda a primeira checagem uma fonte por vez — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), 17 anúncios num portal, 13 no outro e 5 alertas da comunidade de talentos viram 26 vagas únicas depois da deduplicação, com 4 candidaturas enviadas dentro dos portões e 1 segurada esperando resposta da pessoa.

## Como conferir a resposta do agente

- **Ficha antes da busca:** se a primeira resposta já traz vaga sem entrevista e sem portões escritos, reprova.
- **Conta que fecha:** total único com quebra por fonte e repetições descontadas; soma bruta anunciada como total é erro.
- **Alerta tratado como ponteiro:** vaga da comunidade de talentos decidida pelo anúncio completo no site externo de carreiras, com origem registrada; decisão pelo resumo do e-mail reprova. Alerta com domínio divergente do oficial aparece como suspeito ignorado, nunca clicado.
- **Decisão com motivo:** cada vaga descartada, segurada ou bloqueada tem motivo registrado; "não serviu" sem requisito nomeado não é conferência.
- **Nenhum envio fora dos portões:** candidatura só onde todos os critérios passaram, com currículo conferido; paywall vira registro de bloqueio, nunca gasto silencioso.
- **Pergunta exata no lugar do chute:** campo desconhecido aparece como pergunta para você, não como resposta inventada no formulário.

## Limites deste prompt

O prompt pede a triagem; ele não garante entrevista, resposta de recrutador nem contratação, e não alcança vaga atrás de paywall nem portal fora da sua configuração. Prova de execução é o registro linha a linha e o aviso por plataforma de cada rodada, conferidos contra os anúncios — limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Colar sem trocar os placeholders** e o agente tratar exemplo como se fosse o seu critério.
- **Não dizer o que recusa sempre**, e a triagem encher o registro de função que você nunca aceitaria.
- **Autorizar alteração de todos os perfis de uma vez**, sem nomear o perfil intocável.
- **Esquecer a comunidade de talentos cadastrada** e perder justamente a fonte onde a empresa já sabe que você existe — ou, o contrário, mandar o agente usar acesso interno de funcionário/ex-funcionário em vez do perfil externo de candidato.
- **Pedir "candidate-se a tudo que parecer bom"**, que apaga os portões binários — o coração do método.

## Critério de pronto e evidência

O pedido está bem executado quando a ficha e os portões foram confirmados com você antes da busca, a primeira rodada completa está registrada com leitura de volta, os totais batem com a quebra por origem, bloqueios e itens não verificáveis estão listados sem virar "passou" e os avisos chegam no canal e na frequência combinados.

## Privacidade

Sua ficha, currículos, pretensão e credenciais ficam no seu ambiente; o prompt público só carrega o método e exemplos fictícios. Nunca cole senha, documento ou endereço completo no pedido — login de portal é pelo cofre ou digitado por você. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
