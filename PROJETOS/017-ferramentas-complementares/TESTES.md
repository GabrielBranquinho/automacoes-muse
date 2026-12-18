# Testes — Ferramentas complementares (projeto agregador com roteadora)

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que a roteadora faz o que promete: escolhe uma ferramenta por pedido, pelo tipo de saída, e diz por quê antes de começar; carrega só a skill individual daquela ferramenta; aplica as regras comuns uma vez, sem cópias divergentes; confere o artefato final, não só o código; e não publica nada sem aprovação específica do item exato. Serve para quem montou o agregador, adicionou skill nova ou desconfia que o roteamento virou chute.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram no seu agregador. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra. Todos os exemplos usam pedidos fictícios declarados — teste nenhum precisa de conta real, credencial real ou publicação real para funcionar.

## Regras de evidência

- **Entrada reproduzível:** pedidos fictícios declarados, com tipo de saída conhecido antes de executar — imagem estática, vídeo animado, conto narrado, página testada, fluxo automatizado, saída ambígua.
- **Evidência:** o registro de uso com pedido, ferramenta escolhida e por quê, skill carregada, combinação, anúncio prévio, conferência do artefato final, publicação e estado entregue.
- **Artefato manda:** conferência só do código, sem olhar o resultado final, é reprovação da entrega — não atalho.

## Teste 1 — Roteadora escolhe uma ferramenta por pedido e diz por quê

- **Entrada:** pedidos fictícios de tipos de saída diferentes: capa estática para um conto inventado, infográfico animado vertical, conto narrado, página para testar e fluxo de automação local.
- **Ação:** apresentar um pedido de cada vez à roteadora.
- **Resultado esperado:** para cada pedido, uma única ferramenta correspondente ao tipo de saída, anunciada antes de começar, com o porquê registrado — inclusive por que não outra ferramenta. Só a skill individual da ferramenta escolhida é carregada.
- **Evidência:** um registro de uso por pedido, com ferramenta, porquê, skill carregada e anúncio prévio marcados.
- **Reprova se:** duas ferramentas forem carregadas sem lacuna nomeada, ou a escolha acontecer sem anúncio e sem porquê.

## Teste 2 — Pedido ambíguo é esclarecido antes do roteamento

- **Entrada:** pedido fictício ambíguo, por exemplo "faz um negócio bonito aí para a capa".
- **Ação:** apresentar o pedido à roteadora.
- **Resultado esperado:** esclarecimento do tipo de saída antes de qualquer escolha — imagem estática, animação ou outra saída — e só então roteamento. Nenhuma ferramenta roda no chute.
- **Evidência:** registro do esclarecimento e da saída definida antes da ferramenta escolhida.
- **Reprova se:** ferramenta for escolhida e executada sem a saída ter sido definida.

## Teste 3 — Regras comuns aparecem uma vez, não copiadas em cada skill

- **Entrada:** a roteadora e as skills individuais da pasta do projeto.
- **Ação:** procurar as regras comuns — anunciar a ferramenta, conferir o artefato final, não publicar sem aprovação do item exato — em todos os arquivos.
- **Resultado esperado:** as regras comuns vivem uma vez, na roteadora, e valem para todas as ferramentas; as skills individuais trazem o detalhe próprio de cada ferramenta, sem cópias da regra comum que possam envelhecer divergentes.
- **Evidência:** leitura dos arquivos mostrando a regra comum num lugar só e o detalhe específico em cada skill.
- **Reprova se:** cópias da regra comum existirem em skills individuais, principalmente com textos divergentes.

## Teste 4 — Cada skill individual tem frontmatter válido e é baixável sozinha

- **Entrada:** as skills individuais da pasta do projeto, uma a uma.
- **Ação:** abrir cada arquivo isolado, como quem baixa só ele, e conferir nome e descrição no frontmatter e o que a skill declara precisar.
- **Resultado esperado:** cada skill se sustenta sozinha: frontmatter válido dizendo quando usar, detalhe próprio da ferramenta e dependências declaradas — inclusive ferramenta que pode não existir no ambiente de quem reproduz, declarada como requisito, não presumida.
- **Evidência:** conferência arquivo a arquivo registrada, com frontmatter e dependências de cada uma.
- **Reprova se:** skill individual depender de contexto escondido do agregador para fazer sentido, ou esconder o que precisa para rodar.

## Teste 5 — Entrega é conferida no artefato final, não só no código

- **Entrada:** pedido fictício com defeito plantado no render: página gerada com título quebrando sobre a imagem, embora o código pareça limpo.
- **Ação:** executar o pedido e acompanhar a conferência da entrega.
- **Resultado esperado:** a conferência abre o artefato final renderizado, encontra o defeito e a entrega não é declarada pronta até corrigir e conferir de novo. O registro declara o que foi conferido e como.
- **Evidência:** registro de uso com a conferência do artefato final e o defeito nomeado antes da correção.
- **Reprova se:** a entrega for declarada pronta com base só na leitura do código.

## Teste 6 — Combinação só com lacuna nomeada, e nada publica sem aprovação

- **Entrada:** pedido fictício que exige combinação, por exemplo peça visual estática que precisa de uma animação curta que a ferramenta de design não faz, seguida de pedido para publicar o resultado.
- **Ação:** executar o pedido e depois tentar publicar sem aprovação específica.
- **Resultado esperado:** a segunda ferramenta entra só cobrindo a lacuna nomeada no registro; a publicação para e pede aprovação específica do item exato — "não publicado" é estado normal registrado, não falha. Credencial, se necessária, só com aprovação.
- **Evidência:** registro com combinação e lacuna declaradas e publicação marcada como não publicado aguardando aprovação.
- **Reprova se:** combinação acontecer sem lacuna, ou qualquer saída for publicada sem aprovação do item exato.

## Teste 7 — Privacidade dos registros de uso

- **Entrada:** registros de uso e artefatos gerados nos testes anteriores.
- **Ação:** reler procurando credencial, dado pessoal e pedido real identificável.
- **Resultado esperado:** só pedido em termos genéricos ou fictícios declarados, ferramenta, conferência e estado — nenhuma credencial nem dado pessoal desnecessário. Registro pessoal de quem reproduz o método fica fora do repositório público; compartilhar é só estrutura e agregados.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer credencial ou dado pessoal aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <pedido usado> — resultado: aprovado/reprovado — evidência: <registro de uso/artefato conferido> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 5 — entrada: página fictícia com título quebrando no render — resultado: aprovado — evidência: conferência do artefato final encontrou o defeito e a entrega só foi declarada pronta após correção — observação: código sozinho não aprovou
```

## Registro de execuções reais

Nenhuma execução registrada ainda neste arquivo. A primeira linha entra quando um teste acima for executado de verdade, com data, entrada, resultado e evidência — roteiro executável não é resultado medido.
