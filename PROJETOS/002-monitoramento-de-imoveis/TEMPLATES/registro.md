# Registro de monitoramento de imóveis — modelo

Este arquivo é um **modelo para copiar e preencher** a cada anúncio encontrado na pesquisa de imóveis. Ele serve para qualquer pessoa, em qualquer região: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Procurar imóvel em portal é olhar o mesmo anúncio dez vezes: ele some, volta com outro preço, ou continua lá meses depois de alugado. Sem registro, cada pesquisa semanal começa do zero e ninguém sabe o que é novidade, o que caiu de preço e o que saiu do ar.

Este registro é a **memória da pesquisa**: uma linha por anúncio realmente encontrado, com o custo completo calculado e a situação conferida a cada ciclo. É ele que permite avisar só do que mudou — achado novo dentro do teto, queda relevante de preço, anúncio anterior fora do ar — em vez de despejar a lista inteira toda semana.

O ponto central é o **custo total**. Anúncio de aluguel costuma destacar só o aluguel e esconder condomínio e IPTU. Um imóvel de "R$ 500" com condomínio de R$ 350 custa R$ 850 mais IPTU — e quem decide pelo preço-isca descobre isso na visita. Neste registro, quem decide é a soma.

## Como preencher, campo a campo

Copie a tabela abaixo e acrescente uma linha por anúncio. Abaixo dela, a explicação de cada coluna.

```markdown
| tipo | bairro | quartos | área | preço | condomínio | IPTU | custo total | mobiliado / novo-usado | publicado em | link | situação | conferido em |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| <aluguel/compra: apartamento/casa/terreno> | <bairro> | <nº ou "não informado"> | <m² ou "não informado"> | <valor anunciado> | <valor ou "não informado"> | <valor ou "não informado"> | <soma, ou "incompleto"> | <sim/não; novo/usado> | <data do anúncio> | <link do anúncio> | <dentro do teto / acima do teto (referência) / a confirmar (custo incompleto) / fora do ar> | <data da última conferência> |
```

- **tipo**: aluguel ou compra, e a categoria (apartamento, casa, terreno). Aluguel e compra têm regras diferentes neste método: aluguel é filtrado pelo teto de custo total; compra é registrada por categoria, com teto só se você definir um.
- **bairro**: o bairro do anúncio, na ordem de proximidade que você definiu. É o que permite ordenar a lista do mais perto para o mais longe, em vez de ordem aleatória do portal.
- **quartos** e **área**: como o anúncio declara. Dado ausente fica "não informado" — nunca estimado a partir da foto ou de anúncio parecido.
- **preço**: o valor anunciado (aluguel mensal ou preço de venda), copiado sem arredondar. Se o portal mostrar preço "a partir de", registre como está e anote que é preço-isca a confirmar.
- **condomínio** e **IPTU**: os valores mensais declarados, ou "não informado". São as duas parcelas que transformam preço-isca em custo real.
- **custo total**: aluguel + condomínio + IPTU, calculado por você a partir das três colunas anteriores. Se alguma parcela é "não informado", o custo total é **"incompleto"** — nunca uma soma parcial disfarçada de total. É esta coluna, e não o preço, que é comparada com o teto.
- **mobiliado / novo-usado**: o estado declarado do imóvel, porque muda a comparação entre dois anúncios de mesmo custo.
- **publicado em**: a data de publicação que o portal mostra. Anúncio antigo com preço baixo é candidato a anúncio expirado mantido no ar.
- **link**: o endereço do anúncio, para reverificar a cada ciclo e para você abrir direto, sem pesquisar de novo.
- **situação**: dentro do teto, acima do teto (registrado só como referência de mercado, claramente marcado), a confirmar ou fora do ar. "Dentro" e "acima" só se afirmam com o custo total completo: se alguma parcela é "não informado", a situação é **a confirmar (custo incompleto)**, mesmo que a soma conhecida pareça perto do teto — classificar sem a parcela é decisão sem dado. Anúncio que saiu do ar não é apagado: muda de situação, para a queda ser visível e o mesmo imóvel não ser "descoberto" de novo se republicado.
- **conferido em**: a data em que a linha foi reverificada no portal. Linha sem conferência recente é dado velho e deve ser tratada como tal.

## O mecanismo por trás do registro (técnico)

A comparação entre semanas só é válida se a coleta for repetível: **mesmos portais, na mesma ordem, com os mesmos filtros**, toda semana. Mudou o filtro, a diferença de resultado pode ser do filtro, não do mercado — e o registro não tem como separar os dois depois. Por isso a página de acompanhamento (abas por categoria, filtros de preço e proximidade) é gerada a partir destas linhas, e a validação de cada ciclo confere contagens, preço e link antes do aviso. O aviso é por **diferença**: compara o ciclo atual com o anterior e só reporta achado novo dentro do teto, saída do ar e mudança relevante de faixa de preço. Sem novidade, silêncio — monitoramento que avisa sempre vira ruído e é ignorado.

## Limites, com caso concreto

- O registro prova o que o anúncio dizia na data da conferência; **não garante disponibilidade nem preço final**. Caso concreto: imóvel dentro do teto na segunda pode estar alugado na quarta e o anúncio continuar no ar. Antes de visitar, preço vigente, endereço exato, condomínio, IPTU e disponibilidade são confirmados com o anunciante — e nenhum anunciante é contatado sem pedido expresso do dono.
- Portal que exige login que você não quer usar fica fora da pesquisa ou marcado como não verificado. O registro declara a lacuna; não finge cobertura total da região.
- Endereço do anúncio público não é endereço do dono: os dois nunca se misturam neste arquivo, e dado pessoal do dono não entra no registro.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém. Teto de aluguel do exemplo: custo total até R$ 900.

```markdown
| tipo | bairro | quartos | área | preço | condomínio | IPTU | custo total | mobiliado / novo-usado | publicado em | link | situação | conferido em |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| aluguel: apartamento | Bairro Exemplo | 2 | 55 m² | R$ 600 | R$ 180 | R$ 60 | R$ 840 | não mobiliado; usado | 2026-01-10 | https://exemplo.invalid/anuncio-1 | dentro do teto | 2026-01-15 |
| aluguel: apartamento | Bairro Exemplo | 1 | 40 m² | R$ 500 | R$ 350 | R$ 80 | R$ 930 | mobiliado; usado | 2026-01-12 | https://exemplo.invalid/anuncio-2 | acima do teto (referência) — preço-isca: R$ 500 anunciados, R$ 930 de custo total | 2026-01-15 |
| aluguel: casa | Bairro Exemplo | 3 | 70 m² | R$ 650 | não informado | R$ 50 | incompleto | não mobiliado; usado | 2026-01-13 | https://exemplo.invalid/anuncio-3 | a confirmar (custo incompleto) — soma conhecida R$ 700, condomínio não informado; não classificar sem a parcela | 2026-01-15 |
| compra: terreno | Bairro Exemplo | — | 250 m² | R$ 80.000 | — | não informado | — | — | 2025-12-20 | https://exemplo.invalid/anuncio-4 | fora do ar em 2026-01-15 | 2026-01-15 |
```

## Regras deste registro

- **Nunca inventar anúncio, preço, link ou data.** Só entra linha de anúncio realmente encontrado e aberto.
- **Dado ausente é "não informado"**, e custo total com parcela ausente é "incompleto". Estimativa disfarçada de soma é o defeito que este registro existe para evitar.
- **Acima do teto só como referência marcada.** Referência de mercado não se mistura com achado dentro do teto na contagem nem no aviso.
- **Saída do ar também registra.** A linha muda de situação com a data; apagar a linha apaga a evidência da mudança.
