# Testes — Automação 001

## Teste preliminar — 2026-12-04

Pontuação feita somente com título, empresa, local e salário informado, sem leitura da descrição completa. Por isso, todas as notas abaixo são preliminares e não devem ser tratadas como confirmadas.

| Vaga | Nota preliminar | Classificação preliminar |
|---|---|---|
| Eletromecânico Industrial — Savixx — R$ 4.000 a R$ 5.000 | 82 | Enviar |
| Mecânico de Manutenção Industrial — Flexpoli — R$ 2.600 | 74 | Enviar, com ressalva |
| Analista de Desenho Industrial — Cladtek | 68 | Somente registrar |

## Correção após leitura completa — Savixx — 2026-12-04

Após a leitura completa da descrição, a Savixx caiu de 82 preliminar para cerca de 55. A vaga exige experiência comprovada em manutenção eletromecânica, CCM, inversores/soft starters, pneumática e sensores, que não consta como experiência comprovada nos currículos. Por isso, não houve candidatura. Este caso validou o corte de 80 com leitura completa: a nota preliminar, sem a descrição, teria gerado uma candidatura inadequada.

Flexpoli (74 preliminar) e Cladtek (68 preliminar) seguem sem leitura da descrição completa do anúncio exato do Indeed. A busca na web em 4 de dezembro não retornou o anúncio exato da Flexpoli, e a página de Analista de Desenho Industrial encontrada não nomeava a Cladtek.

## Checagens do monitoramento

| Checagem | Vagas avaliadas com descrição completa | Notas 80+ | Notas 70–79 | Descartadas |
|---|---|---|---|---|
| 2026-12-04 20:32 | 9 | 1 (SILIMED, 83) | 0 | 8 |
| 2026-12-05 02:32 | 5 | 0 | 3 | 2 |
| 2026-12-05 08:32 | 12 | 0 | 2 | 10 |

Total nas 3 primeiras checagens: 26 vagas avaliadas com descrição completa, além dos 3 registros preliminares acima.

Notas 70–79 registradas, sem candidatura: Soldador IB NDT Santa Cruz (70), Mecânico IB NDT Santa Cruz (72), Caldeireiro IB NDT Santa Cruz (70), Mecânico de Manutenção Atento Madureira (71) e Ajudante Geral Metalúrgica Cordovil (79).

## Primeira candidatura enviada — SILIMED — 2026-12-05

- Vaga: Auxiliar de Controle de Qualidade, SILIMED - INDUSTRIA DE IMPLANTES LTDA, Vigário Geral, RJ, R$ 1.950 por mês.
- Nota: 83 (função 27, experiência 17, local 10, salário 11, formação 9, risco 9), currículo A.
- Candidatura enviada em 5 de dezembro de 2026 pelo navegador, vaga Sólides 962940.
- Confirmação da Sólides: "Candidatura efetuada com sucesso!"
- Status verificado na área do candidato: em andamento, Etapa 1/3.
- Bloqueios superados no teste: login do Indeed, login direto da Sólides (a senha salva foi redefinida e atualizada no cofre), importação do currículo A com formações sem ano de conclusão (completadas com os dados do currículo A), e o questionário de perfil da Sólides (Profiler) como etapa obrigatória, respondido somente após autorização expressa do responsável e somente com base no perfil documentado.
- Observações do teste: ao tentar excluir a duplicata de Excel importada, o botão Excluir apagou por engano a formação "Técnico em Química", que foi recadastrada com os mesmos dados; a duplicata de Excel foi então completada (Fundação Bradesco/2022) em vez de excluída; os níveis Profissionalizante e Aperfeiçoamento foram marcados como Ensino Técnico porque a Sólides não oferece essas opções.

## Respostas de recrutadores

Nenhuma encontrada até a checagem de 2026-12-05 08:32. Nenhuma candidatura havia sido enviada antes da SILIMED.

## Pendente de teste

- Validação de 1 semana, até 12 de dezembro de 2026, com revisão agendada para 12 de dezembro de 2026, às 9h.
- Leitura completa dos anúncios exatos de Flexpoli e Cladtek no Indeed.
- Cobertura completa das buscas: na checagem de 2026-12-05 08:32, em 4 buscas (eletromecânico, desenhista, trainee, auxiliar de produção industrial) somente a primeira vaga foi lida; os demais resultados seguem pendentes de verificação.

