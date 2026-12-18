# Catálogo de skills — Biblioteca de skills próprias

## Para que serve, em linguagem simples

Este é o **índice único da biblioteca**: as 16 skills próprias publicadas como arquivos individuais baixáveis e sanitizados. Baixe o `SKILL.md` da skill que você quer, coloque na sua IA e ela fará as perguntas de adaptação antes de executar. **12 das 16 skills já estão no padrão completo**: arquivo autossuficiente, com entrevista de adaptação, configuração por placeholders, passo a passo, portões de aprovação, exemplo preenchido fictício, limites e privacidade. **As outras 4 ainda não estão nesse padrão completo — pendência declarada, não promessa:** Agente de Especificação (`agente_especificacao`), Triagem de vagas (`job_vacancy_triage`), Video QA Gate (`video_qa_gate`) e Monitoramento de imóveis (`monitoramento-imoveis`) ainda não têm exemplo preenchido fictício nem bloco de configuração por placeholders; além disso, Agente de Especificação, Triagem de vagas e Video QA Gate ainda não têm seção de privacidade — Monitoramento de imóveis já tem a seção de privacidade, mas continua sem exemplo preenchido e sem bloco de configuração. Quem baixar uma dessas 4 encontra o método, as perguntas de adaptação e os limites dela, mas não deve esperar ainda o exemplo preenchido nem um bloco de configuração por placeholders onde registrar as respostas dentro do arquivo; a elevação das 4 ao padrão completo segue pendente. Nenhum arquivo contém dado pessoal, caminho local ou credencial do autor; "genérico" aqui significa adaptável para qualquer pessoa, nunca raso.

Ao lado de cada skill há também um `PROMPT.md` na mesma pasta: o texto pronto para copiar e colar na sua IA pedindo a execução daquela skill. Baixar a skill não instala conector nem concede permissão no seu ambiente — pré-requisitos e alternativas sem conector estão declarados dentro de cada arquivo.

## Como escolher

- **Quer controlar como o agente trabalha** (especificação, triagem, monitoramento, QA): comece por Agente de Especificação, Triagem de vagas, Monitoramento de imóveis ou Video QA Gate.
- **Quer produzir conteúdo** (vídeo, conto, design, marketing): Produzir Vídeo Dinâmico, Engenharia Reversa de Vídeo, Conto Narrado, Design Visual, Marketing de Conteúdo, Motion Design, Motion com GSAP, Infográfico Animado e Vídeo com Remotion cobrem a cadeia do roteiro ao render conferido.
- **Quer automatizar ou testar**: Automação com n8n para fluxo que roda sozinho, Agente de código OpenCode como executor alternativo isolado e Testar Página no Chrome para inspeção técnica de página.

Se duas skills parecem servir, leia o "quando usar / quando não usar" de cada uma: a fronteira entre elas está escrita no próprio arquivo, não neste índice.

## As 16 skills

