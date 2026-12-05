# Dados — Imóveis (aluguel e compra) — Santa Cruz e arredores

Registro dos achados da pesquisa inicial de 05/12/2026. Todos os valores e
links vêm dos dois relatórios de pesquisa:

- Aluguel: `~/workspace/research_notes/alugueis-ate-600-santa-cruz-rj-20261205-1816/report.md`
- Compra: `~/workspace/research_notes/compra-apartamentos-casas-terrenos-santa-20261205-2105/report.md`

Data de corte: 05/12/2026. Preços são preços anunciados, não preços de
fechamento. Disponibilidade não foi confirmada por contato com anunciante
nem por visita. Quando um dado não estava no relatório de origem, está
registrado como "não informado" — nada foi preenchido por inferência.

Formato de cada linha: `- [PREFIXO-NN] Tipo | Bairro | Endereço | Quartos |
Área | Preço/Aluguel | Condomínio | IPTU | Total | Mobiliado | Publicação |
Link`. O script `scripts/validar_imoveis.py` lê este arquivo e confere as
contagens e a presença de preço e link em cada achado.

## Aluguel — dentro do teto de R$ 600 de custo total (8 achados)

Teto: R$ 600/mês de custo total (aluguel + condomínio + IPTU), sem contar
luz/água quando cobradas à parte, salvo indicação em contrário.

- [ALUGUEL-01] Kitnet | Sepetiba | não informado | 1 quarto | 40 m² | Aluguel: R$ 450 | Condomínio: R$ 1 | IPTU: R$ 1 | Total: ~R$ 452 | Mobiliado: não informado | Publicação: 22/11/2026 | Link: https://www.olx.com.br/imoveis/aluguel/1-quarto/estado-rj/rio-de-janeiro/sepetiba
- [ALUGUEL-02] Kitnet | Cosmos (Santa Margarida) | Próx. Estrada do Encanamento, ponto de ônibus | 1 quarto | 50 m² | Aluguel: R$ 500 | Condomínio: não informado | IPTU: não informado | Total: R$ 500 + luz (água inclusa) | Mobiliado: não informado | Publicação: 26/11/2026 | Link: https://www.olx.com.br/imoveis/aluguel/casas/1-quarto/estado-rj/rio-de-janeiro/santa-cruz
- [ALUGUEL-03] Kitnet | Santa Cruz | não informado | Quarto integrado à sala | não informado | Aluguel: R$ 400 | Condomínio: não informado | IPTU: não informado | Total: R$ 400 + luz (água inclusa) | Mobiliado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.olx.com.br/vi/1548324181
- [ALUGUEL-04] Kitnet | Paciência | Rua Lidice | 1 quarto | 20 m² | Aluguel: R$ 600 | Condomínio: isento | IPTU: isento | Total: R$ 600 | Mobiliado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.vivareal.com.br/aluguel/rj/rio-de-janeiro/zona-oeste/kitnet_residencial/com-condominio-fechado/
- [ALUGUEL-05] Casa tipo kitnet | Sepetiba | Rua Antenor Guirlanda | 1 quarto | 40 m² | Aluguel: R$ 400 | Condomínio: não informado | IPTU: não informado | Total: R$ 400 (cond./IPTU não informados) | Mobiliado: não informado | Publicação: atualizado há mais de 1 mês (lido 05/12/2026) | Link: https://deztop.com/br/imovel/casa-tipo-quitinete-grande-varandao-aluguel-rj-rio-janeiro-area-237532718
- [ALUGUEL-06] Kitnet | Sepetiba | Rua Floriano | 1 quarto | não informado | Aluguel: R$ 350 | Condomínio: não informado | IPTU: não informado | Total: R$ 350 (cond./IPTU não informados) | Mobiliado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://deztop.com/br/imoveis/rj/rio-de-janeiro/sepetiba/aluguel
- [ALUGUEL-07] Kitnet | Santa Cruz (Veridiana) | Rua Projetada E, Lote 7 | 3 cômodos | não informado | Aluguel: R$ 600 | Condomínio: não informado | IPTU: não informado | Total: R$ 600 (luz e água inclusas) | Mobiliado: não mobiliada (fotos) | Publicação: 09/09/2026 | Link: https://www.facebook.com/groups/1443444976090068/permalink/2608321702935717/
- [ALUGUEL-08] Casa | Santa Cruz | Estrada da Pedra (atrás da loja de açaí) | 2 quartos | não informado | Aluguel: R$ 500 | Condomínio: sem condomínio mencionado | IPTU: não informado | Total: R$ 500 + contas (água/luz não detalhadas) | Mobiliado: não mobiliada (vídeo) | Publicação: 10/11/2026 | Link: https://www.facebook.com/moacir.silva.lira.2025/posts/pfbid02sfBaSmCAwApojZc4Z1emUKL8QDXLraLZvrwPohqKcXCFFPguFrVKtuDiorZkmazzl

Observações do aluguel (do relatório de origem):

- Menor custo total de apartamento em condomínio em Santa Cruz: R$ 684
  (Estrada dos Palmares, R$ 500 + condomínio R$ 184). Nenhum apartamento em
  condomínio em Santa Cruz cabe no teto de R$ 600 de custo total.
- Kitnet "Brisa" (ALUGUEL-01): o preço varia entre fontes — OLX R$ 450
  (22/11), R$ 440 (outras listas), Deztop R$ 420 + condomínio R$ 1. Tratar
  como faixa R$ 420–450 e confirmar o valor vigente antes de visitar.
- ALUGUEL-07 é anúncio antigo (~3 meses em 05/12/2026); alta chance de
  indisponível.
- Nenhum anúncio de quarto em república/moradia compartilhada com preço
  verificável foi encontrado para esses bairros.