## Teste automatizado — 2026-12-05

Código real da automação criado em 2026-12-05 (Python 3.12.3, somente
biblioteca padrão, sem dependências externas — ver `requirements.txt`).
Comandos executados a partir de `AUTOMAÇÕES/AUTOMACAO_001/`, com as
saídas reais:

```
$ python3 scripts/pontuacao.py --check
AVISO dedup: par(es) com conteúdo idêntico e jk diferente (duplicata contada 2 vezes): ['El Misti Hostels / V&D Servicos de marketing e turismo ltda']
AVISO dedup: 7 linha(s) sem jk — unicidade NÃO VERIFICÁVEL (D3).
Ledger: AUTOMAÇÕES/AUTOMACAO_001/dados/vagas-avaliadas.md
Checagens: 3 (9, 5, 12)
Total nas checagens: 26
Pré-monitoramento: 3 linhas
Notas 80+: 1 | 70-79: 5 | descartadas: 20
Enviadas: 1 | Respostas: 0 | Entrevistas: 0
Distribuição: 80-89:1, 70-79:5, 60-69:10, 50-59:7, 40-49:2, 30-39:1
OK: ledger confere com os valores esperados.
```

```
$ python3 scripts/gerar_dashboard.py --check
AVISO dedup: par(es) com conteúdo idêntico e jk diferente (duplicata contada 2 vezes): ['El Misti Hostels / V&D Servicos de marketing e turismo ltda']
AVISO dedup: 7 linha(s) sem jk — unicidade NÃO VERIFICÁVEL (D3).
OK: dashboard confere — 26 avaliadas, 1 nota(s) 80+, 5 nota(s) 70-79, 1 enviada(s), 0 resposta(s).
Modo --check: nada foi escrito.
```

```
$ python3 scripts/gerar_dashboard.py
OK: dashboard confere — 26 avaliadas, 1 nota(s) 80+, 5 nota(s) 70-79, 1 enviada(s), 0 resposta(s).
Escrito: AUTOMAÇÕES/AUTOMACAO_001/DASHBOARD.md (12158 caracteres)
```

```
$ python3 scripts/gerar_graficos.py
Distribuição: {'80-89': 1, '70-79': 5, '60-69': 10, '50-59': 7, '40-49': 2, '30-39': 1}
Funil: 26 avaliadas -> 1 nota(s) 80+ -> 1 enviada(s) -> 0 resposta(s) -> 0 entrevista(s)
Por checagem: 2026-12-04 20h32: 9, 2026-12-05 02h32: 5, 2026-12-05 08h32: 12
Escrito: .../IMAGENS/distribuicao-notas.svg (2945 caracteres)
Escrito: .../IMAGENS/funil.svg (1666 caracteres)
Escrito: .../IMAGENS/linha-temporal.svg (2223 caracteres)
```

Verificações após a regeneração:

- `DASHBOARD.md` regenerado é byte-idêntico ao anterior (`diff` sem saída): 26 avaliadas, 1 nota 80+, 5 notas 70–79, 0 respostas, distribuição 1/5/10/7/2/1. Nenhum número mudou.
- Os 3 SVGs foram validados como XML (`xml.etree.ElementTree`) e os valores conferidos: distribuição 1, 5, 10, 7, 2, 1; funil 26, 1, 1, 0, 0; linha temporal 9, 5, 12.
- Workflow `.github/workflows/validate.yml` validado com `yaml.safe_load` (YAML válido) e com conferência estrutural das chaves e dos passos.
- O `--check` falha (exit 1) se qualquer número do ledger divergir dos valores esperados ou se o dashboard gerado diferir do commitado — número errado não é publicado.
- Privacidade: antes de copiar o ledger para `dados/vagas-avaliadas.md`, foi verificado que ele não contém nome completo, telefone, CPF, data de nascimento, endereço completo nem currículos em PDF (só o primeiro nome "Gabriel"). Cópia byte-idêntica ao ledger de origem.

## Atualização do template — 2026-12-05 (v0.3.0)

