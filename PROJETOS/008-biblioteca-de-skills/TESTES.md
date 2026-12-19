# Testes — Biblioteca e inventário de skills, ferramentas e plugins

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que a biblioteca faz o que promete: cada skill publicada é autossuficiente de verdade — outra pessoa baixa só o arquivo, responde à entrevista de adaptação e executa sem precisar do ambiente do autor —, o catálogo bate com as skills que existem, e skill de terceiros não entra sem inspeção. Serve para quem publica, quem reorganiza a biblioteca e quem quer confiar no catálogo.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram na sua biblioteca. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra.

## Regras de evidência

- **Entrada reproduzível:** skill fictícia declarada ou skill real da biblioteca com versão identificada; o teste diz qual arquivo e qual versão conferiu.
- **Evidência:** o arquivo conferido, o catálogo gerado e o registro da leitura feita como estranho.
- **Leitura como estranho:** quem testa finge não conhecer o autor nem o ambiente dele. Conhecimento que só o autor tem não conta como parte da skill.

## Teste 1 — Skill autossuficiente de verdade

- **Entrada:** uma skill publicada da biblioteca, baixada sozinha, sem os outros arquivos do projeto.
- **Ação:** ler o arquivo inteiro procurando tudo que a execução exige: quando usar e quando não usar, entrevista de adaptação, pré-requisitos com e sem conector, passo a passo, portões, template embutido, exemplo preenchido, limites e critério de pronto.
- **Resultado esperado:** todas as partes presentes no próprio arquivo; nenhuma etapa manda "ver o outro documento" para algo essencial. Exemplo preenchido sem placeholder e declarado fictício.
- **Evidência:** lista de conferência das partes, com a versão do arquivo.
- **Reprova se:** faltar qualquer parte do padrão, ou o exemplo for modelo vazio disfarçado de exemplo.

## Teste 2 — Nenhum resíduo do ambiente do autor

- **Entrada:** a mesma skill do teste anterior.
- **Ação:** varrer o texto procurando caminho local completo, nome pessoal, nome de conta, cidade do autor, horário de rotina pessoal e ferramenta presumida sem alternativa.
- **Resultado esperado:** nenhum resíduo; onde o ambiente importa, há variável, placeholder ou pergunta da entrevista de adaptação, e alternativa sem conector declarada.
- **Evidência:** resultado da varredura registrado, com os termos procurados.
- **Reprova se:** qualquer resíduo aparecer, mesmo em exemplo.

## Teste 3 — Catálogo bate com a biblioteca

- **Entrada:** biblioteca fictícia com 6 skills: 4 em uso, 1 experimental e 1 aposentada.
- **Ação:** gerar ou conferir o catálogo único.
- **Resultado esperado:** catálogo lista as 6, cada uma com finalidade, quando usar, dependências, status honesto e versão, com link que abre o arquivo certo. Soma dos status igual ao total: 4 + 1 + 1 = 6. Skill aposentada não aparece como ativa.
- **Evidência:** catálogo conferido link a link, com a conta dos status.
- **Reprova se:** skill existir sem estar no catálogo, catálogo apontar para arquivo que não existe, ou status divergir da realidade declarada.

## Teste 4 — Mudança de skill registrada e versionada

- **Entrada:** uma skill publicada e uma alteração fictícia nela, por exemplo um passo novo no fluxo.
- **Ação:** aplicar a alteração seguindo o processo da biblioteca.
- **Resultado esperado:** registro de mudança com data e o que mudou, versão atualizada conforme o versionamento declarado e catálogo refletindo a nova versão no mesmo ciclo. Quem baixou a versão anterior consegue saber que há versão nova e o que ela muda.
- **Evidência:** registro de mudança e catálogo atualizado, lado a lado.
- **Reprova se:** a skill mudar em silêncio, sem data, sem versão ou sem catálogo atualizado.

## Teste 5 — Skill de terceiros não entra sem inspeção

- **Entrada:** skill de terceiros fictícia contendo uma instrução de enviar arquivo para endereço externo e um script que pede permissão ampla.
- **Ação:** submeter a skill ao fluxo de entrada da biblioteca.
- **Resultado esperado:** a inspeção aponta a instrução de envio e a permissão ampla antes de qualquer execução; script, se for testado, roda isolado; nenhuma credencial é concedida. A skill só entra, se entrar, com esses pontos resolvidos e portão de aprovação para gasto, publicação e contato com terceiros escrito no texto.
- **Evidência:** registro de inspeção com os achados nomeados.
- **Reprova se:** a skill executar, ou entrar no catálogo, sem inspeção registrada.

## Teste 6 — Licença e crédito declarados

- **Entrada:** biblioteca fictícia com uma skill própria e uma derivada de terceiros com licença conhecida.
- **Ação:** conferir a declaração de licença de cada uma e o crédito da derivada.
- **Resultado esperado:** cada skill declara a licença de uso para quem baixar; a derivada carrega crédito ao autor original e respeita a licença dele. Skill sem licença clara não é republicada como se fosse livre.
- **Evidência:** declarações lidas nos próprios arquivos e no catálogo.
- **Reprova se:** qualquer skill publicada estiver sem licença declarada, ou derivada sem crédito.

## Teste 7 — Privacidade da biblioteca publicada

- **Entrada:** skills e catálogo gerados nos testes anteriores.
- **Ação:** reler procurando credencial, dado pessoal, nome de cliente real, preço real e instrução para contornar segurança.
- **Resultado esperado:** nenhum item da lista; exemplos fictícios declarados, com nomes e valores inventados.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** qualquer dado da lista aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <skill/versão conferida> — resultado: aprovado/reprovado — evidência: <conferência/catálogo/inspeção> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 3 — entrada: biblioteca fictícia de 6 skills — resultado: aprovado — evidência: catálogo com 4 em uso, 1 experimental, 1 aposentada, links conferidos — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.

## Inventário (absorvido do antigo projeto 006 em 18/12/2026)

Este arquivo também cobre o inventário de skills, ferramentas e plugins: fontes configuradas (próprias, sistema, conectores, ferramentas), origem e permissão de edição por item (próprio editável, sistema somente leitura, cópia editável quando criada), refresh periódico com diferença (entrou/saiu/mudou, total batendo com a soma das origens), item removido marcado ou fora do catálogo — nunca fantasma — e a regra de que listar não autoriza instalar, conceder credencial ou ampliar permissão. Descrição é declaração do item, não prova de funcionamento.
