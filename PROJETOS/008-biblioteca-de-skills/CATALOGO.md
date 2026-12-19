# Catálogo — Biblioteca e inventário de skills, ferramentas e plugins

## Para que serve, em linguagem simples

Este é o **índice único da biblioteca e do inventário**: as 16 entradas em [`SKILLS/`](SKILLS/) — **3 skills integrais** publicadas aqui como arquivos autossuficientes baixáveis e **13 pontes curtas** que apontam para a fonte única de cada método — e o método de inventário de skills, ferramentas e plugins absorvido do antigo projeto 006 em 18/12/2026. Skill integral: baixe o `SKILL.md`, coloque na sua IA e ela fará as perguntas de adaptação antes de executar, com entrevista, configuração por placeholders, passo a passo, portões de aprovação, exemplo preenchido fictício, limites e privacidade. Ponte: o arquivo só redireciona, porque o método mora num projeto próprio ou no agregador 017 e duas cópias integrais divergiriam com o tempo. Nenhum arquivo contém dado pessoal, caminho local ou credencial do autor; "genérico" aqui significa adaptável para qualquer pessoa, nunca raso. Baixar a skill não instala conector nem concede permissão no seu ambiente.

## Inventário (absorvido do antigo projeto 006 em 18/12/2026)

O inventário lista o que está disponível ao agente — skills próprias, skills do sistema, conectores e ferramentas/plugins instalados — com nome, descrição copiada do item, **origem**, caminho ou identificador público, data e **permissão de edição** (próprio editável, sistema somente leitura, cópia editável quando criada). O **refresh periódico com diferença** avisa só o que entrou, saiu ou mudou, com o total batendo com a soma das origens; **item removido é marcado ou sai, nunca fica fantasma**; e **listar não autoriza** instalar skill de terceiros, conceder credencial ou ampliar permissão — isso é decisão separada, com inspeção. O método completo está na [`SKILL.md`](SKILL.md) desta pasta.

## Como escolher

- **Quer controlar como o agente trabalha** (especificação, triagem, monitoramento, QA): Agente de Especificação (ponte para o 012), Triagem de vagas (ponte para o 001), Monitoramento de imóveis (ponte para o 002) ou Video QA Gate (ponte para o 014).
- **Quer produzir conteúdo** (vídeo, conto, design, marketing): Marketing de Conteúdo e Produzir Vídeo Dinâmico são integrais aqui; Engenharia Reversa de Vídeo e Video QA Gate apontam para o 014; Conto Narrado, Design Visual, Motion Design, Motion com GSAP, Infográfico Animado e Vídeo com Remotion apontam para o agregador 017.
- **Quer automatizar ou testar**: Agente de código OpenCode é integral aqui; Automação com n8n e Testar Página no Chrome apontam para o 017.

Se duas entradas parecem servir, leia o "quando usar / quando não usar" da fonte única: a fronteira está escrita no método, não neste índice.

## Skills integrais nesta biblioteca (3)

| Skill | Finalidade | Arquivo |
|---|---|---|
| Agente de código OpenCode | Usar o OpenCode como agente de código alternativo isolado, sob orquestração. | [SKILLS/agente_codigo_opencode/SKILL.md](SKILLS/agente_codigo_opencode/SKILL.md) |
| Marketing de Conteúdo | Roteiros e ganchos com promessa cumprida e CTA único. | [SKILLS/marketing_conteudo/SKILL.md](SKILLS/marketing_conteudo/SKILL.md) |
| Produzir Vídeo Dinâmico | Vídeo curto sem aparecer na câmera, cortes e legendas curtas. | [SKILLS/produzir_video_dinamico/SKILL.md](SKILLS/produzir_video_dinamico/SKILL.md) |

As integrais mantêm `PROMPT.md` ao lado, no mesmo padrão: como usar, tabela de placeholders, prompt copiável fiel à skill, exemplo integral fictício, limites, critério de pronto e privacidade.

## Pontes para a fonte única (13, desde 18/12/2026)

Motivo comum: o método já tinha fonte única em projeto próprio ou no agregador 017; a cópia integral aqui duplicava o texto e podia divergir. Regras exclusivas da cópia foram incorporadas ao destino antes de pontear, e o `PROMPT.md` duplicado foi removido na mesma data.

