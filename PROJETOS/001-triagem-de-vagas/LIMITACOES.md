# Limitações — Triagem agêntica de vagas

## Para que serve este arquivo, em linguagem simples

Este arquivo diz, sem maquiagem, o que a triagem de vagas **não** faz e onde ela pode falhar mesmo quando o passo a passo da `SKILL.md` é seguido. Ele serve para três momentos práticos: antes de ligar a automação (decidir se o método cabe no seu caso), durante uma checagem (reconhecer uma falha pelo nome, em vez de improvisar) e depois de um resultado ruim (distinguir limite do método de erro de execução). Quem lê só a promessa — "monitora portais, lê cada anúncio e só se candidata quando todos os portões passam" — pode imaginar que vaga boa nunca escapa e que candidatura enviada é quase emprego. Não é. Os limites abaixo são parte do desenho, não defeitos escondidos.

## O que este projeto não promete

Não promete emprego, entrevista nem resposta de recrutador. A triagem controla o que está do seu lado — cobertura dos portais configurados, leitura completa, portões binários, registro deduplicado — e nada do lado da empresa: quantas pessoas se candidataram, se a vaga já tinha dono interno, se o recrutador leu o currículo. Tempo economizado também só pode ser afirmado com medição própria (por exemplo, cronometrar uma semana manual e uma semana com triagem); sem essa medição, qualquer número de "horas poupadas" é chute.

## Limite 1 — A cobertura é só a das fontes configuradas e acessíveis

**Caso concreto (fictício):** você configurou dois portais. Uma padaria do seu bairro anuncia a vaga de atendente só no mural da loja e num grupo de mensagens. A triagem roda perfeita a semana inteira e nunca vê essa vaga — não por falha, mas porque ela nunca entrou em nenhum portal monitorado.

**Por que acontece:** o método lê o que os portais configurados exibem. Vaga atrás de assinatura paga (paywall), vaga que exige login que você não autorizou e vaga fora de portal estão fora do alcance por construção.

**Mitigação e rede de segurança:** a lista de fontes é decisão sua na entrevista de adaptação, a partir da lista indicada de plataformas que a skill apresenta (Brasil e fora, gerais e de nicho — você marca, sem precisar saber os nomes de cabeça) e incluindo a empresa ou comunidade de talentos onde você já é cadastrado e recebe alertas, se houver. A indicação é ponto de partida, não garantia: cada plataforma manda na própria regra de conta, limite, assinatura e teste, muda sem avisar esta documentação, e agregador (Indeed, Jooble e afins) repete anúncio de outro lugar — a deduplicação trata a repetição como uma vaga só, mas o volume bruto da checagem cresce com cada agregador marcado. Marcar todas as plataformas da lista não é cobertura melhor: é volume sem aderência e checagem longa; marcam-se as da sua área e do seu lugar —, e o relatório de cada checagem declara a cobertura ("portais A e B e comunidade da empresa C, nesta ordem") em vez de fingir cobertura total. Na comunidade de talentos, a cobertura é o que a empresa divulga para candidatos externos: alerta que ela não mandou e vaga que só existe no quadro interno dela não são vistos, e o método não usa sistema interno de funcionário ou ex-funcionário para enxergar além disso. Vaga atrás de paywall é registrada como **bloqueada**, sem gasto e sem fingir envio — assim você enxerga o tamanho do que ficou de fora e pode decidir, com dado, se vale assinar algo. O que nunca acontece: pagar, assinar ou contornar o bloqueio por conta da automação.

## Limite 2 — Nota alta não salva requisito obrigatório não atendido

**Caso concreto (fictício):** uma vaga de recepcionista de clínica combina com tudo que você procura e receberia nota 92 de prioridade, mas exige curso técnico de enfermagem concluído, que você não tem. Se a nota mandasse, a candidatura sairia e seria descartada na primeira triagem humana — ou pior, passaria e criaria expectativa sobre um requisito que você não cumpre.

**Por que acontece:** a nota de 0 a 100 mede afinidade geral; requisito obrigatório é binário — atende ou não atende. Misturar os dois é o erro clássico de quem pontua pelo título do anúncio sem ler a descrição inteira.

**Mitigação e rede de segurança:** os portões binários (função alinhada, requisitos obrigatórios reais, salário, local, escala) são aplicados **depois** da leitura completa e **antes** de qualquer candidatura, e a nota serve só para ordenar a leitura. Requisito apenas desejável não bloqueia; requisito obrigatório não atendido bloqueia sempre, com o motivo registrado no ledger. Descrição vazia ou empresa confidencial sem detalhe verificável fica segurada como "a verificar", sem candidatura — ausência de informação não vira aprovação.

## Limite 3 — O anúncio pode estar errado, incompleto ou desatualizado

**Caso concreto (fictício):** o anúncio diz "salário a combinar" e "segunda a sexta", mas na entrevista a escala é 6x1 com domingo. Ou o contrário: o anúncio pede "experiência de 2 anos" no título e, no corpo, aceita "recém-formados". A triagem decide com o texto que existe; ela não sabe o que a empresa quis dizer.

**Por que acontece:** quem escreve anúncio copia modelo antigo, erra campo e raramente corrige. Salário não informado, por exemplo, não significa salário baixo nem alto — significa não informado, e a sua configuração decide se isso bloqueia ou não.

**Mitigação e rede de segurança:** cada requisito é conferido em três estados — atende / não atende / não informado — e o terceiro estado nunca é convertido em chute. Quando a divergência aparece depois (entrevista, e-mail do recrutador), ela é registrada no ledger com data e fonte, sem reescrever o passado. A decisão final sobre uma oferta real repesa deslocamento, escala, sono e estudo: candidatar-se amplamente não obriga a aceitar amplamente.

