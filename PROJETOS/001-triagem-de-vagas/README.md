# 001 — Triagem agêntica de vagas

Monitora portais de vagas em sequência, lê cada anúncio por completo, aplica portões binários de elegibilidade, registra tudo em um ledger deduplicado e só se candidata quando todos os portões passam.

- Categoria: Automação agêntica
- Dificuldade: Alta
- Status: Implementada (em operação; critério binário vigente desde 13/12/2026)
- Atualizado em: 2026-12-15

## Evidência e estado real
Operação real registrada neste repositório em `AUTOMAÇÕES/AUTOMACAO_001/` (ledger, scripts de pontuação/dashboard/gráficos com `--check` e testes). Corte de 14/12/2026 na análise contínua: 358 vagas pontuadas e 24 candidaturas enviadas no histórico do projeto. Números vivos ficam no ledger/dashboard legado, não nesta pasta.

## Como reproduzir
Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela fará a entrevista de adaptação e executará adaptado à sua realidade. [`WORKFLOW.md`](WORKFLOW.md) descreve o fluxo completo, [`PROMPT.md`](PROMPT.md) traz o prompt reproduzível e [`CONFIG.example.yaml`](CONFIG.example.yaml) as variáveis.

## Legado
`AUTOMAÇÕES/AUTOMACAO_001/` continua como registro histórico e código executável; esta pasta é a versão reproduzível e atualizada do método.

## Limites
Não promete emprego, entrevista ou resposta de recrutador. Cobertura é a dos portais configurados e do que estiver acessível sem paywall. Tempo economizado só é afirmado com medição própria.


## Extensão: monitoramento de e-mail de recrutadores a cada 2 horas

Adicionada em 16/12/2026, dentro deste projeto (não é projeto separado): com dezenas de candidaturas aguardando, checar e-mail só na triagem de 6 horas atrasa prazo curto — etapa com janela de 24 horas pode vencer entre checagens.

- Cadência: a cada 2 horas, só respostas, convites, avanços, reprovações e prazos ligados às candidaturas registradas.
- Aviso só com novidade; sem novidade, silêncio (monitoramento que avisa sempre vira ruído e é ignorado).
- Deduplicação contra o registro: o mesmo evento visto no portal e no e-mail é um evento só.
- Etapa nova registrada com data/hora exata, empresa, vaga, nota da vaga e prazo.
- Nunca responder recrutador automaticamente e nunca iniciar teste: resposta segue aprovação do usuário; teste é do usuário.
- Análise geral da caixa de e-mail continua fora do escopo: o monitoramento é estreito, só candidaturas.

```mermaid
graph TD
 A[E-mail novo] --> B{Ligado a candidatura registrada?}
 B -- não --> C[Ignora]
 B -- sim --> D{Evento já registrado?}
 D -- sim --> C
 D -- não --> E[Registra etapa e prazo]
 E --> F[Avisa com destaque e prazo]
```

Caso que justificou: etapa liberada com prazo de 24 horas detectada no mesmo dia pelo monitoramento de 2 horas, com tempo de fazer o teste com calma em vez de descobrir na checagem seguinte.
