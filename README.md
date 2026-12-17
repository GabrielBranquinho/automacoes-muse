# Projetos Muse

Biblioteca pública de 19 projetos reais de automação com agentes de IA, cada um em pasta própria com uma `SKILL.md` autossuficiente: baixe o arquivo, coloque na sua IA (Muse, Claude Code ou outra) e reproduza o projeto adaptado à sua realidade, sem buracos.

Repositório renomeado de `automacoes-muse` para `projetos-muse` em 15/12/2026; a URL antiga redireciona. Licença MIT.

## Comece por aqui

Três exemplos concretos do que há aqui dentro:

1. **[Triagem agêntica de vagas](PROJETOS/001-triagem-de-vagas/README.md)** — lê cada anúncio por completo em seis portais e decide candidatar ou não por portões binários (função alinhada, requisitos reais, piso salarial, local, desqualificadores), sem nota inventada e sem envio fingido quando há bloqueio.
2. **[Monitoramento de imóveis](PROJETOS/002-monitoramento-de-imoveis/README.md)** — acompanha aluguéis e vendas com teto rígido de custo total mensal, filtros de preço e proximidade conferidos, e relatório semanal só do que mudou.
3. **[Concursos públicos + superplano de estudos](PROJETOS/003-concursos-e-superplano/README.md)** — monitora concursos de nível médio, cruza edital com o perfil real e monta plano de estudos por subtema, com exercícios, gabarito e análise de como a banca cobra.

## Como usar em 3 passos

1. Escolha um projeto na tabela abaixo e baixe o `SKILL.md` dele.
2. Anexe o arquivo ao seu agente de IA — Muse, Claude Code ou outro; a skill é autossuficiente e não depende de um fornecedor específico.
3. Cole a mensagem do `PROMPT.md` ao lado da skill, trocando os trechos entre colchetes pelos seus dados e critérios.

Quem quiser tudo de uma vez pode baixar a [SKILL-COMPLETA](SKILL-COMPLETA/SKILL.md), um único arquivo com 35 skills (os 19 projetos + as 16 skills da biblioteca).


https://github.com/user-attachments/assets/7e55aa97-8b5b-47fd-84c7-6cf34d2e1443


## Apoie este repositório / Support this repository — código de convite do Muse: `59FREV`

Este repositório é mantido com o Muse, o agente pessoal de IA da Meta: cada projeto aqui foi construído, testado e documentado com ele, e os tokens são o combustível para continuar — novas automações, manutenção dos projetos e meu estudo. Se você for entrar no Muse, resgate meu código de convite nas Configurações **em até 48 horas após criar a conta**: você e eu ganhamos **1 bilhão de tokens** cada, nos termos da tela de convite, sem custo para você. É uma forma de apoiar este trabalho e ainda começar com saldo de sobra para construir o seu. Entre em https://muse.ai/join; no aplicativo, Configurações > Resgatar código de indicação; na web, Configurações > Geral > Uso > Resgatar código de convite. Código gratuito: nunca pague por um código de convite.

*This repository is maintained with Muse, Meta's personal AI agent: every project here was built, tested and documented with it, and tokens are the fuel to keep going — new automations, project maintenance and my studies. If you join Muse, redeem my invite code in Settings **within 48 hours of creating your account**: we both get **1 billion tokens**, under the terms on the invite screen, at no cost to you. It is a way to support this work and still start with plenty of balance to build your own. Join at https://muse.ai/join; in the app, Settings > Redeem referral code; on the web, Settings > General > Usage > Redeem invite code. The code is free: never pay for an invite code.*

