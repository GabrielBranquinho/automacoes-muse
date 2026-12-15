# 002 — Monitoramento de imóveis

Pesquisa semanal de aluguel dentro de um teto de custo total e de compra por categoria, em uma região definida, com página de acompanhamento e aviso só do que mudou.

- Categoria: Monitoramento
- Dificuldade: Média
- Status: Implementada (atualização semanal)
- Atualizado em: 2026-12-15

## Evidência e estado real
Operação real registrada em `AUTOMAÇÕES/AUTOMACAO_002/` com script de validação (`validar_imoveis.py --check`). Pesquisa inicial registrou 109 achados. Preços e disponibilidade envelhecem em dias: o registro guarda data e link de cada achado.

## Como reproduzir
Baixe [`SKILL.md`](SKILL.md) e coloque na sua IA. Ela fará a entrevista de adaptação e executará adaptado à sua realidade. [`WORKFLOW.md`](WORKFLOW.md) descreve o fluxo completo, [`PROMPT.md`](PROMPT.md) traz o prompt reproduzível e [`CONFIG.example.yaml`](CONFIG.example.yaml) as variáveis.

## Legado
`AUTOMAÇÕES/AUTOMACAO_002/` continua como registro histórico e validador; esta pasta é a versão reproduzível do método.

## Limites
Não garante que o imóvel continua disponível nem que o preço anunciado é o final. Portal que exige login fica fora ou marcado como não verificado.