- Nenhum anúncio mobiliado ≤ R$ 600 foi encontrado; kitnet mobiliada em
  Santa Cruz custa R$ 990–1.090 (OLX).

## Compra — Apartamentos (35 achados)

Sem teto de preço. Ordem: Santa Cruz, Campo Grande, Bangu, Sepetiba.

- [APTO-01] Apartamento | Santa Cruz | Rua Francisco Belisário, 370 (Residencial Palácio Imperial), térreo adaptado PNE | 1 quarto | 44 m² | Preço: R$ 99.000 | Condomínio: não informado | IPTU: R$ 350 | Novo/usado: não informado | Publicação: 06/11/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-1-quartos-santa-cruz-zona-oeste-rio-de-janeiro-com-garagem-44m2-venda-RS99000-id-2921215045/
- [APTO-02] Apartamento | Santa Cruz | Rua Compositor Tunai, 115 (Condomínio Jardim dos Ipês 3) | 2 quartos | 41 m² | Preço: R$ 119.900 | Condomínio: R$ 280/mês | IPTU: não informado | Novo/usado: reformado | Publicação: 13/11/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-santa-cruz-zona-oeste-rio-de-janeiro-com-garagem-41m2-venda-RS119900-id-2922445504/
- [APTO-03] Apartamento | Santa Cruz | Estrada da Pedra, 753 (Condomínio Viva Vida Zona Oeste) | 2 quartos | 44 m² | Preço: R$ 120.000 | Condomínio: R$ 350/mês | IPTU: isento | Novo/usado: não informado | Publicação: 05/11/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-santa-cruz-zona-oeste-rio-de-janeiro-com-garagem-44m2-venda-RS120000-id-2921154476/
- [APTO-04] Apartamento | Santa Cruz | Av. Padre Guilherme Decaminada, 1956 (Condomínio Villaggio Novitá) | 2 quartos | 43 m² | Preço: R$ 129.000 | Condomínio: R$ 300/mês | IPTU: isento | Novo/usado: não informado | Publicação: 15/09/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-santa-cruz-zona-oeste-rio-de-janeiro-43m2-venda-RS129000-id-2911996339/
- [APTO-05] Apartamento | Santa Cruz | Estrada da Pedra, 753 (Viva Vida Zona Oeste) | 2 quartos | 43 m² | Preço: R$ 139.000 | Condomínio: R$ 423/mês | IPTU: não informado | Novo/usado: totalmente reformado, nunca habitado | Publicação: 10/10/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-santa-cruz-zona-oeste-rio-de-janeiro-com-garagem-43m2-venda-RS139000-id-2916793759/
- [APTO-06] Apartamento | Santa Cruz | Rua Felipe Cardoso | 2 quartos | 53 m² | Preço: R$ 139.000 | Condomínio: R$ 315/mês | IPTU: isento | Novo/usado: não informado | Publicação: 17/11/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-santa-cruz-zona-oeste-rio-de-janeiro-com-garagem-53m2-venda-RS139000-id-2923092738/
- [APTO-07] Apartamento | Santa Cruz | Estrada da Pedra, 2243 (Condomínio Viva Vida Harmonia) | 2 quartos | 41 m² | Preço: R$ 140.000 | Condomínio: R$ 390/mês | IPTU: isento | Novo/usado: não informado | Publicação: 27/11/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-santa-cruz-zona-oeste-rio-de-janeiro-41m2-venda-RS140000-id-2924563989/
- [APTO-08] Apartamento | Santa Cruz | Estrada da Pedra, 753 (Viva Vida Zona Oeste) | 2 quartos | 45 m² | Preço: R$ 146.000 | Condomínio: isento | IPTU: isento | Novo/usado: não informado | Publicação: 14/11/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-santa-cruz-zona-oeste-rio-de-janeiro-com-garagem-45m2-venda-RS146000-id-2922514831/
- [APTO-09] Apartamento | Santa Cruz | Rua Francisco Belisário, 370 | 2 quartos | 44 m² | Preço: R$ 172.356 | Condomínio: não informado | IPTU: não informado | Novo/usado: leilão SFI / imóvel retomado, valor de leilão, aceita FGTS, à vista | Publicação: 31/10/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-santa-cruz-zona-oeste-rio-de-janeiro-com-garagem-44m2-venda-RS172356-id-2920243333/
- [APTO-10] Apartamento | Santa Cruz | Estrada de Santa Eugenia, 3000, apto 302, bl 04 | 2 quartos | não informado | Preço: R$ 86.063 (mínimo; avaliação R$ 147.000) | Condomínio: não informado | IPTU: não informado | Novo/usado: retomado Caixa (venda direta) | Publicação: não informado (lido 05/12/2026) | Link: https://venda-imoveis.caixa.gov.br/sistema/detalhe-imovel.asp?hdnOrigem=index&hdnimovel=8787718270049
- [APTO-11] Apartamento | Santa Cruz | Estrada de Santa Eugenia, 3000, apto 107, bl 05 | não informado | 40,54 m² | Preço: R$ 67.768 (mínimo; avaliação R$ 124.000) | Condomínio: não informado | IPTU: não informado | Novo/usado: retomado Caixa (venda direta) | Publicação: não informado (lido 05/12/2026) | Link: https://venda-imoveis.caixa.gov.br/sistema/detalhe-imovel.asp?hdnOrigem=index&hdnimovel=8787717669231
- [APTO-12] Apartamento | Santa Cruz | Rua Felipe Cardoso, 2262 | 2 quartos | 50 m² | Preço: R$ 130.000 | Condomínio: R$ 226/mês | IPTU: isento | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://rj.olx.com.br/rio-de-janeiro-e-regiao/imoveis/otima-oportunidade-apartamento-a-venda-em-santa-cruz-rj-1549413694
- [APTO-13] Apartamento | Santa Cruz | Villaggio Verona, Av. Padre Guilherme Decaminada | 2 quartos | não informado | Preço: R$ 150.000 | Condomínio: R$ 330/mês | IPTU: isento | Novo/usado: reformado | Publicação: não informado (lido 05/12/2026) | Link: https://rj.olx.com.br/rio-de-janeiro-e-regiao/imoveis/apartamento-de-2-quartos-na-decaminada-em-santa-cruz-1553052379
- [APTO-14] Apartamento | Santa Cruz | Palácio Imperial, Rua Francisco Belisário, 370 | 2 quartos | não informado | Preço: R$ 47.168 (venda; avaliado R$ 138.000) | Condomínio: não informado | IPTU: não informado | Novo/usado: retomado Caixa, não é possível visitação, sem fotos internas, não aceita financiamento | Publicação: não informado (lido 05/12/2026) | Link: https://rj.olx.com.br/rio-de-janeiro-e-regiao/imoveis/apartamento-2-quartos-santa-cruz-aceita-financiamento-1445237158
- [APTO-15] Apartamento | Santa Cruz | Rua Itatinga | não informado | 43 m² | Preço: R$ 95.407 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido ao vivo 05/12/2026) | Link: https://www.vivareal.com.br/venda/rj/rio-de-janeiro/zona-oeste/santa-cruz/
- [APTO-16] Apartamento | Santa Cruz | Rua Projetada C | não informado | 41 m² | Preço: R$ 107.259 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido ao vivo 05/12/2026) | Link: https://www.vivareal.com.br/venda/rj/rio-de-janeiro/zona-oeste/santa-cruz/
- [APTO-17] Apartamento | Santa Cruz | Rua Compositor Tunai | não informado | 45 m² | Preço: R$ 110.000 | Condomínio: R$ 260/mês | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido ao vivo 05/12/2026) | Link: https://www.vivareal.com.br/venda/rj/rio-de-janeiro/zona-oeste/santa-cruz/
- [APTO-18] Apartamento | Santa Cruz | Estrada de Santa Eugênia | não informado | 40 m² | Preço: R$ 137.000 | Condomínio: R$ 268/mês | IPTU: R$ 1 | Novo/usado: não informado | Publicação: não informado (lido ao vivo 05/12/2026) | Link: https://www.vivareal.com.br/venda/rj/rio-de-janeiro/zona-oeste/santa-cruz/
- [APTO-19] Apartamento | Santa Cruz | Rua Francisco Belisário | não informado | 42 m² | Preço: R$ 143.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido ao vivo 05/12/2026) | Link: https://www.vivareal.com.br/venda/rj/rio-de-janeiro/zona-oeste/santa-cruz/
- [APTO-20] Apartamento | Santa Cruz | Av. Padre Guilherme Decaminada | não informado | 54 m² | Preço: R$ 76.269 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido ao vivo 05/12/2026) | Link: https://www.vivareal.com.br/venda/rj/rio-de-janeiro/zona-oeste/santa-cruz/
- [APTO-21] Apartamento | Santa Cruz | Rua Projetada B | não informado | 46 m² | Preço: R$ 85.477 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido ao vivo 05/12/2026) | Link: https://www.vivareal.com.br/venda/rj/rio-de-janeiro/zona-oeste/santa-cruz/
- [APTO-22] Apartamento | Campo Grande | Estrada Iaraqua (Cond. Jardim Iaraquã) | 2 quartos | 47 m² | Preço: R$ 125.000 | Condomínio: R$ 630/mês | IPTU: isento | Novo/usado: não informado | Publicação: 12/11/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-apartamento-2-quartos-com-piscina-campo-grande-zona-oeste-rio-de-janeiro-rj-47m2-id-2922266272/
- [APTO-23] Apartamento | Campo Grande | Av. Cesário de Melo, 7800 (Park Rossete) | 2 quartos | 49 m² | Preço: R$ 135.000 | Condomínio: R$ 350/mês | IPTU: isento | Novo/usado: não informado | Publicação: 19/08/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-apartamento-2-quartos-com-piscina-campo-grande-zona-oeste-rio-de-janeiro-rj-49m2-id-2906607632/
- [APTO-24] Apartamento | Campo Grande | Rua Gentil de Ouro, 615 (Cond. Jardins Campo Grande) | 2 quartos | 51 m² | Preço: R$ 139.900 | Condomínio: R$ 210/mês | IPTU: não informado | Novo/usado: mobiliado | Publicação: 15/10/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-apartamento-2-quartos-mobiliado-campo-grande-zona-oeste-rio-de-janeiro-rj-51m2-id-2917573944/
- [APTO-25] Apartamento | Campo Grande | Rua Flor de Itagibá (Cond. Viver Mais Moinho) | 2 quartos | 40 m² | Preço: R$ 150.000 | Condomínio: R$ 270/mês | IPTU: isento | Novo/usado: não informado | Publicação: 23/09/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-apartamento-2-quartos-com-piscina-campo-grande-zona-oeste-rio-de-janeiro-rj-40m2-id-2913829356/
- [APTO-26] Apartamento | Campo Grande | Praça dos Estudantes, 40 | 2 quartos | 90 m² | Preço: R$ 250.000 | Condomínio: R$ 700/mês | IPTU: R$ 530 | Novo/usado: não informado | Publicação: 01/09/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-apartamento-2-quartos-com-cozinha-campo-grande-zona-oeste-rio-de-janeiro-rj-90m2-id-2909209212/
- [APTO-27] Apartamento | Campo Grande | Rua Vítor Alves (Ed. Sinfonia) | 3 quartos | 90 m² | Preço: R$ 320.000 | Condomínio: R$ 750/mês | IPTU: R$ 586 | Novo/usado: não informado | Publicação: 08/10/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-apartamento-3-quartos-com-jardim-campo-grande-zona-oeste-rio-de-janeiro-rj-90m2-id-2916561852/
- [APTO-28] Apartamento | Campo Grande | Rua Avaré | 3 quartos | 82 m² | Preço: R$ 350.000 | Condomínio: R$ 1.223/mês | IPTU: R$ 1.020 | Novo/usado: não informado | Publicação: 10/06/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-apartamento-3-quartos-com-piscina-campo-grande-zona-oeste-rio-de-janeiro-rj-82m2-id-2891972389/
- [APTO-29] Apartamento | Bangu | Estrada do Guandu do Sena, 1440 | 2 quartos | 41 m² | Preço: R$ 142.000 | Condomínio: R$ 255/mês | IPTU: isento | Novo/usado: não informado | Publicação: 22/07/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-bangu-zona-oeste-rio-de-janeiro-com-garagem-41m2-venda-RS142000-id-2900503227/
- [APTO-30] Apartamento | Bangu | Av. Brasil, 33000 | 2 quartos | 54 m² | Preço: R$ 170.000 | Condomínio: R$ 379/mês | IPTU: isento | Novo/usado: construído jan/2015 | Publicação: 06/11/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-bangu-zona-oeste-rio-de-janeiro-com-garagem-54m2-venda-RS170000-id-2921283973/
- [APTO-31] Apartamento | Bangu | Rua Sitia, 189 | 2 quartos | 170 m² | Preço: R$ 250.000 | Condomínio: isento | IPTU: isento | Novo/usado: não informado | Publicação: 26/10/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-bangu-zona-oeste-rio-de-janeiro-com-garagem-170m2-venda-RS265000-id-2919373196/
- [APTO-32] Apartamento | Bangu | Rua Rio da Prata, 10 (Cond. Ville Blench) | 2 quartos | 60 m² | Preço: R$ 270.000 | Condomínio: R$ 600/mês | IPTU: R$ 52 | Novo/usado: primeira locação | Publicação: 30/10/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-bangu-zona-oeste-rio-de-janeiro-com-garagem-60m2-venda-RS270000-id-2920049933/
- [APTO-33] Apartamento | Bangu | Rua Rio da Prata (Cond. Ville Blanche) | 2 quartos | 57 m² | Preço: R$ 330.000 | Condomínio: R$ 600/mês | IPTU: R$ 1 | Novo/usado: entregue jun/2024 | Publicação: 07/07/2026 | Link: https://www.vivareal.com.br/imovel/apartamento-2-quartos-bangu-zona-oeste-rio-de-janeiro-com-garagem-57m2-venda-RS330000-id-2897425495/
- [APTO-34] Apartamento | Sepetiba | Rua Vitória Regia de Sepetiba | 2 quartos | 70 m² | Preço: R$ 210.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/rua-almirante-max-justo-guedes-sepetiba-rio-de-janeiro-rj-brasil/casa
- [APTO-35] Apartamento | Sepetiba | Rua 06 | não informado | 52 m² | Preço: R$ 520.200 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/rua-almirante-max-justo-guedes-sepetiba-rio-de-janeiro-rj-brasil/casa