## Projetos (19)
| # | Projeto | Categoria | Status | Skill |
|---|---|---|---|---|
| 001 | [Triagem agêntica de vagas](PROJETOS/001-triagem-de-vagas/README.md) | Automação agêntica | Implementada (em operação; critério binário vigente desde 13/12/2026) | [SKILL.md](PROJETOS/001-triagem-de-vagas/SKILL.md) |
| 002 | [Monitoramento de imóveis](PROJETOS/002-monitoramento-de-imoveis/README.md) | Monitoramento | Implementada (atualização semanal) | [SKILL.md](PROJETOS/002-monitoramento-de-imoveis/SKILL.md) |
| 003 | [Concursos públicos + superplano de estudos](PROJETOS/003-concursos-e-superplano/README.md) | Monitoramento + educação | Implementada (monitoramento e plano em uso; nenhuma inscrição feita pela automação) | [SKILL.md](PROJETOS/003-concursos-e-superplano/SKILL.md) |
| 004 | [Central de Monitoramento](PROJETOS/004-central-de-monitoramento/README.md) | Painel / observabilidade | Implementada (painel atualizado no menor intervalo das automações) | [SKILL.md](PROJETOS/004-central-de-monitoramento/SKILL.md) |
| 005 | [Marca de conteúdo sem aparecer na câmera](PROJETOS/005-industria-automatica/README.md) | Conteúdo / redes sociais | Implementada (publicação diária com aprovação; métricas iniciais pequenas, sem conclusão de formato) | [SKILL.md](PROJETOS/005-industria-automatica/SKILL.md) |
| 006 | [Inventário de skills, ferramentas e plugins](PROJETOS/006-inventario-de-skills/README.md) | Catálogo / gestão | Implementada (refresh diário) | [SKILL.md](PROJETOS/006-inventario-de-skills/SKILL.md) |
| 007 | [Sistema operacional do agente](PROJETOS/007-sistema-operacional-do-agente/README.md) | Governança / método | Implementada (em medição com revisão datada) | [SKILL.md](PROJETOS/007-sistema-operacional-do-agente/SKILL.md) |
| 008 | [Biblioteca de skills próprias](PROJETOS/008-biblioteca-de-skills/README.md) | Biblioteca | Implementada (16 skills próprias publicadas em arquivos individuais baixáveis) | [SKILL.md](PROJETOS/008-biblioteca-de-skills/SKILL.md) |
| 009 | [Organização dos salvos do Instagram](PROJETOS/009-salvos-do-instagram/README.md) | Organização / redes sociais | Implementada parcialmente (maioria classificada via API; restante exige navegador logado) | [SKILL.md](PROJETOS/009-salvos-do-instagram/SKILL.md) |
| 010 | [Currículos e perfis profissionais (template anonimizado)](PROJETOS/010-curriculos-e-perfis/README.md) | Carreira / método | Método implementado (documentos pessoais fora do repositório) | [SKILL.md](PROJETOS/010-curriculos-e-perfis/SKILL.md) |
| 011 | [Eficiência de token e validação](PROJETOS/011-eficiencia-de-token/README.md) | Método / economia de contexto | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/011-eficiencia-de-token/SKILL.md) |
| 012 | [Agente de Especificação](PROJETOS/012-agente-de-especificacao/README.md) | Governança / método | Publicado em 16/12/2026 (em medição) | [SKILL.md](PROJETOS/012-agente-de-especificacao/SKILL.md) |
| 013 | [Retenção de conhecimento](PROJETOS/013-retencao-de-conhecimento/README.md) | Aprendizagem / revisão espaçada | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/013-retencao-de-conhecimento/SKILL.md) |
| 014 | [Engenharia reversa de vídeo + QA gate](PROJETOS/014-engenharia-reversa-de-video-e-qa/README.md) | Conteúdo / vídeo | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/014-engenharia-reversa-de-video-e-qa/SKILL.md) |
| 015 | [Organização de conversas por frente](PROJETOS/015-organizacao-de-conversas/README.md) | Organização / método | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/015-organizacao-de-conversas/SKILL.md) |
| 016 | [Academia de Desenvolvimento](PROJETOS/016-academia-de-desenvolvimento/README.md) | Educação / curadoria | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/016-academia-de-desenvolvimento/SKILL.md) |
| 017 | [Ferramentas complementares](PROJETOS/017-ferramentas-complementares/README.md) | Biblioteca / ferramentas | Publicado em 16/12/2026 | [SKILL.md](PROJETOS/017-ferramentas-complementares/SKILL.md) |
| 018 | [Checklist por projeto grande](PROJETOS/018-checklist-por-projeto/README.md) | Produtividade / método | Publicado em 17/12/2026 | [SKILL.md](PROJETOS/018-checklist-por-projeto/SKILL.md) |
| 019 | [Vigia de estado — o vidro no vértice do L](PROJETOS/019-vigia-de-estado/README.md) | Produtividade / método | Publicado em 17/12/2026 | [SKILL.md](PROJETOS/019-vigia-de-estado/SKILL.md) |

## Skills baixáveis da biblioteca (16)
Cada skill própria publicada como arquivo individual sanitizado em `PROJETOS/008-biblioteca-de-skills/SKILLS/` (catálogo em [CATALOGO.md](PROJETOS/008-biblioteca-de-skills/CATALOGO.md)):

