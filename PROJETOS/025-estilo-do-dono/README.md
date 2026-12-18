# 025 — Estilo do dono: skill genérica sanitizada

Método para o agente escrever como o dono escreve, a partir de textos que o próprio dono fornece: os traços de estilo são extraídos com evidência contada, viram uma skill reutilizável com placeholders de estilo — tom, estrutura, aberturas, fechamentos, o que nunca fazer — e cada texto novo passa por verificação de fatos e confidencialidade antes de sair. No início o dono aprova cada texto exato; autonomia crescente só depois de testes aprovados com critério declarado antes. Gastar qualquer valor e responder comercial, proposta ou assunto sensível é sempre decisão do dono, em qualquer degrau.

**Categoria:** Conteúdo / método · **Dificuldade:** Alta — o texto sai em nome do dono, então erro de fato, vazamento de dado de terceiro ou decisão comercial tomada pelo agente custam reputação, não só retrabalho. A dificuldade está nos portões, não na escrita.

## Como usar

1. Baixe a [`SKILL.md`](SKILL.md) desta pasta e anexe ao seu agente; ela é autossuficiente.
2. Cole a mensagem do [`PROMPT.md`](PROMPT.md) trocando os placeholders pelos seus dados, ou responda direto à entrevista de adaptação da skill.
3. Forneça textos escritos por você — quantos, de que tipos e de que período — e confirme a autoria. Sem corpus seu, não há estilo a extrair.
4. Confira a tabela de traços extraída, com a contagem de evidência de cada traço, marque o que o agente não deve aprender do seu corpus e aprove a skill de estilo antes do primeiro texto.
5. Aprove cada texto exato no início. Cada correção sua é classificada — estilo, fato ou confidencialidade — e registrada na skill no mesmo ciclo.
6. Só libere autonomia depois da série de testes aprovados combinada antes, para tipo de texto nomeado, com registro de cada publicação e revisão por amostragem. Exceções permanentes nunca entram na autonomia.

Quem quer o fluxo etapa por etapa lê o [`WORKFLOW.md`](WORKFLOW.md); quem quer adaptar sem ler tudo usa a entrevista e o bloco de configuração da skill, que têm os mesmos campos do [`CONFIG.example.yaml`](CONFIG.example.yaml).

## Exemplo de uso completo (fictício)

Pessoa fictícia, de outra área: Lia Prado, arquiteta paisagista autônoma fictícia. Em 2026-02-02 ela forneceu 12 textos escritos por ela entre setembro de 2025 e janeiro de 2026 — 8 posts curtos, 2 textos longos e 2 descrições de serviço, 4.860 palavras no total, média de 405 por texto. A extração contou: abertura com cena concreta em 10 de 12 textos, estrutura problema, decisão, resultado, limite em 9 de 12, número com unidade e contexto em 11 de 12, fechamento com pergunta específica em 7 de 12, superlativo sem prova em 0 de 12 e um termo técnico sem tradução em 1 de 12, marcado como deslize a não aprender. A skill resultante — tom direto e acolhedor, abertura de cena, nunca promessa garantida nem jargão sem traduzir — foi aprovada por ela em 2026-02-05.

O primeiro texto de teste, em 2026-02-06, foi um post sobre canto de sombra. Antes do estilo, os fatos: 3 afirmações conferidas no registro de obra dela, 2 confirmadas e 1 corrigida, porque o prazo de cobertura era 60 dias e não 30. Ela aprovou com 2 correções de estilo, registradas na skill no mesmo dia. Entre 2026-02-06 e 2026-02-20 foram 10 textos de teste aprovados um a um: correções de estilo caíram de 9 nos primeiros 5 textos para 1 nos últimos 5, com as últimas 4 aprovações sem correção de estilo; 23 afirmações foram verificadas, 2 corrigidas e 1 removida por falta de fonte. Cumprido o critério declarado antes, em 2026-02-21 ela liberou publicação sem aprovação prévia só para post curto rotineiro, com registro de cada post e revisão por amostragem de 1 em cada 5. Em 2026-02-24, um pedido de proposta e preço e uma sugestão de anúncio pago caíram nas exceções permanentes: o agente preparou a proposta exata e a estimativa, avisou e parou, sem responder nem gastar. Resultado do exemplo: voz reproduzível com evidência, fato conferido antes da frase e autonomia conquistada por teste — sem nenhum dado pessoal ou biografia dentro da skill. Números fictícios; copie o formato, não os valores.

## O que tem dentro desta pasta

Os 11 arquivos do padrão, sem extra:

