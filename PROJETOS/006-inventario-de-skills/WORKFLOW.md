# Workflow — Inventário de skills, ferramentas e plugins

## Para que serve este arquivo, em linguagem simples

Este arquivo é o **roteiro de execução** do inventário de skills, ferramentas e plugins: um catálogo pesquisável de tudo que o agente tem à disposição — skills próprias, skills do sistema, conectores e ferramentas instaladas — com descrição no idioma da pessoa, origem de cada item e quem pode editar o quê, atualizado em ciclos periódicos com registro do que entrou, saiu ou mudou. É a diferença entre "acho que tenho uma ferramenta para isso" e abrir o catálogo e conferir.

A regra completa, com a entrevista de adaptação, está em [`SKILL.md`](SKILL.md). Aqui está a sequência: o que cada etapa recebe, o que ela entrega e onde ela para. Catálogo desatualizado ou que promete capacidade não verificada é pior que catálogo nenhum: ele vira fonte de verdade falsa.

## Antes de começar: o que precisa existir

- **Fontes definidas na entrevista de adaptação:** quais entram no inventário — skills próprias, skills do sistema, conectores, ferramentas instaladas — e quais ficam fora, declaradas.
- **Idioma e nível de detalhe** do catálogo: descrição curta para buscar e detalhe completo por item, no idioma da pessoa.
- **Regra de permissão:** quem pode editar o quê; se skill do sistema pode virar cópia própria editável e como a cópia se relaciona com o original.
- **Frequência do refresh e canal de aviso de mudança**, combinados antes do primeiro ciclo.

Sem fonte definida, o inventário mistura o que existe com o que alguém lembra que existia — e a contagem nunca fecha.

## Fluxo passo a passo

### Etapa 1 — Coletar os itens de cada fonte

**Entrada:** fontes configuradas. **Ação:** coletar de cada fonte os itens com nome, descrição, origem, caminho ou identificador e data de atualização. **Saída:** lista bruta por origem, com a contagem de cada uma. **Portão:** fonte que falhar na coleta — fora do ar, sem permissão, formato mudado — é registrada como falha de coleta com o estado exato; o catálogo declara a cobertura parcial em vez de publicar total menor fingindo completude. Falha de leitura nunca vira "nada mudou" por omissão.

### Etapa 2 — Normalizar e traduzir sem inventar capacidade

**Entrada:** listas brutas das fontes. **Ação:** normalizar tudo para um formato único e traduzir ou resumir o detalhe no idioma da pessoa, copiando a capacidade que o item declara. **Saída:** itens comparáveis, com descrição fiel à origem. **Portão:** descrição não promete capacidade que o item não declara nem que ninguém verificou. Ferramenta cuja descrição diz "envia e-mail automaticamente" entra com essa descrição literal e a marca de capacidade declarada pelo item, não verificada pelo inventário — catálogo não é prova de funcionamento nem autorização de instalação.

### Etapa 3 — Marcar permissão de edição por item

**Entrada:** itens normalizados e regra de permissão da entrevista. **Ação:** marcar cada item como próprio editável, sistema somente leitura ou cópia editável quando criada. **Saída:** permissão visível em cada linha do catálogo. **Portão:** editar skill própria grava no arquivo real e é relido para confirmar; skill do sistema não se edita no lugar — vira cópia própria, que entra no catálogo como item novo de origem própria, sem apagar o original. Quem lê o catálogo sabe, antes de tentar, o que pode mudar e o que só pode consultar.

### Etapa 4 — Publicar a página pesquisável

**Entrada:** itens normalizados com permissão marcada. **Ação:** publicar página pesquisável com busca, filtro por origem e detalhe completo por item. **Saída:** página relida após publicar, com total exibido igual à soma das origens. **Reprova se:** o total da página não bater com a soma das contagens por origem, o filtro por origem não filtrar, ou item constar na página sem constar na coleta. Contagem que não fecha é defeito do catálogo, não detalhe visual.

### Etapa 5 — Refresh periódico com registro de mudança

**Entrada:** catálogo publicado e fontes configuradas. **Ação:** no ciclo combinado, recoletar as fontes e comparar com o catálogo vigente, registrando o que entrou, o que saiu e o que mudou de descrição, permissão ou data. **Saída:** catálogo atualizado e aviso de mudança listando exatamente as alterações, em vez de republicar o catálogo inteiro como novidade. **Portão:** refresh sem mudança não gera aviso de novidade; rotina sem novidade segue o resumo curto combinado, sem silêncio que pareça execução — e falha de coleta no refresh é novidade que acorda, nunca "tudo bem" por omissão.

### Etapa 6 — Tratar item que some da fonte

**Entrada:** comparação do refresh. **Ação:** item que some da fonte sai do catálogo ou é marcado como removido, com data e origem. **Saída:** nenhum item fantasma — nada continua listado como disponível depois de deixar de existir na fonte. **Reprova se:** item removido continuar aparecendo como opção válida e alguém tentar usá-lo confiando no catálogo. Histórico de removidos pode ficar registrado à parte; o que não pode é o removido se passar por vigente.