[Agente de código OpenCode](PROJETOS/008-biblioteca-de-skills/SKILLS/agente_codigo_opencode/SKILL.md) · [Agente de Especificação](PROJETOS/008-biblioteca-de-skills/SKILLS/agente_especificacao/SKILL.md) · [Automação com n8n](PROJETOS/008-biblioteca-de-skills/SKILLS/automacao_n8n/SKILL.md) · [Conto Narrado](PROJETOS/008-biblioteca-de-skills/SKILLS/conto_narrado/SKILL.md) · [Design Visual](PROJETOS/008-biblioteca-de-skills/SKILLS/design_visual/SKILL.md) · [Engenharia Reversa de Vídeo](PROJETOS/008-biblioteca-de-skills/SKILLS/engenharia_reversa_video/SKILL.md) · [Motion com GSAP](PROJETOS/008-biblioteca-de-skills/SKILLS/gsap_motion/SKILL.md) · [Infográfico Animado](PROJETOS/008-biblioteca-de-skills/SKILLS/infografico_animado/SKILL.md) · [Triagem de vagas](PROJETOS/008-biblioteca-de-skills/SKILLS/job_vacancy_triage/SKILL.md) · [Marketing de Conteúdo](PROJETOS/008-biblioteca-de-skills/SKILLS/marketing_conteudo/SKILL.md) · [Monitoramento de imóveis](PROJETOS/008-biblioteca-de-skills/SKILLS/monitoramento-imoveis/SKILL.md) · [Motion Design](PROJETOS/008-biblioteca-de-skills/SKILLS/motion_design/SKILL.md) · [Produzir Vídeo Dinâmico](PROJETOS/008-biblioteca-de-skills/SKILLS/produzir_video_dinamico/SKILL.md) · [Vídeo com Remotion](PROJETOS/008-biblioteca-de-skills/SKILLS/remotion_video/SKILL.md) · [Testar Página no Chrome](PROJETOS/008-biblioteca-de-skills/SKILLS/testar_pagina_chrome/SKILL.md) · [Video QA Gate](PROJETOS/008-biblioteca-de-skills/SKILLS/video_qa_gate/SKILL.md)

## Como usar: prompt pronto e skill completa

Cada projeto e cada skill da biblioteca tem um `PROMPT.md` ao lado do `SKILL.md`: baixe a skill, anexe ao seu agente de IA e cole a mensagem pronta, trocando os trechos entre colchetes pelos seus dados.

Quem quiser tudo de uma vez baixa [SKILL-COMPLETA/SKILL.md](SKILL-COMPLETA/SKILL.md), um único arquivo com 35 skills (os 19 projetos + as 16 da biblioteca), e usa o [prompt pronto](SKILL-COMPLETA/PROMPT.md) dizendo qual projeto executar primeiro.

## Migração em andamento
- Nenhum: os 10 projetos marcados originalmente foram migrados e, em 16/12/2026, entraram os projetos 011–017 e, em 17/12/2026, os projetos 018 e 019, totalizando 19 projetos em `PROJETOS/`.

## Estrutura
- `PROJETOS/NNN-nome/` — cada projeto com `SKILL.md`, README, workflow, prompt, configuração de exemplo, templates, checklists, análise, testes, limitações e privacidade.
- `AUTOMAÇÕES/` — legado das Automações 001 e 002: registro histórico, dados e código executável com testes. Não é apagado na migração.
- `CATÁLOGO.md`, `ÍNDICE.md`, `DASHBOARD.md`, `CHANGELOG.md` — catálogo, navegação, painel e histórico.
- `CERTIFICADOS/` — projeto reproduzível de organização de certificados e cursos ao longo do tempo, sem dados pessoais.
- `CONECTORES/`, `GUIAS/`, `MODELOS/`, `PADRÕES/` — documentação de apoio.

## Regras
- Nada de dado pessoal desnecessário, credencial ou documento neste repositório público.
- Nenhum resultado, métrica ou teste é afirmado sem evidência; limite é declarado.
- Quem faz não verifica: cada projeto migrado fecha com verificação independente por leitura de volta.
- "PARAR TUDO" suspende execuções e agendamentos do responsável.

## Verificar em 5 minutos (legado executável)
```bash
python3 "AUTOMAÇÕES/AUTOMACAO_001/scripts/pontuacao.py" --check
python3 "AUTOMAÇÕES/AUTOMACAO_001/scripts/gerar_dashboard.py" --check
python3 "AUTOMAÇÕES/AUTOMACAO_002/scripts/validar_imoveis.py" --check
python3 -m unittest discover -s "AUTOMAÇÕES/AUTOMACAO_001/scripts" -p "test_*.py" -v
python3 scripts/validar_projetos.py --check
```
