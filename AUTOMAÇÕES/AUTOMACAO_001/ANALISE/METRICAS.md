# Métricas — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Valores de referência: 2026-12-07, 20h04. Fontes: ledger, aba VAGAS, aba EXECUÇÕES, TESTES.md, Gmail, Notion, Drive
## Atualização: análise contínua de 2026-12-07, 21h01 (subagente de análise)

## Como ler este arquivo

- Cada métrica tem definição operacional, fórmula, denominador e estado.
- "Sem base" significa: o número existe, mas é pequeno demais para virar taxa pública.
- Nenhuma taxa é publicada sem o numerador e o denominador ao lado.

## Métricas de volume e funil

| Métrica | Definição | Fórmula | Valor em 2026-12-07, 20h04 | Estado |
|---|---|---|---|---|
| Avaliadas com descrição completa | Linhas avaliadas no ledger nas 13 checagens | Contagem do ledger | 62 (9 + 5 + 12 + 17 + 1 + 2 + 3 + 3 + 0 + 0 + 1 + 0 + 9) | VERIFICADO |
| Total pontuado | Linhas com nota (checagens + pré-monitoramento) | Contagem do ledger | 65 (62 + 3 pré); +1 manual Infojobs sem nota = 66 linhas no ledger do GitHub | VERIFICADO |
| Vagas únicas avaliadas | Vagas distintas, sem duplicata | Contagem por descrição | 64 (65 linhas − 1 duplicata El Misti/V&D, mesma descrição) | VERIFICADO (por descrição; por jk, NÃO VERIFICÁVEL — 5 linhas sem jk no ledger/GitHub; planilha mostra 3 — ver D19) |
| Notas 80+ | Linhas com nota final 80 ou mais | Contagem do ledger | 1 (SILIMED, 83) | VERIFICADO |
| Notas 70–79 | Linhas com nota final de 70 a 79 | Contagem do ledger | 9 (8 nas checagens + 1 pré: Flexpoli 75) | VERIFICADO |
| Descartadas abaixo de 70 | Linhas com nota final abaixo de 70 | Contagem do ledger | 55 (53 nas checagens + 2 pré: Savixx ~55, Cladtek 51) | VERIFICADO |
| Percentual 80+ | 80+ / pontuadas | 1 / 65 | 1,5% — sem base estatística, não usar como taxa pública | Cálculo, sem base |
| Candidaturas enviadas | Envios confirmados | Contagem de confirmações | 1 (SILIMED, 5/12, Sólides 962940, Etapa 1/3) | VERIFICADO |
| Conversão 80+ → enviadas | Enviadas / vagas 80+ | 1 / 1 | 100% — 1 caso, sem base | Cálculo, sem base |
| Respostas de recrutadores | Respostas recebidas após candidatura | Contagem no Gmail | 0 até 7/12 às 21h02 | VERIFICADO |
| Entrevistas | Convites com data e hora | Contagem de convites | 0 | VERIFICADO |

Após a data de corte, a checagem de 07/12, 20h32 (VERIFICADO no ledger
local e nas abas VAGAS/EXECUÇÕES; seção no GitHub pendente — D18) soma
+5 pontuadas descartadas: total local 70 pontuadas, 60 descartadas, 69
únicas por descrição. Ver RESULTADOS.md.

## Métricas de qualidade da pontuação

| Métrica | Definição | Valor em 2026-12-07, 20h04 | Estado |
|---|---|---|---|
| Nota preliminar × final | Pares de notas da mesma vaga | 3 pares: Savixx 82 → cerca de 55; Flexpoli 74 → 75; Cladtek 68 → 51 | VERIFICADO |
| Falso 80+ | Nota preliminar 80+ que cai abaixo de 80 após leitura completa | 1 (Savixx) | VERIFICADO |
| Notas preliminares sem leitura completa | Flexpoli 74, Cladtek 68 | 0 pendentes — releituras concluídas em 05/12 às 14h35 (ledger e planilha); registro no TESTES.md pendente (D8) | VERIFICADO (leitura); registro pendente |
| Motivo de descarte mais frequente | Contagem de motivos nas 55 descartadas | Exigência de experiência comprovada é o motivo mais citado; contagem exata por motivo ainda não tabulada — ver backlog | PARCIAL |

