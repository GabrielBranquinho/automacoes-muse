# Scripts da triagem de vagas — código executável do projeto 001

## O que é, em linguagem simples

O método do projeto 001 (ver [`../README.md`](../README.md) e
[`../SKILL.md`](../SKILL.md)) diz como ler anúncio, decidir pelos portões e
registrar. Estes scripts fazem a parte mecânica depois do registro:
conferem a conta da nota, apontam duplicata, somam o funil e desenham a
distribuição. Script conta e confere; julgamento (ler o anúncio inteiro,
decidir candidatura, responder recrutador) continua seu e do agente.

Nenhum script busca vaga, acessa portal, lê e-mail ou envia candidatura.
Todos rodam só com a biblioteca padrão do Python 3.12, sem instalar nada, e
o modo `--check` nunca escreve arquivo.

## Como usar

A partir da pasta do projeto (`PROJETOS/001-triagem-de-vagas/`):

```bash
python3 scripts/pontuacao.py --check
python3 scripts/gerar_dashboard.py --check
python3 scripts/gerar_graficos.py --check
python3 -m unittest discover -s scripts -p "test_*.py" -v
```

Sem argumentos, os três scripts leem o exemplo fictício em
[`../dados-exemplo/vagas-exemplo.md`](../dados-exemplo/vagas-exemplo.md) e a
configuração de exemplo [`config-exemplo.json`](config-exemplo.json). Para o
seu registro de verdade, copie a configuração para um arquivo seu, fora de
repositório público, ajuste os cortes e aponte os caminhos:

```bash
python3 scripts/pontuacao.py --check --ledger <seu-registro.md> --config <sua-config.json>
python3 scripts/gerar_dashboard.py --ledger <seu-registro.md> --config <sua-config.json> --saida <seu-dashboard.md>
python3 scripts/gerar_graficos.py --ledger <seu-registro.md> --config <sua-config.json> --saida-dir <sua-pasta-de-graficos>
```

## O que tem aqui

- [`pontuacao.py`](pontuacao.py) — soma os seis componentes (função,
  experiência, local, salário, formação, risco), confere contra a nota
  registrada, classifica pelas faixas da configuração e aponta id duplicado
  e possível duplicata por empresa+vaga+local normalizados.
- [`gerar_dashboard.py`](gerar_dashboard.py) — dashboard Markdown só com
  contagens agregadas e denominador explícito; nenhuma empresa ou vaga é
  copiada para ele.
- [`gerar_graficos.py`](gerar_graficos.py) — dois SVG (distribuição das
  notas e funil) gerados das mesmas contagens, com a contagem ao lado de
  cada barra.
- [`config-exemplo.json`](config-exemplo.json) — cortes e tetos por
  componente, comentados; os tetos somam 100 e o script recusa configuração
  que não feche.
- [`test_pontuacao.py`](test_pontuacao.py) — 10 testes com dados fictícios:
  soma, teto estourado, faixas, duplicata, soma divergente, dashboard e
  gráficos do exemplo.

## Exemplo preenchido (fictício)

O registro de exemplo tem 6 vagas inventadas. Rodando os comandos acima, a
saída conferida é: 6 no total = 2 candidatar (nota maior ou igual a 80) + 1
registrar (70–79) + 3 descartadas (abaixo de 70); distribuição 80–89: 2,
70–79: 1, 60–69: 1, 50–59: 1, 40–49: 1. Se você trocar uma nota do exemplo
sem trocar os componentes, o `--check` reprova nomeando a linha e as duas
somas — é esse o comportamento esperado, não um defeito.

## Medição real agregada (uso de verdade, sem dado específico)

Este código não nasceu de exemplo: ele é a versão sanitizada e parametrizada
do código que rodou na operação real que originou o projeto. O que fica
público é só o agregado honesto, contado na fonte antes da sanitização, com
denominador explícito. Empresa, salário, desfecho individual e qualquer
dado pessoal da operação não entram aqui nem em nenhum arquivo deste
projeto.

