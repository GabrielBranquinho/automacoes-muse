---
name: job-vacancy-triage
description: Triar e candidatar-se a vagas reais por portões binários de elegibilidade após leitura completa de cada anúncio, com portais em sequência, perfis armazenados conferidos e cobertura declarada sem inventar dado de formulário.
---

# Job Vacancy Triage

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir perfil, região, piso salarial ou regras do autor original.

## Quando usar

- Triar, ordenar ou candidatar-se a vagas em um ou mais portais, com critério explícito e registro verificável.

## Quando não usar

- Para candidatar-se sem leitura completa do anúncio.
- Para responder teste de candidatura pelo dono, inventar resposta de formulário ou gastar com assinatura/paywall.

## Perguntas de adaptação (obrigatórias antes de começar)

1. Quais funções contam como alinhadas para você agora, e quais estão fora?
2. Qual é o piso salarial? Salário não informado no anúncio passa ou bloqueia?
3. Qual região aceita (cidade, bairros, distância) e qual escala/horário aceita?
4. Quais requisitos obrigatórios você atende de verdade (diploma, registro, licença, experiência) e quais não atende?
5. Quais portais usar, em qual ordem, e onde ficam os currículos (anexo ou perfil armazenado em cada portal)?
6. Em quais portais a IA pode atualizar perfil/currículo armazenado, e em quais nunca pode tocar sem permissão expressa?
7. Pretensão salarial definida? Disponibilidade para viajar ou mudar de domicílio?
8. Como e onde avisar cada checagem, candidatura e mudança de etapa?

Registre as respostas na configuração abaixo como os portões vigentes da execução. Regra substituída está morta em todo lugar, inclusive em nota antiga; nunca a reviva porque um anúncio pontuou perto dela.

## Configuração de exemplo (placeholders)

Registre as respostas da entrevista aqui, confirmadas pelo dono, como os portões vigentes da execução. Campo sem resposta conhecida vira pergunta exata, nunca presunção; regra substituída está morta em todo lugar, inclusive em nota antiga.

```yaml
triagem:
  funcoes_alinhadas_e_fora: "<funcoes que contam como alinhadas agora e quais estao fora>"
  piso_salarial: "<valor do piso; salario nao informado passa ou bloqueia>"
  regiao_e_escala: "<cidade, bairros ou distancia aceitos; escala e horario aceitos>"
  requisitos_reais: "<requisitos obrigatorios que o dono atende de verdade e quais nao atende>"
  portais_e_curriculos: "<portais na ordem de prioridade; curriculo anexado ou perfil armazenado em cada um>"
  permissao_perfil: "<onde a IA pode atualizar perfil ou curriculo armazenado, campos nomeados, e onde nunca toca sem permissao expressa>"
  pretensao_e_disponibilidade: "<pretensao salarial definida ou indefinida; viajar e mudar de domicilio, sim ou nao>"
  como_avisar: "<como e onde avisar cada checagem, candidatura e mudanca de etapa>"
```

## Rode os portais um por vez

- Trabalhe os portais em sequência, na ordem de prioridade combinada, nunca duas checagens ao mesmo tempo.
- Feche cada portal com o registro escrito e lido de volta antes de começar o próximo.
- Rode cada checagem até o fim; nunca invente corte de tempo que truncque a cobertura.
- Declare claramente o que ficou sem ler quando uma checagem terminar incompleta, em vez de apresentar cobertura parcial como completa.
- Pare só o portal afetado em login expirado, etapa de verificação, limite de taxa ou bloqueio, sem retry em loop, e continue com o próximo portal.
- Reporte cada plataforma em seção própria, declare plataforma sem novidade como sem novidade e dê todo total agregado com a quebra por plataforma.

## Leia cada anúncio por completo

- Abra o anúncio completo de cada vaga antes de decidir qualquer coisa.
- Use conector que retorne o texto completo quando existir; senão, abra o anúncio no navegador.
- Trate julgamento por título ou resumo como provisório e nunca se candidate com base em julgamento provisório.
- Enumere cada página de resultados que a busca retornar e declare a cobertura contra o total no relatório.
- Capture uma chave estável do anúncio (URL ou identificador da plataforma) para cada linha e deduplique entre portais por essa chave.
- Marque linhas sem chave estável como não verificadas e não as conte como vagas únicas.
- Registre portal, chave estável, função, local, salário declarado, rota de candidatura, currículo escolhido, resultado dos portões, nota de prioridade e data da leitura.
- Mantenha varredura de anúncios antigos separada do fluxo atual quando o dono pedir, para ela nunca deslocar anúncios novos.

