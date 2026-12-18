# 006 — Inventário de skills, ferramentas e plugins

À medida que um agente de IA acumula skills próprias, skills do sistema, conectores e ferramentas instaladas, ninguém mais sabe o que existe: a pessoa pede algo que já tinha ferramenta pronta, duplica uma skill que já existia ou tenta editar um arquivo do sistema que é somente leitura. O catálogo na cabeça de quem montou não escala.

Este projeto é um **inventário pesquisável** de tudo que está disponível ao agente: cada item com nome, descrição em linguagem clara, origem, caminho ou identificador, data de atualização e permissão de edição — próprio editável, sistema somente leitura, cópia editável quando criada. O inventário é atualizado em refresh periódico e registra o que entrou, saiu ou mudou desde o último ciclo. Serve para quem opera um agente com muitas capacidades e quer responder "o que eu já tenho para isso?" olhando uma página, não a memória.

- Categoria: catálogo / gestão
- Dificuldade: média
- Estado: método documentado e reproduzível nesta pasta; o inventário lista o que existe nas fontes consultadas na data do refresh

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela traz entrevista de adaptação, passo a passo, portões e modelo de linha do catálogo.
2. Responda à entrevista: quais fontes entram (skills próprias, do sistema, conectores, ferramentas instaladas), idioma do catálogo e nível de detalhe, quem pode editar o quê e se skill do sistema pode virar cópia editável, frequência do refresh e canal de aviso de mudança.
3. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) com os seus valores, trocando cada `<...>`.
4. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e [`WORKFLOW.md`](WORKFLOW.md) para ver o ciclo de coleta e refresh.
5. Na primeira geração, confira alguns itens abrindo a origem: descrição do catálogo tem que ser a do item, sem capacidade inventada.
6. A cada refresh, leia o registro de mudança: o que entrou, saiu ou mudou desde o ciclo anterior.

Sem conectores, você fornece a lista das fontes e a IA normaliza, traduz o detalhe e devolve o catálogo pronto.

## Exemplo de uso completo (fictício)

Itens e contagens abaixo são inventados para mostrar o método.

**Entrada.** Uma pessoa fictícia inventaria quatro fontes: skills próprias, skills do sistema, conectores e ferramentas instaladas, com refresh diário e catálogo em português.

**O que acontece na primeira geração.** A coleta encontra 5 skills próprias, 8 skills do sistema, 3 conectores e 4 ferramentas: total de 20 itens, e a soma das origens bate com o total exibido (5 + 8 + 3 + 4 = 20). Cada linha traz nome, origem, descrição copiada do item, permissão e caminho. Uma skill do sistema de resumo de texto aparece como "somente leitura", com a opção de criar cópia própria editável; a cópia, quando criada, entra como item novo de origem própria, sem apagar o original do catálogo. Uma ferramenta cuja descrição promete "enviar e-mail automaticamente" é registrada com essa descrição literal e a marca de capacidade declarada pelo item, não verificada pelo inventário — catálogo não é autorização de instalação nem prova de funcionamento.

**O que acontece no refresh seguinte.** Uma skill própria nova entra (+1), uma ferramenta some da fonte e é marcada removida em vez de ficar fantasma (−1), e a descrição de um conector muda. Total continua 20 (20 + 1 − 1 = 20), e o aviso de mudança lista exatamente essas três alterações, em vez de republicar o catálogo inteiro como novidade.

**Resultado entregue.** Página pesquisável com filtro por origem e detalhe por item, contagem que bate com a soma das origens e histórico de mudança entre ciclos.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: fontes, normalização, permissão de edição, refresh e item removido.
- [`WORKFLOW.md`](WORKFLOW.md) — o ciclo de coleta, publicação do catálogo e refresh.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — fontes, idioma, frequência e canal de aviso comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo do registro de inventário e mudança, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada refresh, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir cobertura do catálogo sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: catálogo velho, capacidade não verificada.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca aparece no catálogo, principalmente caminho local e credencial.

## Como funciona por dentro

O mecanismo é **coleta normalizada com permissão explícita e refresh com diferença**. Cada fonte é coletada com os mesmos campos — nome, descrição, origem, caminho ou identificador, data — e normalizada para um formato único, com o detalhe resumido no idioma do dono sem inventar capacidade que o item não declara. A permissão de edição é parte do dado: editar skill própria grava no arquivo real e é relido para confirmar; skill do sistema é somente leitura e só vira editável como cópia própria. O refresh compara com o ciclo anterior e registra entrada, saída e mudança; item que some da fonte sai do catálogo ou é marcado removido, nunca fica fantasma fingindo disponibilidade. Skill de terceiros listada não é instalada sem inspeção: estar no catálogo não concede permissão.

## Limites principais

- **O inventário lista o que existe nas fontes consultadas; não garante que ferramenta externa continua disponível.** Caso concreto: conector listado hoje pode ser descontinuado amanhã; a data do refresh no catálogo torna esse risco visível.
- **Descrição é declaração do item, não prova.** Capacidade prometida na descrição pode não funcionar no seu ambiente; o catálogo marca a origem da afirmação em vez de endossá-la.
- **Catálogo desatualizado vira fonte de verdade errada.** Sem refresh com registro de mudança, a página passa a afirmar um sistema que não existe mais.
- **Listar não é autorizar.** Instalar skill de terceiros, conceder credencial ou ampliar permissão são decisões separadas, com inspeção.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Um refresh está pronto quando: todas as fontes configuradas foram coletadas; o total bate com a soma das origens; cada item tem origem, permissão e caminho; entradas, saídas e mudanças desde o ciclo anterior estão registradas; nenhum item fantasma permanece como ativo. A evidência é o registro em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), conferível contra as fontes.

## Privacidade

Caminho local completo, credencial e dado pessoal não entram em catálogo compartilhável; identificador público do item basta para encontrá-lo. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
