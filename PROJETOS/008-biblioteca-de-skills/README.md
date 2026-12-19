# 008 — Biblioteca e inventário de skills, ferramentas e plugins

Skill boa guardada só no ambiente de quem a escreveu ajuda uma pessoa só. E skill compartilhada do jeito errado — com caminho local embutido, nome pessoal, regra privada do ambiente do autor — não funciona na IA de mais ninguém: quem baixa descobre no meio do uso que o arquivo pressupunha um mundo que não é o dele.

Este projeto é uma **biblioteca de skills próprias publicadas como arquivos Markdown autossuficientes**: cada skill é um arquivo que outra pessoa baixa, coloca na própria IA, responde à entrevista de adaptação e usa adaptada à realidade dela. A biblioteca tem catálogo com a finalidade de cada skill, padrão de escrita e regras de segurança para skills de terceiros — inspecionar antes, rodar isolado se for script, nunca conceder credencial ou permissão ampla por indicação. Serve para quem quer publicar o próprio método de trabalho com agente de um jeito reproduzível, e para quem quer baixar uma skill pronta e entender exatamente o que ela faz antes de usar.

- Categoria: biblioteca
- Dificuldade: média
- Estado: 3 skills integrais e 13 pontes de referência para a fonte única como arquivos individuais baixáveis em [`SKILLS/`](SKILLS/), com catálogo em [`CATALOGO.md`](CATALOGO.md)

## Como usar

Para **usar uma skill da biblioteca**:

1. Abra [`CATALOGO.md`](CATALOGO.md), escolha a skill pela finalidade e baixe o arquivo dela em [`SKILLS/`](SKILLS/).
2. Coloque o arquivo na sua IA e peça para executar. A skill faz a entrevista de adaptação antes de começar e nunca presume os dados de quem a escreveu.
3. Confira pré-requisitos no seu ambiente: baixar a skill não instala conector nem concede permissão.

Para **montar a sua biblioteca** no mesmo padrão:

1. Baixe [`SKILL.md`](SKILL.md) desta pasta e coloque na sua IA; ela traz a entrevista e o padrão de publicação.
2. Liste cada skill sua com nome, finalidade, quando usar, quando não usar e dependências.
3. Reescreva cada uma no padrão autossuficiente, removendo caminho local, nome pessoal e dado privado, trocando por variável ou pergunta de adaptação.
4. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) — licença, padrão e versionamento são escolhas suas, declaradas no arquivo.
5. Mantenha catálogo único com link e status honesto de cada skill, e registre mudança com data ao alterar qualquer uma.

## Exemplo de uso completo (fictício)

Pessoa e situação abaixo são inventadas para mostrar o método; as skills citadas são as reais desta biblioteca.

**Entrada.** Uma pessoa fictícia que vende artesanato online quer vídeos curtos dos produtos sem aparecer na câmera. No catálogo, encontra a skill de produzir vídeo dinâmico e a de QA de vídeo.

**O que acontece.** Ela baixa o arquivo da skill de vídeo dinâmico e coloca na IA dela. A entrevista de adaptação pergunta o que a skill precisa saber dela — tema, formato, quem aprova antes de publicar — em vez de presumir a conta de outra pessoa. O primeiro vídeo é produzido seguindo o método, e a skill de QA barra a entrega porque a legenda atrasa em relação à fala no meio do vídeo: defeito verificável, corrigido e re-checado antes de qualquer publicação. Nada é publicado sem aprovação dela sobre o item exato, porque esse portão está escrito no texto da skill, não na boa vontade de quem executa.

Do outro lado, o exemplo de publicação: ao preparar uma skill própria para a biblioteca, ela encontra um caminho local do computador dela embutido no texto. Pelo padrão, o caminho sai e vira pergunta de adaptação — "onde os arquivos ficam no seu ambiente?" — porque genérico aqui significa adaptável por placeholders, nunca raso nem preso ao ambiente do autor.

