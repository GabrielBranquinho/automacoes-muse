# 003 — Concursos públicos e plano de estudos para a prova

Acompanhar concurso público na mão é uma armadilha de prazos: site agregador anuncia vaga que ainda não abriu, o edital oficial sai com retificação, a isenção da taxa vence antes da inscrição e, quando a pessoa finalmente escolhe um concurso, não sabe por onde começar a estudar nem o que cai mais na prova.

Este projeto junta duas metades num método só. A primeira **monitora concursos** de um estado e nível que você define, confirmando cada um no edital oficial e analisando o alinhamento com o seu perfil real — formação, lotação aceitável, prazo e custo. A segunda mantém um **superplano de estudos** em checklist, do fundamento ao nível da prova, organizado em disciplina, tópico e subtópico, com material gratuito e prioridade marcada por recorrência. Serve para quem estuda para concurso e quer a lista de oportunidades e o plano de estudo no mesmo sistema, sem depender de memória para prazo nenhum. Nenhuma inscrição é feita pela automação: inscrever e pagar taxa são decisões suas.

- Categoria: monitoramento + educação
- Dificuldade: alta (duas frentes: prazos oficiais e plano de estudo longo)
- Estado: método documentado e reproduzível nesta pasta; a evidência de cada atualização fica no registro de quem usa

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela traz entrevista de adaptação, passo a passo, portões e modelo de registro.
2. Responda à entrevista: estado e nível, cargos que fazem sentido para a sua formação real, aceita lotação em outra cidade ou não, orçamento de taxa e direito a isenção, horas de estudo por dia, disciplinas fortes e fracas, frequência de atualização e canal de aviso de prazos.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o fluxo completo.
5. Na primeira atualização, confira dois ou três concursos abrindo o edital oficial linkado: cargo, vagas, taxa, datas e lotação têm que bater com o registro.
6. Estude pelo superplano ticando subtópico por subtópico; ao escolher um concurso, peça o plano adaptado à banca dele.

Sem conectores, você fornece os editais e a IA registra, classifica e monta o plano. Sem agendamento, cada atualização é disparada por você — mas os avisos de prazo crítico precisam de alguma rotina, nem que seja a sua.

## Exemplo de uso completo (fictício)

Órgãos, cargos, valores e datas abaixo são inventados para mostrar o método; não são concursos reais.

**Entrada.** Uma pessoa fictícia com formação técnica em administração define: concursos de nível médio num estado fictício; aceita lotação só na própria cidade; orçamento de taxa de até R$ 120 por inscrição, sem direito a isenção; 2 horas de estudo por dia.

**O que acontece numa atualização.** A coleta em fonte agregadora traz 5 concursos; cada um é confirmado no edital oficial. A separação por situação real na data fica assim: 2 com inscrição efetivamente aberta hoje, 2 que abrem depois e 1 apenas anunciado, sem edital. O cabeçalho da lista diz "2 abertos hoje", batendo com a lista — contar os 5 como abertos seria o erro clássico. Na análise de alinhamento:

- Concurso fictício A, cargo de assistente administrativo: 10 vagas, taxa de R$ 90, inscrição até 2026-02-10, prova em 2026-04-19, lotação na própria cidade. Alinhamento alto, com motivo escrito.
- Concurso fictício B, cargo de técnico de arquivo: taxa de R$ 110 dentro do orçamento, mas lotação em qualquer unidade do estado. Como a pessoa não muda de cidade, o conflito é sinalizado no ranking em vez de escondido — alinhamento baixo pelo critério dela, mesmo com taxa pagável.
- Concurso fictício C, anunciado sem edital: entra na lista como "anunciado", sem data de inscrição inventada.

No superplano, um subtópico fictício de português aparece com bandeira vermelha ("quase sempre" cai), material gratuito linkado e exercícios com gabarito; um subtópico de base aparece com bandeira verde ("só a base") e um subtópico raro, com bandeira azul ("raro"). As bandeiras são declaradas como estimativa qualitativa até serem calibradas com provas da banca escolhida.

**Resultado entregue.** Lista separada por situação com contagem que bate, ranking com motivo por concurso, aviso dos prazos críticos com antecedência e superplano pronto para ticar.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: entrevista, confirmação em edital, alinhamento, superplano e bandeiras de prioridade.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo da atualização e da montagem do plano, na ordem.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — estado, nível, cargos-alvo, frequência e horas de estudo comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do registro de concursos, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada atualização, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir cobertura e progresso de estudo sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: agregador não é edital, bandeira não é estatística.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra em registro público e como conferir.

## Como funciona por dentro

Dois mecanismos sustentam o projeto. O primeiro é **fonte oficial manda**: o agregador serve para descobrir, o edital da banca ou do órgão serve para afirmar. Cargo, vagas, remuneração, carga horária, período de inscrição, isenção, taxa, data da prova e lotação só entram no registro conferidos no edital, com link. A situação de cada concurso é separada em "aberto hoje", "abre depois" e "anunciado sem edital", e a contagem do cabeçalho tem que bater com a lista. O segundo mecanismo é **prioridade por recorrência declarada**: o superplano desce de disciplina a subtópico, cada subtópico com material completo gratuito, vídeo e exercícios com gabarito, e bandeira de prioridade — vermelha "quase sempre", amarela "cai muito", verde "só a base", azul "raro". Bandeira é estimativa qualitativa até calibrar com provas reais da banca; tratá-la como estatística é erro nomeado no método. Ao escolher um concurso, o plano é adaptado: bandeiras recalibradas pela banca, cronograma até a prova e lista de documentos.

## Limites principais

- **Não promete aprovação nem vaga.** O método organiza oportunidade, prazo e estudo; a prova continua sendo sua.
- **Edital pode ser retificado.** Data, taxa e até cargo mudam por retificação oficial. Caso concreto: pagar a taxa com o valor da primeira versão do edital pode invalidar a inscrição; prazos e valores são reconfirmados na fonte oficial antes de qualquer pagamento.
- **Lotação pode conflitar com a sua vida.** Concurso com lotação em qualquer unidade do estado é incompatível com não mudar de cidade, por melhor que seja o salário — o ranking sinaliza o conflito em vez de decidir por você.
- **Material é gratuito e sem login obrigatório**, salvo decisão sua; curso pago disfarçado não entra no plano.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Uma atualização está pronta quando: cada concurso da lista tem edital oficial linkado e dados conferidos nele; a contagem por situação bate com a lista; o ranking traz motivo por concurso, não só nota; prazos críticos foram avisados com antecedência; o superplano mantém subtópicos ticáveis com material gratuito. A evidência é o registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md) com link de edital por linha, conferível na fonte.

## Privacidade

Sua formação, orçamento, direito a isenção e progresso de estudo são seus: ficam fora de repositório público. Número de inscrição, documento e comprovante de pagamento nunca entram em registro compartilhável. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
