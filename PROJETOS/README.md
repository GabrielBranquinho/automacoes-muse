# Projetos — Projetos Muse

Esta é a vitrine da pasta `PROJETOS/`: os 24 projetos ativos e a pasta-ponte 006 (001–025) em tabela, a estrutura que cada pasta segue e como essa estrutura é validada. Cada projeto é um método de automação com agente de IA documentado para outra pessoa reproduzir adaptado à realidade dela: baixe o `SKILL.md` do projeto, anexe ao seu agente e cole o `PROMPT.md` ao lado trocando os placeholders `<...>` pelos seus dados.

## Estrutura de cada projeto

Cada projeto fica em `PROJETOS/NNN-nome/`, com 11 arquivos: `SKILL.md` autossuficiente (entrevista de adaptação, passo a passo, portões, exemplo preenchido fictício, limites e privacidade), `README.md` (apresentação com exemplo de uso e resultado), `WORKFLOW.md` (fluxo com entrada e saída por etapa), `PROMPT.md` (mensagem pronta com placeholders), `CONFIG.example.yaml` (configuração comentada só com placeholders e padrões seguros), `TEMPLATES/registro.md` (modelo de registro com exemplo), `CHECKLISTS/pronto-quando.md` (critério verificável item a item), `ANALISE/METODOLOGIA.md` (o que medir, com denominador e contas que precisam fechar), `TESTES.md` (roteiro executável, distinto de resultado medido), `LIMITACOES.md` (o que o método não promete, com caso concreto) e `PRIVACIDADE.md` (o que nunca entra em arquivo público).

Extras existem onde o projeto pede, declarados no README dele: a biblioteca 008 tem `CATALOGO.md` e 16 entradas individuais em `SKILLS/` (3 integrais + 13 pontes); a pasta 006 é ponte com só `README.md`, exceção declarada no validador; o projeto 011 tem estudo de caso, medição e estimativa próprios; o 017 agrega 8 skills individuais em `skills/`; o 019 traz `TEMPLATES/vigia-modelo.sh` e o 020 traz `TEMPLATES/coleta-modelo.py`, scripts modelo comentados; os projetos 001 e 002 trazem `scripts/` com código executável sanitizado, testes, configuração de exemplo e `dados-exemplo/` fictício, e o 001 traz ainda `TEMPLATES/preparacao-entrevista.md`. A contagem conferida na árvore em 2026-12-18, após a reorganização, é de 311 arquivos dentro das 25 pastas (24 projetos ativos + 1 pasta-ponte), incluindo 48 `SKILL.md` (24 de projeto ativo + 16 entradas da biblioteca + 8 agregadas do 017).

Exemplo de uso preenchido (fictício): uma pessoa que perde prazo de edital escolhe o projeto 003, lê o README, baixa a skill e cola o prompt com os dados dela — estado, nível, formação real e orçamento de taxa. O agente faz a entrevista antes de monitorar qualquer coisa, confirma cada concurso no edital oficial e monta o plano de estudos; inscrição e pagamento de taxa continuam decisão dela, nunca da automação.

Limite desta vitrine: a tabela resume status registrado, não operação ao vivo. O que cada projeto promete e não promete está no `LIMITACOES.md` dele, e o resultado de cada execução fica no registro de quem opera.

## Projetos

| # | Projeto | Status |
|---|---|---|
| 001 | [Triagem agêntica de vagas](001-triagem-de-vagas/README.md) | Implementada (em operação; critério binário vigente desde 13/12/2026) |
| 002 | [Monitoramento de imóveis para alugar e comprar](002-monitoramento-de-imoveis/README.md) | Implementada (atualização semanal) |
| 003 | [Concursos públicos e plano de estudos para a prova](003-concursos-e-superplano/README.md) | Implementada (monitoramento e plano em uso; nenhuma inscrição feita pela automação) |
| 004 | [Central de Monitoramento](004-central-de-monitoramento/README.md) | Implementada (painel atualizado no menor intervalo das automações) |
| 005 | [Instagram, YouTube e TikTok automático — marca de conteúdo sem aparecer na câmera](005-industria-automatica/README.md) | Implementada (publicação cruzada em Instagram, YouTube Shorts e TikTok com um pacote exato aprovado; métricas iniciais pequenas, sem conclusão de formato) |
| 006 | [Inventário de skills, ferramentas e plugins — pasta-ponte para o 008](006-inventario-de-skills/README.md) | Pasta-ponte desde 18/12/2026 (fundida ao 008) |
| 007 | [Coordenação do agente de IA — portão, risco, sequência e verificação](007-sistema-operacional-do-agente/README.md) | Implementada (em medição com revisão datada) |
| 008 | [Biblioteca e inventário de skills, ferramentas e plugins](008-biblioteca-de-skills/README.md) | Implementada (3 skills integrais + 13 pontes para a fonte única; inventário absorvido do 006) |
| 009 | [Organização dos posts salvos do Instagram em coleções](009-salvos-do-instagram/README.md) | Implementada parcialmente (maioria classificada via API; restante exige navegador logado) |
| 010 | [Currículos e perfis profissionais coerentes com a realidade](010-curriculos-e-perfis/README.md) | Método implementado (documentos pessoais fora do repositório) |
| 011 | [Eficiência de token e validação](011-eficiencia-de-token/README.md) | Publicado em 16/12/2026 |
| 012 | [Agente de Especificação](012-agente-de-especificacao/README.md) | Publicado em 16/12/2026 (em medição) |
| 013 | [Retenção de conhecimento](013-retencao-de-conhecimento/README.md) | Publicado em 16/12/2026 |
| 014 | [Engenharia reversa de vídeo e controle de qualidade de vídeos curtos](014-engenharia-reversa-de-video-e-qa/README.md) | Publicado em 16/12/2026 |
| 015 | [Organização de conversas por frente](015-organizacao-de-conversas/README.md) | Publicado em 16/12/2026 |
| 016 | [Universidade Digital — curadoria de cursos gratuitos online](016-academia-de-desenvolvimento/README.md) | Publicado em 16/12/2026 |
| 017 | [Ferramentas complementares de produção e automação — skills avulsas reunidas num projeto só](017-ferramentas-complementares/README.md) | Publicado em 16/12/2026 |
| 018 | [Organização de projetos grandes com checklist autorizado pelo dono](018-checklist-por-projeto/README.md) | Publicado em 17/12/2026 |
| 019 | [Vigia de estado — o vidro no vértice do L](019-vigia-de-estado/README.md) | Publicado em 17/12/2026 |
| 020 | [Script na frente, agente supervisiona](020-script-na-frente-agente-supervisiona/README.md) | Publicado em 18/12/2026 |
| 021 | [Sobrecarga de coordenação: escada de correção](021-sobrecarga-de-coordenacao/README.md) | Publicado em 18/12/2026 |
| 022 | [Protocolo de verificação e estado externo](022-protocolo-de-verificacao/README.md) | Publicado em 18/12/2026 |
| 023 | [Superfície nova entra sozinha e auditoria letra por letra](023-superficie-nova-e-auditoria/README.md) | Publicado em 18/12/2026 |
| 024 | [Auditoria de qualidade de repositório por lotes — padrão perfeito](024-auditoria-padrao-perfeito/README.md) | Publicado em 18/12/2026 |
| 025 | [Estilo do dono: skill genérica sanitizada](025-estilo-do-dono/README.md) | Publicado em 18/12/2026 |

