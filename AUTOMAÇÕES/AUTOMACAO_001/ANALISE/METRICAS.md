# Métricas — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Valores de referência: 2026-12-10, 20h04. Fontes: ledger, aba VAGAS, aba EXECUÇÕES, TESTES.md, Gmail, Notion, Drive
## Atualização: análise contínua de 2026-12-10, 21h01 (subagente de análise)

## Como ler este arquivo

- Cada métrica tem definição operacional, fórmula, denominador e estado.
- "Sem base" significa: o número existe, mas é pequeno demais para virar taxa pública.
- Nenhuma taxa é publicada sem o numerador e o denominador ao lado.

## Métricas de volume e funil

| Métrica | Definição | Fórmula | Valor em 2026-12-10, 20h04 | Estado |
|---|---|---|---|---|
| Avaliadas com descrição completa | Linhas avaliadas no ledger nas 25 checagens | Contagem do ledger | 152 (9 + 5 + 12 + 17 + 1 + 2 + 3 + 3 + 0 + 0 + 1 + 0 + 9 + 5 + 7 + 5 + 1 + 30 + 3 + 3 + 6 + 9 + 10 + 3 + 8) | VERIFICADO |
| Total pontuado | Linhas com nota (checagens + pré-monitoramento) | Contagem do ledger | 155 (152 + 3 pré); +1 manual Infojobs sem nota = 156 linhas no ledger local e na planilha no corte | VERIFICADO |
| Vagas únicas avaliadas | Vagas distintas, sem duplicata | Contagem por descrição | 153 por descrição no corte (155 linhas − 2 pares de conteúdo idêntico com jk diferente: El Misti/V&D e GOMES/MotoChefe, contados 2 vezes) | VERIFICADO (por descrição; por jk, NÃO VERIFICÁVEL — 5 linhas sem jk no texto do ledger, efetivo pontuado sem jk = 3; planilha com 144 jk únicos no corte — ver D19) |
| Notas 80+ | Linhas com nota final 80 ou mais | Contagem do ledger | 2 (SILIMED, 83; AGR RH, 81) | VERIFICADO |
| Notas 70–79 | Linhas com nota final de 70 a 79 | Contagem do ledger | 13 (12 nas checagens + 1 pré: Flexpoli 75) | VERIFICADO |
| Descartadas abaixo de 70 | Linhas com nota final abaixo de 70 | Contagem do ledger | 140 (138 nas checagens + 2 pré: Savixx ~55, Cladtek 51) | VERIFICADO |
| Percentual 80+ | 80+ / pontuadas | 2 / 155 | 1,6% — sem base estatística, não usar como taxa pública | Cálculo, sem base |
| Candidaturas enviadas | Envios confirmados | Contagem de confirmações | 2 (SILIMED, 5/12, Sólides 962940, Etapa 1/3, sem resposta; AGR RH, 8/12, Indeed, com respostas em 09/12 e 10/12) | VERIFICADO |
| Conversão 80+ → enviadas | Enviadas / vagas 80+ | 2 / 2 | 100% — 2 casos, sem base | Cálculo, sem base |
| Respostas de recrutadores | Respostas recebidas após candidatura | Contagem no Gmail | 1 candidatura com resposta até 10/12 às 21h03 (AGR RH, 09/12, 15h03:55 e 10/12, 09h01:11; conteúdo NÃO VERIFICÁVEL pelo e-mail) | VERIFICADO (existência) |
| Entrevistas | Convites com data e hora | Contagem de convites | 1 informada pelo responsável (10/12, 09:00; sem convite verificado no Gmail; resultado pendente, não zero) | EXECUTADO (informado) / NÃO VERIFICÁVEL (Gmail) |

Após a data de corte, a checagem de 10/12, 20h32 (VERIFICADO nas abas
VAGAS/EXECUÇÕES da planilha e no ledger operacional local) soma +12
pontuadas, todas descartadas abaixo de 70: total na planilha 167
pontuadas, 152 descartadas, 13 em 70–79. Ver RESULTADOS.md.

## Métricas de qualidade da pontuação

