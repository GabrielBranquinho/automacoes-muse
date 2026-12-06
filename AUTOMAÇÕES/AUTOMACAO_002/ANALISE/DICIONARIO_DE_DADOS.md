# Dicionário de dados — Automação 002
## Versão 1.0.0 — Baseline, 2026-12-05

## Entidades

| Entidade | O que é | Chave | Onde vive |
|---|---|---|---|
| automação | Uma automação do projeto (ex.: AUTOMACAO_002) | `automation_id` (ex.: AUTOMACAO_002) | CATÁLOGO.md, GitHub |
| verificação | Uma verificação semanal (ex.: 2026-12-05, pesquisa inicial; 2026-12-12, 1ª atualização) | `run_id` (ex.: A02-20261205) | `dados/imoveis.md`, página Space |
| achado | Um anúncio de imóvel registrado | `id_achado` = prefixo + número (ex.: ALUGUEL-01, APTO-12, CASA-03, TERRENO-07) + link do anúncio | `dados/imoveis.md` |
| portal | Um site de anúncios (VivaReal, Zap, OLX, QuintoAndar, Imovelweb, Chaves na Mão, Facebook Marketplace) | nome do portal | `dados/imoveis.md` (campo Link) |
| decisão | O que se fez com o achado (manter, atualizar preço, marcar removido, incluir novo) | `decisao` + `motivo` | `dados/imoveis.md`, página Space |

## Campos mínimos de um achado

Campo obrigatório quando aplicável. "Quando aplicável" significa: se a informação
existir no anúncio; nunca inventar um valor para preencher o campo.

| Campo | Tipo | Regra |
|---|---|---|
| `id_achado` | texto (prefixo-NN) | ALUGUEL-NN, APTO-NN, CASA-NN ou TERRENO-NN; estável entre verificações |
| `tipo` | texto | Kitnet, casa, apartamento, terreno (e subtipo quando informado) |
| `bairro` | texto | Bairro, como publicado (Santa Cruz, Sepetiba, Paciência, Cosmos, Inhoaíba, Campo Grande, Bangu) |
| `endereco` | texto | Endereço aproximado do anúncio, quando publicado; "não informado" quando ausente |
| `quartos` | texto | Número de quartos, como publicado; "não informado" quando ausente |
| `area_m2` | texto | Área em m², como publicada; "não informado" quando ausente |
| `preco` | texto | Preço ou aluguel anunciado, com moeda; "não informado" quando ausente |
| `condominio` | texto | Condomínio mensal, como publicado; "não informado" / "isento" quando for o caso |
| `iptu` | texto | IPTU, como publicado; "não informado" / "isento" quando for o caso |
| `total_mensal` | texto | Custo total mensal (aluguel + condomínio + IPTU) para aluguel; "não informado" quando algum encargo não foi publicado — nunca somar por inferência |
| `mobiliado` | texto | "mobiliado" / "não mobiliada" / "não informado" |
| `publicacao` | texto | Data de publicação do anúncio, como publicada; "não informado (lido em 05/12/2026)" quando ausente |
| `link` | URL | Link direto do anúncio; obrigatório em todo achado |
| `estado` | PROPOSTO / CONFIGURADO / EXECUTADO / VERIFICADO / BLOQUEADO / NÃO VERIFICÁVEL | Estado de honestidade operacional (ver METODOLOGIA.md) |
| `fonte` | texto | Portal de origem do anúncio |

## Campos mínimos de uma verificação

| Campo | Tipo | Regra |
|---|---|---|
| `run_id` | texto | Ex.: A02-20261205 (pesquisa inicial), A02-20261212 (1ª atualização) |
| `data_hora` | data e hora | Data da verificação, fuso America/Sao_Paulo |
| `gatilho` | texto | Agendamento (`alugueis-atualizacao-semanal`) ou pesquisa inicial |
| `achados_ativos` | número | Achados da verificação anterior ainda encontrados |
| `achados_novos` | número | Achados novos nesta verificação |
| `achados_removidos` | número | Achados da verificação anterior não encontrados |
| `precos_alterados` | número | Achados ativos com preço diferente |
| `resultado` | concluída / parcial / bloqueada | "Parcial" quando algum portal não pôde ser verificado |
| `duracao_min` | número, quando medido | Duração registrada; hoje não medido |

## Dedup

- Chave de dedup preferida: `link` do anúncio individual.
- Limitação VERIFICADA na baseline: só 63 links únicos entre os 109 achados.
  Os demais links repetidos são páginas de busca de portal (ex.: listagem do
  VivaReal de Santa Cruz, busca do QuintoAndar), não anúncios individuais —
  ou seja, o link nem sempre identifica o anúncio exato.
- Sem link individual, a dedup é por bairro + tipo + preço + área — mais
  fraca, e a unicidade por link é NÃO VERIFICÁVEL na baseline.
- Um achado reaparecido numa verificação não é recriado; o registro é a
  confirmação de que continua ativo, com o preço conferido.

## Classificação de privacidade por campo

- Público no GitHub (quando necessário para a documentação): bairro/região,
  preços anunciados, links de anúncios públicos.
- Endereços abaixo são de ANÚNCIOS públicos, não do responsável — permitido
  quando necessário à documentação do achado.
- Bloqueado no GitHub: nome completo, telefone, CPF, data de nascimento,
  endereço completo do responsável, currículos completos em PDF.
- Campo não previsto nesta lista: bloqueio até o responsável esclarecer.
- Senhas, tokens, cookies e credenciais: nunca entram em arquivo, em nenhum destino.
- Nenhum contato com anunciante, nenhuma visita agendada, nenhum dado pessoal
  do responsável em arquivos do repositório.
