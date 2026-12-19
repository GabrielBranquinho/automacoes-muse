# Registro da biblioteca de skills — modelo

Este arquivo é um **modelo para copiar e preencher** a cada skill publicada na biblioteca. Ele serve para qualquer pessoa que mantenha skills próprias reutilizáveis: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Skill boa guardada na pasta de uma pessoa só ajuda aquela pessoa. A biblioteca existe para o contrário: cada skill vira um arquivo Markdown autossuficiente que outra pessoa baixa, coloca na própria IA, responde a uma entrevista de adaptação e usa — sem precisar do ambiente, dos caminhos nem dos dados de quem escreveu.

Este registro é o **catálogo da biblioteca**: uma linha por skill, dizendo para que ela serve, quando usar, do que ela depende e em que estado ela está. É a partir dele que quem chega escolhe o que baixar, e é ele que impede os dois defeitos clássicos de biblioteca: skill que só funciona na máquina do autor (caminho local embutido, dado pessoal vazado) e catálogo que promete skill aposentada como se estivesse viva.

## Como preencher, campo a campo

Copie a tabela abaixo e acrescente uma linha por skill. Abaixo dela, a explicação de cada coluna.

```markdown
| skill | finalidade | quando usar | quando não usar | dependências | status | versão | link |
|---|---|---|---|---|---|---|---|
| <nome> | <o que ela faz, em uma frase> | <situação que dispara> | <situação em que ela não serve> | <conectores/ferramentas ou "nenhuma"> | <em uso / experimental / aposentada> | <versão ou data> | <link do arquivo> |
```

- **skill**: o nome como ela se declara no próprio arquivo. Catálogo e arquivo com nomes diferentes quebram a busca e a citação.
- **finalidade**: o que a skill faz, em uma frase que um leigo entende e um técnico não acha vaga. "Automatiza coisas" não é finalidade; "monitora portais de vagas e registra candidaturas com portões binários" é.
- **quando usar** e **quando não usar**: o gatilho e o anti-gatilho. O "quando não usar" é tão importante quanto o outro: skill aplicada fora do contexto dela (por exemplo, sem autorização para a ação externa envolvida) produz o dano que o portão de aprovação existe para evitar.
- **dependências**: conectores, ferramentas ou acessos que a skill precisa para funcionar de verdade — e o que acontece sem eles. Skill autossuficiente declara a alternativa sem conector (o dono fornece os dados e a IA processa) em vez de simplesmente falhar no ambiente de quem baixou.
- **status**: em uso, experimental ou aposentada — honesto. Experimental não é vergonha; vergonha é experimental disfarçada de pronta. Aposentada continua no catálogo marcada como aposentada, para quem baixou saber que ela não recebe mais correção.
- **versão**: versão semântica ou data da última mudança, conforme o padrão que você adotar. Ao mudar uma skill, a mudança e a data são registradas: quem baixou precisa saber o que mudou e se vale baixar de novo.
- **link**: onde o arquivo da skill está. Catálogo sem link é índice de biblioteca sem prateleira.

## O mecanismo por trás do registro (técnico)

A biblioteca se sustenta num **padrão de arquivo**: toda skill publicada é reescrita no formato autossuficiente — entrevista de adaptação antes de começar, pré-requisitos com e sem conector, passo a passo, portões de aprovação, templates embutidos, critério de pronto, erros comuns e limites honestos. Antes de publicar, caminho local, nome pessoal e dado privado são removidos e trocados por variável ou pergunta de adaptação; o que é genérico é adaptável por placeholder, nunca raso por omissão. Skill que manda gastar, publicar ou falar com terceiros carrega o portão de aprovação no próprio texto. Skill de terceiros entra na biblioteca só depois de inspeção, com crédito e licença respeitados, e script de terceiro só roda isolado — copiar sem inspecionar é o defeito que a regra de segurança existe para barrar. A licença de uso de quem baixa é declarada na biblioteca, não presumida.

## Limites, com caso concreto

- Baixar a skill **não instala conector nem concede permissão**: cada ambiente adapta pré-requisitos. Caso concreto: skill de triagem baixada por quem não tem acesso aos portais funciona no modo manual (a pessoa fornece os anúncios, a IA classifica e devolve o registro), e o catálogo declara isso na coluna de dependências em vez de prometer automação completa.
- O catálogo prova o que foi publicado e em que versão; não prova que a skill funciona no ambiente de quem baixou. Por isso cada skill carrega critério de pronto e testes de aceitação próprios: a verificação é de quem adapta, com o roteiro na mão.
- Nenhuma skill publicada contém credencial, dado pessoal ou instrução para contornar segurança. Se uma skill só funciona com o dado pessoal do autor embutido, ela não está pronta para a biblioteca — volta para reescrita com placeholder.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
| skill | finalidade | quando usar | quando não usar | dependências | status | versão | link |
|---|---|---|---|---|---|---|---|
| triagem-de-vagas | monitora portais, lê anúncios por completo, aplica portões binários e registra candidaturas | busca de emprego com vários portais | sem autorização para candidatar; como promessa de emprego | navegador/conectores dos portais, ou modo manual com anúncios fornecidos | em uso | 2026-01-10 | <link do arquivo> |
| monitoramento-de-imoveis | pesquisa semanal de aluguel por custo total e compra por categoria, avisando só o que mudou | acompanhar região com teto definido | para contatar anunciante sem pedido do dono | acesso aos portais, ou lista fornecida pelo dono | em uso | 2026-01-08 | <link do arquivo> |
| relatorio-antigo-exemplo | gerava relatório semanal em formato aposentado | — | qualquer uso novo | nenhuma | aposentada em 2026-01-05, substituída pela central de monitoramento | 2025-11-30 | <link do arquivo> |
```

## Regras deste registro

- **Status honesto sempre.** Em uso, experimental ou aposentada, com data quando aposenta. Catálogo que infla status perde a confiança de quem baixa.
- **Mudança registrada com data.** Quem baixou a versão anterior precisa conseguir saber o que mudou.
- **Sem dado pessoal, sem caminho local, sem credencial** em skill publicada — placeholder e pergunta de adaptação no lugar.
- **Evidência de conclusão:** skill publicada relida no link do catálogo, na versão registrada, sem dado pessoal nem caminho local. Publicação sem essa leitura de volta não entra como pronta.
- **Crédito e licença** de skill de terceiros são registrados junto, nunca omitidos.

## Inventário (absorvido do antigo projeto 006 em 18/12/2026)

Este arquivo também cobre o inventário de skills, ferramentas e plugins: fontes configuradas (próprias, sistema, conectores, ferramentas), origem e permissão de edição por item (próprio editável, sistema somente leitura, cópia editável quando criada), refresh periódico com diferença (entrou/saiu/mudou, total batendo com a soma das origens), item removido marcado ou fora do catálogo — nunca fantasma — e a regra de que listar não autoriza instalar, conceder credencial ou ampliar permissão. Descrição é declaração do item, não prova de funcionamento.