| Métrica | Definição | Valor em 2026-12-10, 20h04 | Estado |
|---|---|---|---|
| Nota preliminar × final | Pares de notas da mesma vaga | 3 pares: Savixx 82 → cerca de 55; Flexpoli 74 → 75; Cladtek 68 → 51 | VERIFICADO |
| Falso 80+ | Nota preliminar 80+ que cai abaixo de 80 após leitura completa | 1 (Savixx) | VERIFICADO |
| Notas preliminares sem leitura completa | Flexpoli 74, Cladtek 68 | 0 pendentes — releituras concluídas em 05/12 às 14h35 (ledger e planilha); registro operacional no TESTES.md pendente (D8; seção Fase D de 10/12 não cobre as tabelas operacionais) | VERIFICADO (leitura); registro pendente |
| Motivo de descarte mais frequente | Contagem de motivos nas 140 descartadas | Exigência de experiência comprovada é o motivo mais citado; contagem exata por motivo ainda não tabulada — ver backlog | PARCIAL |

## Métricas de confiabilidade

| Métrica | Definição | Valor em 2026-12-10, 20h04 | Estado |
|---|---|---|---|
| Cobertura de buscas | Buscas com leitura completa / total de buscas | Lacuna das 08h32 resolvida em 14h32 (12 termos enumerados por completo, 84 cartões); checagens recentes com limitação registrada (cabeçalhos do Indeed maiores que os cartões principais, inclusive 08/12, 14h32); denominador total de buscas por checagem não registrado — cobertura NÃO VERIFICÁVEL como percentual | NÃO VERIFICÁVEL (percentual) |
| Bloqueios por tipo | Login recusado, Profiler, cobertura, site fora | 5 erros classificados E1–E5 (ver LIMITACOES_ANALITICAS.md); E2 e E3 resolvidos; E1 segue aberto | VERIFICADO |
| Tempo por checagem | Duração registrada na aba EXECUÇÕES | Aproximações registradas nas checagens recentes (10/12: ≈6 min às 02h32, ≈8 min de coleta às 08h32, ≈6 min às 14h32, ≈6 min às 20h32 pós-corte; 09/12: ≈5, ≈7, ≈7 e ≈8 min; 08/12, 14h32 ≈2h incluindo a candidatura) — aproximações, não medição por etapa | PARCIAL |
| Tempo por candidatura | Duração da candidatura no navegador | 2 casos: SILIMED 32 min (09h05–09h37, 05/12); AGR RH ≈118 min de navegador (14h36–16h34, 08/12, coleta + candidatura) | VERIFICADO (2 casos) |
| Tempo economizado | Tempo manual de referência menos tempo da automação | NÃO ESTIMADO — sem referência manual medida | NÃO VERIFICÁVEL |
| Tempo desde a criação até a resposta | Dias/horas da criação (04/12/2026) até a resposta do recrutador | AGR RH: 1ª resposta em 09/12, 15h03:55 — cerca de 22h29 após a confirmação de envio (08/12, 16h34:50); 2ª mensagem em 10/12, 09h01:11 — cerca de 40h26 após a confirmação; SILIMED: PENDENTE (não zero), cerca de 131h26 desde o envio (05/12, 09h37) até 10/12, 21h03; hora da criação não registrada nas fontes, sem cálculo em horas desde a criação | VERIFICADO (AGR RH) / PENDENTE (SILIMED) |
| Tempo desde a criação até a entrevista | Dias/horas da criação até o convite para entrevista | Informada pelo responsável em 10/12, 09:00 (sem convite verificado no Gmail; resultado pendente, não zero) — em data, cerca de 6 dias após a criação (04/12), sem cálculo em horas desde a criação | EXECUTADO (informado) / NÃO VERIFICÁVEL (Gmail) |
| Tempo desde a criação até a contratação | Dias/horas da criação até a contratação | PENDENTE (não zero) — na contratação, fechar a análise e pausar a automação | PENDENTE |

## Métricas por dimensão (contagens, não taxas)

