#!/usr/bin/env python3
"""Automação 001 — Regenera DASHBOARD.md a partir do ledger.

Somente biblioteca padrão do Python 3.12 (argparse, difflib, re, sys,
pathlib). Lê dados/vagas-avaliadas.md, calcula os números e regenera
DASHBOARD.md a partir do template embutido abaixo, que preserva as
seções e o texto do dashboard atual; apenas os valores calculados são
substituídos.

Os tempos medidos (seção 8) não vêm do ledger: são constantes do
dashboard atual e são verificados, não recalculados.

Regra de segurança: se os números calculados divergirem dos valores
esperados em pontuacao.py (ESPERADO, atualizado a cada consolidação),
o script PARA e reporta a divergência em
vez de publicar número errado — tanto em --check quanto na escrita.

Uso:
  python3 scripts/gerar_dashboard.py --check   # só verifica, sem escrever
  python3 scripts/gerar_dashboard.py           # regenera DASHBOARD.md
"""

import argparse
import difflib
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pontuacao import (  # noqa: E402
    LEDGER,
    empresa_curta,
    estatisticas,
    local_curto,
    parse_ledger,
    vaga_curta,
    verificar,
)

BASE = Path(__file__).resolve().parent.parent
DASHBOARD = BASE / "DASHBOARD.md"

# Tempos medidos (seção 8 do dashboard): constantes verificadas, não
# recalculadas — não existem no ledger. Se sumirem do template, --check falha.
TEMPOS_ESPERADOS = ["Tempo por checagem", "32 min", "09h05"]

