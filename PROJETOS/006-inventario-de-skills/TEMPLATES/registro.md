# Registro do inventário de skills, ferramentas e plugins — modelo

Este arquivo é um **modelo para copiar e preencher** a cada item catalogado. Ele serve para qualquer pessoa, em qualquer ambiente de agente: troque os espaços entre `< >` pelos seus valores e apague o que não se aplicar. Genérico aqui significa **adaptável**, nunca raso: o modelo já vem com a explicação do que cada campo significa, o porquê técnico de ele existir e um exemplo preenchido no fim.

## Para que serve este registro, em linguagem simples

Um agente com dezenas de skills, ferramentas e plugins tem um problema bobo e caro: na hora de usar, ninguém lembra o que existe, onde está, nem o que pode ser editado. A capacidade existe, mas não é encontrada — e o trabalho é refeito na mão ou com a ferramenta errada.

Este registro é o **catálogo pesquisável** de tudo que o agente tem à disposição: uma linha por item, com o que ele faz, de onde veio, se pode ser editado e onde ele mora. Com o catálogo atualizado, escolher a ferramenta certa vira consulta, não memória. E a atualização é automática e periódica, porque catálogo desatualizado vira fonte de verdade falsa: promete ferramenta que sumiu e esconde a que chegou.

## Como preencher, campo a campo

Copie a tabela abaixo e acrescente uma linha por item. Abaixo dela, a explicação de cada coluna.

```markdown
| nome | origem | descrição | editável | atualizado em | caminho/identificador | situação |
|---|---|---|---|---|---|---|
| <nome do item> | <próprio / sistema / conector / ferramenta instalada> | <o que faz, no idioma do dono> | <sim / não / cópia editável> | <data da última mudança na fonte> | <caminho ou identificador> | <ativo / removido em AAAA-MM-DD> |
```

- **nome**: o nome como o item se declara na fonte. Nome inventado no catálogo quebra a busca: quem procura pelo nome real não encontra, e quem encontra não sabe qual item é.
- **origem**: de onde o item vem — skill própria, skill do sistema, conector, ferramenta instalada. A origem decide quase tudo o resto: permissão de edição, confiança e o que acontece quando ele some.
- **descrição**: o que o item faz, resumido e traduzido para o idioma do dono, **sem inventar capacidade que o item não declara**. Descrição que promete mais que a ferramenta entrega é o defeito central de catálogo: o agente escolhe pela descrição, descobre no meio do trabalho que a capacidade não existe, e o retrabalho é do dono.
- **editável**: próprio editável, sistema somente leitura, ou cópia editável quando uma cópia foi criada para adaptar. Editar skill própria grava no arquivo real e é relido para confirmar; skill do sistema não se edita no lugar — cria-se cópia, e o catálogo registra as duas linhas e a relação entre elas.
- **atualizado em**: a data da última mudança do item na fonte, não a data em que o catálogo foi gerado. É o que permite ver item parado há meses e item que mudou ontem.
- **caminho/identificador**: onde o item mora — caminho do arquivo, nome do conector, identificador da ferramenta. Sem isso, o catálogo é lista de intenções: sabe que existe, não sabe abrir.
- **situação**: ativo ou removido com data. Item que some da fonte sai do catálogo ou é marcado removido; nunca fica fantasma, sendo escolhido para tarefas que não pode mais executar.

## O mecanismo por trás do registro (técnico)

O inventário é **coleta + normalização + diferença**. Coleta: cada fonte (skills próprias, sistema, conectores, ferramentas) é lida do seu lugar oficial. Normalização: tudo vira o mesmo formato de linha, com descrição no idioma do dono, para a busca e o filtro por origem funcionarem sobre o conjunto. Diferença: a cada refresh periódico, o catálogo novo é comparado com o anterior e o que entrou, saiu ou mudou é registrado e avisado — é a diferença, não a lista inteira, que merece atenção do dono. A página pesquisável com filtro por origem e detalhe por item é gerada a partir destas linhas; editar a página à mão em vez do registro cria duas verdades.

## Limites, com caso concreto

- O inventário lista o que existe **nas fontes consultadas**; não garante que ferramenta externa continua disponível, nem que conector continua autorizado. Caso concreto: conector listado como ativo pode ter a autorização expirada; o catálogo diz que ele existe, a tentativa de uso descobre que ele não responde — e essa descoberta atualiza a situação da linha.
- Catálogo não é autorização de instalação. Skill de terceiros listada aqui não foi inspecionada nem aprovada: instalar exige inspeção prévia, e script de terceiro só roda isolado. A linha registra existência, não confiança.
- Descrição traduzida pode perder precisão técnica. Quando a decisão depende do detalhe, vale a descrição original do item na fonte, apontada pelo caminho/identificador.

## Exemplo preenchido

Valores ilustrativos, para mostrar o nível de detalhe esperado — não são dados de ninguém:

```markdown
| nome | origem | descrição | editável | atualizado em | caminho/identificador | situação |
|---|---|---|---|---|---|---|
| triagem-de-vagas | próprio | monitora portais de vagas, aplica portões binários e registra candidaturas | sim | 2026-01-10 | <pasta de skills próprias>/triagem-de-vagas/SKILL.md | ativo |
| planilhas | conector | lê e edita planilhas da conta conectada | não | 2026-01-02 | conector de planilhas | ativo |
| editor-de-video | ferramenta instalada | corta, legenda e exporta vídeo vertical | não | 2025-12-18 | <caminho do executável> | ativo |
| skill-antiga-exemplo | próprio | fazia relatório semanal (substituída pela central) | sim | 2025-11-30 | <pasta de skills próprias>/skill-antiga-exemplo/SKILL.md | removido em 2026-01-05 |
```

## Regras deste registro

- **Descrição copiada da fonte, nunca embelezada.** Capacidade não declarada pelo item não aparece no catálogo.
- **Refresh com registro de mudança.** Entrou, saiu ou mudou desde o último ciclo é avisado; lista inteira repetida sem diferença é ruído.
- **Fantasma não fica.** Item removido da fonte é marcado removido com data ou sai do catálogo no mesmo ciclo.
- **Evidência de conclusão do refresh:** diferença entre o catálogo novo e o anterior (entrou, saiu, mudou) registrada e avisada. Refresh sem diferença conferida não é declarado feito.
- **Credencial nunca entra.** Conector se registra pelo nome e pela situação, nunca por token, senha ou chave.