Observações dos apartamentos (do relatório de origem):

- VivaReal ao vivo em 05/12/2026 (Santa Cruz): 851 imóveis à venda, valor
  médio R$ 139 mil, área média 45 m², R$ 3,1 mil/m². Médias por bairro:
  Paciência R$ 132,5 mil; Cosmos R$ 142,0 mil; Inhoaíba R$ 187,0 mil.
- APTO-31: o slug da URL traz "RS265000", divergente dos R$ 250.000 do
  texto do anúncio. Valor registrado é o do texto.
- APTO-34 e APTO-35: os dois valores são inconsistentes entre si em R$/m²
  (R$ 3.000/m² vs R$ 10.004/m²), o que sugere erro de cadastro ou
  tipologias muito diferentes — não foi possível esclarecer.
- Não foram encontrados apartamentos individuais com preço em Paciência,
  Cosmos e Inhoaíba nesta pesquisa.
- Valores de R$ 1,25 mi–R$ 1,97 mi na lista da OLX e de R$ 1,2 mi
  (163 m², Rua Hermes Lima) no Imovelweb constam só em lista, sem detalhe
  individual verificado, e não entram como achados individuais.

## Compra — Casas (46 achados)

Sem teto de preço. Ordem: Santa Cruz, Sepetiba, Paciência/Cosmos/Inhoaíba/Bangu, listas de agregadores.

