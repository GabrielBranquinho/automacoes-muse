# Como reproduzir a triagem — Automação 001

Reprodução local da pontuação e do dashboard da Automação 001, sem acesso ao Indeed, ao Gmail ou a qualquer API.

## Pré-requisitos

- Python 3.12 (só biblioteca padrão; ver `AUTOMAÇÕES/AUTOMACAO_001/requirements.txt`).
- O ledger em `AUTOMAÇÕES/AUTOMACAO_001/dados/vagas-avaliadas.md` (cópia do ledger de dedup, sem dados bloqueados).
- `AUTOMAÇÕES/AUTOMACAO_001/config.yaml` com fonte, região, piso, corte e currículos.

## Passos

1. Ver a pontuação e a classificação de uma vaga:
   `python3 scripts/pontuacao.py --check` (a partir de `AUTOMAÇÕES/AUTOMACAO_001/`).
2. Conferir os números do dashboard sem escrever nada:
   `python3 scripts/gerar_dashboard.py --check`
3. Regenerar o dashboard a partir do ledger:
   `python3 scripts/gerar_dashboard.py`
4. Regenerar os gráficos em SVG:
   `python3 scripts/gerar_graficos.py`

## O que é verificado

- 26 linhas avaliadas nas 3 checagens (9 + 5 + 12), 1 com 80+ (SILIMED, 83), 5 entre 70–79, 0 respostas.
- Distribuição de notas: 80–89: 1; 70–79: 5; 60–69: 10; 50–59: 7; 40–49: 2; 30–39: 1.
- Unicidade NÃO VERIFICÁVEL: 7 linhas sem jk e 1 duplicata contada 2 vezes (El Misti/V&D).

## O que este guia não faz

- Não busca vagas no Indeed nem lê o Gmail: a coleta depende do agendamento do Muse a cada 6 horas.
- Não envia candidaturas: a candidatura exige o navegador, login no cofre e, quando houver questionário obrigatório, autorização expressa.
- Não afirma taxa de conversão, previsão ou economia de tempo: com 1 envio, nada disso é calculável.
