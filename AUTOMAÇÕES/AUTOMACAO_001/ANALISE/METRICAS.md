# Métricas — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Valores de referência: 2026-12-08, 20h04. Fontes: ledger, aba VAGAS, aba EXECUÇÕES, TESTES.md, Gmail, Notion, Drive
## Atualização: análise contínua de 2026-12-08, 21h01 (subagente de análise)

## Como ler este arquivo

- Cada métrica tem definição operacional, fórmula, denominador e estado.
- "Sem base" significa: o número existe, mas é pequeno demais para virar taxa pública.
- Nenhuma taxa é publicada sem o numerador e o denominador ao lado.

## Métricas de volume e funil

| Métrica | Definição | Fórmula | Valor em 2026-12-08, 20h04 | Estado |
|---|---|---|---|---|
| Avaliadas com descrição completa | Linhas avaliadas no ledger nas 17 checagens | Contagem do ledger | 80 (9 + 5 + 12 + 17 + 1 + 2 + 3 + 3 + 0 + 0 + 1 + 0 + 9 + 5 + 7 + 5 + 1) | VERIFICADO |
| Total pontuado | Linhas com nota (checagens + pré-monitoramento) | Contagem do ledger | 83 (80 + 3 pré); +1 manual Infojobs sem nota = 84 linhas no ledger do GitHub | VERIFICADO |
| Vagas únicas avaliadas | Vagas distintas, sem duplicata | Contagem por descrição | 82 (83 linhas − 1 duplicata El Misti/V&D, mesma descrição) | VERIFICADO (por descrição; por jk, NÃO VERIFICÁVEL — 5 linhas sem jk no texto do ledger/GitHub; planilha mostra 3 — ver D19) |
| Notas 80+ | Linhas com nota final 80 ou mais | Contagem do ledger | 2 (SILIMED, 83; AGR RH, 81) | VERIFICADO |
| Notas 70–79 | Linhas com nota final de 70 a 79 | Contagem do ledger | 9 (8 nas checagens + 1 pré: Flexpoli 75) | VERIFICADO |
| Descartadas abaixo de 70 | Linhas com nota final abaixo de 70 | Contagem do ledger | 72 (70 nas checagens + 2 pré: Savixx ~55, Cladtek 51) | VERIFICADO |
| Percentual 80+ | 80+ / pontuadas | 2 / 83 | 2,4% — sem base estatística, não usar como taxa pública | Cálculo, sem base |
| Candidaturas enviadas | Envios confirmados | Contagem de confirmações | 2 (SILIMED, 5/12, Sólides 962940, Etapa 1/3; AGR RH, 8/12, Indeed, aguardando retorno) | VERIFICADO |
| Conversão 80+ → enviadas | Enviadas / vagas 80+ | 2 / 2 | 100% — 2 casos, sem base | Cálculo, sem base |
| Respostas de recrutadores | Respostas recebidas após candidatura | Contagem no Gmail | 0 até 8/12 às 21h03 | VERIFICADO |
| Entrevistas | Convites com data e hora | Contagem de convites | 0 | VERIFICADO |

Após a data de corte, a checagem de 08/12, 20h32 (VERIFICADO no ledger
local e nas abas VAGAS/EXECUÇÕES; seção no GitHub pendente — D21) soma
+30 pontuadas (1 em 70–79, 29 descartadas): total local 113 pontuadas,
101 descartadas, 112 únicas por descrição. Ver RESULTADOS.md.

## Métricas de qualidade da pontuação

| Métrica | Definição | Valor em 2026-12-08, 20h04 | Estado |
|---|---|---|---|
| Nota preliminar × final | Pares de notas da mesma vaga | 3 pares: Savixx 82 → cerca de 55; Flexpoli 74 → 75; Cladtek 68 → 51 | VERIFICADO |
| Falso 80+ | Nota preliminar 80+ que cai abaixo de 80 após leitura completa | 1 (Savixx) | VERIFICADO |
| Notas preliminares sem leitura completa | Flexpoli 74, Cladtek 68 | 0 pendentes — releituras concluídas em 05/12 às 14h35 (ledger e planilha); registro no TESTES.md pendente (D8) | VERIFICADO (leitura); registro pendente |
| Motivo de descarte mais frequente | Contagem de motivos nas 72 descartadas | Exigência de experiência comprovada é o motivo mais citado; contagem exata por motivo ainda não tabulada — ver backlog | PARCIAL |

## Métricas de confiabilidade