- [CASA-01] Casa | Santa Cruz | Rua José Carlos Matta Machado, 365 (Aterrado do Leme), duplex | 3 quartos | 180 m² | Preço: R$ 130.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: somente à vista | Publicação: 13/11/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-casa-3-quartos-santa-cruz-zona-oeste-rio-de-janeiro-rj-180m2-id-2922376086/
- [CASA-02] Casa | Santa Cruz | Estrada de Sepetiba, casa de condomínio, duplex | 2 quartos | 80 m² | Preço: R$ 165.000 | Condomínio: R$ 130/mês | IPTU: não informado | Novo/usado: aceita financiamento e FGTS | Publicação: não informado (lido 05/12/2026) | Link: https://loft.com.br/imovel/casa-estrada-de-sepetiba-santa-cruz-rio-de-janeiro-2-quartos-80m2/rhybghv8?tipoTransacao=venda
- [CASA-03] Casa | Santa Cruz | Beco do Camarão | 2 quartos (1 suíte) | 145 m² | Preço: R$ 220.000 | Condomínio: não informado | IPTU: R$ 1 | Novo/usado: não informado | Publicação: 26/11/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-casa-2-quartos-com-cozinha-santa-cruz-zona-oeste-rio-de-janeiro-rj-145m2-id-2924439688/
- [CASA-04] Casa | Santa Cruz | Rua dos Bandeirantes, 3, perto do Assaí | 4 quartos | 177 m² | Preço: R$ 270.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: 26/11/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-casa-4-quartos-com-churrasqueira-santa-cruz-zona-oeste-rio-de-janeiro-rj-177m2-id-2924512409/
- [CASA-05] Casa | Santa Cruz | Via Serviente Dez, casa de condomínio | 2 quartos | 70 m² | Preço: R$ 280.000 | Condomínio: não informado | IPTU: R$ 50 | Novo/usado: não informado | Publicação: não informado (lido ao vivo 05/12/2026) | Link: https://www.vivareal.com.br/venda/rj/rio-de-janeiro/zona-oeste/santa-cruz/
- [CASA-06] Casa | Santa Cruz | Av. Cesário de Melo, 12799, casa linear, quintal grande | 3 quartos | terreno 459 m² | Preço: R$ 300.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: aceita financiamento e FGTS | Publicação: 09/11/2026 | Link: https://www.imovelweb.com.br/casas-venda-sepetiba-3-quartos.html
- [CASA-07] Casa | Santa Cruz | Rua Margon Garsote | 3 quartos | 220 m² | Preço: R$ 400.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: somente à vista | Publicação: não informado (lido 05/12/2026) | Link: https://www.imovelweb.com.br/casas-venda-sepetiba-3-quartos.html
- [CASA-08] Casa | Santa Cruz | Av. Isabel, perto do Santa Cruz Shopping | 3 quartos | 300 m² | Preço: R$ 400.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.imovelweb.com.br/casas-venda-sepetiba-3-quartos.html
- [CASA-09] Casa | Santa Cruz | Rua Fernanda, 1295 | 3 quartos | 300 m² | Preço: R$ 580.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.imovelweb.com.br/casas-venda-sepetiba-3-quartos.html
- [CASA-10] Casa | Santa Cruz | Rua do Império, duplex com 3 suítes | 3 quartos | 300 m² | Preço: R$ 650.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: 21/10/2026 | Link: https://www.imovelweb.com.br/casas-venda-sepetiba-3-quartos.html
- [CASA-11] Casa | Santa Cruz | Rua Isabel | 2 quartos | não informado | Preço: R$ 150.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/santa-cruz-rio-de-janeiro-rj-brasil/casa/churrasqueira
- [CASA-12] Casa | Santa Cruz | Travessa Boa Esperança | 2 quartos | 160 m² | Preço: R$ 340.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/santa-cruz-rio-de-janeiro-rj-brasil/casa/churrasqueira
- [CASA-13] Casa | Santa Cruz | Rua Santa Ana | 4 quartos | 100 m² | Preço: R$ 640.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/santa-cruz-rio-de-janeiro-rj-brasil/casa/churrasqueira
- [CASA-14] Casa | Santa Cruz | Estrada do Guandu | 4 quartos | 480 m² | Preço: R$ 1.270.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/santa-cruz-rio-de-janeiro-rj-brasil/casa/churrasqueira
- [CASA-15] Casa | Santa Cruz | Rua Projetada Onze | 3 quartos | 300 m² | Preço: R$ 1.439.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/santa-cruz-rio-de-janeiro-rj-brasil/casa/churrasqueira
- [CASA-16] Casa | Sepetiba | Rua Paranabi, 06, construída em 2011 | 2 quartos | 122 m² | Preço: R$ 125.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.imovelweb.com.br/imoveis-venda-sepetiba-2-quartos.html
- [CASA-17] Casa | Sepetiba | Rua Aristides Gouveia, 1017, duplex | 2 quartos | 90 m² | Preço: R$ 130.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.imovelweb.com.br/imoveis-venda-sepetiba-2-quartos.html
- [CASA-18] Casa | Sepetiba | Rua Dr. João Carlos Vital, casa de vila | 2 quartos | 130 m² | Preço: R$ 130.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.imovelweb.com.br/imoveis-venda-sepetiba-2-quartos.html
- [CASA-19] Casa | Sepetiba | Rua Francisco Alencar | 4 quartos | 120 m² | Preço: R$ 150.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/rua-francisco-alencar-rio-de-janeiro-rj-brasil/casa
- [CASA-20] Casa | Sepetiba | Travessa Três Poderes, 2 casas no mesmo terreno | não informado | não informado | Preço: R$ 170.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.imovelweb.com.br/imoveis-venda-sepetiba-2-quartos.html
- [CASA-21] Casa | Sepetiba | Estrada de Sepetiba, Cond. Brisamar 1 | 2 quartos | não informado | Preço: R$ 200.000 | Condomínio: R$ 130/mês | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.imovelweb.com.br/imoveis-venda-sepetiba-2-quartos.html
- [CASA-22] Casa | Sepetiba | Rua Nunes | 3 quartos | 260 m² | Preço: R$ 220.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/rua-francisco-alencar-rio-de-janeiro-rj-brasil/casa
- [CASA-23] Casa | Sepetiba | Praia do Cardo, lote 01, perto da praia | não informado | não informado | Preço: R$ 349.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: 05/10/2026 | Link: https://rj.olx.com.br/rio-de-janeiro-e-regiao/imoveis/vende-se-ampla-casa-na-praia-do-cardo-em-sepetiba-1507552469
- [CASA-24] Casa | Sepetiba | Rua 6, dois pavimentos independentes, terreno 450 m² (15x30), 3 km da Praia da Dona Luiza | 4 quartos | terreno 450 m² | Preço: R$ 350.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: 25/11/2026 | Link: https://www.mansouimoveis.com.br/imovel/casa-rio-de-janeiro-4-quartos/CA4640-MAQC
- [CASA-25] Casa | Sepetiba | Rua Jardim Paulista | 3 quartos | 160 m² | Preço: R$ 350.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/rua-francisco-alencar-rio-de-janeiro-rj-brasil/casa
- [CASA-26] Casa | Sepetiba | Rua Antônio Jacinto, churrasqueira | 3 quartos | 250 m² | Preço: R$ 850.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/rua-francisco-alencar-rio-de-janeiro-rj-brasil/casa
- [CASA-27] Casa | Sepetiba | Rua Vitória Regia de Sepetiba | 6 quartos | 354 m² | Preço: R$ 3.560.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/rua-francisco-alencar-rio-de-janeiro-rj-brasil/casa
- [CASA-28] Casa | Paciência/Cosmos | Rua Raimundo de Farias, 12 | 2 quartos (1 suíte) | não informado | Preço: R$ 133.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: 07/11/2026 | Link: https://www.chavesnamao.com.br/imovel/casa-a-venda-2-quartos-com-garagem-rj-rio-de-janeiro-paciencia-80m2-RS133000/id-48609552/
- [CASA-29] Casa | Cosmos | Rua Silvan Castelo Neto, 125 | 2 quartos | 120 m² | Preço: R$ 190.000 | Condomínio: isento | IPTU: isento | Novo/usado: não informado | Publicação: 10/11/2026 | Link: https://www.vivareal.com.br/imovel/casa-2-quartos-cosmos-zona-oeste-rio-de-janeiro-com-garagem-120m2-venda-RS190000-id-2921765849/
- [CASA-30] Casa | Cosmos | acesso pela Rua Guarujá/Estrada da Paciência, duplex | 2 quartos | 73 m² | Preço: R$ 239.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: 12/11/2026 | Link: https://www.zapimoveis.com.br/imovel/venda-casa-2-quartos-cosmos-zona-oeste-rio-de-janeiro-rj-73m2-id-2922180286/
- [CASA-31] Casa | Cosmos | Rua Sapucaia, 155, próxima à Estrada de Paciência e à estação de trem | 2 quartos | 76 m² | Preço: R$ 239.900 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: 13/11/2026 | Link: https://www.vivareal.com.br/imovel/casa-2-quartos-cosmos-zona-oeste-rio-de-janeiro-com-garagem-76m2-venda-RS239900-id-2922453261/
- [CASA-32] Casa | Inhoaíba | Rua São José | 2 quartos | 60 m² | Preço: R$ 173.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.zapimoveis.com.br/venda/casas/rj+rio-de-janeiro+perto-de-estacao-inhoaiba/
- [CASA-33] Casa | Inhoaíba | não informado | 2 quartos | não informado | Preço: R$ 200.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.zapimoveis.com.br/venda/casas/rj+rio-de-janeiro+perto-de-estacao-inhoaiba/
- [CASA-34] Casa | Cosmos | Rua Santo Mariano | 3 quartos | 200 m² | Preço: R$ 290.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.zapimoveis.com.br/venda/casas/rj+rio-de-janeiro+perto-de-estacao-inhoaiba/
- [CASA-35] Casa | Inhoaíba | não informado | 4 quartos | 170 m² | Preço: R$ 300.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.zapimoveis.com.br/venda/casas/rj+rio-de-janeiro+perto-de-estacao-inhoaiba/
- [CASA-36] Casa | Inhoaíba | Rua Adilson Slater | 4 quartos | 140 m² | Preço: R$ 320.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.zapimoveis.com.br/venda/casas/rj+rio-de-janeiro+perto-de-estacao-inhoaiba/
- [CASA-37] Casa | Inhoaíba | não informado | 2 quartos | 97 m² | Preço: R$ 360.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.zapimoveis.com.br/venda/casas/rj+rio-de-janeiro+perto-de-estacao-inhoaiba/
- [CASA-38] Casa | Bangu | Rua Maria da Conceição Souza | 2 quartos | 120 m² | Preço: R$ 100.000 | Condomínio: não informado | IPTU: R$ 1 | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.zapimoveis.com.br/venda/casas/rj+rio-de-janeiro+perto-de-estacao-inhoaiba/
- [CASA-39] Casa | Cosmos | Rua Groselha | 2 quartos | 200 m² | Preço: R$ 380.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/santa-cruz-rio-de-janeiro-rj-brasil/casa/churrasqueira
- [CASA-40] Casa | Cosmos | não informado | 5 quartos | 872 m² | Preço: R$ 5.000.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/santa-cruz-rio-de-janeiro-rj-brasil/casa/churrasqueira
- [CASA-41] Casa | Paciência | Rua das Orquídeas | 15 quartos | 1.500 m² | Preço: R$ 3.200.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/santa-cruz-rio-de-janeiro-rj-brasil/casa/churrasqueira
- [CASA-42] Casa | Sepetiba | Rua 55 | 3 quartos | não informado | Preço: R$ 535.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.quintoandar.com.br/comprar/imovel/santa-cruz-rio-de-janeiro-rj-brasil/casa/churrasqueira
- [CASA-43] Casa | Cosmos | casa linear em vila | não informado | não informado | Preço: R$ 99.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://imoveis.trovit.com.br/casa-cosmos-rio-janeiro-garagem
- [CASA-44] Casa | Cosmos | Cond. Residencial Palmares | não informado | não informado | Preço: R$ 110.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://imoveis.trovit.com.br/casa-cosmos-rio-janeiro-garagem
- [CASA-45] Casa | Cosmos | não informado | não informado | não informado | Preço: R$ 150.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: somente à vista | Publicação: não informado (lido 05/12/2026) | Link: https://imoveis.trovit.com.br/casa-cosmos-rio-janeiro-garagem
- [CASA-46] Casa | Cosmos/Inhoaíba | 2 casas no mesmo terreno | não informado | não informado | Preço: R$ 250.000 | Condomínio: não informado | IPTU: não informado | Novo/usado: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://imoveis.trovit.com.br/casa-cosmos-rio-janeiro-garagem

