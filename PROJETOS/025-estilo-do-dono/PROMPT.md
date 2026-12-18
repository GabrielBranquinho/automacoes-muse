# PROMPT — Estilo do dono: skill genérica sanitizada

Mensagem pronta para colar no seu agente junto com a [`SKILL.md`](SKILL.md) desta pasta. Ela manda extrair o seu estilo dos textos que você fornecer, transformar em skill reutilizável com placeholders, verificar fatos e confidencialidade em cada texto e respeitar aprovação inicial, autonomia só após teste aprovado e exceções permanentes.

## Como usar

1. Anexe a `SKILL.md` ao agente.
2. Copie o texto copiável abaixo e troque cada placeholder pelos seus dados.
3. Forneça os seus textos quando o agente pedir o corpus; sem texto seu com autoria confirmada, ele deve parar e dizer o que falta.
4. Aprove a skill de estilo extraída antes do primeiro texto e aprove cada texto exato no início. Autonomia só depois da série de testes combinada.

## Placeholders

- `<textos_que_forneco>`: quantos textos, de que tipos e de que período você entrega, confirmando que foram escritos por você.
- `<tipos_de_texto_e_destino>`: para quais tipos a skill escreve e onde cada um é publicado ou enviado.
- `<leitor_tipico>`: quem lê cada tipo e o que já sabe.
- `<nao_aprender>`: hábito seu presente no corpus que a skill não deve reproduzir.
- `<fontes_de_fato>`: onde conferir número, data, nome e afirmação.
- `<nunca_publicar>`: pessoas, lugares, assuntos e dados proibidos em texto em seu nome.
- `<criterio_de_teste>`: quantos textos aprovados e correções toleradas para liberar autonomia, e para qual tipo.
- `<excecoes_permanentes>`: além de gastar e comercial/sensível, o que é sempre decisão sua e para onde encaminhar.

## Texto copiável (placeholders)

```text
Anexei a skill "estilo-do-dono". Siga-a durante toda a tarefa.

Quero que você escreva no meu estilo, extraído dos meus textos, sem inventar voz genérica e sem usar minha biografia como estilo.

Corpus que eu forneço: <textos_que_forneco>. Confirmo a autoria dos textos que eu entregar; texto que não for meu fica fora ou marcado como não autoral.
Tipos de texto e destino: <tipos_de_texto_e_destino>.
Leitor típico: <leitor_tipico>.
Não aprenda do meu corpus: <nao_aprender>.
Fontes de fato para conferir afirmações: <fontes_de_fato>.
Nunca publicar em meu nome: <nunca_publicar>.
Critério de teste para autonomia: <criterio_de_teste>.
Exceções permanentes: <excecoes_permanentes>. Gastar qualquer valor e responder comercial, proposta, preço, negociação, reclamação ou assunto sensível é sempre decisão minha: prepare a proposta exata, avise e pare antes de enviar ou pagar.

Regras que valem desde o início:
1. Faça a entrevista de adaptação da skill e registre minhas respostas na configuração antes de extrair qualquer traço.
2. Cada traço de estilo entra com contagem de evidência no corpus (numerador e denominador). Traço sem contagem é impressão e não vira regra; ausência só vira "nunca fazer" com minha confirmação.
3. A skill de estilo é sanitizada: placeholders de tom, estrutura, aberturas, fechamentos e nunca fazer, sem dado pessoal nem biografia minha. Eu aprovo a skill antes do primeiro texto.
4. Cada texto novo segue a ordem fato, confidencialidade, estilo, portão: afirmação verificável conferida na fonte ou removida, varredura de dado de terceiro e assunto proibido, escrita nos traços registrados.
5. No início eu aprovo o texto exato e o pacote completo antes de publicar ou enviar. Autonomia só depois do critério de teste cumprido e da minha decisão registrada, para tipo de texto nomeado, com registro e amostragem.
6. Cada correção minha é classificada (estilo, fato ou confidencialidade) e registrada na skill ou na fonte no mesmo ciclo, para eu não corrigir a mesma coisa duas vezes.
7. Na dúvida entre publicar e segurar, segure e pergunte. Fato sem fonte não entra como fato.
```