Na tabela, "Implementada" descreve o método em uso por quem opera e "Publicado em" registra a data em que o projeto entrou no repositório — o mesmo termo, com a mesma data, nas quatro vitrines (README principal, CATÁLOGO, DASHBOARD e esta). Nenhum dos dois promete o mesmo resultado para quem reproduzir, porque conta, conector e critério são de cada um.

## Validação da estrutura

O script `scripts/validar_projetos.py` (somente biblioteca padrão do Python) confere, para cada pasta `PROJETOS/NNN-*/`: os 11 arquivos do padrão, frontmatter com `name` e `description` em todo `SKILL.md` sob `PROJETOS/` (inclusive as skills individuais da biblioteca 008), links internos relativos existentes e ausência de padrões proibidos óbvios (CPF formatado, telefone brasileiro formatado, caminho local absoluto ou de workspace pessoal).

```bash
python3 scripts/validar_projetos.py --check
```

Saída registrada em 2026-12-15, na publicação do validador (registro datado, com os 10 projetos da época — não é a contagem atual):

```text
Projetos conferidos: 10
Arquivos em PROJETOS: 128
SKILL.md com frontmatter conferido: 26
Links internos conferidos: 83
OK: estrutura de PROJETOS válida, sem padrões proibidos.
```

Contagem atual conferida na árvore em 2026-12-18, após a reorganização: 24 projetos ativos + 1 pasta-ponte, 311 arquivos dentro das pastas de projeto e 48 `SKILL.md` sob `PROJETOS/`. O número de links internos conferidos só existe como saída do validador executado; sem execução registrada com data, ele não é afirmado aqui.

A CI roda o mesmo validador: o workflow `.github/workflows/validate.yml` inclui `PROJETOS/**` e `scripts/validar_projetos.py` nos `paths` de `push` e `pull_request` e o passo final:

```yaml
      - name: Validar estrutura de PROJETOS
        run: |
          python3 scripts/validar_projetos.py --check
```

Histórico honesto da ampliação: a tentativa de aplicá-la pela integração do GitHub em 2026-12-15 foi recusada com erro 403 (sem permissão para workflows). A ampliação foi então aplicada pela interface web do GitHub (commits `43e81fa`, `686cc99` e `7e3a463`); as execuções #37 e #38 do GitHub Actions falharam por indentação YAML do novo passo e foram corrigidas em seguida. A CI de `PROJETOS` está **ativa**, com evidência na [execução #39](https://github.com/GabrielBranquinho/projetos-muse/actions/runs/49457460547), que passou incluindo o passo "Validar estrutura de PROJETOS" com saída OK (10 projetos, 128 arquivos, 26 `SKILL.md`, 83 links internos). O workflow vigente cobre o código executável dos projetos 001 e 002 (scripts e testes sobre os exemplos fictícios) e a estrutura de `PROJETOS/`.

## Como conferir esta vitrine

1. Conte as pastas `PROJETOS/NNN-*/`: precisam ser 25, de 001 a 025, sem buraco de numeração.
2. Abra um projeto qualquer e confira os 11 arquivos da estrutura; extra sem declaração no README do projeto é defeito.
3. Rode o validador localmente com o comando acima e compare a saída com a contagem da árvore; divergência vira correção na vitrine ou na estrutura, nunca ajuste silencioso do número.
4. Status que não bate com o README do projeto se corrige na tabela, com a data da conferência registrada no [DASHBOARD.md](../DASHBOARD.md).
