# Como reproduzir a triagem localmente — parte executável do projeto 001

Este guia reproduz, na sua máquina e sem conta nenhuma, a parte executável
da triagem de vagas: a conferência da pontuação de anúncios já registrados,
a geração do dashboard agregado e a dos gráficos. Ele não busca vaga, não lê
e-mail e não envia candidatura — coleta e candidatura dependem da conta e da
autorização de quem opera, pelo método do
[projeto 001](../PROJETOS/001-triagem-de-vagas/README.md). O que dá para
conferir aqui é a conta: dado o registro, pontuação, faixas e totais são
determinísticos e qualquer pessoa pode refazer.

## Pré-requisitos

- Python 3.12, somente biblioteca padrão; nada para instalar.
- O código em `PROJETOS/001-triagem-de-vagas/scripts/`, com o exemplo
  fictício em `PROJETOS/001-triagem-de-vagas/dados-exemplo/vagas-exemplo.md`
  e a configuração de exemplo `scripts/config-exemplo.json` (cortes e tetos
  por componente; copie e ajuste os seus fora de repositório público).

## Passos

A partir da raiz do repositório:

1. Conferir pontuação, soma dos componentes e deduplicação, sem escrever:
   `python3 PROJETOS/001-triagem-de-vagas/scripts/pontuacao.py --check`
2. Conferir os números do dashboard agregado, sem escrever:
   `python3 PROJETOS/001-triagem-de-vagas/scripts/gerar_dashboard.py --check`
3. Conferir as contagens dos gráficos, sem escrever:
   `python3 PROJETOS/001-triagem-de-vagas/scripts/gerar_graficos.py --check`
4. Rodar os testes com dados fictícios:
   `python3 -m unittest discover -s PROJETOS/001-triagem-de-vagas/scripts -p "test_*.py" -v`

Para o seu registro de verdade, aponte `--ledger <seu-registro.md>` e
`--config <sua-config.json>` nos três scripts; dashboard e gráficos só
escrevem arquivo quando você passa `--saida` ou `--saida-dir`. O modo
`--check` é o padrão de conferência: recalcula e compara, sem alterar nada.

## Como ler o resultado

Exemplo de leitura preenchido, com o registro fictício que acompanha o
código: 6 vagas = 2 candidatar (nota maior ou igual a 80) + 1 registrar
(70–79) + 3 descartadas (abaixo de 70), e o dashboard precisa mostrar
exatamente esses números e o total 6 como denominador. Se mostrar 7, há
linha duplicada ou critério de entrada divergente, e a reprodução reprovou —
o defeito está no registro ou no critério, nunca se "ajusta" o total na mão
para fechar.

Medição real agregada, para você perceber que há uso de verdade por trás do
método sem nenhum dado específico de operação: no período de 04/12/2026 a
12/12/2026, a operação que originou o projeto registrou 33 checagens e 194
vagas avaliadas nelas, com 2 notas de 80 ou mais, 21 entre 70–79, 171
descartadas abaixo de 70 (2 + 21 + 171 = 194), 4 candidaturas enviadas e 2
respostas de recrutadores registradas até 12/12/2026. Empresa, salário e
desfecho individual não entram em arquivo público; a tabela completa, com
denominadores, está em
[`PROJETOS/001-triagem-de-vagas/scripts/README.md`](../PROJETOS/001-triagem-de-vagas/scripts/README.md).

Duas limitações conhecidas deste desenho, declaradas para ninguém repetir
sem saber: a unicidade de anúncio depende do identificador capturado na
coleta, e linha sem identificador estável não prova que é única; e nota de
aderência mede encaixe com o critério configurado, não probabilidade de
contratação. O método atual do projeto 001 usa portões binários justamente
para não decidir candidatura por um número só; a nota é prioridade de
leitura.

## O que este guia não faz

- Não busca vagas em portal nenhum nem lê e-mail: coleta depende de
  agendamento e conta de quem opera.
- Não envia candidatura: candidatura exige leitura completa do anúncio,
  critério cumprido e respostas aprovadas pela pessoa.
- Não afirma taxa de conversão, previsão ou economia de tempo: com volume
  pequeno de envios, nada disso é calculável, e o guia declara em vez de
  estimar.
