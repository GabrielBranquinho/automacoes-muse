# Projetos — Projetos Muse

Cada projeto fica em `PROJETOS/NNN-nome/`, com `SKILL.md` autossuficiente, README, workflow, prompt, configuração de exemplo, templates, checklists, análise, testes, limitações e privacidade.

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
