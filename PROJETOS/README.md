# Projetos — Projetos Muse

Cada projeto fica em `PROJETOS/NNN-nome/`, com `SKILL.md` autossuficiente, README, workflow, prompt, configuração de exemplo, templates, checklists, análise, testes, limitações e privacidade. Total: 19 projetos (001–019).

| # | Projeto | Status |
|---|---|---|
| 001 | [Triagem agêntica de vagas](001-triagem-de-vagas/README.md) | Implementada (em operação; critério binário vigente desde 13/12/2026) |
| 002 | [Monitoramento de imóveis](002-monitoramento-de-imoveis/README.md) | Implementada (atualização semanal) |
| 003 | [Concursos públicos + superplano de estudos](003-concursos-e-superplano/README.md) | Implementada (monitoramento e plano em uso; nenhuma inscrição feita pela automação) |
| 004 | [Central de Monitoramento](004-central-de-monitoramento/README.md) | Implementada (painel atualizado no menor intervalo das automações) |
| 005 | [Marca de conteúdo sem aparecer na câmera](005-industria-automatica/README.md) | Implementada (publicação diária com aprovação; métricas iniciais pequenas, sem conclusão de formato) |
| 006 | [Inventário de skills, ferramentas e plugins](006-inventario-de-skills/README.md) | Implementada (refresh diário) |
| 007 | [Sistema operacional do agente](007-sistema-operacional-do-agente/README.md) | Implementada (em medição com revisão datada) |
| 008 | [Biblioteca de skills próprias](008-biblioteca-de-skills/README.md) | Implementada (16 skills próprias publicadas em arquivos individuais baixáveis) |
| 009 | [Organização dos salvos do Instagram](009-salvos-do-instagram/README.md) | Implementada parcialmente (maioria classificada via API; restante exige navegador logado) |
| 010 | [Currículos e perfis profissionais (template anonimizado)](010-curriculos-e-perfis/README.md) | Método implementado (documentos pessoais fora do repositório) |
| 011 | [Eficiência de token e validação](011-eficiencia-de-token/README.md) | Estudo de caso em medição |
| 012 | [Agente de Especificação](012-agente-de-especificacao/README.md) | Implementada (em medição com revisão datada) |
| 013 | [Retenção de conhecimento](013-retencao-de-conhecimento/README.md) | Implementada (espaço em uso) |
| 014 | [Engenharia reversa de vídeo + QA gate](014-engenharia-reversa-de-video-e-qa/README.md) | Implementada (regras em uso na produção) |
| 015 | [Organização de conversas por frente](015-organizacao-de-conversas/README.md) | Implementada (mapa de chats em uso) |
| 016 | [Academia de Desenvolvimento](016-academia-de-desenvolvimento/README.md) | Implementada (curadoria com revisão mensal) |
| 017 | [Ferramentas complementares](017-ferramentas-complementares/README.md) | Implementada (8 skills agregadas) |
| 018 | [Checklist por projeto grande](018-checklist-por-projeto/README.md) | Implementada (painel em uso) |
| 019 | [Vigia de estado — o vidro no vértice do L](019-vigia-de-estado/README.md) | Implementada (vigia em uso; teste de clique real pendente) |

## Validação da estrutura

O script `scripts/validar_projetos.py` (somente biblioteca padrão do Python) confere, para cada pasta `PROJETOS/NNN-*/`: os 11 arquivos do padrão, frontmatter com `name` e `description` em todo `SKILL.md` sob `PROJETOS/` (inclusive as skills individuais da biblioteca 008), links internos relativos existentes e ausência de padrões proibidos óbvios (CPF formatado, telefone brasileiro formatado, caminho local absoluto ou de workspace pessoal).

```bash
python3 scripts/validar_projetos.py --check
```

Saída registrada em 2026-12-15, na publicação do validador:

```text
Projetos conferidos: 10
Arquivos em PROJETOS: 128
SKILL.md com frontmatter conferido: 26
Links internos conferidos: 83
OK: estrutura de PROJETOS válida, sem padrões proibidos.
```

A CI roda o mesmo validador: o workflow `.github/workflows/validate.yml` inclui `PROJETOS/**` e `scripts/validar_projetos.py` nos `paths` de `push` e `pull_request` e o passo final:

```yaml
      - name: Validar estrutura de PROJETOS
        run: |
          python3 scripts/validar_projetos.py --check
```

Histórico honesto da ampliação: a tentativa de aplicá-la pela integração do GitHub em 2026-12-15 foi recusada com erro 403 (sem permissão para workflows). A ampliação foi então aplicada pela interface web do GitHub (commits `43e81fa`, `686cc99` e `7e3a463`); as execuções #37 e #38 do GitHub Actions falharam por indentação YAML do novo passo e foram corrigidas em seguida. A CI de `PROJETOS` está **ativa**, com evidência na [execução #39](https://github.com/GabrielBranquinho/projetos-muse/actions/runs/49457460547), que passou incluindo o passo "Validar estrutura de PROJETOS" com saída OK (10 projetos, 128 arquivos, 26 `SKILL.md`, 83 links internos). O workflow vigente cobre as Automações 001 e 002 e a estrutura de `PROJETOS/`.