- [`SKILL.md`](SKILL.md) — a skill autossuficiente: o que é, quando usar, as seis peças, entrevista, configuração com placeholders, mecanismo, portões, exemplo preenchido, erros comuns, limites, privacidade e critério de pronto.
- [`README.md`](README.md) — esta apresentação, com exemplo de uso completo e resultado.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo em etapas, com entrada, saída e portão de cada uma.
- [`PROMPT.md`](PROMPT.md) — mensagem pronta para colar no agente, com placeholders e exemplo preenchido.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — configuração comentada só com placeholders e padrões seguros; nenhum executável lê o YAML, quem lê é o agente como contrato de adaptação.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de registro de corpus, traços, aprovações, correções, fatos e degraus, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — critério de pronto verificável item a item, com exemplo que passa e exemplo que não passa.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — o que medir e como, com denominadores e contas que precisam fechar.
- [`LIMITACOES.md`](LIMITACOES.md) — o que o método não promete, com 6 limites de caso concreto, mecanismo e mitigação.
- [`TESTES.md`](TESTES.md) — roteiro executável de 7 testes, distinto de resultado medido, com registro de execuções vazio declarado.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em arquivo público, com exemplo que reprova e versão que passa.

## Como funciona por dentro (técnico)

O ciclo tem estado externo e ordem fixa. O corpus fornecido pelo dono é registrado com quantidade, tipos, período, palavras e autoria; a extração produz tabela de traços com numerador e denominador no corpus, porque traço sem contagem é impressão e impressão vira regra errada. A skill de estilo é escrita dos placeholders preenchidos e aprovada pelo dono antes do primeiro texto. Cada texto novo segue fato, confidencialidade, estilo, portão: afirmações conferidas na fonte e registradas com veredito, varredura de dado de terceiro e assunto proibido, escrita nos traços registrados e aprovação conforme o degrau vigente. Correção do dono é classificada e volta para a skill ou para a fonte no mesmo ciclo. Autonomia sobe por degrau declarado antes do teste — série de textos aprovados com correções contadas —, vale só para tipo de texto nomeado, mantém registro e amostragem, e nunca cobre gasto nem comercial/sensível. A medição compara correções de estilo por texto entre início e período recente, sempre com denominador, para o próximo degrau ser decisão com número.

## Limites honestos

O método reproduz traços observáveis de escrita do corpus fornecido; não reproduz julgamento nem o que o dono diria sobre assunto novo. Corpus pequeno ou de um tipo só gera skill estreita, e estilo muda com o tempo sem reextração periódica. Fato conferido depende de fonte certa: fonte errada com estilo perfeito produz texto convincente e errado. Autonomia com amostragem encontra defeito depois de publicado, e exceção permanente só protege se o agente reconhecer o caso como exceção. Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Para quem este projeto resolve, e para quem não resolve

Resolve para quem já escreve em nome próprio com alguma frequência e sente dois custos opostos: aprovar cada texto consome o tempo que a automação devia economizar, e liberar sem critério produz texto que não soa como ele, com fato não conferido ou decisão que não era do agente. O método troca esses dois custos por um custo único e visível no início — fornecer o corpus, aprovar a skill extraída e aprovar a série de testes — e depois mantém registro e amostragem como custo permanente menor. Não resolve para quem não tem texto próprio para fornecer, para quem quer imitar outra pessoa, nem para quem espera que estilo substitua fonte de fato: sem corpus não há extração, sem fonte não há afirmação e sem teste não há autonomia. Também não resolve texto que exige responsável técnico assinando; nesses casos o estilo pode ajudar na redação, mas a responsabilidade continua de quem assina e o portão de aprovação não cai por degrau nenhum.

## O que muda na prática depois de adotar

Antes, a correção do dono morria no texto corrigido: o agente repetia a abertura genérica, a promessa exagerada e o jargão sem tradução porque nada registrava a regra. Depois, cada correção é classificada e volta para a skill ou para a fonte no mesmo ciclo, a tabela de traços mostra com contagem por que cada regra existe e a série de testes mostra com denominador se a correção está caindo. O dono deixa de ser revisor de cada vírgula e passa a ser dono de três decisões que continuam dele: aprovar a skill que define a voz, liberar cada degrau de autonomia com critério cumprido e decidir gasto e comercial/sensível sempre. É essa divisão — forma delegável com evidência, fato conferido na fonte, decisão comercial nunca delegada — que torna o método reproduzível por outra pessoa com outros textos, outra área e outro canal, trocando só os placeholders.
