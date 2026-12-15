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

Para a CI rodar o mesmo validador, o workflow `.github/workflows/validate.yml` precisa incluir `PROJETOS/**` (e `scripts/validar_projetos.py`) nos `paths` de `push` e `pull_request` e um passo:

```yaml
      - name: Validar estrutura de PROJETOS
        run: |
          python3 scripts/validar_projetos.py --check
```

A tentativa de aplicar essa ampliação em 2026-12-15 foi recusada pela integração do GitHub com erro 403 (sem permissão para workflows), sem insistência nem rota alternativa. Portanto a CI de `PROJETOS` **não está ativa**: o passo acima é manual, para quem tiver permissão de workflows no GitHub aplicar nas configurações do repositório. O workflow vigente continua cobrindo somente as Automações 001 e 002. Sem evidência de execução no GitHub Actions, nenhuma CI nova é declarada verde.
