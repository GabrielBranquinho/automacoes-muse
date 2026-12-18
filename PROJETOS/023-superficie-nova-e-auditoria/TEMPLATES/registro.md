# TEMPLATES/registro.md — Registro de superfícies, achados, correções e cobertura

Modelo de registro do método: onde cada superfície criada, entrada nos dois lugares, achado, correção, proposta, exceção consciente e cobertura de auditoria ficam anotados de forma enxuta. Serve para a próxima sessão, outra frente ou outra pessoa saber o que é vigiado, o que divergiu e o que foi lido — sem reconstruir contexto — e para medir se a garantia está sendo cumprida. O registro real é privado; aqui só o modelo e um exemplo fictício preenchido.

## O que registrar

- **Superfície criada:** lugar público novo onde o trabalho aparece — página, perfil, artigo, hub, espaço, site, issue — com data, quem criou e a entrada nos dois lugares no mesmo ciclo: roteiro da auditoria periódica e monitoramento recorrente, com o que conferir em cada um. Criação sem as duas entradas é defeito registrado, não pendência esquecida.
- **Achado:** divergência de número, termo, promessa ou padrão de qualidade, com superfície e item nomeados, valor exibido, valor da fonte de verdade e como foi achado — monitoramento, coleta por script, comentário, leitura do dono ou auditoria.
- **Correção:** achado corrigido dentro da autonomia no mesmo ciclo, um item por vez sem colidir com lote em andamento no mesmo recurso, com leitura de volta do lugar publicado e aviso ao dono.
- **Proposta:** achado de exceção permanente ou de superfície só de leitura, com a proposta exata entregue ao dono no mesmo ciclo e a decisão dele quando vier. Proposta sem decisão continua aberta e visível, não some do registro.
- **Exceção consciente:** publicação datada cujo número envelheceu, preservada como registro, com a publicação nova que traz o estado atual e as duas datas e valores.
- **Cobertura de auditoria:** inventário contado antes da leitura, itens lidos letra por letra, itens fora nomeados um a um quando houver amostragem, e achados com destino. Sem denominador, "auditei tudo" não é afirmação conferível.

## Modelo de linha de ocorrência

```text
- <data> · <tipo: criação/achado/correção/proposta/exceção/cobertura> ·
  <superfície e item, com valor exibido e valor da fonte> ·
  origem: <criação/monitoramento/script/comentário/dono/auditoria> ·
  destino: <registrada nos dois lugares/corrigido e relido/proposta
  exata entregue/exceção consciente/cobertura declarada> ·
  quem: <quem criou/achou/corrigiu/auditou>
```

## Definição dos campos

- **Data:** o dia da ocorrência, não o dia em que alguém lembrou de registrar. Registro atrasado declara o atraso — superfície descoberta meses depois entra com a data da descoberta e o atraso nomeado.
- **Tipo:** criação, achado, correção, proposta, exceção ou cobertura — é o que permite contar depois quantas superfícies entraram no mesmo ciclo, quantas divergências fora do ciclo foram corrigidas no mesmo ciclo e qual foi a cobertura da auditoria.
- **Superfície e item:** o lugar exato — qual superfície, qual arquivo, página, post ou perfil — com o valor exibido e o valor da fonte de verdade quando houver número ou termo em divergência ("12 trilhas exibidas, 14 na fonte", não só "número errado").
- **Origem:** como o fato apareceu. Achado de monitoramento, comentário ou leitura do dono tem o mesmo peso de achado de auditoria: a origem explica a velocidade da descoberta, não muda o destino.
- **Destino:** o que foi feito no mesmo ciclo. Criação só fecha com entrada nos dois lugares; correção só fecha com leitura de volta e aviso; exceção e só-leitura fecham o ciclo com proposta exata entregue, e a decisão do dono entra como linha nova; publicação datada fecha como exceção consciente com a publicação nova apontada.
- **Quem:** quem criou, achou, corrigiu ou auditou. Na cobertura, quem leu letra por letra precisa ser nomeável, para o veredito não ser de ninguém.

## Exemplo preenchido (fictício)

Coletivo fictício de trilhas guiadas; coordenadora fictícia como dona do trabalho; fonte de verdade com 14 trilhas ativas. Linhas reais do formato, caso e números inventados:

