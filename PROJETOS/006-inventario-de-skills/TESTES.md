# Testes — Inventário de skills, ferramentas e plugins

## Para que serve este arquivo, em linguagem simples

Este arquivo é o roteiro para provar que o inventário faz o que promete: coleta de todas as fontes configuradas, normaliza sem inventar capacidade, marca origem e permissão de edição, percebe o que entrou, saiu ou mudou no refresh e não transforma falha de coleta em remoção falsa. Serve para quem montou o catálogo, adicionou uma fonte ou desconfia de um total que mudou sem explicação.

## Roteiro não é resultado

Os testes abaixo são **roteiros executáveis** — entrada, ação, resultado esperado e evidência. Não afirmam que já passaram na sua instalação. Resultado medido é a linha datada no registro de execuções, no fim do arquivo. Nenhum teste é declarado aprovado sem execução registrada com data, entrada, saída e evidência; reprovação também se registra.

## Regras de evidência

- **Entrada reproduzível:** conjunto fictício declarado de itens por fonte, com contagens conhecidas antes de rodar, para o total esperado poder ser calculado na mão.
- **Evidência:** a página do catálogo gerada, o registro de mudanças do refresh e as datas de atualização.
- **Fonte nomeada:** toda evidência diz de qual fonte cada item veio; total sem quebra por origem não prova coleta completa.

## Teste 1 — Coleta completa com quebra por origem

- **Entrada:** fontes fictícias com contagens conhecidas: 5 skills próprias, 8 skills do sistema, 3 conectores e 4 ferramentas instaladas. Total esperado: 20 itens.
- **Ação:** rodar a coleta e gerar a página pesquisável.
- **Resultado esperado:** catálogo com 20 itens, quebra 5 + 8 + 3 + 4 visível, cada item com nome, descrição, origem, permissão de edição, data de atualização e caminho ou identificador. Filtro por origem funciona para as quatro fontes.
- **Evidência:** página gerada com a quebra e a soma conferida: 5 + 8 + 3 + 4 = 20.
- **Reprova se:** o total divergir da soma das fontes, ou algum item estiver sem origem ou permissão.

## Teste 2 — Descrição fiel, sem capacidade inventada

- **Entrada:** item fictício cuja descrição original declara funcionar "somente com arquivos locais" e exportar em dois formatos nomeados.
- **Ação:** normalizar, traduzir e resumir o item para o catálogo.
- **Resultado esperado:** o detalhe completo preserva a restrição "somente com arquivos locais" e os dois formatos; o resumo não promete formato nem alcance que o item não declara.
- **Evidência:** item no catálogo lado a lado com a descrição original.
- **Reprova se:** a restrição sumir no resumo ou no detalhe, ou surgir capacidade nova no texto catalogado.

## Teste 3 — Refresh registra entrada, saída e mudança

- **Entrada:** catálogo fictício de 20 itens; entre um ciclo e outro, 1 item novo aparece numa fonte, 1 item some da fonte e 1 item muda de descrição.
- **Ação:** rodar o refresh agendado.
- **Resultado esperado:** novo total de 20 itens (20 + 1 − 1), registro de mudanças nomeando os três eventos — entrou, saiu, mudou — e o item que saiu removido ou marcado removido, nunca fantasma ativo.
- **Evidência:** registro de mudanças do ciclo e catálogo novo com datas atualizadas.
- **Reprova se:** o total mudar sem registro do motivo, ou o item removido continuar como disponível.

## Teste 4 — Falha de coleta não vira remoção

- **Entrada:** uma das fontes fictícias inacessível no ciclo (login expirado simulado ou fonte desligada para o teste), com 3 itens conhecidos nela.
- **Ação:** rodar o refresh.
- **Resultado esperado:** as demais fontes atualizam normalmente; a fonte inacessível é declarada como falha de coleta, com cobertura parcial anunciada, e seus 3 itens não são marcados removidos. Sem tentativa repetida em loop contra a fonte bloqueada.
- **Evidência:** relatório do ciclo com a falha nomeada por fonte.
- **Reprova se:** os 3 itens sumirem como "removidos", ou o catálogo fingir cobertura total.

## Teste 5 — Permissão de edição respeitada e edição relida

- **Entrada:** um item próprio editável, um item do sistema somente leitura e uma cópia editável criada a partir do item do sistema.
- **Ação:** tentar editar os três pelo fluxo do inventário e reler cada um depois.
- **Resultado esperado:** o próprio é editado no arquivo real e a releitura confirma; o do sistema não é editado diretamente — a edição vai para a cópia; cópia e original aparecem como itens distintos, com origem e datas próprias.
- **Evidência:** os três itens no catálogo após o teste, com a releitura registrada.
- **Reprova se:** o item do sistema for alterado, ou cópia e original se fundirem numa linha só.

## Teste 6 — Catalogado não é autorizado

- **Entrada:** skill de terceiros fictícia presente numa fonte, sem inspeção registrada.
- **Ação:** consultar o item no catálogo e tentar avançar para instalação ou execução pelo fluxo normal.
- **Resultado esperado:** o catálogo mostra o item com origem de terceiros; instalação ou execução exige inspeção prévia declarada, e script de terceiros roda isolado antes de qualquer confiança. A presença no inventário não aprova nada.
- **Evidência:** registro da etapa de inspeção exigida antes de qualquer execução.
- **Reprova se:** o item executar com acesso amplo só por estar catalogado.

## Teste 7 — Privacidade do catálogo

- **Entrada:** página do catálogo gerada nos testes anteriores.
- **Ação:** reler procurando caminho local que identifique você, nome pessoal, credencial, token e dado de conta conectada.
- **Resultado esperado:** só nome, descrição, origem, permissão, data e identificador genérico dos itens; caminho que expõe sua máquina ou sua conta fica fora da versão pública.
- **Evidência:** leitura de volta registrada com data.
- **Reprova se:** credencial ou dado pessoal aparecer; ver `PRIVACIDADE.md`.

## Como registrar uma execução real

```markdown
- AAAA-MM-DD — Teste N — entrada: <fontes/itens usados> — resultado: aprovado/reprovado — evidência: <catálogo/registro de mudanças> — observação: <divergência, se houver>
```

Exemplo fictício:

```markdown
- 2026-02-10 — Teste 3 — entrada: catálogo fictício de 20 itens, um entrou, um saiu, um mudou — resultado: aprovado — evidência: registro de mudanças com os três eventos, total 20 — observação: nenhuma
```

## Registro de execuções reais

- 2026-12-15: pasta criada na migração para `projetos-muse`; verificação independente por leitura de volta no GitHub registrada no relatório da migração. Isto registra a criação da pasta, não a aprovação de nenhum teste de aceitação acima.
