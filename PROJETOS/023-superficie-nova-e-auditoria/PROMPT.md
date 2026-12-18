# PROMPT — Superfície nova entra sozinha e auditoria letra por letra

Mensagem pronta para colar no seu agente de IA junto com a [`SKILL.md`](SKILL.md) desta pasta. Ela serve para o agente adotar o método no seu trabalho concreto: registrar toda superfície nova no roteiro da auditoria e no monitoramento no mesmo ciclo da criação, corrigir achado fora do ciclo no mesmo ciclo e auditar tudo letra por letra com cobertura declarada.

## Como usar

1. Anexe a [`SKILL.md`](SKILL.md) ao agente (Muse, Claude Code ou outra IA).
2. Copie o texto da seção "Texto copiável" e troque cada placeholder `<...>` pelos seus dados: onde o roteiro de superfícies mora, onde o monitoramento recorrente roda, qual é a fonte de verdade, quais superfícies são só de leitura.
3. Placeholder sem resposta conhecida não se inventa: deixe a pergunta para o agente fazer na entrevista de adaptação, e responda você — ou registre "a definir".
4. O agente deve fazer a entrevista e inventariar as superfícies existentes antes de criar ou auditar qualquer coisa. Se ele criar uma página nova e declarar pronto sem registrar nos dois lugares, o método já foi furado na primeira criação.

## Placeholders

- `<trabalho>` — o trabalho concreto cujas superfícies serão vigiadas.
- `<inventario_inicial_superficies>` — as superfícies que já existem e onde o inventário inicial fica registrado.
- `<onde_roteiro_superficies>` — onde mora o roteiro da auditoria periódica, quem lê e quem registra superfície nova.
- `<onde_monitoramento_recorrente>` — onde roda o monitoramento recorrente e com que periodicidade.
- `<leitura_leve_monitoramento>` — o que o monitoramento lê em cada superfície e o que conta como novidade.
- `<fonte_de_verdade>` — onde número e termo exibidos são conferidos.
- `<periodicidade_auditoria>` — de quanto em quanto tempo a auditoria completa acontece.
- `<padrao_qualidade>` — o padrão conferido item a item na auditoria.
- `<superficies_so_leitura>` — superfícies que não se alteram sem permissão.
- `<regra_publicacao_datada>` — o que é registro datado e onde a exceção consciente é anotada.
- `<onde_registro_achados>` — onde criação, achado, correção, proposta e cobertura são registrados.
- `<quem_audita_e_corrige>` — quem lê letra por letra e quem corrige dentro da autonomia.
- `<excecoes_permanentes>` — o que nunca executa sem decisão sua.

## Texto copiável (placeholders)

