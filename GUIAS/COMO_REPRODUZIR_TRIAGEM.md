# Como reproduzir a triagem localmente — parte executável da Automação 001

Este guia reproduz, na sua máquina e sem conta nenhuma, a parte executável histórica da triagem de vagas: a pontuação de anúncios já registrados num ledger e a geração do dashboard a partir dele. Ele não busca vaga, não lê e-mail e não envia candidatura — coleta e candidatura são agênticas, externas ao repositório e dependem da conta e da autorização de quem opera. O que dá para conferir aqui é a conta: dado o ledger, a pontuação e os totais são determinísticos e qualquer pessoa pode refazer.

## Pré-requisitos

- Python 3.12, somente biblioteca padrão (ver `AUTOMAÇÕES/AUTOMACAO_001/requirements.txt`).
- O ledger em `AUTOMAÇÕES/AUTOMACAO_001/dados/vagas-avaliadas.md`, cópia sanitizada do registro de deduplicação.
- `AUTOMAÇÕES/AUTOMACAO_001/config.yaml` com fonte, região, piso, corte e currículos da época do registro. São valores históricos daquele desenho; o critério vigente da triagem é o método do [projeto 001](../PROJETOS/001-triagem-de-vagas/README.md), por portões binários e leitura completa de cada anúncio.

## Passos

1. Conferir pontuação e classificação sem escrever nada, a partir de `AUTOMAÇÕES/AUTOMACAO_001/`:
   `python3 scripts/pontuacao.py --check`
2. Conferir os números do dashboard sem escrever nada:
   `python3 scripts/gerar_dashboard.py --check`
3. Regenerar o dashboard a partir do ledger:
   `python3 scripts/gerar_dashboard.py`
4. Regenerar os gráficos em SVG:
   `python3 scripts/gerar_graficos.py`

O modo `--check` é o padrão de conferência: ele recalcula e compara com o esperado registrado, sem alterar arquivo. Rodar sem `--check` escreve resultado derivado; faça isso numa cópia se a intenção é só conferir.

## Como ler o resultado

Os números vigentes de uma reprodução são os que o `--check` calcula a partir do ledger presente, com a data de corte do próprio ledger. Este guia não crava contagem em tempo presente, porque ela muda a cada consolidação do registro — número copiado para guia envelhece e passa a mentir com cara de fato.

Exemplo de leitura preenchido (fictício): um ledger de teste com 10 anúncios avaliados, 2 acima do corte histórico, 3 na faixa intermediária e 5 descartados, fecha a conta 2 + 3 + 5 = 10, e o dashboard gerado precisa mostrar exatamente esses três números e o total. Se o dashboard mostrar 11, há linha duplicada ou critério de entrada divergente, e a reprodução reprovou — o defeito está no registro ou no script, nunca se "ajusta" o total na mão para fechar.

Duas limitações conhecidas deste desenho histórico, declaradas para ninguém repetir sem saber: a unicidade de anúncio depende do identificador capturado na coleta, e linha sem identificador não prova que é única; e nota de aderência mede encaixe com o perfil configurado, não probabilidade de contratação. O método atual do projeto 001 troca o corte por nota por portões binários justamente para não decidir candidatura por um número só.

## O que este guia não faz

- Não busca vagas em portal nenhum nem lê e-mail: coleta depende de agendamento e conta de quem opera.
- Não envia candidatura: candidatura exige leitura completa do anúncio, critério cumprido e respostas aprovadas pela pessoa.
- Não afirma taxa de conversão, previsão ou economia de tempo: com volume pequeno de envios, nada disso é calculável, e o guia declara em vez de estimar.