| Métrica | Definição | Valor em 2026-12-08, 20h04 | Estado |
|---|---|---|---|
| Cobertura de buscas | Buscas com leitura completa / total de buscas | Lacuna das 08h32 resolvida em 14h32 (12 termos enumerados por completo, 84 cartões); checagens recentes com limitação registrada (cabeçalhos do Indeed maiores que os cartões principais, inclusive 08/12, 14h32); denominador total de buscas por checagem não registrado — cobertura NÃO VERIFICÁVEL como percentual | NÃO VERIFICÁVEL (percentual) |
| Bloqueios por tipo | Login recusado, Profiler, cobertura, site fora | 5 erros classificados E1–E5 (ver LIMITACOES_ANALITICAS.md); E2 e E3 resolvidos; E1 segue aberto | VERIFICADO |
| Tempo por checagem | Duração registrada na aba EXECUÇÕES | Aproximações registradas nas checagens recentes (08/12: ≈4 min às 02h32, ≈3 min às 08h32, ≈14 min às 20h32 pós-corte; 14h32 ≈2h incluindo a candidatura) — aproximações, não medição por etapa | PARCIAL |
| Tempo por candidatura | Duração da candidatura no navegador | 2 casos: SILIMED 32 min (09h05–09h37, 05/12); AGR RH ≈118 min de navegador (14h36–16h34, 08/12, coleta + candidatura) | VERIFICADO (2 casos) |
| Tempo economizado | Tempo manual de referência menos tempo da automação | NÃO ESTIMADO — sem referência manual medida | NÃO VERIFICÁVEL |
| Tempo desde a criação até a resposta | Dias/horas da criação (04/12/2026) até a resposta do recrutador | PENDENTE (não zero) — sem resposta até 08/12, 21h03; cerca de 83h26 desde o envio SILIMED (05/12, 09h37) e 4h28 desde o envio AGR RH (08/12, 16h34:50); hora da criação não registrada nas fontes, sem cálculo em horas desde a criação | PENDENTE |
| Tempo desde a criação até a entrevista | Dias/horas da criação até o convite para entrevista | PENDENTE (não zero) | PENDENTE |
| Tempo desde a criação até a contratação | Dias/horas da criação até a contratação | PENDENTE (não zero) — na contratação, fechar a análise e pausar a automação | PENDENTE |

## Métricas por dimensão (contagens, não taxas)

| Dimensão | Contagem de avaliadas | 80+ | Estado |
|---|---|---|---|
| CV A (Técnico em Química) | 1 enviada (SILIMED) | 1 | VERIFICADO (contagem) |
| CV C (Soldador) | 1 enviada (AGR RH); 1 vaga 70–79 com CV C indicado (IB NDT Soldador) | 1 | VERIFICADO (contagem) |
| CV B, D | 6 vagas 70–79 com CV indicado (B: 5, D: 1) | 0 | VERIFICADO (contagem) |
| Santa Cruz, RJ (no local) | 5 avaliadas no corte de 07/12 (3 IB NDT + 1 Ternium Soldador + 1 Cladtek, Distrito Industrial); recontagem literal na aba VAGAS em 08/12: 4 com "Santa Cruz" no local entre as 113 pontuadas locais | 0 | VERIFICADO (contagem) |
| Vigário Geral / Centro e entorno | 2 linhas com Vigário Geral na aba VAGAS (SILIMED 83 enviada; Inspetor de Controle de Qualidade SILIMED 68) | 1 | VERIFICADO (contagem na aba VAGAS, 08/12) |
| Salário não informado (literal, incluindo "(bolsa)") | 50 das 113 pontuadas locais na aba VAGAS (contagem em 08/12, incluindo a checagem pós-corte de 20h32) | 0 | VERIFICADO (contagem na aba VAGAS, 08/12) |
| Salário só na entrevista ou "a combinar" | 5 das 113 locais; mais 1 "a verificar" | 0 | VERIFICADO (contagem na aba VAGAS, 08/12) |

Taxas por CV, região, salário ou cargo: não calcular com 2 envios. Apresentar contagens.

## O que não é métrica

- Nota 83 não é 83% de chance de aprovação. A nota mede aderência ao perfil, não probabilidade.
- 32 minutos de navegador não equivalem a 32 minutos de trabalho humano economizado.
- Ausência de resposta do recrutador não é rejeição. A SILIMED está em Etapa 1/3 e a AGR RH aguarda retorno, ambas pendentes.