| Skill | Finalidade | Arquivo |
|---|---|---|
| Agente de código OpenCode | Usar o OpenCode como agente de código alternativo isolado, sob orquestração. | [SKILLS/agente_codigo_opencode/SKILL.md](SKILLS/agente_codigo_opencode/SKILL.md) |
| Agente de Especificação | Portão de especificação com ficha de 6 campos, travas e risco por níveis. | [SKILLS/agente_especificacao/SKILL.md](SKILLS/agente_especificacao/SKILL.md) |
| Automação com n8n | Fluxos locais com n8n, isolados, para o que precisa rodar sozinho. | [SKILLS/automacao_n8n/SKILL.md](SKILLS/automacao_n8n/SKILL.md) |
| Conto Narrado | Conto de mundo com uma regra, edição ancorada palavra a palavra. | [SKILLS/conto_narrado/SKILL.md](SKILLS/conto_narrado/SKILL.md) |
| Design Visual | Peças visuais limpas e técnicas, uma mensagem por peça. | [SKILLS/design_visual/SKILL.md](SKILLS/design_visual/SKILL.md) |
| Engenharia Reversa de Vídeo | Análise mensurável de vídeo de referência e regras de edição. | [SKILLS/engenharia_reversa_video/SKILL.md](SKILLS/engenharia_reversa_video/SKILL.md) |
| Motion com GSAP | Animação curta e legível com GSAP local e conferência de frames. | [SKILLS/gsap_motion/SKILL.md](SKILLS/gsap_motion/SKILL.md) |
| Infográfico Animado | Vídeo vertical explicativo com gráfico do mecanismo em 4 batidas. | [SKILLS/infografico_animado/SKILL.md](SKILLS/infografico_animado/SKILL.md) |
| Triagem de vagas | Candidatura por portões binários após leitura completa do anúncio. | [SKILLS/job_vacancy_triage/SKILL.md](SKILLS/job_vacancy_triage/SKILL.md) |
| Marketing de Conteúdo | Roteiros e ganchos com promessa cumprida e CTA único. | [SKILLS/marketing_conteudo/SKILL.md](SKILLS/marketing_conteudo/SKILL.md) |
| Monitoramento de imóveis | Aluguel com teto de custo total verificado e compra por categoria. | [SKILLS/monitoramento-imoveis/SKILL.md](SKILLS/monitoramento-imoveis/SKILL.md) |
| Motion Design | Direção de motion com storyboard, folha de estilo e grade fixa. | [SKILLS/motion_design/SKILL.md](SKILLS/motion_design/SKILL.md) |
| Produzir Vídeo Dinâmico | Vídeo curto sem aparecer na câmera, cortes e legendas curtas. | [SKILLS/produzir_video_dinamico/SKILL.md](SKILLS/produzir_video_dinamico/SKILL.md) |
| Vídeo com Remotion | Vídeo programático vertical reproduzível com verificação de render. | [SKILLS/remotion_video/SKILL.md](SKILLS/remotion_video/SKILL.md) |
| Testar Página no Chrome | Inspeção técnica com Chrome DevTools MCP isolado e headless. | [SKILLS/testar_pagina_chrome/SKILL.md](SKILLS/testar_pagina_chrome/SKILL.md) |
| Video QA Gate | Portão de qualidade de vídeo antes da entrega e da publicação. | [SKILLS/video_qa_gate/SKILL.md](SKILLS/video_qa_gate/SKILL.md) |

Status de todas: em uso no ambiente do autor; a versão publicada é a cópia sanitizada e generalizada, sem as regras privadas do ambiente original. Skill nova, alterada ou aposentada entra neste catálogo no mesmo ciclo em que muda, com a contagem conferida contra as pastas — catálogo divergindo da pasta é defeito, não detalhe.

## Exemplo de uso (fictício)

Uma pessoa fictícia quer produzir vídeos curtos de confeitaria sem aparecer na câmera. Ela baixa [Produzir Vídeo Dinâmico](SKILLS/produzir_video_dinamico/SKILL.md), coloca o arquivo na IA dela e pede para executar. A IA faz a entrevista de adaptação (tema, formato, ferramentas, quem aprova o pacote exato), registra as respostas na configuração de placeholders do próprio arquivo e só então produz o primeiro vídeo seguindo o passo a passo, com QA antes da entrega e publicação só após aprovação do pacote exato. Se o vídeo precisar de gráfico explicativo, ela baixa também o Infográfico Animado e repete o mesmo ritual: um arquivo por vez, entrevista antes de executar, nenhum dado do autor original presumido.

## Limites deste catálogo

- **Catálogo é índice, não garantia.** Ele diz o que existe e para que serve; o método, os portões e os limites de cada skill moram no arquivo dela, que deve ser lido antes de executar.
- **Baixar não instala.** Conector, ferramenta externa e permissão são pré-requisitos do seu ambiente, declarados em cada skill com alternativa quando possível.
- **Cópia baixada envelhece.** Mudanças são registradas com data no projeto; se a sua cópia é antiga, confira este catálogo antes de confiar nela.
