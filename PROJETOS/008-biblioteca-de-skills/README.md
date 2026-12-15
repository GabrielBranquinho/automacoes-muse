# 008 — Biblioteca de skills próprias

Coleção das skills próprias do agente, cada uma como arquivo Markdown autossuficiente que outra pessoa pode baixar, adaptar e usar na própria IA, com catálogo e regras de segurança para skills de terceiros.

- Categoria: Biblioteca
- Dificuldade: Média
- Status: Implementada (16 skills próprias publicadas como arquivos individuais baixáveis em `SKILLS/`)
- Atualizado em: 2026-12-15

## Evidência e estado real
16 skills próprias reais em uso: especificação, triagem de vagas, monitoramento de imóveis, vídeo dinâmico, Remotion, GSAP, motion design, design visual, marketing de conteúdo, engenharia reversa de vídeo, infográfico animado, conto narrado, n8n, agente de código alternativo, teste de página no Chrome e QA de vídeo. Skills de terceiros indicadas não foram instaladas quando a trava de segurança bloqueou; equivalentes próprios foram escritos.

## Como reproduzir
Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela fará a entrevista de adaptação e executará adaptado à sua realidade. [`WORKFLOW.md`](WORKFLOW.md) descreve o fluxo completo, [`PROMPT.md`](PROMPT.md) traz o prompt reproduzível e [`CONFIG.example.yaml`](CONFIG.example.yaml) as variáveis.

## Skills publicadas (16)
Catálogo completo com finalidade de cada uma em [`CATALOGO.md`](CATALOGO.md). Links diretos:

[Agente de código OpenCode](SKILLS/agente_codigo_opencode/SKILL.md) · [Agente de Especificação](SKILLS/agente_especificacao/SKILL.md) · [Automação com n8n](SKILLS/automacao_n8n/SKILL.md) · [Conto Narrado](SKILLS/conto_narrado/SKILL.md) · [Design Visual](SKILLS/design_visual/SKILL.md) · [Engenharia Reversa de Vídeo](SKILLS/engenharia_reversa_video/SKILL.md) · [Motion com GSAP](SKILLS/gsap_motion/SKILL.md) · [Infográfico Animado](SKILLS/infografico_animado/SKILL.md) · [Triagem de vagas](SKILLS/job_vacancy_triage/SKILL.md) · [Marketing de Conteúdo](SKILLS/marketing_conteudo/SKILL.md) · [Monitoramento de imóveis](SKILLS/monitoramento-imoveis/SKILL.md) · [Motion Design](SKILLS/motion_design/SKILL.md) · [Produzir Vídeo Dinâmico](SKILLS/produzir_video_dinamico/SKILL.md) · [Vídeo com Remotion](SKILLS/remotion_video/SKILL.md) · [Testar Página no Chrome](SKILLS/testar_pagina_chrome/SKILL.md) · [Video QA Gate](SKILLS/video_qa_gate/SKILL.md)

Cada arquivo é autossuficiente e sanitizado: frontmatter, quando usar/não usar, perguntas de adaptação, método real da skill e limites honestos, sem dado pessoal, caminho local ou regra privada do ambiente do autor.

## Legado
Sem pasta legada neste repositório; nasce direto em `PROJETOS/`. As skills vivas ficam no ambiente do agente; aqui entram as cópias publicadas sanitizadas, o catálogo e o padrão de escrita/adaptação.

## Limites
Baixar a skill não instala conector nem concede permissão; cada ambiente adapta pré-requisitos.
