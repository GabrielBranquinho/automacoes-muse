# Métricas — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Valores de referência: 2026-12-05, 11h15. Fontes: ledger, aba VAGAS, aba EXECUÇÕES, TESTES.md

## Como ler este arquivo

- Cada métrica tem definição operacional, fórmula, denominador e estado.
- "Sem base" significa: o número existe, mas é pequeno demais para virar taxa pública.
- Nenhuma taxa é publicada sem o numerador e o denominador ao lado.

## Métricas de volume e funil

| Métrica | Definição | Fórmula | Valor em 2026-12-05, 11h15 | Estado |
|---|---|---|---|---|
| Avaliadas com descrição completa | Linhas avaliadas no ledger nas 3 checagens | Contagem do ledger | 26 (9 + 5 + 12) | VERIFICADO |
| Vagas únicas avaliadas | Vagas distintas, sem duplicata | Contagem por jk único | NÃO VERIFICÁVEL — 7 linhas sem jk; 1 duplicata de anúncio contada 2 vezes (ver QUALIDADE_DOS_DADOS.md, D3) | NÃO VERIFICÁVEL |
| Notas 80+ | Linhas com nota final 80 ou mais | Contagem do ledger | 1 (SILIMED, 83) | VERIFICADO |
| Notas 70–79 | Linhas com nota final de 70 a 79 | Contagem do ledger | 5 | VERIFICADO |
| Descartadas abaixo de 70 | Linhas com nota final abaixo de 70 | Contagem do ledger | 20 | VERIFICADO |
| Percentual 80+ | 80+ / avaliadas | 1 / 26 | 3,8% — sem base estatística, não usar como taxa pública | Cálculo, sem base |
| Candidaturas enviadas | Envios confirmados | Contagem de confirmações | 1 (SILIMED, 5/12, Sólides 962940, Etapa 1/3) | VERIFICADO |
| Conversão 80+ → enviadas | Enviadas / vagas 80+ | 1 / 1 | 100% — 1 caso, sem base | Cálculo, sem base |
| Respostas de recrutadores | Respostas recebidas após candidatura | Contagem no Gmail | 0 até 5/12 às 08h32; nenhuma candidatura havia sido enviada antes da SILIMED | VERIFICADO |
| Entrevistas | Convites com data e hora | Contagem de convites | 0 | VERIFICADO |

## Métricas de qualidade da pontuação

| Métrica | Definição | Valor em 2026-12-05, 11h15 | Estado |
|---|---|---|---|
| Nota preliminar × final | Pares de notas da mesma vaga | 1 par: Savixx 82 → cerca de 55 | VERIFICADO |
| Falso 80+ | Nota preliminar 80+ que cai abaixo de 80 após leitura completa | 1 (Savixx) | VERIFICADO |
| Notas preliminares sem leitura completa | Flexpoli 74, Cladtek 68 | 2 pendentes | BLOQUEADO (leitura pendente) |
| Motivo de descarte mais frequente | Contagem de motivos nas 20 descartadas | Exigência de experiência comprovada é o motivo mais citado; contagem exata por motivo ainda não tabulada — ver backlog | PARCIAL |

## Métricas de confiabilidade

| Métrica | Definição | Valor em 2026-12-05, 11h15 | Estado |
|---|---|---|---|
| Cobertura de buscas | Buscas com leitura completa / total de buscas | Checagem 5/12 08h32: 4 buscas incompletas (eletromecânico, desenhista, trainee, auxiliar de produção industrial); denominador total de buscas não registrado — cobertura NÃO VERIFICÁVEL como percentual | NÃO VERIFICÁVEL (percentual) |
| Bloqueios por tipo | Login recusado, Profiler, cobertura, site fora | 3 erros classificados (ver LIMITACOES_ANALITICAS.md) | VERIFICADO |
| Tempo por checagem | Duração registrada na aba EXECUÇÕES | ≈11 min (4/12 20h32), ≈3 min (5/12 02h32), ≈5 min (5/12 08h32) — aproximações, não medição por etapa | PARCIAL |
| Tempo por candidatura | Duração da candidatura no navegador | 32 min, 1 caso (SILIMED, 09h05–09h37) | VERIFICADO (1 caso) |
| Tempo economizado | Tempo manual de referência menos tempo da automação | NÃO ESTIMADO — sem referência manual medida | NÃO VERIFICÁVEL |

## Métricas por dimensão (contagens, não taxas)

| Dimensão | Contagem de avaliadas | 80+ | Estado |
|---|---|---|---|
| CV A (Técnico em Química) | 1 enviada (SILIMED) | 1 | VERIFICADO (contagem) |
| CV B, C, D | 3 vagas 70–79 com CV indicado (IB NDT: C, B, D) + 1 (Atento, B) | 0 | VERIFICADO (contagem) |
| Santa Cruz, RJ | 4 avaliadas (3 IB NDT + 1 Ternium Soldador) | 0 | VERIFICADO (contagem) |
| Vigário Geral / Centro e entorno | 1 (SILIMED, Vigário Geral) | 1 | VERIFICADO (contagem) |
| Salário não informado (literal) | 7 das 26 | 0 | VERIFICADO (contagem) |
| Salário só na entrevista ou "a combinar" | 5 das 26 | 0 | VERIFICADO (contagem) |

Taxas por CV, região, salário ou cargo: não calcular com 1 envio. Apresentar contagens.

## O que não é métrica

- Nota 83 não é 83% de chance de aprovação. A nota mede aderência ao perfil, não probabilidade.
- 32 minutos de navegador não equivalem a 32 minutos de trabalho humano economizado.
- Ausência de resposta do recrutador não é rejeição. A SILIMED está em Etapa 1/3, aguardando retorno.