## Decida por portões binários, não por nota

- Confira primeiro os desqualificadores explícitos, como credencial que o dono não tem, licença obrigatória, matrícula exigida ou experiência acima do nível combinado.
- Registre a conferência requisito a requisito como atende, não atende ou não informado antes da decisão; requisito apenas desejável nunca bloqueia.
- Candidate-se somente quando todos os portões combinados passarem após leitura completa e dedup: função alinhada, requisitos obrigatórios, salário declarado contra o piso, local e qualquer outro portão que o dono definiu.
- Siga a regra combinada para salário não informado em vez de presumir uma; salário declarado abaixo do piso continua sendo reprovação.
- Segure anúncio com descrição vazia ou empresa confidencial sem detalhe verificável como "a verificar", em vez de candidatar às cegas.
- Mantenha nota numérica, se usar, só como prioridade interna de relatório: nota nunca bloqueia nem autoriza candidatura sozinha.

## Confira o que será realmente enviado

- Antes de candidatar, estabeleça se o portal envia currículo anexado ou o currículo e perfil armazenados naquele portal.
- Leia o currículo e os campos de perfil armazenados antes de candidatar por eles e compare cada campo com fatos que o dono realmente confirmou.
- Nunca trate campo de perfil pré-preenchido (disponibilidade para viajar ou mudar, pretensão, título, resumo, datas) como confirmado só porque já está preenchido.
- Pergunte ao dono antes de atualizar currículo ou perfil armazenado, salvo permissão permanente daquele portal cobrir a mudança; realinhe os campos a cada vaga onde o dono concordou com isso.
- Permissão estreita continua estreita: permissão para mudar campos nomeados muda só esses campos e nada mais no perfil.
- Preencha formulário só com respostas factuais conhecidas; nunca invente resposta para pergunta desconhecida, comportamental ou subjetiva.
- Transforme resposta desconhecida, pretensão indefinida ou campo sensível na pergunta exata para o dono e segure aquela candidatura até ele responder.
- Trate a resposta crua do dono como matéria-prima, nunca como texto para colar em formulário ou mensagem a recrutador.
- Reescreva cada resposta crua na forma profissional que o empregador vai ler, sem acrescentar fato que o dono não deu, mostre esse texto exato ao dono e envie só depois que ele aprovar.
- Deixe teste de candidatura para o dono fazer ele mesmo; nunca inicie nem responda, nem para ver como funciona.
- Confira teste só em modo leitura, para prazo ou conclusão, sem mudar nada na candidatura, e reporte o que o status realmente mostra.
- Deixe o dono digitar ele mesmo identificadores sensíveis e endereço completo quando essa for a preferência dele.
- Registre vaga atrás de paywall ou assinatura como bloqueada, sem gastar e sem fingir envio; vaga esperando teste do dono fica registrada como esperando o dono.

## Reconcilie registros antes de reportar

- Compare ledger, acompanhamento e registros do repositório ou das notas e liste cada divergência encontrada.
- Corrija status desatualizado só a partir de confirmação de candidatura verificada e guarde o comprovante.
- Verifique a confirmação antes de reportar a vaga como enviada.
- Liste cada candidatura ainda esperando o dono, com as perguntas exatas sem resposta, na seção daquela plataforma.
- Reporte convite de recrutador que chegou em seção própria e em destaque, nunca enterrado no fim do relatório, dizendo claramente que é convite recebido, não candidatura enviada por você.
- Dê ao convite função, tipo de contrato, remuneração com fixo e variável separados, local, data e prazo de resposta, mais leitura honesta de aderência, principalmente se o prazo for no dia seguinte.

## Alternativas para resultado melhor

- Peça ao dono para estreitar fonte ou região quando a cobertura continuar incompleta entre execuções.
- Rode uma segunda busca com termos de nível de entrada quando vagas de experiência completa raramente passarem nos portões.
- Mantenha lista curta de anúncios segurados como "a verificar" para leitura completa posterior, em vez de descartá-los após varredura de resumos.

## Limites honestos

Triagem bem feita não garante resposta, entrevista ou contratação. Cobertura depende do que cada portal mostra para a conta e a busca usadas; declare o que não foi lido.

