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

Registre as respostas como os portões vigentes da execução. Regra substituída está morta em todo lugar, inclusive em nota antiga; nunca a reviva porque um anúncio pontuou perto dela.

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
