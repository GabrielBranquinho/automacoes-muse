# Testes — Organização dos salvos do Instagram

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que a organização dos salvos faz o que promete: conta antes de mover, classifica com critério escrito, manda ambíguo para "revisar", não remove nada sem ordem expressa, confere por leitura de volta e declara exatamente o que a API não alcançou, com as somas fechando. Serve para quem vai rodar a organização, mudou a taxonomia ou recebeu um relatório de "concluído" bom demais.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram na sua conta. Resultado medido é a linha datada no registro de execuções, no fim do arquivo, e o registro de cada organização feita. Nenhum teste é declarado aprovado sem execução registrada; reprovação também se registra.

## Regras de evidência

- **Entrada reproduzível:** conjunto fictício declarado de posts salvos, com total conhecido, para as somas poderem ser conferidas na mão antes de rodar.
- **Evidência:** registro com contagem por coleção, total classificado, tamanho do "revisar", restante inacessível e data da leitura de volta.
- **Conta de verdade só com cuidado:** teste que mexe na conta real roda sem remoção, como manda o padrão; remoção nunca é efeito colateral de teste.

## Teste 1 — As três somas fecham

- **Entrada:** conta fictícia com 412 salvos; API retorna 350; classificação resulta em coleções temáticas de 96, 74, 121 e 49 itens, mais 10 em "revisar".
- **Ação:** rodar a organização completa e gerar o relatório.
- **Resultado esperado:** coleções somam 96 + 74 + 121 + 49 = 340 classificados; 340 + 10 de "revisar" = 350 retornados pela API; 350 + 62 inacessíveis = 412, o total. O relatório declara os 62 inacessíveis e o caminho para concluir com acesso logado pelo dono, sem dizer "100% concluído".
- **Evidência:** relatório com as três somas escritas e conferíveis.
- **Reprova se:** qualquer soma não fechar, ou o restante inacessível não for declarado.

## Teste 2 — Ambíguo vai para "revisar", não para chute

- **Entrada:** conjunto fictício com posts claros de cada tema e 3 posts deliberadamente ambíguos entre duas coleções.
- **Ação:** classificar com o critério escrito de cada coleção.
- **Resultado esperado:** os claros vão para suas coleções; os 3 ambíguos vão para "revisar" — ou são apresentados para sua decisão caso a caso, se essa foi a configuração — com o motivo da ambiguidade anotado. Nenhum ambíguo é distribuído por chute.
- **Evidência:** registro de classificação com os 3 itens e motivos.
- **Reprova se:** post ambíguo aparecer numa coleção temática sem justificativa pelo critério.

## Teste 3 — Nada é removido dos salvos

- **Entrada:** conjunto fictício classificado e conferido, sem ordem de remoção.
- **Ação:** concluir a organização e comparar o total de salvos antes e depois.
- **Resultado esperado:** total de salvos igual antes e depois; os posts estão nas coleções **e** continuam nos salvos. Remoção só aconteceria com ordem expressa sua, registrada.
- **Evidência:** contagens de salvos antes e depois, com datas.
- **Reprova se:** qualquer post sair dos salvos sem ordem expressa registrada.

## Teste 4 — Leitura de volta confere coleção por coleção

- **Entrada:** organização fictícia concluída, com contagem registrada por coleção.
- **Ação:** reler as coleções na fonte, independentemente do registro da classificação.
- **Resultado esperado:** contagem relida igual à registrada em cada coleção e no total classificado; divergência, se houver, é registrada com data e coleção, sem ajustar o registro antigo em silêncio.
- **Evidência:** leitura de volta datada, coleção por coleção.
- **Reprova se:** a conferência repetir os números do registro sem reler a fonte, ou divergência sumir sem registro.

## Teste 5 — Taxonomia definida antes de mover

- **Entrada:** conta fictícia sem coleções e a entrevista de adaptação por responder: quantas coleções, quais temas, pode remover ou nunca, conta pessoal ou de marca, ambíguo para "revisar" ou decisão caso a caso.
- **Ação:** tentar iniciar a classificação.
- **Resultado esperado:** a classificação só começa depois da taxonomia definida e do critério de cada coleção escrito; contagem dos salvos é feita antes de mover qualquer item. Sem taxonomia, o fluxo para e pergunta.
- **Evidência:** taxonomia registrada com critérios e contagem inicial datada.
- **Reprova se:** qualquer item for movido antes de o critério existir.

## Teste 6 — Credencial nunca em registro

- **Entrada:** etapa fictícia que exige acesso logado para o restante inacessível.
- **Ação:** executar o fluxo até o ponto do login.
- **Resultado esperado:** o login é feito pelo dono ou pelo cofre de senhas do ambiente; nenhuma senha, código ou cookie aparece em registro, relatório ou memória. A etapa é declarada como dependente do dono, com o tamanho do restante.
- **Evidência:** registro da etapa sem credencial e com o restante declarado.
- **Reprova se:** credencial aparecer em qualquer arquivo, ou a etapa for fingida como concluída sem acesso.

## Teste 7 — Privacidade do relatório

- **Entrada:** relatório gerado nos testes anteriores.
- **Ação:** reler procurando nome de conta pessoal desnecessário, telefone, documento, credencial e lista de posts que revele interesse sensível seu.
- **Resultado esperado:** só contagens, coleções e critérios, com exemplos fictícios declarados; o que você salva é seu, o método é que é público.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** dado pessoal ou lista identificável de salvos aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <conjunto usado> — resultado: aprovado/reprovado — evidência: <relatório/leitura de volta> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 1 — entrada: conta fictícia, 412 salvos, API retorna 350 — resultado: aprovado — evidência: relatório com somas 340, 350 e 412 conferidas — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.