Período medido: 04/12/2026 a 12/12/2026, 33 checagens registradas.

| Indicador agregado | Contagem | Denominador |
|---|---:|---|
| Vagas avaliadas nas checagens | 194 | 33 checagens |
| Vagas avaliadas antes do monitoramento | 3 | fora das 33 checagens |
| Total pontuado no período | 197 | 194 + 3 |
| Nota 80 ou mais | 2 | 194 avaliadas nas checagens |
| Nota 70–79 | 21 | 194 avaliadas nas checagens |
| Descartadas abaixo de 70 | 171 | 194 avaliadas nas checagens |
| Candidaturas enviadas no período | 4 | 197 pontuadas |
| Respostas de recrutadores registradas | 2 mensagens | até 12/12/2026 |
| Entrevistas com convite verificável | 0 | até 12/12/2026 |

Conta que fecha: 2 + 21 + 171 = 194. Distribuição das 194 por faixa de dez:
80–89: 2; 70–79: 21; 60–69: 48; 50–59: 77; 40–49: 31; 30–39: 14; 20–29: 1
(soma 194). Leitura honesta: nota alta foi rara (2 em 194, cerca de 1%), a
maioria caiu abaixo do corte de registro, e volume pequeno de candidaturas
não sustenta taxa de conversão nem previsão — por isso nenhuma é afirmada.
O critério vigente do projeto trocou o corte por nota por portões binários
(ver [`../SKILL.md`](../SKILL.md)); a nota aqui é prioridade de leitura, e
estes números descrevem o desenho da época, não uma promessa para quem
reproduzir.

## Como funciona por dentro (técnico)

- Parse de tabela Markdown linha a linha, sem dependência externa; linha
  fora do formato de 7 células é ignorada como texto, linha no formato com
  nota não numérica reprova com número da linha.
- Deduplicação por chave normalizada (sem acento, minúsculas, só
  alfanumérico) de empresa+vaga+local, mais unicidade de id. Colisão é
  apontada, nunca resolvida apagando: duas vagas reais podem compartilhar
  título, empresa e cidade.
- Dashboard e gráficos derivam das mesmas `estatisticas()` do
  `pontuacao.py`; número derivado não se edita à mão, corrige-se o registro
  e gera-se de novo.
- Configuração é JSON porque a biblioteca padrão lê JSON sem instalar
  parser de YAML; os placeholders de critério do método continuam em
  [`../CONFIG.example.yaml`](../CONFIG.example.yaml).

## Limites, com caso concreto

- **Nota não é probabilidade.** Uma vaga com nota 88 pode exigir um
  requisito obrigatório que você não tem; pelos portões do método ela está
  fora, e o script de pontuação sozinho não sabe disso. Quem decide é a
  leitura completa, não a soma.
- **Dedup não prova unicidade.** Anúncio republicado com título levemente
  diferente passa como vaga nova; anúncio legítimo repetido pela mesma
  empresa colide como duplicata. O script aponta; você confirma no anúncio.
- **Denominador pequeno engana em gráfico.** No exemplo de 6 vagas, uma
  vaga muda a barra em cerca de 17 pontos percentuais. Leia a contagem.
- **Registro errado gera dashboard errado com cara de certo.** O `--check`
  confere coerência interna (soma, ids, conta das faixas), não a verdade do
  que você registrou.

## Privacidade

Seu registro real, sua configuração com cortes pessoais e qualquer dado de
candidatura ficam fora de repositório público. O que pode ser compartilhado
é o método, o código e agregado sem identificação, como a tabela acima.
Regras completas em [`../PRIVACIDADE.md`](../PRIVACIDADE.md). Exemplo que
reprova: publicar a linha do registro com empresa, salário e desfecho.
Versão que passa: publicar só "194 avaliadas, 2 acima de 80, 4
candidaturas no período", sem dizer de quem nem para onde.