```text
Anexei a skill "Superfície nova entra sozinha e auditoria letra por
letra". Aplique o método ao trabalho <trabalho>, seguindo as regras da
skill durante toda a tarefa. Antes de criar ou auditar qualquer
superfície, faça a entrevista de adaptação da skill, inventarie as
superfícies que já existem e registre as respostas nesta configuração:

auditoria:
  inventario_inicial_superficies: "<inventario_inicial_superficies>"
  onde_roteiro_superficies: "<onde_roteiro_superficies>"
  onde_monitoramento_recorrente: "<onde_monitoramento_recorrente>"
  leitura_leve_monitoramento: "<leitura_leve_monitoramento>"
  fonte_de_verdade: "<fonte_de_verdade>"
  periodicidade_auditoria: "<periodicidade_auditoria>"
  padrao_qualidade: "<padrao_qualidade>"
  superficies_so_leitura: "<superficies_so_leitura>"
  regra_publicacao_datada: "<regra_publicacao_datada>"
  onde_registro_achados: "<onde_registro_achados>"
  quem_audita_e_corrige: "<quem_audita_e_corrige>"
excecoes_permanentes: "<excecoes_permanentes>"

Regras que valem em toda criação e toda auditoria:
1. Superfície nova de divulgação ou publicação (página, perfil,
   artigo, hub, espaço, site, issue — qualquer lugar público novo onde
   o trabalho aparece) entra automaticamente, no mesmo ciclo em que é
   criada e sem eu precisar lembrar ou pedir, em dois lugares: o
   roteiro da auditoria de coerência periódica e o monitoramento
   recorrente, com leitura leve de comentários, estado e números
   contra a fonte de verdade. Quem cria registra nos dois lugares
   antes de declarar pronto.
2. Na auditoria periódica, veja tudo letra por letra em todas as
   superfícies: repositório arquivo por arquivo, cada projeto e skill,
   redes sociais, artigos, perfis, hubs e filas, espaços internos.
   Script conta e confere primeiro; você lê letra por letra e julga
   coerência de números e termos e o padrão de qualidade (linguagem
   fácil com exemplo preenchido + técnica precisa com mecanismo,
   limites com caso concreto e evidência; genérico adaptável, nunca
   raso). Amostragem só declarada, com o que ficou fora nomeado item a
   item: nunca declare perfeito ou coerente o que não foi lido.
   Superfície só de leitura gera proposta exata, não edição.
3. A auditoria periódica é rotina de garantia, não fila de espera:
   achou fora do padrão em qualquer momento (monitoramento, coleta por
   script, comentário, minha leitura), corrija no mesmo ciclo dentro
   da autonomia, um item por vez sem colidir com lote em andamento no
   mesmo recurso, com leitura de volta e aviso para mim.
4. Artigo e publicação datada são registro datado: não edite para
   atualizar números. A novidade entra em publicação nova e a
   divergência antiga fica registrada como exceção consciente.
5. Gastar qualquer valor, comercial, proposta e sensível são decisão
   minha. Apagar histórico, reescrever o passado e editar superfície
   só de leitura só com minha decisão expressa. Nesses casos, entregue
   proposta exata e aviso no mesmo ciclo do achado.

Se faltar dado para responder a entrevista, pergunte. Não invente
superfície, número, cobertura de auditoria nem correção que não
aconteceu.
```

## Exemplo preenchido (fictício)