## Portões de aprovação (resumo)

- Skill de terceiros não é instalada sem inspeção; estar no catálogo não autoriza instalação nem concessão de permissão.
- Edição só onde a permissão marcada permite, gravando no arquivo real e relendo para confirmar.
- Descrição copia a capacidade declarada pelo item; capacidade não verificada é marcada como declarada, não como fato.
- Falha de coleta é declarada com cobertura parcial; nunca vira silêncio nem total fingido.

## Exemplo preenchido (fictício)

Itens, contagens e nomes abaixo são inventados para mostrar o roteiro inteiro; não são o inventário de nenhum sistema real.

**Etapa 1 — coleta.** Uma pessoa fictícia inventaria quatro fontes: skills próprias, skills do sistema, conectores e ferramentas instaladas, com catálogo em português e refresh diário. A coleta encontra 6 skills próprias, 9 skills do sistema, 4 conectores e 5 ferramentas.

**Etapas 2 e 3 — normalização e permissão.** Cada item entra no formato único, com descrição no idioma da pessoa copiada do que o item declara. Uma skill do sistema de resumo de texto aparece como somente leitura, com a opção de criar cópia própria editável; quando a cópia é criada, ela entra como item novo de origem própria — as skills próprias passam a 7 — sem apagar o original do catálogo. Uma ferramenta cuja descrição promete "agendar reuniões automaticamente" é registrada com essa descrição literal e a marca de capacidade declarada, não verificada pelo inventário.

**Etapa 4 — página pesquisável.** O total publicado é 7 + 9 + 4 + 5 = 25 itens, e a soma das origens bate com o total exibido na página, conferida por leitura de volta com busca e filtro por origem funcionando.

**Etapas 5 e 6 — refresh e item que some.** No refresh do dia seguinte, uma skill própria nova entra (+1), uma ferramenta some da fonte e é marcada removida em vez de ficar fantasma (−1) e a descrição de um conector muda. O total continua 25 (25 + 1 − 1 = 25), e o aviso de mudança lista exatamente essas três alterações. Na semana seguinte, uma das fontes falha na coleta: o refresh registra a falha, declara a cobertura parcial daquele ciclo e mantém o catálogo anterior marcado como não atualizado naquela origem, em vez de publicar total menor como se fosse o inventário completo.

**Resultado do exemplo:** página pesquisável com filtro por origem, contagem que bate com a soma das origens, permissão visível por item, histórico de mudança entre ciclos e nenhuma capacidade prometida além do que cada item declara.

## Limites, com caso concreto

- **O inventário lista o que existe nas fontes consultadas; não garante que ferramenta externa continua disponível.** Caso concreto: conector listado hoje pode ser descontinuado pelo provedor amanhã; o refresh marca a saída quando ela aparece na fonte, não antes.
- **Descrição não é teste.** Item que declara uma capacidade pode falhar ao executá-la; o catálogo registra a declaração e marca o que não foi verificado.
- **Fonte fora do inventário é ponto cego declarado.** Ferramenta instalada fora das fontes configuradas não aparece — e a lista de fontes do catálogo diz exatamente onde ele olha.
- **Refresh tem latência por desenho.** Entre um ciclo e outro, item novo ainda não consta e item removido ainda aparece; a data do último refresh fica visível na página.

Limites completos, com mitigação de cada um, em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns neste roteiro

- **Catálogo desatualizado virando fonte de verdade**, com item fantasma sendo recomendado como disponível.
- **Descrição prometendo capacidade não verificada**, escrita por entusiasmo em vez de copiada do item.
- **Total que não bate com a soma das origens**, publicado sem conferência.
- **Falha de coleta virando silêncio**, e o catálogo envelhecendo sem ninguém saber.
- **Editar skill do sistema no lugar**, em vez de criar cópia própria editável.
- **Tratar presença no catálogo como autorização** para instalar skill de terceiros sem inspeção.

## Critério de pronto e evidência

Um ciclo está pronto quando: as fontes coletadas estão declaradas, inclusive a que falhou e por quê; cada item tem nome, origem, descrição fiel, permissão marcada, caminho ou identificador e data de atualização; o total publicado bate com a soma das origens; a página foi relida com busca e filtro funcionando; o refresh registrou o que entrou, saiu e mudou; e nenhum item removido continua listado como vigente. A evidência é o catálogo publicado mais o registro de mudança do ciclo — contagem conferida na fonte, nunca número copiado do ciclo anterior.

## Privacidade

O catálogo lista ferramentas, não dados da pessoa: caminho pessoal, credencial e conteúdo privado nunca entram na descrição de item nenhum. Neste projeto público só entra o método, com itens e contagens fictícios declarados. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