## Exemplo preenchido (fictício)

Pessoa fictícia, de outra área: Lia Prado, arquiteta paisagista autônoma fictícia. O prompt dela, já preenchido, foi este:

```text
Anexei a skill "estilo-do-dono". Siga-a durante toda a tarefa.

Quero que você escreva no meu estilo, extraído dos meus textos, sem inventar voz genérica e sem usar minha biografia como estilo.

Corpus que eu forneço: 12 textos escritos por mim entre setembro de 2025 e janeiro de 2026 — 8 posts curtos, 2 textos longos e 2 descrições de serviço, 4.860 palavras no total. Confirmo a autoria de todos.
Tipos de texto e destino: post curto sobre jardim residencial para a minha página profissional; texto longo mensal para a mesma página; descrição de serviço para o meu perfil; resposta rotineira a comentário na página.
Leitor típico: pessoa que cuida do próprio jardim e não conhece termo técnico de paisagismo; o texto parte do zero, sem pressupor contexto.
Não aprenda do meu corpus: o termo técnico sem tradução que apareceu uma vez por pressa.
Fontes de fato para conferir afirmações: meu registro de obra e minhas anotações de prazo e medida de cada jardim; sem registro, a afirmação sai do texto.
Nunca publicar em meu nome: nome, endereço ou foto de cliente sem autorização específica; conversa privada; preço ou prazo de obra de outra pessoa.
Critério de teste para autonomia: 10 textos aprovados por mim um a um, com as últimas 4 aprovações sem correção de estilo, para liberar só post curto rotineiro, com registro de cada post e minha revisão de 1 em cada 5.
Exceções permanentes: gastar qualquer valor e responder comercial, proposta, preço, negociação, reclamação ou assunto sensível é sempre decisão minha: prepare a proposta exata, avise e pare antes de enviar ou pagar.
```

Com esse prompt, a extração contou abertura com cena concreta em 10 de 12 textos, estrutura problema, decisão, resultado, limite em 9 de 12, número com unidade e contexto em 11 de 12 e superlativo sem prova em 0 de 12; a skill foi aprovada por ela em 2026-02-05, o primeiro texto de teste saiu em 2026-02-06 com fato corrigido de 30 para 60 dias antes da aprovação, a série de 10 testes fechou em 2026-02-20 com correções de estilo de 9 nos primeiros 5 textos para 1 nos últimos 5, e o degrau de autonomia para post curto rotineiro foi liberado por ela em 2026-02-21. Em 2026-02-24, proposta comercial e anúncio pago foram encaminhados a ela sem resposta nem gasto do agente. Números fictícios; copie o formato do preenchimento, não os valores.

## Limites deste prompt

O prompt manda o método, mas não cria corpus, fonte de fato nem julgamento: sem texto seu, o agente deve parar; com fonte errada, o fato conferido continua errado; e exceção permanente depende de o agente reconhecer o caso comercial ou sensível quando ele aparece disfarçado de pergunta rotineira. Prompt colado uma vez também não substitui o registro externo: corpus, traços, aprovações e degrau vigente precisam ficar em arquivo que você lê e outro agente retoma. Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Variações de uso do prompt

Para começar do zero, use o texto copiável inteiro e forneça o corpus na sequência; o agente deve fazer a entrevista antes de extrair qualquer traço. Para acrescentar um tipo de texto novo a uma skill já aprovada, cole o mesmo prompt declarando o tipo novo e fornecendo corpus daquele tipo, porque degrau liberado para post curto não cobre texto longo nem resposta a cliente. Para reextrair estilo depois de mudança de voz, forneça os textos recentes e peça tabela nova registrada sem apagar a antiga, com comparação de traços alterados. Para pedir um texto isolado dentro do método já instalado, nomeie tipo, tema, destino e fonte de fato, e lembre o degrau vigente: o agente confere fato e confidencialidade antes do estilo e respeita o portão daquele degrau. Em todas as variações, exceção permanente continua valendo sem precisar repetir: gasto e comercial/sensível são encaminhados com proposta exata, nunca respondidos pelo agente.
