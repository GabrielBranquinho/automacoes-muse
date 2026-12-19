# Catálogo — Projetos Muse

Este catálogo existe para escolher: 24 projetos ativos em `PROJETOS/` (001–025, com o 006 como pasta-ponte para o 008), mais as 16 entradas da biblioteca 008 (3 integrais + 13 pontes), cada um com categoria, dificuldade e status registrado. Quem já sabe o que quer usa o [ÍNDICE.md](ÍNDICE.md) para o caminho exato; quem ainda está decidindo compara aqui.

## Como escolher

1. Comece pelo problema, não pela ferramenta: triagem e monitoramento (001–004), conteúdo e vídeo (005, 014, 025), organização e memória (009, 013, 015; o inventário do antigo 006 mora no 008), governança e método do agente (007, 011, 012, 018, 019, 020, 021, 022, 023, 024), carreira e estudo (003, 010, 016) e bibliotecas de skills (008, 017).
2. Olhe a dificuldade como custo de adoção, não como nota de qualidade: "alta" costuma significar ação externa em seu nome, prazo oficial, produção com aprovação ou regra que vale para todas as outras tarefas. A dificuldade de cada linha vem do README do próprio projeto.
3. Abra o README do projeto escolhido e confira o exemplo preenchido e os limites antes de baixar a skill: é lá que está o que o método não promete.
4. Baixe o `SKILL.md`, anexe ao seu agente e cole o `PROMPT.md` ao lado trocando os placeholders `<...>` pelos seus dados. A entrevista de adaptação da skill vem antes de qualquer execução.

Exemplo de escolha preenchido (fictício): uma pessoa com três automações rodando e medo de falha silenciosa compara 004 (painel de observabilidade, dificuldade média) com 007 (governança do agente, dificuldade alta). O problema dela é enxergar estado, não criar regra nova, então ela escolhe o 004 primeiro e deixa o 007 para quando o painel mostrar onde a regra faz falta. Escolher pelo problema evita adotar governança pesada para resolver falta de visibilidade.

Limites do catálogo: status é o estado registrado nas vitrines, com data onde ela importa — não é telemetria ao vivo nem promessa de resultado para quem reproduzir. Dificuldade é estimativa de adoção de quem documentou, não medida. E projeto fora da tabela não existe neste repositório: candidato futuro só entra aqui depois de publicado em `PROJETOS/`, com as contagens atualizadas no mesmo ciclo.

## Projetos