TEMPLATE = '# Dashboard — Automação 001\n## Triagem agêntica de vagas industriais (Indeed + LinkedIn)\n\n- Automação: AUTOMACAO_001\n- Versão: 1.0.0 — criado em 2026-12-05, por decisão do Gabriel ("Sim, criar agora")\n- Data de corte: 2026-12-12, 20h04 (consolidação diária; checagens até 12/12 14h32, primeira com Indeed + LinkedIn; revisão de 12/12/2026 encerrou o baseline congelado da validação)\n- Fontes: ledger `vagas-avaliadas.md`, planilha Muse_Registro_Operacional (abas VAGAS e EXECUÇÕES), Notion "Automações Muse: Central", GitHub (TESTES.md e pasta ANALISE/)\n- População: linhas avaliadas nas 33 checagens do monitoramento (de 04/12 20h32 a 12/12 14h32, a cada 6h, mais a checagem extra de 05/12 18h37). Total do ledger: {total_ledger} linhas pontuadas ({total} nas checagens + {pre} pré-monitoramento, com leitura completa nas 3 linhas); +1 registro manual Infojobs sem nota (Pro Master), fora das pontuadas.\n- Atualização: na consolidação diária da 001 (20h), somente quando houver mudança.\n- Detalhes e metodologia: `ANALISE/RESULTADOS.md`, `ANALISE/METRICAS.md`, `ANALISE/METODOLOGIA.md`, `ANALISE/QUALIDADE_DOS_DADOS.md`, `ANALISE/LIMITACOES_ANALITICAS.md`.\n\n## Regra de leitura\n\n- Todo número traz data de corte, fonte e população. Sem isso, não vai para a versão pública.\n- Estados: PROPOSTO, CONFIGURADO, EXECUTADO, VERIFICADO, BLOQUEADO, NÃO VERIFICÁVEL.\n- "{total} avaliadas" significa {total} linhas avaliadas nas checagens. "{total} vagas únicas" é NÃO VERIFICÁVEL (ver D3 em QUALIDADE_DOS_DADOS.md).\n- Nota 83 não é 83% de chance de aprovação. A nota mede aderência ao perfil, não probabilidade.\n- Ausência de resposta do recrutador não é rejeição. Até 12/12/2026, 20h04: SILIMED em Etapa 1/3, sem resposta; AGR RH enviou 2 mensagens (09/12, 15h03:55 e 10/12, 09h01:11), conteúdo só visível na conta Indeed, com entrevista em 10/12 informada por Gabriel (sem convite verificado no Gmail); Caderno Nacional (11/12, 15h19) e FLEXPOLI (11/12, 15h26) aguardando retorno.\n- Nenhuma taxa, previsão ou economia de tempo com estes números: 4 envios não sustentam taxa.\n\n## Snapshot\n\n| Indicador | Valor | Estado |\n|---|---|---|\n| Avaliadas (33 checagens) | {total} linhas ({checagens_soma}) | VERIFICADO |\n| Vagas únicas | NÃO VERIFICÁVEL (5 linhas com "sem jk capturado" no texto do ledger; 2 com jk recuperado em 07/12/2026 — Atento Brasil, nota 71, e Ajudante Geral Cordovil, nota 79; efetivo pontuado sem jk = 3 — Guerbet, Radix e Brava Energia; +1 registro manual sem jk — Pro Master; 3 pares com conteúdo idêntico e jk diferente contados 2 vezes (El Misti/V&D e GOMES/MotoChefe ×2); unicidade não comprovável — D3) | NÃO VERIFICÁVEL |\n| Notas 80+ | {n80} ({vaga80}) | VERIFICADO |\n| Notas 70–79 | {n70} | VERIFICADO |\n| Descartadas abaixo de 70 | {descartadas} | VERIFICADO |\n| Candidaturas enviadas | {enviadas} (SILIMED, 05/12, Sólides 962940, Etapa 1/3, sem resposta até 12/12/2026, 20h04; AGR RH Ajudante de Soldador, 08/12, Indeed, CV C, mensagens do recrutador em 09/12, 15h03:55 e 10/12, 09h01:11; Caderno Nacional Auxiliar de Manutenção, nota 74, 11/12 15h19, CV B; FLEXPOLI Mecânico, nota 78 após reavaliação, 11/12 15h26, Indeed, CV B — as duas últimas abaixo do corte 80, por decisão de Gabriel) | VERIFICADO |\n| Respostas de recrutadores | {respostas} mensagens da AGR RH (09/12, 15h03:55 e 10/12, 09h01:11; e-mails são só notificações do Indeed — conteúdo e etapa NÃO verificáveis a partir do e-mail) | VERIFICADO (existência); conteúdo NÃO VERIFICÁVEL |\n| Entrevistas | {entrevistas} com convite verificável no Gmail (entrevista AGR RH em 10/12 informada por Gabriel, sem convite no Gmail) | VERIFICADO |\n| Issues no GitHub | 5 criadas em 2026-12-05 (E1 #1 aberta; E2 #2 e E3 #3 resolvidas; backlog #4 e #5 abertas) | VERIFICADO |\n| Cobertura | Lacuna das 08h32 resolvida em 05/12 14h32 (12 termos enumerados por completo, 84 cartões); checagens seguintes com limitação registrada (cabeçalhos do Indeed maiores que os cartões principais exibidos); percentual NÃO VERIFICÁVEL (denominador não registrado) | VERIFICADO |\n| Validação | 1 semana, até 12/12/2026; revisão realizada em 12/12/2026 — baseline congelado encerrado e sync do ledger liberado | VERIFICADO |\n\n## 1. Funil do período — 33 checagens\n\nPeríodo de validação, 04–12/12/2026 (9 dias, checagens a cada 6h). Funil em contagens, não em taxas.\n\n| Etapa | Contagem | Fonte |\n|---|---|---|\n| Avaliadas com descrição completa | {total} linhas | Ledger, 33 checagens |\n| Notas 80+ | {n80} | Ledger |\n| Candidaturas enviadas | {enviadas} | Ledger + confirmações Sólides (SILIMED), Indeed (AGR RH e FLEXPOLI) e Caderno Nacional |\n| Respostas de recrutadores | {respostas} | Gmail, até 12/12 20h04 (conteúdo só na conta Indeed) |\n| Entrevistas (convite com data e hora) | {entrevistas} | Gmail |\n\n![Funil](IMAGENS/funil.svg)\n\nGráfico sugerido (quando houver série suficiente): funil por semana — avaliadas → 80+ → enviadas → respostas → entrevistas. Com 4 envios, preferir esta tabela.\n\nDecisão que apoia: se o volume de 80+ é suficiente ou se precisa expandir a fonte. A revisão de 12/12/2026 encerrou a validação, manteve o corte em 80 e aprovou o LinkedIn como 2º portal (primeira checagem conjunta em 12/12 14h32: 7 vagas novas, nenhuma 80+); em 12/12 à noite Gabriel aprovou validar os seis portais juntos (Indeed, LinkedIn, InfoJobs, Gupy, Catho e Vagas.com).\n\n## 2. Linha temporal por dia\n\n| Data / checagem | Avaliadas | 80+ | 70–79 | Descartadas | Enviadas na checagem |\n|---|---|---|---|---|---|\n{tabela_temporal}\n\nCandidaturas enviadas: SILIMED, 2026-12-05, 09h05–09h37, pelo navegador (Sólides 962940), Etapa 1/3, sem resposta do recrutador até 12/12/2026, 20h04; AGR RH Ajudante de Soldador (nota 81), 2026-12-08, pelo Indeed (CV C), mensagens do recrutador em 09/12, 15h03:55 e 10/12, 09h01:11 (conteúdo somente na conta Indeed); Caderno Nacional Auxiliar de Manutenção (nota 74), 2026-12-11, 15h19, pelo site da empresa (CV B); FLEXPOLI Mecânico (nota 78 após reavaliação; vaga pré-monitoramento), 2026-12-11, 15h26, pelo Indeed (CV B). Total de envios até a data de corte: {enviadas}. Na coluna "Enviadas na checagem" só conta envio feito durante a checagem (AGR RH, 08/12 14h32); os demais foram fora das checagens.\n\n![Linha temporal](IMAGENS/linha-temporal.svg)\n\nGráfico sugerido: linha por dia com duas séries — avaliadas e 80+. Com 9 dias, preferir esta tabela. Não afirmar causa para a variação de volume entre checagens (sem período de comparação).\n\n## 3. Distribuição das notas finais\n\nContagem conferida nota por nota no ledger. Soma: {soma_dist} = {total}.\n\n| Faixa de nota | Quantidade |\n|---|---|\n{tabela_distribuicao}\n\n![Distribuição das notas](IMAGENS/distribuicao-notas.svg)\n\nGráfico sugerido: histograma / barras por faixa. Com {total} linhas, esta tabela já basta para a versão pública.\n\n### Qualidade da pontuação — preliminar × final\n\n| Vaga | Nota preliminar | Nota final | Variação |\n|---|---|---|---|\n| Savixx — Eletromecânico Industrial | 82 | cerca de 55 | −27 |\n| Flexpoli — Mecânico de Manutenção Industrial | 74 | 75, depois 78 na reavaliação de 11/12 | +1, depois +4 |\n| Cladtek — Analista de Desenho Industrial | 68 | 51 | −17 |\n\nFalso 80+: 1 (Savixx). A nota preliminar não decide candidatura: sem a descrição completa, a Savixx teria sido enviada com 82.\n\nGráfico sugerido: dispersão preliminar × final, com a linha do corte 80. Com 3 pares completos, preferir esta tabela.\n\n## 4. Vagas 70–79 — só registrar (corte de candidatura: 80+)\n\n| Vaga | Empresa | Local | Nota | CV indicado |\n|---|---|---|---|---|\n{tabela_70_79}\n\nAjudante Geral, nota 79, está a 1 ponto do corte de 80. Sem experiência exigida, metalúrgica com manutenção preventiva, temporário com possibilidade de efetivação. Exceções por decisão de Gabriel em 11/12/2026: Caderno Nacional (74, na tabela acima) e FLEXPOLI Mecânico pré-monitoramento (78 após reavaliação, fora das checagens) foram candidatadas abaixo do corte; a FLEXPOLI Auxiliar de Mecânico (78, checagem de 11/12 20h32) é vaga distinta e não foi candidatada.\n\n## 5. Comparativo por CV, região e salário — contagens, não taxas\n\nCom 4 envios, não calcular taxas por dimensão. Apresentar contagens.\n\n### Por CV indicado\n\n| CV | Avaliadas com CV indicado | 80+ |\n|---|---|---|\n| A (Técnico em Química) | {cv_a_n} | {cv_a_80} |\n| B (Mecânico) | {cv_b_n} | {cv_b_80} |\n| C (Soldador) | {cv_c_n} | {cv_c_80} |\n| D (Caldeireiro) | {cv_d_n} | {cv_d_80} |\n| Sem CV indicado | {cv_sem_n} | {cv_sem_80} |\n\n### Por região (contagens)\n\n| Região / local | Avaliadas | 80+ |\n|---|---|---|\n| Santa Cruz, RJ | {reg_sc_n} | {reg_sc_80} |\n| Vigário Geral, RJ | {reg_vg_n} | {reg_vg_80} |\n| Madureira, RJ | {reg_mad_n} | {reg_mad_80} |\n| Cordovil, RJ | {reg_cor_n} | {reg_cor_80} |\n| Demais localidades no Rio de Janeiro | {reg_demais_n} | {reg_demais_80} |\n\n### Por faixa salarial (contagens)\n\n| Salário | Avaliadas | 80+ |\n|---|---|---|\n| Não informado (literal) | {sal_ninf_n} | {sal_ninf_80} |\n| Só na entrevista ou "a combinar" | {sal_ent_n} | {sal_ent_80} |\n| Informado (inclui {sal_piso_n} no piso de R$ 1.621,00) | {sal_inf_n} | {sal_inf_80} |\n\nGráfico sugerido: barras por CV e por região, com taxa de 80+ — somente quando houver amostra suficiente. Hoje, usar estas tabelas.\n\nDecisão que apoia: focar num tipo de vaga ou manter a busca ampla. Com estes números, ainda não há base para focar.\n\n## 6. Motivos de descarte — {descartadas} descartadas\n\nContagem exata por motivo: ainda não tabulada (backlog B2 em LIMITACOES_ANALITICAS.md). Não publicar contagem por motivo até a tabulação.\n\nMotivo mais citado na leitura do ledger: exigência de experiência comprovada acima da experiência atual (ex.: CAPEANS 2 anos, MVM 5 anos, Ternium Soldador 6G/NR13, Savixx CCM e inversores). Outros motivos presentes: fora do foco industrial (manutenção predial, produção alimentícia, comunicação visual), formação exigida acima da atual (superior completo, graduação em andamento, estar cursando técnico) e salário/local não informados.\n\nGráfico sugerido: barras ordenadas / Pareto por motivo — somente após a tabulação. Até lá, esta seção fica como texto.\n\n## 7. Erros e confiabilidade — issues\n\nDecisão do Gabriel em 2026-12-05: issues — GitHub Issues. Issues criadas em 2026-12-05 (v0.3.0): E1 #1 aberta (lacuna resolvida em 14h32, fechamento pendente); E2 #2 e E3 #3 resolvidas; backlog #4 (capturar jk) aberta e #5 (Flexpoli/Cladtek) aberta (releituras concluídas em 14h32, fechamento pendente). Os 3 erros abaixo estão classificados em `ANALISE/LIMITACOES_ANALITICAS.md` (E1–E3).\n\n| Erro | Tipo | Data | Estado | Impacto |\n|---|---|---|---|---|\n| E1 — Cobertura incompleta | Cobertura | 2026-12-05 08h32 | Resolvido em 05/12 14h32 (issue #1 segue aberta — fechamento pendente) | 4 buscas com leitura só da primeira vaga (eletromecânico, desenhista, trainee, auxiliar de produção industrial); demais resultados não avaliados; não era possível afirmar que não existe vaga 80+ oculta — lacuna resolvida em 14h32, com os 12 termos enumerados por completo (84 cartões) |\n| E2 — Login recusado | Bloqueio externo / autenticação | 2026-12-04 e 2026-12-05 | Resolvido (VERIFICADO) | Candidatura SILIMED atrasada; enviada em 05/12, 09h37, após redefinição de senha e atualização do cofre |\n| E3 — Profiler obrigatório | Bloqueio externo | 2026-12-05 | Resolvido para a SILIMED (VERIFICADO) | Candidatura travada até autorização expressa para responder o questionário, só com base no perfil documentado; o risco se repete em cada candidatura por ATS com questionário obrigatório |\n\nGráfico sugerido: linha de cobertura por dia (% de buscas completas) — somente quando o total de buscas por checagem passar a ser registrado. Hoje, o percentual é NÃO VERIFICÁVEL.\n\n## 8. Tempos medidos — medição já, desde agora\n\nDecisão do Gabriel em 2026-12-05: a medição de tempo entra já, desde agora — não só na Fase 4. Passa a ser registrada por checagem e por candidatura, por etapa, quando houver medição. Tabela tabulada até a checagem de 09/12 14h32; os tempos das checagens de 09/12 20h32 a 12/12 14h32 constam em prosa no ledger e ainda não foram tabulados aqui.\n\n| Medição | Valor | Estado |\n|---|---|---|\n| Tempo por checagem — 04/12 20h32 | ≈11 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 05/12 02h32 | ≈3 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 05/12 08h32 | ≈5 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 05/12 14h32 | ≈12 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 05/12 18h37 (alerta, fora do ciclo) | não medido — duração total não registrada; leitura do anúncio 18:36–18:37 | NÃO VERIFICÁVEL |\n| Tempo por checagem — 05/12 20h32 | ≈6 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 06/12 02h32 | não registrado na aba EXECUÇÕES | NÃO VERIFICÁVEL |\n| Tempo por checagem — 06/12 08h32 | ≈3 min (navegador 08:33–08:35) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 06/12 14h32 | ≈2 min (navegador 14:33–14:34) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 06/12 20h32 | ≈2 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 07/12 02h32 | ≈1 min (navegador 02:33–02:34) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 07/12 08h32 | ≈15 min (navegador 08:33–08:47) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 07/12 14h32 | ≈3 min (navegador 14:33–14:35) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 07/12 20h32 | ≈6 min (navegador 20:33–20:38) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 08/12 02h32 | ≈4 min (navegador 02:33–02:36) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 08/12 08h32 | ≈3 min (navegador 08:33–08:36) | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 08/12 14h32 | ≈2h (coleta + candidatura, navegador 14:33–16:34) | PARCIAL (aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 08/12 20h32 | ≈14 min | PARCIAL (aproximação do registro na aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 09/12 02h32 | ≈5 min (navegador 02:33–02:37) | PARCIAL (aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 09/12 08h32 | ≈6 min (navegador 08:33–08:39) | PARCIAL (aba EXECUÇÕES, não medição por etapa) |\n| Tempo por checagem — 09/12 14h32 | ≈7 min (navegador 14:33–14:40) | PARCIAL (aba EXECUÇÕES, não medição por etapa) |\n| Tempo do navegador para candidatar — SILIMED | 32 min (09h05–09h37, 05/12), 1 caso | VERIFICADO (1 caso) |\n| Tempo da candidatura — AGR RH Ajudante de Soldador | ≈2h de coleta + envio (14h36–16:34, 08/12), 1 caso | PARCIAL (aba EXECUÇÕES; o Indeed exibiu apenas "Sua inscrição foi enviada", sem protocolo) |\n| Tempo da candidatura até a resposta do recrutador | AGR RH: 1ª mensagem em 09/12/2026, 15h03:55 (≈22h29 após a confirmação de envio de 08/12, 16h34:50; conteúdo somente na conta Indeed); 2ª mensagem em 10/12/2026, 09h01:11; SILIMED: sem resposta até 12/12/2026, 20h04 (pendente, não zero) | PARCIAL (Gmail; conteúdo da mensagem não verificado) |\n| Tempo economizado | NÃO ESTIMADO — sem referência manual comparável medida | NÃO VERIFICÁVEL |\n\nRegra: 32 minutos de navegador não equivalem a 32 minutos de trabalho humano economizado. Sem referência manual medida, não afirmar economia.\n\n## 9. Divergências que afetam este dashboard\n\n- D1 (média) — Notion desatualizado: CORRIGIDO em 2026-12-05 — a tarefa SILIMED foi atualizada para Status "Em andamento", enviada, Etapa 1/3, verificado por leitura de volta.\n- D2 (baixa) — Pré-monitoramento só no ledger: CORRIGIDO em 2026-12-05 — as 3 linhas foram registradas na aba VAGAS (linhas 28–30), marcadas como pré-monitoramento. "{total} avaliadas" = 33 checagens; total do ledger = {total_ledger} linhas pontuadas ({total} + 3 pré-monitoramento). O registro manual Infojobs de 06/12 (Pro Master, sem nota) está na planilha, fora da contagem de avaliadas pontuadas. Em 2026-12-05 as linhas 28–30 foram realinhadas (a coluna L, Risco, estava ausente e o jk estava na coluna errada); jk agora na coluna R, verificado por leitura de volta.\n- D3 (alta) — Unicidade não comprovável: 5 linhas pontuadas de 05/12 08h32 seguem com "sem jk capturado" no texto do ledger; dessas, 2 tiveram o jk recuperado em 07/12/2026 (Atento Brasil, nota 71, e Ajudante Geral Cordovil, nota 79), restando efetivo pontuado sem jk = 3 (Guerbet, Radix e Brava Energia); há ainda +1 registro manual sem jk (Pro Master, Infojobs, sem nota, fora das pontuadas). Os jks de Mecânico/Alinhador (51ade3aeb6a43018) e Montador MVM (6792d081914cc318), observados em 05/12 20h32, não fazem parte dessas 5 linhas. A aba VAGAS tem as colunas de jk, CV, motivo e decisão (R:U) desde 2026-12-05, e as linhas 28–30 (pré-monitoramento) foram realinhadas em 2026-12-05 com o jk na coluna R; 3 pares com conteúdo idêntico e jk diferente contados 2 vezes (El Misti/V&D, nota 60; GOMES/MotoChefe Auxiliar de Mecânica, nota 58; GOMES/MotoChefe Mecânico Automobilístico, nota 54 — avisos de dedup de pontuacao.py). Unicidade segue sem prova (D3).\n- D4 (baixa) — Aba EXECUÇÕES com versão "rascunho": CORRIGIDO em 2026-12-05 — versão nas 3 execuções corrigida para 1.0.0, verificado por leitura de volta.\n\nDetalhes em `ANALISE/QUALIDADE_DOS_DADOS.md`.\n\n## 10. O que não afirmar com estes números\n\n- Nenhuma taxa de conversão (4 envios não sustentam taxa).\n- Nenhuma previsão de volume de 80+ ou de resposta (sem série).\n- Nenhuma economia de tempo (sem referência manual).\n- Nenhuma causa para variação de volume entre checagens (sem período "antes" medido).\n- Nenhuma taxa por CV, região, salário ou cargo (amostra de 4 envios).\n\n## Privacidade\n\n- Pode ir para o GitHub: cidade/região, e-mail, experiência Ternium, formação, foto, piso salarial.\n- Não pode ir para o GitHub: nome completo, telefone, CPF, data de nascimento, endereço completo, currículos completos em PDF.\n- Só incluir um item permitido quando necessário para a documentação; permitido não é obrigação de publicar. Campo não previsto = bloqueio até esclarecer.\n- Nenhum item bloqueado foi incluído neste arquivo. Antes de tornar o repositório público, revisar arquivos e histórico de commits.\n\n## Como atualizar\n\n- Atualizar na consolidação diária da 001 (20h), somente quando houver mudança de número, etapa ou erro.\n- Fonte canônica: ledger + planilha como registro de execução; GitHub como documentação; Notion como gestão; Drive como arquivo. Se divergir, o ledger vence.\n- Cada atualização traz nova data de corte e registra a mudança no CHANGELOG.md.\n- Análises públicas: todas as 33 checagens (volume e funil, qualidade da pontuação, comparativo por período, comparativo por dimensão, erros e confiabilidade). Gráficos: todos, não importa por qual começa — com poucos dados, preferir tabela.\n'


