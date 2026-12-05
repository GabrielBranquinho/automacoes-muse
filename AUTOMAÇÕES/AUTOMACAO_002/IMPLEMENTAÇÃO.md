# Implementação — Automação 002

## Conectores usados

- Pesquisa na web — portais VivaReal, Zap Imóveis, OLX, QuintoAndar, Imovelweb, Chaves na Mão, Loft, Wimoveis, Nestoria/Trovit, Caixa — Imóveis à venda, Facebook (grupos).
- Página Space — slug `alugueis-ate-r-600-santa-cruz-e-arredores`, 5 abas (Aluguel, Comprar apartamento, Comprar casa, Comprar terreno, Financiamento e custos), com filtros de preço e de proximidade.
- Agendamento `alugueis-atualizacao-semanal` — semanal, sábado ~15h58.
- GitHub — este repositório, documentação da automação.
- Python 3.12 (somente biblioteca padrão) — `scripts/validar_imoveis.py`.

## Passo a passo

1. **Pesquisa inicial de aluguel (2026-12-05).** Pesquisa profunda de aluguéis até R$ 600/mês de custo total em Santa Cruz e arredores: 8 achados dentro do teto (kitnets/casas simples fora de condomínio de prédio, sobretudo em Sepetiba e Cosmos) e o menor total de apartamento em condomínio em Santa Cruz, R$ 684 (Estrada dos Palmares). Relatório em `~/workspace/research_notes/alugueis-ate-600-santa-cruz-rj-20261205-1816/report.md`.
2. **Pesquisa inicial de compra (2026-12-05).** Pesquisa profunda de imóveis à venda sem teto de preço: 35 apartamentos, 46 casas e 20 terrenos registrados na página, com faixas por bairro, financiamento (MCMV Faixas 1–4, Caixa SBPE) e custos de fechamento (~4%–6%, ITBI 3%). Relatório em `~/workspace/research_notes/compra-apartamentos-casas-terrenos-santa-20261205-2105/report.md`.
3. **Página Space (2026-12-05).** Página criada com slug `alugueis-ate-r-600-santa-cruz-e-arredores` e 5 abas (Aluguel, Comprar apartamento, Comprar casa, Comprar terreno, Financiamento e custos), com filtros de preço e de proximidade.
4. **Aprovação e agendamento (2026-12-05).** Automação aprovada pelo responsável; agendamento semanal `alugueis-atualizacao-semanal` criado (sábado ~15h58).
5. **Documentação neste repositório (2026-12-05).** Esta pasta, mais a linha no `CATÁLOGO.md`, o painel em `DASHBOARD.md` e a versão 0.4.0 no `CHANGELOG.md`.
6. **Atualização semanal.** A cada sábado, o prompt executor em `PROMPT.md` é executado: nova pesquisa nos portais, comparação com a semana anterior, atualização de `dados/imoveis.md`, `DASHBOARD.md` e da página Space, validação com `scripts/validar_imoveis.py` e aviso somente do que mudou.

## Arquivos desta pasta

- `README.md` — ficha completa da automação, seguindo o modelo em `MODELOS/MODELO_AUTOMAÇÃO.md`.
- `FUNCIONAMENTO.md` — critério de teto, classificação, faixas de financiamento e fluxo.
- `IMPLEMENTAÇÃO.md` — este arquivo.
- `PROMPT.md` — prompt original e prompt reproduzível.
- `TESTES.md` — testes realizados e resultados.
- `LIMITAÇÕES.md` — limitações e solução de problemas.
- `DASHBOARD.md` — snapshot com os números da pesquisa inicial (05/12/2026).
- `ANALISE/RESULTADOS.md` — resumo dos resultados da pesquisa inicial com as faixas por categoria.
- `IMAGENS/README.md` — sem gráficos ainda; serão adicionados quando houver série semanal.
- `config.yaml` — região, teto de aluguel, categorias de compra, portais, frequência semanal, Space slug e cron.
- `requirements.txt` — sem dependências externas; somente biblioteca padrão do Python 3.12.
- `dados/imoveis.md` — registro dos achados de 05/12/2026 (8 aluguel + 35 apartamentos + 46 casas + 20 terrenos = 109).
- `scripts/validar_imoveis.py` — valida `dados/imoveis.md`: contagens por categoria, preço e link em cada achado, ausência de valores bloqueados.

## Código e execução local

Código real em Python 3.12, somente biblioteca padrão (sem dependências
externas — ver `requirements.txt`). Todos os comandos abaixo rodam a
partir de `AUTOMAÇÕES/AUTOMACAO_002/`:

```bash
python3 scripts/validar_imoveis.py --check   # verifica dados/imoveis.md, sem escrever nada
python3 scripts/validar_imoveis.py           # mesmo comportamento; não escreve nada
```

- `validar_imoveis.py` lê `dados/imoveis.md`, conta os achados por
  categoria (esperado: 8 aluguel, 35 apartamentos, 46 casas, 20 terrenos),
  verifica que todo achado tem preço (`Aluguel:` ou `Preço:`) e link
  (`Link:` com URL), verifica que nenhum valor bloqueado aparece (nome
  completo, CPF, telefone) e imprime os totais. Sai com código 0 se tudo
  confere, 1 se houver qualquer divergência.

Saídas reais da execução de 2026-12-05: ver "Teste automatizado —
2026-12-05" em `TESTES.md`.

## Workflow de validação

Não há workflow novo para a Automação 002 nesta versão. O workflow
existente `.github/workflows/validate.yml` (na raiz do repositório) cobre
a Automação 001. A validação da 002 é feita localmente com
`scripts/validar_imoveis.py` a cada atualização semanal, com a saída
registrada em `TESTES.md`. Não tocar em `.github/workflows/`.