| # | Projeto | Categoria | Dificuldade | Status | Documentação |
|---|---|---|---|---|---|
| 001 | Triagem agêntica de vagas | Automação agêntica | Alta | Implementada (em operação; critério binário vigente desde 13/12/2026) | [PROJETOS/001-triagem-de-vagas/](PROJETOS/001-triagem-de-vagas/README.md) |
| 002 | Monitoramento de imóveis para alugar e comprar | Monitoramento | Média | Implementada (atualização semanal) | [PROJETOS/002-monitoramento-de-imoveis/](PROJETOS/002-monitoramento-de-imoveis/README.md) |
| 003 | Concursos públicos e plano de estudos para a prova | Monitoramento + educação | Alta | Implementada (monitoramento e plano em uso; nenhuma inscrição feita pela automação) | [PROJETOS/003-concursos-e-superplano/](PROJETOS/003-concursos-e-superplano/README.md) |
| 004 | Central de Monitoramento | Painel / observabilidade | Média | Implementada (painel atualizado no menor intervalo das automações) | [PROJETOS/004-central-de-monitoramento/](PROJETOS/004-central-de-monitoramento/README.md) |
| 005 | Instagram, YouTube e TikTok automático — marca de conteúdo sem aparecer na câmera | Conteúdo / redes sociais | Alta | Implementada (publicação cruzada em Instagram, YouTube Shorts e TikTok com um pacote exato aprovado; métricas iniciais pequenas, sem conclusão de formato) | [PROJETOS/005-industria-automatica/](PROJETOS/005-industria-automatica/README.md) |
| 006 | Inventário de skills, ferramentas e plugins | Catálogo / gestão | Média | Pasta-ponte desde 18/12/2026 (fundida ao 008) | [PROJETOS/006-inventario-de-skills/](PROJETOS/006-inventario-de-skills/README.md) |
| 007 | Coordenação do agente de IA — portão, risco, sequência e verificação | Governança / método | Alta | Implementada (em medição com revisão datada) | [PROJETOS/007-sistema-operacional-do-agente/](PROJETOS/007-sistema-operacional-do-agente/README.md) |
| 008 | Biblioteca e inventário de skills, ferramentas e plugins | Biblioteca | Média | Implementada (3 skills integrais + 13 pontes para a fonte única; inventário absorvido do 006) | [PROJETOS/008-biblioteca-de-skills/](PROJETOS/008-biblioteca-de-skills/README.md) |
| 009 | Organização dos posts salvos do Instagram em coleções | Organização / redes sociais | Média | Implementada parcialmente (maioria classificada via API; restante exige navegador logado) | [PROJETOS/009-salvos-do-instagram/](PROJETOS/009-salvos-do-instagram/README.md) |
| 010 | Currículos e perfis profissionais coerentes com a realidade | Carreira / método | Média | Método implementado (documentos pessoais fora do repositório) | [PROJETOS/010-curriculos-e-perfis/](PROJETOS/010-curriculos-e-perfis/README.md) |
| 011 | Eficiência de token e validação | Método / medição | Média | Publicado em 16/12/2026 | [PROJETOS/011-eficiencia-de-token/](PROJETOS/011-eficiencia-de-token/README.md) |
| 012 | Agente de Especificação — portão antes de executar tarefa com IA | Governança / método | Média | Publicado em 16/12/2026 (em medição) | [PROJETOS/012-agente-de-especificacao/](PROJETOS/012-agente-de-especificacao/README.md) |
| 013 | Retenção de conhecimento | Aprendizagem / memória | Média | Publicado em 16/12/2026 | [PROJETOS/013-retencao-de-conhecimento/](PROJETOS/013-retencao-de-conhecimento/README.md) |
| 014 | Engenharia reversa de vídeo e controle de qualidade de vídeos curtos | Vídeo / qualidade | Alta | Publicado em 16/12/2026 | [PROJETOS/014-engenharia-reversa-de-video-e-qa/](PROJETOS/014-engenharia-reversa-de-video-e-qa/README.md) |
| 015 | Organização de conversas por frente | Organização / método | Média | Publicado em 16/12/2026 | [PROJETOS/015-organizacao-de-conversas/](PROJETOS/015-organizacao-de-conversas/README.md) |
| 016 | Universidade Digital — curadoria de cursos gratuitos online | Curadoria / educação | Média | Publicado em 16/12/2026 | [PROJETOS/016-academia-de-desenvolvimento/](PROJETOS/016-academia-de-desenvolvimento/README.md) |
| 017 | Ferramentas complementares de produção e automação — skills avulsas reunidas num projeto só | Agregador / roteamento | Média | Publicado em 16/12/2026 | [PROJETOS/017-ferramentas-complementares/](PROJETOS/017-ferramentas-complementares/README.md) |
| 018 | Organização de projetos grandes com checklist autorizado pelo dono | Gestão de projeto / método | Média | Publicado em 17/12/2026 | [PROJETOS/018-checklist-por-projeto/](PROJETOS/018-checklist-por-projeto/README.md) |
| 019 | Vigia de estado — o vidro no vértice do L | Automação local / observabilidade | Alta | Publicado em 17/12/2026 | [PROJETOS/019-vigia-de-estado/](PROJETOS/019-vigia-de-estado/README.md) |
| 020 | Script na frente, agente supervisiona | Governança / método | Média | Publicado em 18/12/2026 | [PROJETOS/020-script-na-frente-agente-supervisiona/](PROJETOS/020-script-na-frente-agente-supervisiona/README.md) |
| 021 | Sobrecarga de coordenação: escada de correção | Governança / método | Média | Publicado em 18/12/2026 | [PROJETOS/021-sobrecarga-de-coordenacao/](PROJETOS/021-sobrecarga-de-coordenacao/README.md) |
| 022 | Protocolo de verificação e estado externo | Governança / método | Média | Publicado em 18/12/2026 | [PROJETOS/022-protocolo-de-verificacao/](PROJETOS/022-protocolo-de-verificacao/README.md) |
| 023 | Superfície nova entra sozinha e auditoria letra por letra | Governança / método | Alta | Publicado em 18/12/2026 | [PROJETOS/023-superficie-nova-e-auditoria/](PROJETOS/023-superficie-nova-e-auditoria/README.md) |
| 024 | Auditoria de qualidade de repositório por lotes — padrão perfeito | Governança / método | Alta | Publicado em 18/12/2026 | [PROJETOS/024-auditoria-padrao-perfeito/](PROJETOS/024-auditoria-padrao-perfeito/README.md) |
| 025 | Estilo do dono: skill genérica sanitizada | Conteúdo / método | Alta | Publicado em 18/12/2026 | [PROJETOS/025-estilo-do-dono/](PROJETOS/025-estilo-do-dono/README.md) |