def tabela_temporal(stats):
    linhas = []
    for c in stats["por_checagem"]:
        if c["vagas_80"]:
            cel80 = f"{c['n80']} (" + ", ".join(
                f"{empresa_curta(l['empresa'])}, {l['nota']}"
                for l in c["vagas_80"]) + ")"
        else:
            cel80 = str(c["n80"])
        linhas.append(
            f"| {c['rotulo']} | {c['total']} | {cel80} | {c['n70']} | "
            f"{c['descartadas']} | {c['enviadas']} |")
    linhas.append(
        f"| **Total ({len(stats['por_checagem'])} checagens)** | "
        f"**{stats['total']}** | **{stats['n80']}** | **{stats['n70']}** | "
        f"**{stats['descartadas']}** | **{sum(c['enviadas'] for c in stats['por_checagem'])}** |")
    return "\n".join(linhas)


def tabela_distribuicao(stats):
    ordem = ["80-89", "70-79", "60-69", "50-59", "40-49", "30-39", "20-29"]
    return "\n".join(
        f"| {faixa.replace('-', '–')} | {stats['distribuicao'][faixa]} |"
        for faixa in ordem)


def tabela_70_79(stats):
    linhas = []
    for linha in stats["linhas_70_79"]:
        linhas.append(
            f"| {vaga_curta(linha['vaga'])} | {empresa_curta(linha['empresa'])} | "
            f"{local_curto(linha['local'])} | {linha['nota']} | {linha['cv']} |")
    return "\n".join(linhas)