Observações das casas (do relatório de origem):

- CASA-28: divergência de bairro — o anúncio do Chaves na Mão está
  classificado como Paciência, o título diz Cosmos e o texto diz Paciência.
  Registrado como Paciência/Cosmos.
- CASA-29: o texto do anúncio diz Inhoaíba, embora classificado como
  Cosmos. Registrado como Cosmos, com a divergência anotada aqui.
- Não foram extraídos preços individuais de casas em Campo Grande nesta
  pesquisa.
- CASA-06, CASA-07, CASA-08, CASA-09 e CASA-10 compartilham a URL da
  página de lista do Imovelweb porque o relatório de origem não trouxe
  link individual para cada uma.

## Compra — Terrenos (20 achados)

Sem teto de preço. R$/m² calculado a partir do preço e da área informados
nos próprios anúncios (quando ambos estavam no relatório de origem).

- [TERRENO-01] Terreno | Santa Cruz | Rua Nagib Assad, 10 | não informado | 128 m² (8x16) | Preço: R$ 19.900 | Condomínio: isento | IPTU: isento | R$/m²: R$ 155 | Documentação/topografia: não informado | Publicação: 15/10/2026 | Link: https://www.vivareal.com.br/imovel/lote-terreno-santa-cruz-zona-oeste-rio-de-janeiro-128m2-venda-RS19900-id-2917673898/
- [TERRENO-02] Terreno | Santa Cruz | Rua Massâpe, 47 | não informado | 250 m² (10x25) | Preço: R$ 30.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 120 | Documentação/topografia: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.wimoveis.com.br/propriedades/terreno-em-santa-cruz:-otima-oportunidade!-3023256944.html
- [TERRENO-03] Terreno | Santa Cruz | Rua Felipe Cardoso, 5530, dentro do condomínio Cajueiro | não informado | 300 m² (10x30) | Preço: R$ 80.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 267 | Documentação/topografia: murado, água e luz na porta, em frente a ponto de BRT | Publicação: 23/09/2026 | Link: https://www.vivareal.com.br/imovel/lote-terreno-santa-cruz-zona-oeste-rio-de-janeiro-300m2-venda-RS80000-id-2913879020/
- [TERRENO-04] Terreno | Santa Cruz | Rua Massâpe, 215, dois terrenos planos vizinhos | não informado | 2.000 m² cada (20x100) | Preço: R$ 350.000 cada | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 175 (informado no anúncio) | Documentação/topografia: não informado | Publicação: 10/06/2025 | Link: https://www.vivareal.com.br/imovel/lote-terreno-santa-cruz-zona-oeste-rio-de-janeiro-2000m2-venda-RS350000-id-2812964029/
- [TERRENO-05] Terreno | Santa Cruz | Rua Ajuricaba, 563, sítio com casa de 481 m² | não informado | 12.185 m² | Preço: R$ 1.800.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 148 | Documentação/topografia: medidas em RGI | Publicação: 28/10/2026 | Link: https://www.vivareal.com.br/imovel/lote-terreno-santa-cruz-zona-oeste-rio-de-janeiro-com-garagem-12185m2-venda-RS1800000-id-2919694356/
- [TERRENO-06] Terreno | Santa Cruz (Guaratiba) | Rua Ajuricaba | não informado | 3.000 m² (30x103) | Preço: R$ 380.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 127 | Documentação/topografia: com RGI e IPTU, pode ser financiado, topografia feita | Publicação: há mais de 1 ano (lido 05/12/2026) | Link: https://www.wimoveis.com.br/propriedades/terreno-santa-cruz-3011731121.html
- [TERRENO-07] Terreno | Santa Cruz | Rua Vieira Ravasco, condomínio Reserva das Garças, Ilha de Guaratiba | não informado | 300 m² | Preço: R$ 300.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 1.000 | Documentação/topografia: totalmente infraestruturado, totalmente legalizado, pronto para construir | Publicação: há mais de 1 ano (lido 05/12/2026) | Link: https://www.wimoveis.com.br/propriedades/terreno-para-venda-em-santa-cruz-rio-de-janeiro-3021932717.html
- [TERRENO-08] Terreno | Santa Cruz | a 30 m da praça em frente ao Batalhão Villagran Cabrita | não informado | 105 m² | Preço: R$ 130.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 1.238 | Documentação/topografia: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/travessa-uniao_santa-cruz/terreno/venda
- [TERRENO-09] Terreno | Santa Cruz | não informado | não informado | 4.800 m² | Preço: R$ 2.000.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 416 | Documentação/topografia: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/travessa-uniao_santa-cruz/terreno/venda
- [TERRENO-10] Terreno | Santa Cruz | não informado | não informado | 43.023 m² | Preço: R$ 13.950.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 324 | Documentação/topografia: plano, 151 m de frente | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/travessa-uniao_santa-cruz/terreno/venda
- [TERRENO-11] Terreno | Santa Cruz | não informado | não informado | 200.000 m² | Preço: R$ 15.000.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 75 | Documentação/topografia: área industrial, 5 min da Av. Brasil | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/travessa-uniao_santa-cruz/terreno/venda
- [TERRENO-12] Terreno | Paciência | não informado | não informado | 152 m² (8x19) | Preço: R$ 50.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 328 | Documentação/topografia: com energia, internet, água e asfalto, à vista | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/travessa-campeiro-mor/terreno/venda
- [TERRENO-13] Terreno | Sepetiba | Rua Esperança (anúncio diz Santa Cruz) | não informado | 150 m² | Preço: R$ 65.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 433 | Documentação/topografia: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/rua-esperanca_sepetiba/terreno/venda
- [TERRENO-14] Terreno | Paciência | Condomínio Mansões do Varanda, plano e de esquina | não informado | 200 m² | Preço: R$ 75.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 375 | Documentação/topografia: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/travessa-campeiro-mor/terreno/venda
- [TERRENO-15] Terreno | Santa Cruz | não informado | não informado | 550 m² (10x55) | Preço: R$ 98.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 178 | Documentação/topografia: não informado | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/travessa-campeiro-mor/terreno/venda
- [TERRENO-16] Terreno | Guaratiba (Retiro) | não informado | não informado | 552 m² (16x34,5) | Preço: R$ 160.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 290 | Documentação/topografia: documentado e sem dívidas | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/travessa-campeiro-mor/terreno/venda
- [TERRENO-17] Terreno | Guaratiba | não informado | não informado | 3.090 m² (30x103) | Preço: R$ 339.200 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 110 | Documentação/topografia: frutíferas, bambuzal, lago e nascente | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/travessa-campeiro-mor/terreno/venda
- [TERRENO-18] Terreno | Sepetiba | Reserva das Garças, Ilha de Guaratiba | não informado | 316 m² | Preço: R$ 280.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 886 | Documentação/topografia: totalmente plano | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/sepetiba/terreno/venda
- [TERRENO-19] Terreno | Sepetiba | Reserva das Garças, Ilha de Guaratiba | não informado | 330 m² (11x30) | Preço: R$ 300.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 909 | Documentação/topografia: totalmente plano | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/sepetiba/terreno/venda
- [TERRENO-20] Terreno | Guaratiba (Pedra de Guaratiba) | não informado | não informado | 520 m² | Preço: R$ 400.000 | Condomínio: não informado | IPTU: não informado | R$/m²: R$ 769 | Documentação/topografia: com RGI | Publicação: não informado (lido 05/12/2026) | Link: https://www.nestoria.com.br/sepetiba/terreno/venda