```text
Anexei a skill "Superfície nova entra sozinha e auditoria letra por
letra". Aplique o método ao trabalho de divulgação das trilhas do
coletivo, seguindo as regras da skill durante toda a tarefa. Antes de
criar ou auditar qualquer superfície, faça a entrevista de adaptação
da skill, inventarie as superfícies que já existem e registre as
respostas nesta configuração:

auditoria:
  inventario_inicial_superficies: "seis superfícies iniciais do
    coletivo registradas no registro de superfícies: site de guias,
    perfil em rede social, blog, página de inscrições, perfil
    profissional e espaço interno de roteiros"
  onde_roteiro_superficies: "registro de superfícies do coletivo, na
    seção do roteiro da auditoria mensal; a equipe lê, quem cria
    registra"
  onde_monitoramento_recorrente: "passagem diária de leitura leve
    sobre a lista de superfícies do mesmo registro"
  leitura_leve_monitoramento: "comentários novos, página no ar e
    número de trilhas exibido contra a fonte; divergência ou falha de
    leitura é novidade que acorda o agente"
  fonte_de_verdade: "registro de trilhas do coletivo, mantido pela
    coordenadora"
  periodicidade_auditoria: "mensal, no primeiro dia do mês"
  padrao_qualidade: "cada guia diz o que é, para quem serve, como usar
    e traz exemplo preenchido; mecanismo preciso de distância,
    desnível e tempo; limites com caso concreto; evidência datada"
  superficies_so_leitura: "perfil profissional do coletivo, que só a
    coordenadora altera"
  regra_publicacao_datada: "artigo do blog é registro datado e não se
    edita para atualizar número; novidade em publicação nova e
    exceção consciente no registro de coerência"
  onde_registro_achados: "registro de superfícies e achados do
    coletivo"
  quem_audita_e_corrige: "agente lê letra por letra e corrige dentro
    da autonomia; coordenadora decide as exceções"
excecoes_permanentes: "gastar, parceria comercial, assunto sensível,
  apagar histórico e editar o perfil profissional só com decisão da
  coordenadora"

Regras que valem em toda criação e toda auditoria:
1. Superfície nova de divulgação ou publicação (página, perfil,
   artigo, hub, espaço, site, issue — qualquer lugar público novo onde
   o trabalho aparece) entra automaticamente, no mesmo ciclo em que é
   criada e sem eu precisar lembrar ou pedir, em dois lugares: o
   roteiro da auditoria de coerência periódica e o monitoramento
   recorrente, com leitura leve de comentários, estado e números
   contra a fonte de verdade. Quem cria registra nos dois lugares
   antes de declarar pronto.
2. Na auditoria periódica, veja tudo letra por letra em todas as
   superfícies: repositório arquivo por arquivo, cada projeto e skill,
   redes sociais, artigos, perfis, hubs e filas, espaços internos.
   Script conta e confere primeiro; você lê letra por letra e julga
   coerência de números e termos e o padrão de qualidade (linguagem
   fácil com exemplo preenchido + técnica precisa com mecanismo,
   limites com caso concreto e evidência; genérico adaptável, nunca
   raso). Amostragem só declarada, com o que ficou fora nomeado item a
   item: nunca declare perfeito ou coerente o que não foi lido.
   Superfície só de leitura gera proposta exata, não edição.
3. A auditoria periódica é rotina de garantia, não fila de espera:
   achou fora do padrão em qualquer momento (monitoramento, coleta por
   script, comentário, minha leitura), corrija no mesmo ciclo dentro
   da autonomia, um item por vez sem colidir com lote em andamento no
   mesmo recurso, com leitura de volta e aviso para mim.
4. Artigo e publicação datada são registro datado: não edite para
   atualizar números. A novidade entra em publicação nova e a
   divergência antiga fica registrada como exceção consciente.
5. Gastar qualquer valor, comercial, proposta e sensível são decisão
   minha. Apagar histórico, reescrever o passado e editar superfície
   só de leitura só com minha decisão expressa. Nesses casos, entregue
   proposta exata e aviso no mesmo ciclo do achado.

Se faltar dado para responder a entrevista, pergunte. Não invente
superfície, número, cobertura de auditoria nem correção que não
aconteceu.
```

Com esse prompt, o caso fictício andou assim: as páginas novas de calendário (2026-04-03) e de depoimentos (2026-04-20) entraram no roteiro da auditoria mensal e no monitoramento diário no mesmo ciclo da criação, 2 de 2, sem a coordenadora precisar lembrar. O monitoramento achou o perfil em rede social com "12 trilhas" contra as 14 da fonte e a correção saiu no mesmo ciclo, com leitura de volta e aviso; comentário de leitor e leitura da coordenadora geraram mais 2 correções no mesmo ciclo, e o perfil profissional só de leitura, com "13 trilhas", virou proposta exata. O artigo datado de 2026-03-02, com "11 trilhas", foi preservado e a novidade saiu em publicação nova em 2026-04-15. Na auditoria mensal de 2026-05-01, script contou 8 superfícies e 50 itens, o agente leu letra por letra 46, declarou fora 4 artigos datados antigos nomeados um a um — cobertura de 46 de 50 (92%) — e os 5 achados fecharam em 3 correções, 1 proposta e 1 exceção consciente.

## Limites deste prompt

O prompt instala a regra, não a garante: agente pode criar superfície e declarar pronto sem registrar, e é o registro de criações conferido contra o inventário — mais a auditoria com cobertura declarada — que torna a omissão detectável. Prompt também não cria monitoramento sozinho: se a passagem recorrente não existe ou ninguém lê o que ela coleta, a leitura leve vira texto bonito. E nenhum prompt substitui a leitura: onde o inventário não coube na auditoria, o veredito honesto continua sendo cobertura declarada com o fora nomeado, nunca "tudo perfeito". Detalhe em [`LIMITACOES.md`](LIMITACOES.md).