def contexto(stats):
    checagens_soma = " + ".join(str(c["total"]) for c in stats["por_checagem"])
    soma_dist = " + ".join(str(stats["distribuicao"][f]) for f in
                           ["80-89", "70-79", "60-69", "50-59", "40-49", "30-39", "20-29"])
    if len(stats["linhas_80"]) == 1:
        l80 = stats["linhas_80"][0]
        vaga80 = f"{empresa_curta(l80['empresa'])}, {l80['nota']}"
    else:
        vaga80 = "; ".join(f"{empresa_curta(l['empresa'])}, {l['nota']}"
                            for l in stats["linhas_80"])
    sal_inf_80 = stats["sal_80_informado"]
    if sal_inf_80 == 1:
        l80 = stats["linhas_80"][0]
        sal_inf_80_txt = f"1 ({empresa_curta(l80['empresa'])}, {l80['salario']})"
    else:
        sal_inf_80_txt = str(sal_inf_80)
    return {
        "total": stats["total"],
        "total_ledger": stats["total_ledger"],
        "pre": stats["pre_monitoramento"],
        "checagens_soma": checagens_soma,
        "n80": stats["n80"],
        "vaga80": vaga80,
        "n70": stats["n70"],
        "descartadas": stats["descartadas"],
        "enviadas": stats["enviadas"],
        "respostas": stats["respostas"],
        "entrevistas": stats["entrevistas"],
        "soma_dist": soma_dist,
        "tabela_temporal": tabela_temporal(stats),
        "tabela_distribuicao": tabela_distribuicao(stats),
        "tabela_70_79": tabela_70_79(stats),
        "cv_a_n": stats["cv_n"]["A"], "cv_a_80": stats["cv_80"]["A"],
        "cv_b_n": stats["cv_n"]["B"], "cv_b_80": stats["cv_80"]["B"],
        "cv_c_n": stats["cv_n"]["C"], "cv_c_80": stats["cv_80"]["C"],
        "cv_d_n": stats["cv_n"]["D"], "cv_d_80": stats["cv_80"]["D"],
        "cv_sem_n": stats["cv_n"]["sem"], "cv_sem_80": stats["cv_80"]["sem"],
        "reg_sc_n": stats["reg_n"]["Santa Cruz"],
        "reg_sc_80": stats["reg_80"]["Santa Cruz"],
        "reg_vg_n": stats["reg_n"]["Vigário Geral"],
        "reg_vg_80": stats["reg_80"]["Vigário Geral"],
        "reg_mad_n": stats["reg_n"]["Madureira"],
        "reg_mad_80": stats["reg_80"]["Madureira"],
        "reg_cor_n": stats["reg_n"]["Cordovil"],
        "reg_cor_80": stats["reg_80"]["Cordovil"],
        "reg_demais_n": stats["reg_n"]["demais"],
        "reg_demais_80": stats["reg_80"]["demais"],
        "sal_ninf_n": stats["sal_n"]["nao_informado"],
        "sal_ninf_80": 0,
        "sal_ent_n": stats["sal_n"]["entrevista"],
        "sal_ent_80": 0,
        "sal_piso_n": stats["sal_n"]["piso"],
        "sal_inf_n": stats["sal_n"]["informado"],
        "sal_inf_80": sal_inf_80_txt,
    }