Observações dos terrenos (do relatório de origem):

- TERRENO-04 é um único anúncio para dois terrenos vizinhos de 2.000 m²
  cada, a R$ 350.000 cada. Conta como 1 achado (1 anúncio).
- TERRENO-11: R$/m² = R$ 15.000.000 / 200.000 m² = R$ 75/m² (calculado;
  o relatório de origem não informou o R$/m² deste).
- Documentação e topografia da maioria dos terrenos: só informadas nos
  casos citados acima; "não informado" significa ausência no anúncio, não
  irregularidade.
- TERRENO-13: o anúncio diz Santa Cruz, mas a URL é de Sepetiba;
  divergência registrada, sem resolução silenciosa.

## Financiamento e custos (referência — 05/12/2026)

Resumo das condições citadas nos relatórios de origem; não é simulação
oficial. Confirmar na Caixa antes de fechar qualquer negócio.

- Minha Casa, Minha Vida (Portaria MCID nº 333, de 30/03/2026; gov.br):
  Faixa 1 até R$ 3.200/mês; Faixa 2 de R$ 3.200,01 a R$ 5.000; Faixa 3 de
  R$ 5.000,01 a R$ 9.600; Faixa 4 (Classe Média) até R$ 13.000. Tetos de
  imóvel: Faixa 3 até R$ 400 mil; Faixa 4 até R$ 600 mil. No Rio de
  Janeiro, Faixas 1 e 2 limitam o imóvel a R$ 275 mil. Subsídio/desconto
  do FGTS de até ~R$ 55 mil nas Faixas 1 e 2. Juros aproximados: Faixa 1
  4,25%–5% a.a.; Faixa 2 5%–6,5% a.a.; Faixa 3 7,66% a.a.; Faixa 4 10% a.a.
  nominal. Prazo até 420 meses (35 anos); parcela limitada a 30% da renda
  bruta.
