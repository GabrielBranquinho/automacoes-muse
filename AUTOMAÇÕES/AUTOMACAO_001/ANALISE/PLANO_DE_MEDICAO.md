# Plano de medição — Automação 001
## Triagem agêntica de vagas industriais (Indeed)

- Automação: AUTOMACAO_001
- Versão do plano: 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
- Estado: EXECUTADO (criado) e VERIFICADO (números conferidos no ledger, na planilha e no GitHub em 2026-12-05, 11h15)
- Frequência de atualização deste plano: na consolidação diária da 001 (20h), somente quando houver mudança de pergunta, decisão ou indicador

## Regra de cadência

A frequência de atualização é específica por automação. A 001 é diária, às 20h.
Cada automação futura define o seu próprio período quando for implementada.
Nunca herdar a cadência da 001 para outra automação.

## Matriz perguntas / decisões / dados / indicadores

| # | Pergunta | Decisão que apoia | Indicador | Fórmula | Fonte canônica | Frequência |
|---|---|---|---|---|---|---|
| P1 | Quantas vagas entram e quantas viram candidatura? | Expandir a fonte (LinkedIn, etc.) ou manter só Indeed | Avaliadas/dia; 80+/avaliadas; enviadas/80+ | Contagem do ledger por checagem | Ledger + aba VAGAS | Diária, na consolidação das 20h |
| P2 | O corte 80 está acertando? | Manter, subir ou baixar o corte; ajustar pesos | Nota preliminar × nota final por vaga; falso 80+ | Contagem por vaga com as duas notas | Ledger + TESTES.md | Semanal, na revisão |
| P3 | Uma mudança melhorou o resultado? | Manter ou reverter o ajuste | 80+ antes/depois; descarte por experiência antes/depois | Comparação por período, com data da mudança registrada | Ledger + CHANGELOG | A cada mudança + semanal |
| P4 | Onde está o resultado? | Focar num tipo de vaga ou manter a busca ampla | 80+ por CV, região, salário e cargo | Contagem por dimensão | Ledger + aba VAGAS | Semanal |
| P5 | A automação perde vaga? | Corrigir a fonte ou aceitar a limitação | Cobertura; bloqueios por tipo; issues abertas | Buscas incompletas / total de buscas | Ledger + LIMITAÇÕES.md | Diária |
| P6 | Quanto custa em tempo? | Vale o esforço? | Minutos por checagem; minutos por candidatura | Tempo registrado por execução | Registro de execução | Quando houver medição |

## Estado atual de cada pergunta (2026-12-05, 11h15)

- P1: VERIFICADO com 3 checagens. 26 linhas avaliadas no ledger (9 + 5 + 12). 1 com 80+ enviada. 0 respostas até 5/12 às 08h32.
- P2: PARCIALMENTE VERIFICADO. Um caso com as duas notas: Savixx, 82 preliminar → cerca de 55 final. Dois casos pendentes: Flexpoli (74) e Cladtek (68), sem leitura completa do anúncio exato.
- P3: NÃO VERIFICÁVEL. A inclusão dos termos de nível de entrada aconteceu antes da primeira checagem; não existe período "antes" medido para comparar. Registrar a data de cada mudança futura.
- P4: NÃO VERIFICÁVEL como taxa. Com 1 vaga enviada, apresentar contagens, não taxas por CV, região, salário ou cargo.
- P5: VERIFICADO. Cobertura incompleta em 4 buscas na checagem de 5/12 às 08h32; 3 erros classificados (ver LIMITACOES_ANALITICAS.md).
- P6: NÃO MEDIDO. Tempos por checagem existem na aba EXECUÇÕES (≈11, ≈3 e ≈5 min), mas são aproximações do registro, não medição por etapa. A candidatura SILIMED levou 32 min no navegador (09h05–09h37), um único caso. Tempo economizado: NÃO ESTIMADO, sem referência manual medida.

## O que este plano não cobre

- Análise econômica (tipo E do Perplexity): proposta, sem dados. Só entra quando P6 tiver medição.
- Análise preditiva (tipo H): proposta futura. Não usar com 26 linhas avaliadas.
- Comparação entre automações: só existe a 001. A estrutura deste plano se repete por automação futura, com a sua própria pergunta e frequência.