def renderizar(stats):
    return TEMPLATE.format(**contexto(stats))


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Regenera o DASHBOARD.md da Automação 001 a partir do ledger.")
    parser.add_argument("--check", action="store_true",
                        help="só verifica, sem escrever nada")
    parser.add_argument("--ledger", default=str(LEDGER),
                        help="caminho do ledger (padrão: dados/vagas-avaliadas.md)")
    args = parser.parse_args(argv)

    texto_ledger = Path(args.ledger).read_text(encoding="utf-8")
    checagens, pre = parse_ledger(args.ledger)
    erros, stats = verificar(checagens, pre, texto_ledger)
    if erros:
        print("DIVERGÊNCIA — números do ledger não conferem; nada foi escrito:")
        for erro in erros:
            print(f"  - {erro}")
        return 1

    gerado = renderizar(stats)
    for tempo in TEMPOS_ESPERADOS:
        if tempo not in gerado:
            print(f"DIVERGÊNCIA — tempo medido ausente no dashboard gerado: {tempo!r}")
            return 1

    atual = DASHBOARD.read_text(encoding="utf-8") if DASHBOARD.exists() else ""
    if args.check:
        # Modo verificação: só compara, sem escrever. A divergência aqui
        # significa que o DASHBOARD.md commitado está desatualizado em
        # relação ao ledger — regenerar sem --check.
        if gerado != atual:
            print("DIVERGÊNCIA — dashboard gerado difere do DASHBOARD.md atual:")
            for linha in difflib.unified_diff(
                    atual.splitlines(), gerado.splitlines(),
                    fromfile="DASHBOARD.md (atual)", tofile="DASHBOARD.md (gerado)",
                    lineterm=""):
                print(linha)
            return 1
        print(f"OK: dashboard confere — {stats['total']} avaliadas, "
              f"{stats['n80']} nota(s) 80+, {stats['n70']} nota(s) 70-79, "
              f"{stats['enviadas']} enviada(s), {stats['respostas']} resposta(s).")
        print("Modo --check: nada foi escrito.")
        return 0
    if gerado != atual:
        print("Dashboard desatualizado — regenerando a partir do ledger.")
    DASHBOARD.write_text(gerado, encoding="utf-8")
    print(f"Escrito: {DASHBOARD} ({len(gerado)} caracteres)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