- Caixa SBPE (fontes secundárias, nov/2026): financia até 80% do valor de
  avaliação na tabela SAC (entrada mínima de 20%) e até 70% na Price
  (entrada de 30%); taxa de balcão a partir de ~10,92% a.a. + TR (outra
  fonte cita ~11,19% a.a.). Teto do SFH: R$ 2,25 milhões segundo fontes
  secundárias; a página do fgts.gov.br informa R$ 1.500.000 — conflito
  não resolvido no relatório de origem.
- FGTS: pode ser usado como entrada, amortização ou pagamento de parcelas;
  exige mínimo de 3 anos sob o regime do FGTS, não ter financiamento ativo
  no SFH e não ser proprietário de outro imóvel residencial no município
  de residência/trabalho.
- Custos de fechamento no Rio: reservar ~4%–6% do preço — ITBI 3% +
  escritura e registro (~0,9% juntos num exemplo de R$ 2 mi) + advogado
  (~1%, opcional). Corretagem de 6%–8% é, em regra, do vendedor.
- Exemplo numérico (a partir das alíquotas acima, não de simulação
  oficial): apartamento de R$ 140.000 → ITBI R$ 4.200 + escritura/registro
  estimados em ~R$ 1.300–R$ 2.800 → reservar ~R$ 5.500–R$ 8.400 (4%–6%).

## Totais da pesquisa inicial (05/12/2026)

- Aluguel dentro do teto (R$ 600 de custo total): 8 achados.
- Compra — apartamentos: 35 achados.
- Compra — casas: 46 achados.
- Compra — terrenos: 20 achados.
- Total de achados registrados: 109.
