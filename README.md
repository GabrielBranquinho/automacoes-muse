# Projetos Muse

Biblioteca pública de projetos reais construídos com um agente de IA, cada um em pasta própria com uma `SKILL.md` autossuficiente: baixe o arquivo, coloque na sua IA (Muse, Claude Code ou outra) e reproduza o projeto adaptado à sua realidade, sem buracos.

Repositório renomeado de `automacoes-muse` para `projetos-muse` em 15/12/2026; a URL antiga redireciona. Licença MIT.

## Projetos migrados (10 de 10 marcados)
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

## Skills baixáveis da biblioteca (16)
Cada skill própria publicada como arquivo individual sanitizado em `PROJETOS/008-biblioteca-de-skills/SKILLS/` (catálogo em [CATALOGO.md](PROJETOS/008-biblioteca-de-skills/CATALOGO.md)):

[Agente de código OpenCode](PROJETOS/008-biblioteca-de-skills/SKILLS/agente_codigo_opencode/SKILL.md) · [Agente de Especificação](PROJETOS/008-biblioteca-de-skills/SKILLS/agente_especificacao/SKILL.md) · [Automação com n8n](PROJETOS/008-biblioteca-de-skills/SKILLS/automacao_n8n/SKILL.md) · [Conto Narrado](PROJETOS/008-biblioteca-de-skills/SKILLS/conto_narrado/SKILL.md) · [Design Visual](PROJETOS/008-biblioteca-de-skills/SKILLS/design_visual/SKILL.md) · [Engenharia Reversa de Vídeo](PROJETOS/008-biblioteca-de-skills/SKILLS/engenharia_reversa_video/SKILL.md) · [Motion com GSAP](PROJETOS/008-biblioteca-de-skills/SKILLS/gsap_motion/SKILL.md) · [Infográfico Animado](PROJETOS/008-biblioteca-de-skills/SKILLS/infografico_animado/SKILL.md) · [Triagem de vagas](PROJETOS/008-biblioteca-de-skills/SKILLS/job_vacancy_triage/SKILL.md) · [Marketing de Conteúdo](PROJETOS/008-biblioteca-de-skills/SKILLS/marketing_conteudo/SKILL.md) · [Monitoramento de imóveis](PROJETOS/008-biblioteca-de-skills/SKILLS/monitoramento-imoveis/SKILL.md) · [Motion Design](PROJETOS/008-biblioteca-de-skills/SKILLS/motion_design/SKILL.md) · [Produzir Vídeo Dinâmico](PROJETOS/008-biblioteca-de-skills/SKILLS/produzir_video_dinamico/SKILL.md) · [Vídeo com Remotion](PROJETOS/008-biblioteca-de-skills/SKILLS/remotion_video/SKILL.md) · [Testar Página no Chrome](PROJETOS/008-biblioteca-de-skills/SKILLS/testar_pagina_chrome/SKILL.md) · [Video QA Gate](PROJETOS/008-biblioteca-de-skills/SKILLS/video_qa_gate/SKILL.md)

## Como usar: prompt pronto e skill completa

Cada projeto e cada skill da biblioteca tem um `PROMPT.md` ao lado do `SKILL.md`: baixe a skill, anexe ao seu agente de IA e cole a mensagem pronta, trocando os trechos entre colchetes pelos seus dados.

Quem quiser tudo de uma vez baixa [SKILL-COMPLETA/SKILL.md](SKILL-COMPLETA/SKILL.md), um único arquivo com as 26 skills do repositório, e usa o [prompt pronto](SKILL-COMPLETA/PROMPT.md) dizendo qual projeto executar primeiro.

## Migração em andamento
- Nenhum: os 10 projetos marcados foram migrados.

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