## Métricas de confiabilidade

| Métrica | Definição | Valor em 2026-12-06, 20h04 | Estado |
|---|---|---|---|
| Cobertura de buscas | Buscas com leitura completa / total de buscas | Lacuna das 08h32 resolvida em 14h32 (12 termos enumerados por completo, 84 cartões); checagens de 14h32 e 18h37 sem lacuna registrada; denominador total de buscas por checagem não registrado — cobertura NÃO VERIFICÁVEL como percentual | NÃO VERIFICÁVEL (percentual) |
| Bloqueios por tipo | Login recusado, Profiler, cobertura, site fora | 3 erros classificados (ver LIMITACOES_ANALITICAS.md); E2 e E3 resolvidos; E1 segue aberto | VERIFICADO |
| Tempo por checagem | Duração registrada na aba EXECUÇÕES | ≈11 min (4/12 20h32), ≈3 min (5/12 02h32), ≈5 min (5/12 08h32) — aproximações, não medição por etapa; durações de 14h32, 18h37 e 20h32 não registradas | PARCIAL |
| Tempo por candidatura | Duração da candidatura no navegador | 32 min, 1 caso (SILIMED, 09h05–09h37) | VERIFICADO (1 caso) |
| Tempo economizado | Tempo manual de referência menos tempo da automação | NÃO ESTIMADO — sem referência manual medida | NÃO VERIFICÁVEL |
| Tempo desde a criação até a resposta | Dias/horas da criação (04/12/2026) até a resposta do recrutador | PENDENTE (não zero) — sem resposta até 07/12, 21h02; cerca de 59h25 desde o envio (05/12, 09h37); hora da criação não registrada nas fontes, sem cálculo em horas desde a criação | PENDENTE |
| Tempo desde a criação até a entrevista | Dias/horas da criação até o convite para entrevista | PENDENTE (não zero) | PENDENTE |
| Tempo desde a criação até a contratação | Dias/horas da criação até a contratação | PENDENTE (não zero) — na contratação, fechar a análise e pausar a automação | PENDENTE |

## Métricas por dimensão (contagens, não taxas)

| Dimensão | Contagem de avaliadas | 80+ | Estado |
|---|---|---|---|
| CV A (Técnico em Química) | 1 enviada (SILIMED) | 1 | VERIFICADO (contagem) |
| CV B, C, D | 7 vagas 70–79 com CV indicado (B: 5, C: 1, D: 1) | 0 | VERIFICADO (contagem) |
| Santa Cruz, RJ (no local) | 5 avaliadas (3 IB NDT + 1 Ternium Soldador + 1 Cladtek, Distrito Industrial) | 0 | VERIFICADO (contagem) |
| Vigário Geral / Centro e entorno | 1 (SILIMED, Vigário Geral) | 1 | VERIFICADO (contagem) |
| Salário não informado (literal, incluindo "(bolsa)") | 29 das 65 pontuadas no corte (33 das 70 locais pós-corte) | 0 | VERIFICADO (contagem na aba VAGAS, 07/12) |
| Salário só na entrevista ou "a combinar" | 5 das 65; mais 1 "a verificar" (R$ 258.513/ano) | 0 | VERIFICADO (contagem) |

Taxas por CV, região, salário ou cargo: não calcular com 1 envio. Apresentar contagens.

## O que não é métrica

- Nota 83 não é 83% de chance de aprovação. A nota mede aderência ao perfil, não probabilidade.
- 32 minutos de navegador não equivalem a 32 minutos de trabalho humano economizado.
- Ausência de resposta do recrutador não é rejeição. A SILIMED está em Etapa 1/3, aguardando retorno.
