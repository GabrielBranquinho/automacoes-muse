# Prompt pronto — Job Vacancy Triage

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a triagem de vagas reais por portões binários de elegibilidade nas suas fontes — portais de vagas e, quando houver, empresa ou comunidade de talentos onde você já é cadastrado e recebe alertas por e-mail, com site externo de carreiras. Em linguagem simples: o agente trabalha as fontes uma por vez na ordem combinada, lê cada anúncio por completo — na comunidade de talentos, o alerta é só ponteiro e a decisão sai do anúncio completo no site externo de carreiras —, confere requisito a requisito contra os portões que você definiu — função alinhada, requisitos obrigatórios, salário contra o piso, local — e só se candidata quando todos passam. Nota numérica, se existir, é só prioridade de relatório: nunca bloqueia nem autoriza candidatura sozinha.

O prompt já carrega as regras que não podem ficar de fora: fontes uma por vez, alerta de comunidade de talentos tratado como ponteiro com decisão pelo anúncio completo e link só com domínio oficial conferido, só perfil externo de candidato nunca sistema interno, perfil armazenado conferido antes de enviar, formulário só com dado factual conhecido e teste de candidatura feito por você. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<FUNCOES_ALINHADAS>` | Quais funções contam como alinhadas para você agora, e quais estão fora. | auxiliar de biblioteca e atendente de livraria contam; função que exige diploma que eu não tenho está fora |
| `<PISO_SALARIAL>` | Seu piso salarial e se salário não informado no anúncio passa ou bloqueia. | piso de R$ 2.200,00; salário não informado bloqueia, não passa |
| `<REGIAO_E_ESCALA>` | Região aceita e escala ou horário aceitos. | a cidade onde moro e as vizinhas até 15 km; aceito escala de segunda a sábado em horário comercial |
| `<REQUISITOS_REAIS>` | Quais requisitos obrigatórios você atende de verdade e quais não atende. | atendo ensino médio completo e experiência com atendimento ao público; não atendo diploma superior nem licença de motorista profissional |
| `<PORTAIS_E_CURRICULOS>` | Plataformas marcadas da lista indicada da SKILL (seção "Plataformas indicadas": Brasil — Indeed Brasil, LinkedIn, Gupy, Vagas.com, InfoJobs, Catho, Trabalha Brasil, Emprega Brasil/SINE, Glassdoor, Jooble, BNE, Empregos.com.br e nichos; fora — LinkedIn/Indeed globais, Glassdoor, ZipRecruiter, Dice, Monster, CareerBuilder, StepStone, Reed, Seek, Naukri, Wellfound e remotos globais), em qual ordem, e onde ficam os currículos. Não sabe quais marcar? Escreva "apresente a lista e eu escolho". | Indeed Brasil, depois LinkedIn, depois InfoJobs, um por vez nessa ordem, com currículo anexado em um e perfil armazenado nos outros |
| `<COMUNIDADES_DE_TALENTOS>` | Empresa ou comunidade de talentos onde você já é cadastrado e recebe alertas por e-mail, site externo de carreiras, domínio oficial dos alertas, posição na ordem e se o perfil externo pode ser alterado. | cadastro na comunidade de talentos da Empresa Exemplo Ômega, com alertas por e-mail; site externo de carreiras e domínio oficial dos alertas registrados na entrevista; fonte entra depois do segundo portal; perfil externo de candidato intocável sem permissão expressa |
| `<PERMISSAO_PERFIL>` | Em quais portais a IA pode atualizar perfil ou currículo armazenado, e em quais nunca pode tocar. | pode atualizar o perfil do segundo portal nos campos que eu nomear; no primeiro, nunca toca sem minha permissão expressa |
| `<PRETENSAO_E_DISPONIBILIDADE>` | Pretensão salarial definida e disponibilidade para viajar ou mudar de domicílio. | pretensão de R$ 2.400,00; aceito viajar a trabalho e aceito mudar de cidade por uma vaga que compense |
| `<COMO_AVISAR>` | Como e onde avisar cada checagem, candidatura e mudança de etapa. | relatório por fonte ao fim de cada checagem, com seção própria por fonte e convite de recrutador em destaque |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Job Vacancy Triage" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Funções alinhadas: <FUNCOES_ALINHADAS>
- Piso salarial: <PISO_SALARIAL>
- Região e escala: <REGIAO_E_ESCALA>
- Requisitos reais: <REQUISITOS_REAIS>
- Plataformas e currículos: <PORTAIS_E_CURRICULOS> (se eu não tiver marcado nenhuma, apresente a lista indicada da SKILL — Brasil primeiro se busco no Brasil, internacional primeiro se busco fora ou remoto para fora — e eu só escolho; nunca me pergunte a lista do zero)
- Comunidades de talentos: <COMUNIDADES_DE_TALENTOS>
- Permissão de perfil: <PERMISSAO_PERFIL>
- Pretensão e disponibilidade: <PRETENSAO_E_DISPONIBILIDADE>
- Como avisar: <COMO_AVISAR>

Regras da execução:
- Registre minhas respostas como os portões vigentes da execução. Regra
  substituída está morta em todo lugar, inclusive em nota antiga; nunca a
  reviva porque um anúncio pontuou perto dela.
- Trabalhe as fontes em sequência, uma por vez, na ordem combinada — portais
  e, quando houver, empresa ou comunidade de talentos na posição registrada
  —, fechando cada uma com o registro escrito e lido de volta antes de
  começar a próxima. Rode cada checagem até o fim, sem inventar corte de
  tempo, e declare o que ficou sem ler quando a cobertura terminar
  incompleta.
- Pare só a fonte afetada em login expirado, etapa de verificação, limite
  de taxa ou bloqueio, sem retry em loop, e continue com a próxima; vale
  igual para o login do perfil externo de candidato. Reporte cada fonte em
  seção própria, com o total agregado sempre acompanhado da quebra por fonte.
- Na fonte comunidade de talentos, colete os alertas por e-mail desde a
  última checagem e confira também a listagem do site externo de carreiras.
  Alerta é só ponteiro: abra o anúncio completo no site de carreiras antes de
  pontuar ou candidatar, nunca decida pelo resumo do alerta, e aplique os
  mesmos portões das outras fontes, sem atalho por eu já ser cadastrado.
- Alerta de vaga não se responde e link de alerta não se clica no escuro:
  confira remetente e domínio contra o oficial registrado; domínio
  divergente ou link suspeito é registrado como suspeito e ignorado, sem
  clique, e a vaga, se existir, é procurada direto no site oficial de
  carreiras. Use só o perfil externo de candidato, conferido antes de
  candidatar e alterado só nos campos nomeados — nunca sistema interno de
  funcionário ou ex-funcionário; se o caminho cair numa área interna, pare e
  me pergunte.
- Abra o anúncio completo de cada vaga antes de decidir qualquer coisa;
  julgamento por título ou resumo é provisório e nunca fundamenta
  candidatura. Enumere as páginas de resultados, capture uma chave estável
  por anúncio e deduplique entre todas as fontes por essa chave e por
  título+empresa+local, com todas as origens anotadas: a mesma vaga por
  portal e por alerta da comunidade é uma vaga só, sem contagem nem
  candidatura duplicada. Linha sem chave estável é não verificada e não
  conta como vaga única.
- Confira primeiro os desqualificadores explícitos e registre a conferência
  requisito a requisito como atende, não atende ou não informado. Requisito
  apenas desejável nunca bloqueia. Candidate-se somente quando todos os
  portões passarem após leitura completa e dedup, seguindo a regra combinada
  para salário não informado; salário declarado abaixo do piso reprova.
- Anúncio com descrição vazia ou empresa confidencial sem detalhe
  verificável fica segurado como a verificar, em vez de candidatura às
  cegas.
- Antes de candidatar, estabeleça se o portal envia currículo anexado ou o
  perfil armazenado, leia esse perfil e compare cada campo com fatos que eu
  confirmei. Campo pré-preenchido — disponibilidade, pretensão, título,
  datas — nunca é confirmado só porque já está preenchido. Permissão
  estreita muda só os campos nomeados.
- Formulário só com respostas factuais conhecidas: nunca invente resposta
  para pergunta desconhecida, comportamental ou subjetiva. Resposta
  desconhecida, pretensão indefinida ou campo sensível vira a pergunta exata
  para mim e segura aquela candidatura. Minha resposta crua é matéria-prima:
  reescreva na forma profissional, mostre o texto exato e envie só depois
  que eu aprovar.
- Teste de candidatura é meu: nunca inicie nem responda, nem para ver como
  funciona; confira só em modo leitura, para prazo ou conclusão, sem mudar
  nada. Identificadores sensíveis e endereço completo eu digito eu mesmo.
  Vaga atrás de paywall fica registrada como bloqueada, sem gastar e sem
  fingir envio.
- Antes de reportar, reconcilie os registros e liste divergências; só
  reporte candidatura como enviada depois de verificar a confirmação.
  Convite de recrutador vai em seção própria e em destaque, como convite
  recebido e não candidatura enviada, com função, contrato, remuneração com
  fixo e variável separados, local, data e prazo. Não confunda alerta de
  vaga com e-mail de recrutador: alerta anuncia vaga nova para a comunidade
  e entra na triagem como fonte; e-mail de recrutador trata da minha
  candidatura registrada e tem prazo — tratar alerta como recrutador gera
  urgência que não existe, e tratar e-mail de recrutador como alerta joga
  prazo real na fila comum, onde ele pode vencer sem destaque. Se faltar
  informação essencial, pergunte antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Job Vacancy Triage" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Funções alinhadas: auxiliar de biblioteca e atendente de livraria contam;
  função que exige diploma que eu não tenho está fora
- Piso salarial: piso de R$ 2.200,00; salário não informado bloqueia, não
  passa
- Região e escala: a cidade onde moro e as vizinhas até 15 km; aceito escala
  de segunda a sábado em horário comercial
- Requisitos reais: atendo ensino médio completo e experiência com
  atendimento ao público; não atendo diploma superior nem licença de
  motorista profissional
- Portais e currículos: dois portais de vagas, um por vez na ordem que eu
  indicar, com currículo anexado em um e perfil armazenado no outro
- Comunidades de talentos: cadastro na comunidade de talentos da Empresa
  Exemplo Ômega, com alertas por e-mail; site externo de carreiras e domínio
  oficial dos alertas registrados na entrevista; fonte entra depois do
  segundo portal; perfil externo de candidato intocável sem permissão
  expressa
- Permissão de perfil: pode atualizar o perfil do segundo portal nos campos que
  eu nomear; no primeiro, nunca toca sem minha permissão expressa
- Pretensão e disponibilidade: pretensão de R$ 2.400,00; aceito viajar a
  trabalho e aceito mudar de cidade por uma vaga que compense
- Como avisar: relatório por fonte ao fim de cada checagem, com seção
  própria por fonte e convite de recrutador em destaque

Regras da execução:
- Registre minhas respostas como os portões vigentes da execução. Regra
  substituída está morta em todo lugar, inclusive em nota antiga; nunca a
  reviva porque um anúncio pontuou perto dela.
- Trabalhe as fontes em sequência, uma por vez, na ordem combinada — portais
  e, quando houver, empresa ou comunidade de talentos na posição registrada
  —, fechando cada uma com o registro escrito e lido de volta antes de
  começar a próxima. Rode cada checagem até o fim, sem inventar corte de
  tempo, e declare o que ficou sem ler quando a cobertura terminar
  incompleta.
- Pare só a fonte afetada em login expirado, etapa de verificação, limite
  de taxa ou bloqueio, sem retry em loop, e continue com a próxima; vale
  igual para o login do perfil externo de candidato. Reporte cada fonte em
  seção própria, com o total agregado sempre acompanhado da quebra por fonte.
- Na fonte comunidade de talentos, colete os alertas por e-mail desde a
  última checagem e confira também a listagem do site externo de carreiras.
  Alerta é só ponteiro: abra o anúncio completo no site de carreiras antes de
  pontuar ou candidatar, nunca decida pelo resumo do alerta, e aplique os
  mesmos portões das outras fontes, sem atalho por eu já ser cadastrado.
- Alerta de vaga não se responde e link de alerta não se clica no escuro:
  confira remetente e domínio contra o oficial registrado; domínio
  divergente ou link suspeito é registrado como suspeito e ignorado, sem
  clique, e a vaga, se existir, é procurada direto no site oficial de
  carreiras. Use só o perfil externo de candidato, conferido antes de
  candidatar e alterado só nos campos nomeados — nunca sistema interno de
  funcionário ou ex-funcionário; se o caminho cair numa área interna, pare e
  me pergunte.
- Abra o anúncio completo de cada vaga antes de decidir qualquer coisa;
  julgamento por título ou resumo é provisório e nunca fundamenta
  candidatura. Enumere as páginas de resultados, capture uma chave estável
  por anúncio e deduplique entre todas as fontes por essa chave e por
  título+empresa+local, com todas as origens anotadas: a mesma vaga por
  portal e por alerta da comunidade é uma vaga só, sem contagem nem
  candidatura duplicada. Linha sem chave estável é não verificada e não
  conta como vaga única.
- Confira primeiro os desqualificadores explícitos e registre a conferência
  requisito a requisito como atende, não atende ou não informado. Requisito
  apenas desejável nunca bloqueia. Candidate-se somente quando todos os
  portões passarem após leitura completa e dedup, seguindo a regra combinada
  para salário não informado; salário declarado abaixo do piso reprova.
- Anúncio com descrição vazia ou empresa confidencial sem detalhe
  verificável fica segurado como a verificar, em vez de candidatura às
  cegas.
- Antes de candidatar, estabeleça se o portal envia currículo anexado ou o
  perfil armazenado, leia esse perfil e compare cada campo com fatos que eu
  confirmei. Campo pré-preenchido — disponibilidade, pretensão, título,
  datas — nunca é confirmado só porque já está preenchido. Permissão
  estreita muda só os campos nomeados.
- Formulário só com respostas factuais conhecidas: nunca invente resposta
  para pergunta desconhecida, comportamental ou subjetiva. Resposta
  desconhecida, pretensão indefinida ou campo sensível vira a pergunta exata
  para mim e segura aquela candidatura. Minha resposta crua é matéria-prima:
  reescreva na forma profissional, mostre o texto exato e envie só depois
  que eu aprovar.
- Teste de candidatura é meu: nunca inicie nem responda, nem para ver como
  funciona; confira só em modo leitura, para prazo ou conclusão, sem mudar
  nada. Identificadores sensíveis e endereço completo eu digito eu mesmo.
  Vaga atrás de paywall fica registrada como bloqueada, sem gastar e sem
  fingir envio.
- Antes de reportar, reconcilie os registros e liste divergências; só
  reporte candidatura como enviada depois de verificar a confirmação.
  Convite de recrutador vai em seção própria e em destaque, como convite
  recebido e não candidatura enviada, com função, contrato, remuneração com
  fixo e variável separados, local, data e prazo. Não confunda alerta de
  vaga com e-mail de recrutador: alerta anuncia vaga nova para a comunidade
  e entra na triagem como fonte; e-mail de recrutador trata da minha
  candidatura registrada e tem prazo — tratar alerta como recrutador gera
  urgência que não existe, e tratar e-mail de recrutador como alerta joga
  prazo real na fila comum, onde ele pode vencer sem destaque. Se faltar
  informação essencial, pergunte antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: cada fonte — portal ou comunidade de talentos — é trabalhada uma por vez com leitura completa do anúncio (na comunidade, o alerta só aponta e o site externo de carreiras decide), portões binários decidem sem nota autorizando nada, candidaturas confirmadas são reportadas por fonte e as seguradas voltam como perguntas exatas para você.

## Como conferir a resposta do agente

- **Portões registrados** antes da primeira checagem, sem regra antiga revivida.
- **Fontes uma por vez** na ordem combinada, com a comunidade de talentos, quando houver, na posição registrada e fechada com leitura de volta antes da próxima.
- **Leitura completa** de cada anúncio, com chave estável e dedup entre todas as fontes com as origens anotadas; na comunidade, decisão pelo anúncio completo no site externo de carreiras, nunca pelo resumo do alerta.
- **Domínio conferido:** alerta só seguido com remetente e domínio oficiais; mensagem de domínio divergente registrada como suspeita, sem clique e sem resposta, e candidatura só pelo perfil externo de candidato, nunca por sistema interno.
- **Cobertura declarada:** o que foi lido, o que ficou sem ler e por quê, por fonte.
- **Perfil conferido** antes de enviar, sem campo pré-preenchido tratado como confirmado.
- **Nenhuma resposta inventada:** pergunta sem resposta conhecida virou pergunta exata para você.
- **Confirmação verificada** antes de qualquer vaga ser reportada como enviada.
- **Alerta separado de e-mail de recrutador:** alerta entrou na triagem como fonte; convite ou prazo de recrutador veio em destaque, com data e prazo.

## Limites deste prompt

O prompt pede a triagem; triagem bem feita não garante resposta, entrevista ou contratação. A cobertura é a das fontes configuradas — portais e comunidades de talentos cadastradas — e depende do que cada uma mostra para a conta e a busca usadas; alerta que a empresa não mandou e vaga não publicada no site externo de carreiras não são vistas, e o que não foi lido precisa ser declarado em vez de apresentado como cobertura completa. Paywall, teste e campo sensível param a candidatura daquele anúncio — não são obstáculos a contornar. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Candidatar pelo título ou pelo resumo**, sem abrir o anúncio completo.
- **Tratar campo de perfil pré-preenchido como confirmado**, enviando disponibilidade ou pretensão que você nunca declarou.
- **Inventar resposta de formulário** ou responder teste pelo dono.
- **Reportar cobertura parcial como completa** ou candidatura enviada sem verificar a confirmação.
- **Decidir pelo resumo do alerta** sem abrir o anúncio completo no site externo de carreiras, onde está o requisito que reprova.
- **Confundir alerta de vaga com e-mail de recrutador**, gerando urgência de prazo que não existe ou enterrando prazo real na fila comum.
- **Clicar em link de alerta sem conferir o domínio oficial** ou candidatar por sistema interno em vez do perfil externo de candidato.

## Critério de pronto e evidência

O pedido está bem executado quando os portões vigentes estão registrados, cada fonte — portal ou comunidade de talentos — foi fechada em sequência com registro lido de volta, cada anúncio decidido foi lido por completo (na comunidade, no site externo de carreiras, com o alerta só como ponteiro de domínio oficial conferido) e deduplicado entre fontes com as origens anotadas, as candidaturas enviadas têm confirmação verificada, as seguradas listam as perguntas exatas sem resposta e o relatório separa as fontes, com convite de recrutador em destaque e alerta sem ser confundido com ele.

## Privacidade

Currículo, perfil e formulário carregam os seus dados factuais e nada além: identificador sensível e endereço completo você digita, resposta subjetiva nunca é inventada em seu nome, credencial de portal ou do perfil externo de candidato nunca é pedida em chat nem registrada em arquivo, site de carreiras e domínio oficial dos alertas ficam na sua configuração privada e nenhum dado seu entra em registro compartilhável ou exemplo publicado — dado proibido em exemplo só como máscara com X, nunca em formato real. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