**Resultado entregue.** Skill usada em ambiente diferente do original, com adaptação declarada, defeito barrado antes de publicar e nenhum dado de quem escreveu vazando para quem baixou.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra da biblioteca: padrão autossuficiente, sanitização, catálogo e segurança com skills de terceiros.
- [`CATALOGO.md`](CATALOGO.md) — catálogo completo das 16 entradas (3 integrais + 13 pontes), com a finalidade de cada uma.
- [`SKILLS/`](SKILLS/) — as 16 entradas (3 integrais + 13 pontes) individuais baixáveis, cada uma em sua pasta: agente de código alternativo, agente de especificação, automação com n8n, conto narrado, design visual, engenharia reversa de vídeo, motion com GSAP, infográfico animado, triagem de vagas, marketing de conteúdo, monitoramento de imóveis, motion design, produzir vídeo dinâmico, vídeo com Remotion, testar página no Chrome e QA de vídeo.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo de publicar e manter uma skill na biblioteca.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — licença, padrão de escrita e versionamento comentados, com placeholders.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de registro da biblioteca, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento de cada publicação, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir uso e qualidade das skills sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: skill presa ao ambiente do autor, cópia sem inspeção.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável com evidência esperada.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o que nunca entra numa skill publicada e como conferir antes de publicar.

## Como funciona por dentro

O mecanismo é **arquivo autossuficiente sanitizado**. Cada skill publicada carrega tudo de que precisa: frontmatter com nome e descrição, quando usar e quando não usar, entrevista de adaptação, pré-requisitos com e sem conector, passo a passo, portões de aprovação, templates embutidos, critério de pronto, erros comuns e limites honestos. Sanitização é a trava que torna isso possível: caminho local, nome pessoal e dado privado saem e viram variável ou pergunta, então o arquivo funciona em outro ambiente sem carregar a vida de quem escreveu. Skill que manda gastar, publicar ou falar com terceiros exige portão de aprovação escrito no próprio texto. Do lado de quem baixa, a regra de segurança é simétrica: skill de terceiros é inspecionada antes de usar, script roda isolado, e nenhuma credencial ou permissão ampla é concedida por indicação. Mudança em skill publicada é registrada com data, porque quem baixou precisa saber o que mudou.

## Limites principais

- **Baixar a skill não instala conector nem concede permissão.** Cada ambiente adapta pré-requisitos; skill que depende de ferramenta ausente declara a ausência em vez de fingir funcionamento.
- **Skill só funciona no ambiente do autor quando a sanitização falha.** Caso concreto: caminho local embutido quebra na primeira execução de quem baixou — por isso caminho vira pergunta de adaptação, sempre.
- **Copiar skill de terceiros sem inspeção e sem crédito ou licença é defeito**, não atalho. A biblioteca publica método próprio ou adaptado com origem declarada.
- **Catálogo desatualizado mente.** Status de cada skill — em uso, experimental, aposentada — precisa acompanhar a realidade, ou quem baixa escolhe pela vitrine errada.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

Uma skill está pronta para a biblioteca quando: o arquivo é autossuficiente no padrão acima; a varredura de dado pessoal e caminho local está limpa; o catálogo lista a skill com finalidade e status honesto; a licença de uso está declarada. A evidência é o próprio arquivo publicado e a linha dele em [`CATALOGO.md`](CATALOGO.md), conferíveis por quem baixa.

## Privacidade

Nenhuma skill publicada contém credencial, dado pessoal ou instrução para contornar segurança. Exemplo dentro de skill é fictício e declarado, sem biografia de quem escreveu disfarçada de exemplo. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).

## Inventário: o que o agente já tem (absorvido do antigo projeto 006 em 18/12/2026)

Além de publicar skills, esta pasta mantém o **inventário pesquisável de skills, ferramentas e plugins disponíveis ao agente**: cada item com nome, descrição em linguagem clara copiada do próprio item, origem (própria, do sistema, conector, ferramenta instalada), caminho ou identificador público, data de atualização e **permissão de edição** — próprio editável, sistema somente leitura, cópia editável quando criada. O inventário passa por **refresh periódico com diferença**: o aviso lista o que entrou, saiu ou mudou desde o ciclo anterior, o total bate com a soma das origens e **item removido sai ou é marcado removido, nunca fica fantasma**. E a regra que protege o resto: **listar não autoriza** — skill de terceiros no catálogo não é instalada sem inspeção, e descrição é declaração do item, não prova. Exemplo fictício: 5 próprias + 8 do sistema + 3 conectores + 4 ferramentas = 20 itens; no refresh, +1 skill nova, −1 ferramenta removida e 1 descrição alterada mantêm o total em 20, com as três mudanças listadas.
