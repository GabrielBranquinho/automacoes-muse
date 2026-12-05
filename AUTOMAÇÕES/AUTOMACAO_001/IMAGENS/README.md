# Imagens — Automação 001

Gráficos gerados por `scripts/gerar_graficos.py` (SVG puro, biblioteca
padrão do Python 3.12, sem matplotlib). Todos os valores vêm somente do
ledger `dados/vagas-avaliadas.md`, data de corte 2026-12-05 11h15.

| Imagem | O que mostra |
|---|---|
| `distribuicao-notas.svg` | Barras por faixa de nota das 26 avaliadas: 80–89: 1; 70–79: 5; 60–69: 10; 50–59: 7; 40–49: 2; 30–39: 1. A faixa 80–89 está destacada. |
| `funil.svg` | Funil em contagens: 26 avaliadas → 1 nota 80+ → 1 candidatura enviada → 0 respostas de recrutadores → 0 entrevistas. Com 1 envio, não calcular taxas. |
| `linha-temporal.svg` | Avaliadas por checagem: 04/12 20h32: 9; 05/12 02h32: 5; 05/12 08h32: 12. Total: 26. |

Fonte dos dados: ledger `dados/vagas-avaliadas.md` (3 checagens do
monitoramento). Para regenerar: `python3 scripts/gerar_graficos.py`
a partir de `AUTOMAÇÕES/AUTOMACAO_001/`.
