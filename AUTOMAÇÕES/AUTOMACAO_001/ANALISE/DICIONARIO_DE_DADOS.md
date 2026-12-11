# Dicionário de dados — Automação 001
## Versão 1.0.0 — Fase 1, Diagnóstico, 2026-12-05
## Atualização: análise contínua de 2026-12-10, 21h01 (subagente de análise)

## Entidades

| Entidade | O que é | Chave | Onde vive |
|---|---|---|---|
| automação | Uma automação do projeto (ex.: AUTOMACAO_001) | `automation_id` (ex.: AUTOMACAO_001) | CATÁLOGO.md, GitHub |
| execução | Uma checagem do agendamento (ex.: 2026-12-05 08:32) | `run_id` (ex.: A01-20261205-0832) | Ledger, aba EXECUÇÕES |
| evento | Um fato registrado dentro de uma execução (ex.: vaga avaliada, candidatura enviada, bloqueio) | `event_id` (execução + jk ou descrição) | Ledger, aba VAGAS |
| vaga | Um anúncio exato do Indeed | `id_vaga` = jk do Indeed, ou link exato quando o jk não foi capturado | Ledger, aba VAGAS |
| decisão | O que se fez com a vaga (registrar, descartar, enviar, bloquear) | `decisao` + `motivo` | Ledger, aba VAGAS |
| candidatura | Um envio confirmado a um processo seletivo | Vaga + canal (ex.: Sólides 962940) + data | Ledger, Notion, TESTES.md |
| incidente | Um erro ou bloqueio com causa e impacto | Tipo + data da checagem | LIMITAÇÕES.md, ERROS (ver LIMITACOES_ANALITICAS.md) |

## Campos mínimos de um evento de vaga

Campo obrigatório quando aplicável. "Quando aplicável" significa: se a informação
existir na fonte; nunca inventar um valor para preencher o campo.

| Campo | Tipo | Regra |
|---|---|---|
| `data_hora` | data e hora, fuso America/Sao_Paulo | Data e hora da checagem que avaliou a vaga |
| `run_id` | texto | ID da execução (ex.: A01-20261205-0832) |
| `id_vaga` | texto (jk) ou link exato | Identificador do Indeed para dedup. Se não capturado, registrar "sem jk capturado" — e a vaga fica sem prova de unicidade |
| `titulo` | texto | Título do anúncio, como publicado |
| `empresa` | texto | Empresa, como publicada |
| `local` | texto | Local, como publicado (ex.: Vigário Geral, RJ) |
| `salario_informado` | texto | Salário como publicado, ou "não informado" / "a verificar" / "informado na entrevista" |
| `nota_preliminar` | número, quando houver | Só com título, empresa e salário, sem leitura completa. Sempre marcada como preliminar |
| `nota_final` | número + 6 critérios (função 0–30, experiência 0–20, local 0–15, salário 0–15, formação 0–10, risco 0–10) | Só após leitura da descrição completa do anúncio exato |
| `curriculo_usado` | A, B, C, D ou Completo | Somente para vagas 80+ enviadas ou para vagas 70–79 registradas com CV indicado |
| `decisao` | registrada / descartada / enviada / bloqueada | Sempre com `motivo` |
| `motivo` | texto | Motivo da decisão, como registrado no ledger |
| `estado` | PROPOSTO / CONFIGURADO / EXECUTADO / VERIFICADO / BLOQUEADO / NÃO VERIFICÁVEL | Estado de honestidade operacional (ver METODOLOGIA.md) |
| `fonte` | Indeed / Gmail / Sólides / outra | Origem do dado, com link quando houver |

## Campos mínimos de uma execução

| Campo | Tipo | Regra |
|---|---|---|
| `run_id` | texto | Ex.: A01-20261205-0832 |
| `data_hora` | data e hora | Início da checagem |
| `gatilho` | texto | Agendamento (ex.: indeed-vagas-triagem-6h) |
| `alertas_lidos` | lista | IDs dos alertas do Gmail lidos, quando houver |
| `buscas` | lista | Termos buscados e, por busca, se a leitura foi completa ou incompleta |
| `avaliadas` | número | Linhas avaliadas com descrição completa nesta execução |
| `resultado` | concluída / parcial / bloqueada | "Parcial" quando houve bloqueio ou cobertura incompleta |
| `duracao_min` | número, quando medido | Duração registrada; hoje é aproximação (≈), não medição por etapa |

## Dedup

- Chave de dedup: `id_vaga` (jk do Indeed).
- Sem jk, a dedup é por título + empresa + local — mais fraca, e a unicidade fica NÃO VERIFICÁVEL.
- Uma vaga reaparecida numa busca não é reavaliada; o ledger registra a confirmação de dedup.
- Caso real: CAPEANS ELÉTRICA (jk 522b75ba0b4f4fe5, nota 54) reapareceu na checagem de 5/12 às 08h32 e não foi reavaliada.

## Classificação de privacidade por campo

- Público no GitHub (quando necessário para a documentação): cidade/região, experiência na Ternium, formação, piso salarial.
- Permitido pelo responsável, só quando necessário: e-mail, foto.
- Bloqueado no GitHub: nome completo, telefone, CPF, data de nascimento, endereço completo, currículos completos em PDF.
- Campo não previsto nesta lista: bloqueio até o responsável esclarecer.
- Senhas, tokens, cookies e credenciais: nunca entram em arquivo, em nenhum destino.

## Divergência conhecida do modelo atual (2026-12-10, VERIFICADO)

- A aba VAGAS da planilha tem as colunas de jk (R), CV (S), motivo (T) e
  decisão (U) preenchidas nas 168 linhas de dados (167 pontuadas +
  1 manual sem nota; leitura de 10/12, 21h03, inclui a checagem
  pós-corte de 20h32) — ver D2/D15 em QUALIDADE_DOS_DADOS.md.
- 5 linhas do texto do ledger estão como "sem jk capturado"
  (todas da checagem de 05/12, 08h32; o script `pontuacao.py --check`
  reporta 5); na planilha, 3 pontuadas com "sem jk capturado" literal
  na coluna R (Guerbet, Radix, Brava Energia) e 8 linhas da checagem
  de 10/12, 14h32 com a coluna R vazia (jks constam no texto do
  ledger operacional) — divergência de texto a reconciliar (D19).
  Unicidade por jk segue NÃO VERIFICÁVEL. Avisos de dedup do script:
  pares com conteúdo idêntico e jk diferente contados 2 vezes
  (El Misti/V&D e GOMES/MotoChefe).
- O funil do dashboard gerado cobre só as linhas das checagens (152 no
  corte local de 10/12, 20h04); as 3 linhas pré-monitoramento ficam fora do
  funil, com a população declarada no cabeçalho — ver D9. No GitHub, o
  dashboard segue no corte de 09/12 porque o sync do ledger está
  segurando pelo baseline congelado (D25).
