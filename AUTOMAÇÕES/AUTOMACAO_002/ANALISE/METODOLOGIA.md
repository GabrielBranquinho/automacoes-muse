# Metodologia — Automação 002
## Versão 1.0.0 — Baseline, 2026-12-05

## Regra de honestidade operacional

Todo fato registrado usa um destes estados, sem misturar:

- PROPOSTO: ideia ou plano, ainda sem configuração.
- CONFIGURADO: agendamento, conector ou regra criada, ainda sem execução.
- EXECUTADO: a ação rodou, com registro de quando e o que fez.
- VERIFICADO: o resultado foi conferido na fonte (anúncio, portal, relatório de pesquisa).
- BLOQUEADO: travou por login, portal fora, dado ausente ou decisão pendente, com motivo.
- NÃO VERIFICÁVEL: não há fonte para confirmar, e não se afirma como fato.

Separar sempre: fato, cálculo, estimativa, hipótese e recomendação. Indicar
confiança alta, moderada ou baixa quando a afirmação depender de poucos casos.

## Como um achado é registrado

- Só entra em `dados/imoveis.md` o que foi lido no anúncio ou no relatório
  de pesquisa de 05/12/2026. Campo ausente no anúncio fica "não informado" —
  nada é preenchido por inferência.
- Preço é preço anunciado. Total mensal de aluguel só é registrado quando
  aluguel, condomínio e IPTU estão publicados; quando algum encargo não foi
  publicado, o total fica "a confirmar" ou com a ressalva registrada.
- Teto de aluguel: R$ 600/mês de custo total (aluguel + condomínio + IPTU).
  Luz/água à parte são destacadas, não somadas, salvo indicação em contrário.
- Região, em ordem de proximidade de Santa Cruz: Santa Cruz, Sepetiba,
  Paciência, Cosmos, Inhoaíba, Campo Grande e, se necessário, Bangu (RJ).
- Compra: sem teto de preço; apartamentos, casas e terrenos, do mais barato
  ao mais caro.
- Frequência: semanal, sábado ~15h58 (agendamento `alugueis-atualizacao-semanal`).
  A cada verificação, conferir se cada achado continua ativo e com o mesmo
  valor, registrar novos achados dentro do teto e avisar somente o que mudou.

## Como um fato vira VERIFICADO

1. O dado existe em `dados/imoveis.md`, com preço e link do anúncio.
2. O mesmo dado aparece no relatório de pesquisa de origem ou no portal.
3. Divergência entre fontes vira registro em QUALIDADE_DOS_DADOS.md e, se
   afetar um resultado, vira issue de registro — nunca se escolhe em silêncio
   a fonte mais favorável.

## Fonte canônica

- Registro de execução: `dados/imoveis.md` (109 achados na baseline) e os
  relatórios de pesquisa externos ao repositório, não versionados (aluguel e compra,
  05/12/2026).
- Apresentação: a página Space (slug `alugueis-ate-r-600-santa-cruz-e-arredores`,
  5 abas) — espelha os achados, com filtros de preço e de proximidade.
- Validação: `scripts/validar_imoveis.py` confere contagens por categoria,
  preço e link em cada achado e ausência de valores bloqueados.
- Sem Zapier, sem Gmail, sem planilha, sem Notion nesta automação até decisão
  em contrário (a 001 usa esses; a 002, hoje, é pesquisa + página).

## Antes / depois não prova causa

- Uma mudança de preço entre verificações é um fato (o anúncio mudou); a
  causa (mercado, sazonalidade, erro de anúncio) é NÃO VERIFICÁVEL sem
  evidência adicional.
- Com 1 semana de baseline, qualquer afirmação de tendência de preço é
  NÃO VERIFICÁVEL.

## O que é arquitetura proposta, não verificada

- Medição de tempo por verificação: proposta; o tempo da pesquisa inicial
  não foi registrado por etapa.
- GitHub Issues para acompanhamento de erros da 002: proposta; hoje existem
  0 Issues da 002 (as 5 existentes são da 001).

## Privacidade

- PODE ir para o GitHub: bairro/região, preços anunciados, links de anúncios
  públicos. Só incluir quando necessário; permitido não é obrigação de publicar.
- NÃO PODE ir para o GitHub: nome completo, telefone, CPF, data de nascimento,
  endereço completo do responsável, currículos completos em PDF.
- Endereços nos achados são de ANÚNCIOS públicos, não do responsável.
- Campo não previsto: bloqueio até o responsável esclarecer.
- Senhas, tokens, cookies e credenciais: nunca em arquivo, em nenhum destino.
- Pasta MINHA VIDA no Drive: nunca entra no GitHub e não se altera, move ou
  exclui sem autorização explícita.
- Antes de tornar o repositório público: revisar arquivos e histórico de commits,
  porque o histórico também fica visível.