| Dimensão | Contagem de avaliadas | 80+ | Estado |
|---|---|---|---|
| CV A (Técnico em Química) | 1 enviada (SILIMED) | 1 | VERIFICADO (contagem) |
| CV C (Soldador) | 1 enviada (AGR RH); 2 vagas 70–79 com CV C indicado no corte (IB NDT Soldador 70; AGR RH Soldador Temporário 73) | 1 | VERIFICADO (contagem) |
| CV B, D | 6 vagas 70–79 com CV indicado (B: 5, D: 1) | 0 | VERIFICADO (contagem) |
| Santa Cruz, RJ (no local) | Recontagem literal na aba VAGAS em 10/12, 21h03: 4 com "Santa Cruz" no local entre as 167 pontuadas da planilha (inclui a checagem pós-corte de 20h32) | 0 | VERIFICADO (contagem) |
| Vigário Geral / Centro e entorno | 2 linhas com Vigário Geral na aba VAGAS (SILIMED 83 enviada; Inspetor de Controle de Qualidade SILIMED 68) | 1 | VERIFICADO (contagem na aba VAGAS, 08/12) |
| Salário não informado (literal, incluindo "(bolsa)") | 79 das 167 pontuadas na aba VAGAS (contagem em 10/12, 21h03, incluindo a checagem pós-corte de 20h32) | 0 | VERIFICADO (contagem na aba VAGAS, 10/12) |
| Salário só na entrevista ou "a combinar" | 6 das 167 (4 "informado na entrevista" + 2 "a combinar"); mais 1 "a verificar" | 0 | VERIFICADO (contagem na aba VAGAS, 10/12) |

Taxas por CV, região, salário ou cargo: não calcular com 2 envios. Apresentar contagens.

## O que não é métrica

- Nota 83 não é 83% de chance de aprovação. A nota mede aderência ao perfil, não probabilidade.
- 32 minutos de navegador não equivalem a 32 minutos de trabalho humano economizado.
- Ausência de resposta do recrutador não é rejeição. A SILIMED está em Etapa 1/3 sem resposta (pendente); a AGR RH respondeu em 09/12 e 10/12, mas o conteúdo das mensagens não foi verificado — não afirmar etapa, aprovação/reprovação ou teor a partir do e-mail.

## Atualização 2026-12-11, 21h01

- Enviadas passa a ter dois grupos que NÃO se somam numa taxa só:
  automáticas 80+ (2) e autorizadas pelo responsável abaixo do
  corte (2, notas 74 e 78, em 11/12). Qualquer leitura futura de
  resposta/entrevista deve separar os grupos (denominadores
  distintos, decisão distinta).
- Regra de local sem bairro (11/12): local apenas "Rio de Janeiro"
  não penaliza a nota; séries antes/depois de 11/12 não são
  diretamente comparáveis no critério local sem registrar a mudança.
- Snapshot 11/12, 20h32: 187 pontuadas (2 em 80+, 20 em 70–79,
  165 abaixo de 70), 4 enviadas, 1 candidatura com resposta
  (AGR RH), 1 entrevista informada (resultado pendente),
  contratação PENDENTE. Tempo economizado: NÃO ESTIMADO.

## Atualização 2026-12-12, 21h01

Snapshot VERIFICADO 12/12 20h04: 197 pontuadas (194/33 checagens + 3 pré)
+ 1 manual = 198 linhas; 80+ 2/197; 70–79 22/197; enviadas 4
(2 automáticas 80+; 2 autorizadas 74/78); respostas 1 candidatura
(AGR RH, 2 mensagens). Contagens, não taxas públicas de conversão:
denominador de enviadas pequeno e heterogêneo (D27). Quebra por origem
passa a ser obrigatória em todo total (decisão 12/12): no corte, só
Indeed + LinkedIn tinham coleta; Gupy/Vagas.com/InfoJobs/Catho entram a
partir da checagem 20h32, ainda parcial (+9 provisórias abaixo de 70,
fora do snapshot — D28). Tempo criação (04/12) → 1ª resposta
09/12 15:03:55; → entrevista informada 10/12 09:00; → contratação
PENDENTE. SILIMED sem resposta desde 05/12 (pendente, não zero).
Tempo por checagem registrado por portal em 12/12 20h32 (7/3/4/5 min
nos 4 primeiros); tempo economizado NÃO ESTIMADO.