Após a criação das Issues #1–#5, o template em `scripts/gerar_dashboard.py` foi atualizado: linha de Issues no snapshot, seção 7, referências aos gráficos em `IMAGENS/` e divergências D1, D2 e D4 marcadas como corrigidas. O script recusou escrever enquanto o gerado diferia do commitado (regra de segurança) e, após conferir que a única diferença era o texto do template, o dashboard foi regenerado com os números verificados: `gerar_dashboard.py --check` passa (26 avaliadas, 1 nota 80+, 5 notas 70–79, 1 enviada, 0 respostas; DASHBOARD.md com 12.372 caracteres).

## Execução datada — 2026-12-10 (Fase D)

Comandos executados de verdade em cópia local segura dos arquivos do
repositório (commit base `1362735`, branch `main`), Python 3.12.3,
somente biblioteca padrão. Os modos `--check` não escrevem arquivos;
nenhum dado operacional foi alterado. Caminhos nas saídas resumidos
para a forma relativa do repositório.

```
$ python3 AUTOMAÇÕES/AUTOMACAO_001/scripts/pontuacao.py --check
AVISO dedup: par(es) com conteúdo idêntico e jk diferente (duplicata contada 2 vezes): ['El Misti Hostels / V&D Servicos de marketing e turismo ltda']
AVISO dedup: 5 linha(s) sem jk — unicidade NÃO VERIFICÁVEL (D3).
Checagens: 21 (9, 5, 12, 17, 1, 2, 3, 3, 0, 0, 1, 0, 9, 5, 7, 5, 1, 30, 3, 3, 6)
Total nas checagens: 122
Pré-monitoramento: 3 linhas
Notas 80+: 2 | 70-79: 9 | descartadas: 111
Enviadas: 2 | Respostas: 1 | Entrevistas: 0
Distribuição: 80-89:2, 70-79:9, 60-69:37, 50-59:49, 40-49:18, 30-39:6, 20-29:1
OK: ledger confere com os valores esperados.
exit=0
```

```
$ python3 AUTOMAÇÕES/AUTOMACAO_001/scripts/gerar_dashboard.py --check
OK: dashboard confere — 122 avaliadas, 2 nota(s) 80+, 9 nota(s) 70-79, 2 enviada(s), 1 resposta(s).
Modo --check: nada foi escrito.
exit=0

$ python3 AUTOMAÇÕES/AUTOMACAO_001/scripts/gerar_graficos.py --check
Distribuição: {'80-89': 2, '70-79': 9, '60-69': 37, '50-59': 49, '40-49': 18, '30-39': 6, '20-29': 1}
Funil: 122 avaliadas -> 2 nota(s) 80+ -> 2 enviada(s) -> 1 resposta(s) -> 0 entrevista(s)
Modo --check: nada foi escrito.
exit=0

$ python3 AUTOMAÇÕES/AUTOMACAO_002/scripts/validar_imoveis.py --check
  ALUGUEL: 8 (esperado 8)
  APTO: 35 (esperado 35)
  CASA: 46 (esperado 46)
  TERRENO: 20 (esperado 20)
Total de achados: 109 (esperado 109)
OK: dados/imoveis.md confere — contagens, preços, links e privacidade.
exit=0
```

Testes unitários adicionados em `scripts/test_pontuacao.py` (unittest,
somente biblioteca padrão; cobrem pontuação/tetos, classificação pelo
corte, faixa, chave de dedup com jk e fallback, e `parse_ledger` com
ledger sintético, incluindo escape `\|` e nota preliminar — não leem
nem escrevem o ledger real):

```
$ python3 -m unittest discover -s "AUTOMAÇÕES/AUTOMACAO_001/scripts" -p "test_*.py" -v
Ran 12 tests in 0.003s
OK
exit=0
```

(Tempo de execução varia entre execuções; o resultado registrado é
12 testes, OK, exit 0.)

### Pendência documentada — `ESPERADO` hardcoded

Os valores esperados do ledger estão fixos no código
(`ESPERADO` em `scripts/pontuacao.py`, atualizado a cada consolidação).
Refatorar isso agora **não** foi feito de propósito: o baseline da
validação da Automação 001 está congelado até a revisão de
12/12/2026, e trocar o instrumento de medição antes quebraria a
comparação antes/depois. Reavaliar a refatoração somente após essa
revisão.