## Skills baixáveis (projeto 008)
As 16 entradas da biblioteca (3 integrais + 13 pontes para a fonte única) (catálogo detalhado em [PROJETOS/008-biblioteca-de-skills/CATALOGO.md](PROJETOS/008-biblioteca-de-skills/CATALOGO.md)):

[Agente de código OpenCode](PROJETOS/008-biblioteca-de-skills/SKILLS/agente_codigo_opencode/SKILL.md) · [Agente de Especificação](PROJETOS/008-biblioteca-de-skills/SKILLS/agente_especificacao/SKILL.md) · [Automação com n8n](PROJETOS/008-biblioteca-de-skills/SKILLS/automacao_n8n/SKILL.md) · [Conto Narrado](PROJETOS/008-biblioteca-de-skills/SKILLS/conto_narrado/SKILL.md) · [Design Visual](PROJETOS/008-biblioteca-de-skills/SKILLS/design_visual/SKILL.md) · [Engenharia Reversa de Vídeo](PROJETOS/008-biblioteca-de-skills/SKILLS/engenharia_reversa_video/SKILL.md) · [Motion com GSAP](PROJETOS/008-biblioteca-de-skills/SKILLS/gsap_motion/SKILL.md) · [Infográfico Animado](PROJETOS/008-biblioteca-de-skills/SKILLS/infografico_animado/SKILL.md) · [Triagem de vagas](PROJETOS/008-biblioteca-de-skills/SKILLS/job_vacancy_triage/SKILL.md) · [Marketing de Conteúdo](PROJETOS/008-biblioteca-de-skills/SKILLS/marketing_conteudo/SKILL.md) · [Monitoramento de imóveis para alugar e comprar](PROJETOS/008-biblioteca-de-skills/SKILLS/monitoramento-imoveis/SKILL.md) · [Motion Design](PROJETOS/008-biblioteca-de-skills/SKILLS/motion_design/SKILL.md) · [Produzir Vídeo Dinâmico](PROJETOS/008-biblioteca-de-skills/SKILLS/produzir_video_dinamico/SKILL.md) · [Vídeo com Remotion](PROJETOS/008-biblioteca-de-skills/SKILLS/remotion_video/SKILL.md) · [Testar Página no Chrome](PROJETOS/008-biblioteca-de-skills/SKILLS/testar_pagina_chrome/SKILL.md) · [Video QA Gate](PROJETOS/008-biblioteca-de-skills/SKILLS/video_qa_gate/SKILL.md)

## Código executável dos projetos 001 e 002
O código das duas primeiras automações vive sanitizado dentro dos projetos numerados, com testes, exemplo fictício e medição real apenas agregada e datada: [scripts do projeto 001](PROJETOS/001-triagem-de-vagas/scripts/README.md) (pontuação, dedup, dashboard e gráficos) e [scripts do projeto 002](PROJETOS/002-monitoramento-de-imoveis/scripts/README.md) (validador de contagens, custo total, preço e link).

Nota de correção: descrições antigas da Automação 001 citavam corte de nota 80+ e fonte única; o critério vigente desde 13/12/2026 é o binário descrito em [PROJETOS/001-triagem-de-vagas/](PROJETOS/001-triagem-de-vagas/README.md), com fontes em sequência — portais e, quando houver, empresa/comunidade de talentos cadastrada com alertas por e-mail e site externo de carreiras, mesmo processo e mesmos portões — e nota apenas como prioridade interna.

Status permitidos: Planejada, Desenvolvida, Implementada, Testada, Validada, Experimental, Indisponível, Descontinuada. Validada só após teste aprovado e confirmação do responsável. Na prática das linhas acima, "Implementada" descreve o método em uso por quem opera e "Publicado em" registra a data em que o projeto entrou no repositório; nenhum dos dois promete o mesmo resultado para quem reproduzir, porque conta, conector e critério são de cada um.
