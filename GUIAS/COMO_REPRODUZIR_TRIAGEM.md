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

Os números vigentes são os calculados a partir do ledger pelos scripts
(`--check`) e registrados, com data de corte, no
`AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md` gerado — este guia não crava
contagens em tempo presente, porque elas mudam a cada consolidação.

- Corte de 2026-12-09, 20h04 (consolidação diária): 122 linhas avaliadas
  em 21 checagens (+ 3 de pré-monitoramento), 2 com nota 80+, 9 entre
  70–79, 111 descartadas, 2 candidaturas enviadas e 1 resposta de
  recrutador. Distribuição: 80–89: 2; 70–79: 9; 60–69: 37; 50–59: 49;
  40–49: 18; 30–39: 6; 20–29: 1.
- Unicidade NÃO VERIFICÁVEL (D3): o texto do ledger tem 5 linhas como
  "sem jk capturado" (checagem de 2026-12-05 08h32), mas 2 tiveram o jk
  recuperado depois, em 2026-12-07 08h32 (Mecânico de Manutenção —
  Atento Brasil, nota 71; Ajudante Geral — Cordovil, nota 79), de modo
  que o efetivo documentado sem jk é 3 (Guerbet, Radix e Brava
  Energia). Há ainda 1 duplicata contada 2 vezes (El Misti/V&D).
- Registro histórico (primeiras 3 checagens, até 2026-12-05 08h32):
  26 linhas avaliadas (9 + 5 + 12), 1 com 80+ (SILIMED, 83), 5 entre
  70–79, 0 respostas; distribuição 80–89: 1; 70–79: 5; 60–69: 10;
  50–59: 7; 40–49: 2; 30–39: 1.

## O que este guia não faz

- Não busca vagas no Indeed nem lê o Gmail: a coleta depende do agendamento do Muse a cada 6 horas.
- Não envia candidaturas: a candidatura exige o navegador, login no cofre e, quando houver questionário obrigatório, autorização expressa.
- Não afirma taxa de conversão, previsão ou economia de tempo: com o volume de envios registrado no dashboard, nada disso é calculável.