## Exemplo preenchido (fictício, completo)

Situação fictícia: uma pessoa fictícia procura vaga de auxiliar de biblioteca ou atendente de livraria, com piso de R$ 2.200,00 e salário não informado bloqueando, na cidade onde mora e nas vizinhas até 15 km, em escala de segunda a sábado em horário comercial. Atende ensino médio completo e experiência com atendimento ao público; não atende diploma superior nem licença de motorista profissional. Pretensão de R$ 2.400,00; aceita viajar a trabalho e aceita mudar de cidade. Dois portais fictícios, um por vez: no Portal A, currículo anexado e perfil que a IA nunca toca sem permissão expressa; no Portal B, perfil armazenado que a IA pode atualizar só nos campos nomeados por ela. Relatório por portal ao fim de cada checagem.

**Portal A, fechado e lido de volta antes do Portal B:** 18 anúncios lidos por completo, cada um com chave estável registrada. Pelos portões binários, 15 reprovaram — entre eles, um com salário declarado de R$ 1.900,00, abaixo do piso; um sem salário informado, bloqueado pela regra combinada; e um exigindo diploma superior, desqualificador explícito — e 3 passaram em todos os portões: 15 mais 3 fecham os 18 lidos. Dos 3 que passaram, 2 candidaturas foram enviadas com o currículo anexado e confirmação verificada antes do relatório, com salário declarado de R$ 2.350,00 e R$ 2.600,00. A terceira ficou segurada: o formulário perguntava um dado factual que a pessoa nunca confirmou, e a pergunta exata voltou para ela em vez de resposta inventada. Fora desses 18 lidos por completo, um anúncio atrás de paywall foi registrado como bloqueado, sem gasto e sem envio fingido, e um anúncio com descrição vazia ficou como "a verificar", sem candidatura às cegas — nenhum dos dois entrou na conta dos lidos nem foi apresentado como cobertura completa.

**Portal B, só depois do A fechado:** 12 anúncios lidos por completo; 1 era o mesmo anúncio já visto no Portal A, deduplicado pela chave estável, restando 11 únicos — 12 menos 1 duplicado. Dos 11 únicos, 10 reprovaram nos portões e 1 passou, com salário declarado de R$ 2.500,00: 10 mais 1 fecham os 11. Antes de candidatar pelo perfil armazenado, a IA leu o perfil e achou o campo de disponibilidade para mudar preenchido como "não", contra o fato confirmado de que a pessoa aceita mudar; como a permissão cobria só os campos nomeados e esse era um deles, o campo foi realinhado e relido antes do envio, e nenhum outro campo do perfil foi tocado. A candidatura foi enviada e a confirmação, verificada. Um teste de candidatura pedido por um anúncio ficou registrado como esperando a dona da busca, sem ser iniciado nem respondido pela IA.

**Relatório, com quebra por plataforma:** Portal A — 18 lidos por completo, 2 enviadas confirmadas e 1 segurada com a pergunta exata; fora dos lidos, 1 bloqueada por paywall e 1 a verificar, declaradas como cobertura não completa. Portal B — 12 lidos, 1 duplicado removido, 1 enviada confirmada e 1 teste esperando a pessoa. No total, 29 anúncios únicos lidos (18 do A mais 11 únicos do B) e 3 candidaturas enviadas confirmadas. Em seção própria e em destaque, um convite de recrutador recebido — convite, não candidatura enviada — com função, tipo de contrato, remuneração com fixo e variável separados, local, data e prazo de resposta no dia seguinte, e leitura honesta de aderência. Nenhuma nota numérica autorizou ou bloqueou candidatura; quando usada, ela só ordenou a prioridade do relatório.

## Privacidade

Currículo, perfil armazenado e formulário carregam os dados factuais do dono e nada além: identificador sensível e endereço completo são digitados por ele quando essa é a preferência dele, resposta comportamental ou subjetiva nunca é inventada em nome dele e a resposta crua dele é reescrita, mostrada no texto exato e só enviada após aprovação. Registro de triagem e relatório guardam portal, chave do anúncio, função, local, salário declarado e resultado dos portões — nunca documento, endereço completo ou credencial de portal. Exemplo declarado fictício usa outra área, outros valores e outras restrições, sem reproduzir a busca real de ninguém.