```text
- 2026-04-03 · criação · página nova de calendário de trilhas, sétima
  superfície · origem: criação · destino: registrada no mesmo ciclo no
  roteiro da auditoria mensal (ler as 3 páginas de datas e o número de
  trilhas) e no monitoramento diário (comentários, estado, número
  contra a fonte), antes do "pronto" · quem: quem criou a página
- 2026-04-10 · achado · perfil em rede social exibindo "12 trilhas",
  fonte com 14 trilhas ativas · origem: monitoramento diário ·
  destino: correção no mesmo ciclo, linha seguinte · quem: passagem de
  leitura leve
- 2026-04-10 · correção · perfil em rede social atualizado de 12 para
  14 trilhas · origem: achado do monitoramento · destino: corrigido
  dentro da autonomia, leitura de volta do perfil publicado conferindo
  o número novo no ar, aviso à coordenadora · quem: agente
- 2026-04-14 · correção · guia do site com nome antigo do ponto de
  encontro atualizado · origem: comentário de leitor · destino:
  corrigido no mesmo ciclo, um item por vez depois do lote de edição
  do site fechar, sem colidir no mesmo recurso, com leitura de volta e
  aviso · quem: agente
- 2026-04-15 · exceção · artigo do blog datado de 2026-03-02 exibindo
  "11 trilhas", certo na data; estado atual de 14 trilhas · origem:
  coerência · destino: exceção consciente registrada, artigo preservado
  sem edição e novidade em publicação nova de 2026-04-15 com as 14
  trilhas · quem: agente, com ciência da coordenadora
- 2026-04-16 · correção · página de inscrições oferecendo vagas de
  trilha encerrada, vagas retiradas · origem: leitura da coordenadora ·
  destino: corrigido no mesmo ciclo, leitura de volta da página e
  aviso · quem: agente
- 2026-04-16 · proposta · perfil profissional só de leitura exibindo
  "13 trilhas", fonte com 14 · origem: monitoramento diário · destino:
  proposta exata de texto entregue à coordenadora no mesmo ciclo, sem
  edição, aguardando decisão dela · quem: agente
- 2026-04-20 · criação · página nova de depoimentos, oitava superfície ·
  origem: criação · destino: registrada no mesmo ciclo no roteiro da
  auditoria mensal (ler as 2 páginas) e no monitoramento diário
  (comentários, estado, números contra a fonte), antes do "pronto" ·
  quem: quem criou a página
- 2026-05-01 · cobertura · auditoria mensal: script contou 8
  superfícies e 50 itens legíveis (18 páginas do site de guias + 9
  artigos do blog + 12 posts da rede social + 3 páginas do calendário
  + 2 da página de inscrições + 1 perfil profissional + 3 roteiros do
  espaço interno + 2 páginas de depoimentos = 50) e comparou números,
  termos e links com a fonte · origem: auditoria · destino: agente leu
  letra por letra 46 de 50 itens (92%); fora da leitura, nomeados um a
  um e conferidos só pelo script, os 4 artigos datados antigos do blog
  de 2026-02-09, 2026-02-23, 2026-03-02 e 2026-03-16; nenhum veredito
  de perfeição sobre os 4 não lidos · quem: agente auditor
- 2026-05-01 · achado · auditoria mensal com 5 divergências: termo
  antigo em 2 guias do site, 1 link interno quebrado, perfil
  profissional só de leitura ainda com "13 trilhas" e o artigo datado
  de 2026-03-02 com "11 trilhas" · origem: auditoria · destino: 3
  corrigidas no mesmo ciclo com leitura de volta e aviso, 1 proposta
  exata renovada à coordenadora e 1 exceção consciente já registrada ·
  quem: agente auditor
```

Resumo agregado fictício do período, contado das linhas do registro completo (não só das linhas acima): superfícies criadas em abril de 2026: 2; registradas nos dois lugares no mesmo ciclo: 2 de 2. Divergências achadas fora da auditoria no mês: 4 — 3 corrigíveis dentro da autonomia, corrigidas no mesmo ciclo (3 de 3), e 1 de superfície só de leitura, virada proposta exata e ainda aguardando decisão no fim do mês. Cobertura da auditoria de 2026-05-01: 46 de 50 itens lidos letra por letra (92%), com 4 fora nomeados um a um; achados da auditoria: 5, fechando em 3 correções, 1 proposta e 1 exceção consciente (3 + 1 + 1 = 5).

## Regras do registro

- Linha de criação sem as duas entradas — roteiro da auditoria e monitoramento — não está completa: superfície publicada sem registro é defeito nomeado, com correção no ciclo da descoberta.
- Achado sem superfície, item, valor exibido e valor da fonte não permite conferir a correção depois. "Número errado em algum lugar" não é achado, é impressão.
- Correção só fecha com leitura de volta do lugar publicado e aviso ao dono. Corrigir no rascunho e declarar pronto é o defeito que o método combate.
- Proposta entregue não é achado fechado: ela fica aberta e visível até a decisão do dono entrar como linha nova. Superfície só de leitura divergente por meses precisa aparecer como divergente por meses.
- Exceção consciente nomeia as duas datas e os dois valores, para o próximo auditor distinguir história datada de erro — e não "corrigir" o passado nem perdoar erro presente como história.
- Cobertura sempre com denominador e com o fora nomeado item a item. Percentual sem inventário contado é número sem fonte.
- O registro real fica fora de arquivo público: inventário real, comentários de leitores, números reais e propostas são operação de quem usa. Público é o modelo e o exemplo fictício declarado.