| Ponte | Fonte única (destino) | Motivo |
|---|---|---|
| [Agente de Especificação](SKILLS/agente_especificacao/SKILL.md) | [Projeto 012](../../012-agente-de-especificacao/SKILL.md) | método virou projeto próprio com pasta completa |
| [Automação com n8n](SKILLS/automacao_n8n/SKILL.md) | [Agregador 017](../../017-ferramentas-complementares/skills/automacao-n8n/SKILL.md) | skill individual carregada pela roteadora do 017 |
| [Conto Narrado](SKILLS/conto_narrado/SKILL.md) | [Agregador 017](../../017-ferramentas-complementares/skills/conto-narrado/SKILL.md) | skill individual carregada pela roteadora do 017 |
| [Design Visual](SKILLS/design_visual/SKILL.md) | [Agregador 017](../../017-ferramentas-complementares/skills/design-visual/SKILL.md) | skill individual carregada pela roteadora do 017 |
| [Engenharia Reversa de Vídeo](SKILLS/engenharia_reversa_video/SKILL.md) | [Projeto 014](../../014-engenharia-reversa-de-video-e-qa/SKILL.md) | método virou projeto próprio com o QA de vídeos curtos |
| [Motion com GSAP](SKILLS/gsap_motion/SKILL.md) | [Agregador 017](../../017-ferramentas-complementares/skills/gsap-motion/SKILL.md) | skill individual carregada pela roteadora do 017 |
| [Infográfico Animado](SKILLS/infografico_animado/SKILL.md) | [Agregador 017](../../017-ferramentas-complementares/skills/infografico-animado/SKILL.md) | skill individual carregada pela roteadora do 017 |
| [Triagem de vagas](SKILLS/job_vacancy_triage/SKILL.md) | [Projeto 001](../../001-triagem-de-vagas/SKILL.md) (produto auto-apply-jobs-agent) | método é o projeto 001; cópia duplicava a fonte |
| [Monitoramento de imóveis](SKILLS/monitoramento-imoveis/SKILL.md) | [Projeto 002](../../002-monitoramento-de-imoveis/SKILL.md) | método é o projeto 002 com pasta completa |
| [Motion Design](SKILLS/motion_design/SKILL.md) | [Agregador 017](../../017-ferramentas-complementares/skills/motion-design/SKILL.md) | skill individual carregada pela roteadora do 017 |
| [Vídeo com Remotion](SKILLS/remotion_video/SKILL.md) | [Agregador 017](../../017-ferramentas-complementares/skills/remotion-video/SKILL.md) | skill individual carregada pela roteadora do 017 |
| [Testar Página no Chrome](SKILLS/testar_pagina_chrome/SKILL.md) | [Agregador 017](../../017-ferramentas-complementares/skills/testar-pagina-chrome/SKILL.md) | skill individual carregada pela roteadora do 017 |
| [Video QA Gate](SKILLS/video_qa_gate/SKILL.md) | [Projeto 014](../../014-engenharia-reversa-de-video-e-qa/SKILL.md) | QA de vídeo mora no projeto 014 |

## Conjunto de redes sociais (fronteiras)

Marketing de conteúdo e produção de vídeo formam um conjunto só, sem sobreposição: **Marketing de Conteúdo** (integral aqui) decide roteiro, gancho e CTA; **Produzir Vídeo Dinâmico** (integral aqui) produz o vídeo curto sem aparecer na câmera; o **[projeto 005](../../005-industria-automatica/README.md)** opera a marca e a publicação cruzada em Instagram, YouTube e TikTok; o **[projeto 009](../../009-salvos-do-instagram/README.md)** organiza os posts salvos do Instagram em coleções (consumo e referência, não publicação); o **[projeto 014](../../014-engenharia-reversa-de-video-e-qa/README.md)** analisa vídeo de referência e faz o controle de qualidade antes da entrega; o **[projeto 017](../../017-ferramentas-complementares/README.md)** reúne as ferramentas complementares de produção (motion, infográfico, conto, design, Remotion, GSAP); e o **[projeto 025](../../025-estilo-do-dono/README.md)** cuida do estilo de escrita do dono nos textos que saem em nome dele. Cada um dono do seu método; o conjunto se usa em cadeia, um arquivo por vez.

## Exemplo de uso (fictício)

Uma pessoa fictícia quer produzir vídeos curtos de confeitaria sem aparecer na câmera. Ela baixa [Produzir Vídeo Dinâmico](SKILLS/produzir_video_dinamico/SKILL.md), coloca o arquivo na IA dela e pede para executar: entrevista de adaptação, produção pelo passo a passo, QA antes da entrega e publicação só após aprovação do pacote exato. Se o vídeo precisar de gráfico explicativo, o catálogo a manda pela ponte do Infográfico Animado até a fonte única no agregador 017 — um arquivo por vez, entrevista antes de executar, nenhum dado do autor original presumido.

## Limites deste catálogo

- **Catálogo é índice, não garantia.** Ele diz o que existe e para que serve; o método, os portões e os limites moram na fonte única, que deve ser lida antes de executar.
- **Baixar não instala.** Conector, ferramenta externa e permissão são pré-requisitos do seu ambiente, declarados em cada skill com alternativa quando possível.
- **Cópia baixada envelhece.** Mudanças são registradas com data; se a sua cópia é antiga, confira este catálogo antes de confiar nela. Skill nova, alterada ou aposentada entra neste catálogo no mesmo ciclo em que muda, com a contagem conferida contra as pastas — catálogo divergindo da pasta é defeito, não detalhe.