## Limite 4 — Portal bloqueia, sessão expira e formulário pergunta o que você não respondeu

**Caso concreto (fictício):** no meio da checagem, o portal B pede verificação em duas etapas; no portal A, uma vaga aprovada em todos os portões abre um formulário com a pergunta "por que você quer trabalhar aqui?" e um campo de pretensão que você nunca definiu. Sem rede de segurança, a automação ou trava tudo ou inventa respostas em seu nome.

**Por que acontece:** login expira, limite de taxa dispara e formulário de candidatura mistura dado factual com pergunta subjetiva. Nenhum método elimina isso; o que muda é o comportamento diante do bloqueio.

**Mitigação e rede de segurança:** bloqueio para **só aquela fonte** na rodada, sem tentativa repetida em loop, e as demais fontes seguem na ordem — login expirado do perfil externo de candidato na comunidade de talentos não trava os portais, e vice-versa. Campo sem resposta conhecida, pergunta comportamental, teste e pretensão não definida viram **pergunta exata para você**; a candidatura só conclui depois da sua resposta, reescrita para leitura do recrutador e aprovada por você. Teste de candidatura é sempre seu — a automação nunca inicia nem responde teste em seu nome.

## Limite 5 — Currículo cadastrado no portal pode estar velho e mandar na candidatura

**Caso concreto (fictício):** você atualizou o currículo em PDF há um mês, mas o portal C continua com o cadastro antigo, dizendo que você aceita mudar de cidade — coisa que você nunca confirmou. A candidatura sai com o dado velho porque foi o cadastro do portal, não o PDF novo, que o recrutador recebeu.

**Por que acontece:** cada portal guarda a própria versão do seu perfil, e campo presumido ("viajar/mudar: sim" marcado por padrão) parece fato quando é só padrão do formulário.

**Mitigação e rede de segurança:** antes de candidatar por portal que usa currículo cadastrado, a triagem verifica esse cadastro e confirma com você se pode atualizar; perfil que você declarou intocável só muda com permissão expressa. Campo que você nunca confirmou é tratado como desconhecido e vira pergunta, nunca como "sim".

## Limite 6 — A mesma vaga em vários portais infla contagem e duplica candidatura

**Caso concreto (fictício):** a mesma vaga de auxiliar de estoque aparece nos portais A, B e C com títulos levemente diferentes. Sem deduplicação, o relatório diz "3 vagas novas", você se candidata três vezes para a mesma empresa e a consolidação diária vira ficção.

**Por que acontece:** empresa anuncia onde der, e cada portal gera o próprio identificador. Título igual não prova vaga igual, e título diferente não prova vaga diferente.

**Mitigação e rede de segurança:** deduplicação por identificador do anúncio e por título+empresa+local, antes de somar qualquer total; todo total do aviso vem com quebra por origem. O mesmo evento visto no portal e no e-mail de recrutador é um evento só no registro. Se a deduplicação ficar em dúvida, o item é marcado para conferência em vez de contado duas vezes.

## Limite 7 — Alerta de comunidade de talentos não é anúncio, e pode nem ser da empresa

**Caso concreto (fictício):** você é cadastrado na comunidade de talentos da Empresa Exemplo Ômega. Chega um alerta com título perfeito para você — mas o resumo do e-mail não diz que a vaga exige um diploma que você não tem; isso só está no anúncio completo no site de carreiras. Na mesma semana, chega outro "alerta da Ômega" com domínio parecido, mas não igual ao oficial, pedindo para "confirmar o cadastro" clicando num link.

**Por que acontece:** alerta é mensagem automática de divulgação, escrita para atrair clique, não para decidir candidatura: ele resume, omite requisito e às vezes repete vaga já encerrada. E nome de empresa conhecida é isca clássica de e-mail falso: quem clica e digita a senha do perfil de candidato numa página imitada entrega a conta.

**Mitigação e rede de segurança:** o alerta é tratado só como ponteiro — a decisão sai da leitura completa do anúncio no site externo de carreiras, com os mesmos portões e a mesma deduplicação das outras fontes, e a origem (alerta + comunidade) fica registrada no ledger. Antes de qualquer clique, remetente e domínio são conferidos contra o domínio oficial registrado na entrevista de adaptação; divergente é registrado como suspeito e ignorado, sem clique e sem resposta — alerta nunca se responde —, e a vaga, se existir, é procurada direto no site oficial. Credencial do perfil externo de candidato fica no cofre, como a de qualquer portal. E alerta não se confunde com e-mail de recrutador: alerta anuncia vaga nova para a comunidade inteira e entra na triagem; e-mail de recrutador trata da sua candidatura e entra no monitoramento de prazos. Misturar os dois gera urgência falsa de um lado e prazo real escondido do outro.

## Como usar estes limites na prática

1. **Antes de ligar:** confira se as fontes que você usa de verdade estão na configuração — portais e, se houver, a comunidade de talentos cadastrada, com domínio oficial dos alertas registrado — e se o piso salarial e os desqualificadores estão escritos. Limite 1 e 2 nascem aqui.
2. **Durante a checagem:** bloqueio, formulário subjetivo e descrição vazia têm comportamento definido (limites 3 e 4) — segurar e perguntar é o funcionamento correto, não falha.
3. **Ao ler o aviso:** total sem quebra por portal, candidatura sem motivo registrado e "tudo certo" sem item não verificado são sinais de que algum limite foi maquiado. O relatório honesto lista divergências e itens bloqueados pelo nome.

## Resumo em uma frase

A triagem garante processo — leitura completa, portões, registro e aviso — dentro das fontes configuradas; ela não garante resultado do outro lado, não inventa dado que falta e para onde o bloqueio mandar, declarando o que ficou de fora.
