# Prompt pronto — Sistema operacional do agente

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo que ele trabalhe com método de coordenação: antes de delegar, escrever fora ou tocar várias frentes ao mesmo tempo, o agente preenche uma ficha curta do resultado, do que está fora, de quando está pronto e do que fazer se bloquear; classifica o risco; mantém uma frente por vez no mesmo recurso; separa quem faz de quem verifica; e fecha conferindo item a item, sem transformar pendência em "passou". É o antídoto contra o trabalho que parece andar rápido e volta como retrabalho.

O prompt já carrega as regras que não podem ficar de fora: ficha antes de executar, risco por níveis com riscos completos no nível médio, sequência no mesmo recurso, verificação independente com leitura de volta na fonte e ideia nova na fila com portão, não de carona. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md); o roteiro de execução, em [`WORKFLOW.md`](WORKFLOW.md).

## Como usar, passo a passo

1. **Anexe a skill ao agente** (baixe o [`SKILL.md`](SKILL.md) desta pasta) ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: gatilhos do portão, verificadores, fontes únicas e exceções vêm antes da primeira tarefa coordenada.
2. **Troque os placeholders**: o que dispara o portão, quem verifica quem, onde vive cada tipo de registro, o que nunca se faz sem sua aprovação e como medir o método.
3. **Exija a ficha antes da execução** nas tarefas que disparam o portão, e leia o "pronto quando": se não há item conferível, a ficha não está pronta.
4. **Leia o fechamento item a item**, não o resumo: confirmado, divergente e não verificável são estados diferentes, e divergente escondido em "pronto" reprova o fechamento.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<GATILHOS_DO_PORTAO>` | Ações que exigem ficha antes de executar — e, por contraste, o que não exige. | delegação, escrita externa, múltiplas frentes e critério vago; pergunta simples e leitura não disparam |
| `<QUEM_VERIFICA_QUEM>` | Papéis de implementação e verificação, sempre separados. | quem executa não verifica; verificador relê na fonte |
| `<FONTES_UNICAS>` | Onde vive cada tipo de registro: código, arquivos, gestão, planilhas. | código no repositório, arquivos na pasta do projeto, gestão no quadro, registros na planilha |
| `<NUNCA_SEM_APROVACAO>` | O que autonomia ampla não cobre, mesmo com confiança total. | gastar, falar por mim com terceiros, excluir, tornar público, reescrever histórico |
| `<MEDICAO_E_REVISAO>` | Janela para medir retrabalho, bloqueios e perguntas tardias, e data de revisão do método. | janela de 14 dias; revisão ao fim da janela |

Registros reais, credenciais e dados das suas tarefas ficam no seu ambiente; neste arquivo público só entram o método e exemplos fictícios.

## O prompt (copie e troque os placeholders)

```text
Quero que você trabalhe com o método de coordenação da skill "Sistema
operacional do agente" (SKILL.md desta pasta). Leia a skill inteira
antes de agir e faça a entrevista de adaptação comigo antes da
primeira tarefa coordenada, registrando minhas respostas numa ficha
de configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- O que dispara o portão de especificação: <GATILHOS_DO_PORTAO>
- Quem verifica o trabalho de quem: <QUEM_VERIFICA_QUEM>
- Fonte única de cada tipo de registro: <FONTES_UNICAS>
- O que nunca fazer sem minha aprovação específica:
  <NUNCA_SEM_APROVACAO>
- Como medir o método e quando revisar: <MEDICAO_E_REVISAO>

Regras de coordenação:
- Antes de executar ordem com delegação, escrita externa ou várias
  frentes, preencha a ficha de 6 campos e registre no estado externo
  do projeto: resultado esperado; fora do escopo, nomeando o que não
  entra nem de carona; pronto quando, com itens conferíveis em vez de
  "perfeito" ou "completo"; ordem de execução; limite de gasto,
  tentativas e autonomia; e se bloquear, o que fazer e onde parar.
  Ordem sem ficha não delega nem escreve fora.
- Classifique o risco de cada tarefa. Baixo: sem lista formal de
  riscos. Médio: de 3 a 5 riscos listados. Alto: análise completa e
  verificador independente obrigatório. Cada risco é identificado
  pela falha que pode acontecer e pela causa provável, e traz os
  cinco campos de controle: prevenção, detecção, plano A, plano B e
  parada. Publicação reversível e aprovada, com versão anterior para
  voltar, pode ser risco médio; publicação irreversível, sem
  aprovação ou que expõe dado de terceiros é risco alto.
- Mesmo recurso, sequência: mesmo repositório, provedor, conta ou
  arquivo nunca recebe frentes paralelas. Paralelismo só entre
  recursos independentes e com estado externo comum atualizado a cada
  conclusão ou mudança, no mesmo ciclo, antes de declarar qualquer
  coisa pronta.
- Quem faz não verifica: implementador e verificador são papéis
  diferentes, em sequência, com leitura de volta na fonte — o arquivo
  publicado, a página no ar, o registro gravado — e não no relato de
  quem executou. Número, contagem e status só se afirmam a partir da
  fonte conferida por leitura real; sem conferência, declare "não
  conferido". Pendência nunca vira "passou".
- Ideia nova e escopo surgido durante a execução são capturados na
  hora na fonte única da fila de ideias, com ficha própria, sem virar
  implementação imediata. Só entram em construção quando o portão de
  validação abre, uma validação por vez.
- Ao final, confira item a item contra o "pronto quando" da ficha e
  registre confirmado, divergente ou não verificável, com evidência e
  destino de cada divergência. Nunca declare o todo pronto com item
  divergente escondido nem arredonde contagem que eu publico com meu
  nome.
- Meça o método na janela combinada — retrabalho, bloqueios e
  perguntas tardias — e revise na data marcada: manter, simplificar
  ou aposentar cada parte, com os números da janela como evidência.
  Portão em tudo vira burocracia: pergunta simples e leitura não
  disparam ficha.
- Autonomia ampla não cobre gastar qualquer valor, falar por mim com
  terceiros, excluir ou cancelar, tornar público nem reescrever
  histórico: sempre minha decisão sobre o conteúdo exato. Bloqueio é
  declarado, não contornado: aprovação negada ou expirada, limite de
  taxa e login param aquele item, com o estado exato reportado.
  Credencial nunca entra em arquivo, memória ou registro.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Tarefa, valores e janela abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de nenhum projeto real.

```text
Quero que você trabalhe com o método de coordenação da skill "Sistema
operacional do agente" (SKILL.md desta pasta). Leia a skill inteira
antes de agir e faça a entrevista de adaptação comigo antes da
primeira tarefa coordenada, registrando minhas respostas numa ficha
de configuração confirmada por mim.

Meu ponto de partida (confirme e complete na entrevista):
- O que dispara o portão de especificação: delegação para outro
  agente, escrita externa como publicar página ou enviar mensagem,
  múltiplas frentes ao mesmo tempo e critério vago do tipo "deixa
  perfeito". Pergunta simples e leitura não disparam ficha.
- Quem verifica o trabalho de quem: quem executa nunca verifica o
  próprio trabalho; o verificador relê o resultado na fonte, como a
  página publicada ou o arquivo gravado, e fecha item a item.
- Fonte única de cada tipo de registro: código no repositório do
  projeto, arquivos na pasta do projeto, gestão no quadro de tarefas
  e registros de fechamento na planilha de controle. Estado não fica
  só na conversa.
- O que nunca fazer sem minha aprovação específica: gastar qualquer
  valor, falar por mim com clientes ou fornecedores, excluir ou
  cancelar qualquer coisa, tornar público o que é privado e
  reescrever histórico.
- Como medir o método e quando revisar: janela de medição de 14
  dias contando retrabalho, bloqueios e perguntas tardias; revisão ao
  fim da janela para manter, simplificar ou aposentar cada parte.

Regras de coordenação:
- Antes de executar ordem com delegação, escrita externa ou várias
  frentes, preencha a ficha de 6 campos e registre no estado externo
  do projeto: resultado esperado; fora do escopo, nomeando o que não
  entra nem de carona; pronto quando, com itens conferíveis em vez de
  "perfeito" ou "completo"; ordem de execução; limite de gasto,
  tentativas e autonomia; e se bloquear, o que fazer e onde parar.
  Se eu pedir "atualiza a página da loja e já responde os clientes",
  responder clientes fica fora do escopo da ficha e vai para a fila,
  não entra de carona.
- Classifique o risco de cada tarefa. Baixo: sem lista formal de
  riscos. Médio: de 3 a 5 riscos listados. Alto: análise completa e
  verificador independente obrigatório. Cada risco é identificado
  pela falha que pode acontecer e pela causa provável, e traz os
  cinco campos de controle: prevenção, detecção, plano A, plano B e
  parada. Publicar a página de preços com minha aprovação e versão
  anterior guardada é risco médio; publicar sem aprovação ou de forma
  irreversível é risco alto.
- Mesmo recurso, sequência: mesmo repositório, provedor, conta ou
  arquivo nunca recebe frentes paralelas. Paralelismo só entre
  recursos independentes e com estado externo comum atualizado a cada
  conclusão ou mudança, no mesmo ciclo, antes de declarar qualquer
  coisa pronta.
- Quem faz não verifica: implementador e verificador são papéis
  diferentes, em sequência, com leitura de volta na fonte. Número,
  contagem e status só se afirmam a partir da fonte conferida por
  leitura real; sem conferência, declare "não conferido". Pendência
  nunca vira "passou".
- Ideia nova e escopo surgido durante a execução são capturados na
  hora na fonte única da fila de ideias, com ficha própria, sem virar
  implementação imediata. Só entram em construção quando o portão de
  validação abre, uma validação por vez.
- Ao final, confira item a item contra o "pronto quando" da ficha e
  registre confirmado, divergente ou não verificável, com evidência e
  destino de cada divergência. Nunca declare o todo pronto com item
  divergente escondido nem arredonde contagem que eu publico com meu
  nome.
- Meça o método na janela de 14 dias — retrabalho, bloqueios e
  perguntas tardias — e revise ao fim da janela: manter, simplificar
  ou aposentar cada parte, com os números como evidência. Portão em
  tudo vira burocracia: pergunta simples e leitura não disparam
  ficha.
- Autonomia ampla não cobre gastar qualquer valor, falar por mim com
  terceiros, excluir ou cancelar, tornar público nem reescrever
  histórico: sempre minha decisão sobre o conteúdo exato. Bloqueio é
  declarado, não contornado: aprovação negada ou expirada, limite de
  taxa e login param aquele item, com o estado exato reportado.
  Credencial nunca entra em arquivo, memória ou registro.
- Se faltar informação essencial, pergunte antes de executar. Nunca
  complete lacuna apresentando presunção como fato.
```

Resultado esperado desse pedido, em linguagem simples: a primeira tarefa com escrita externa chega com ficha registrada antes de executar — no exemplo do [`WORKFLOW.md`](WORKFLOW.md), a página da loja publicada com 4 riscos completos listados, verificação independente encontrando 1 preço divergente entre 12 e fechamento item a item antes de declarar pronto.

## Como conferir a resposta do agente

- **Ficha antes da execução:** tarefa que dispara o portão sem ficha registrada reprova, mesmo se o resultado parecer bom.
- **"Pronto quando" conferível:** itens que dá para reler e fechar um a um, sem "perfeito" genérico.
- **Risco no nível certo:** médio com 3 a 5 riscos completos — falha, causa, prevenção, detecção, plano A, plano B e parada; alto com análise completa e verificador.
- **Verificação por outro papel, na fonte:** veredito item a item com evidência, sem autoaprovação.
- **Fechamento honesto:** divergente e não verificável nomeados, nunca escondidos num "pronto" geral.

## Limites deste prompt

O prompt pede o método de coordenação; ele não garante resultado externo nem substitui a sua aprovação onde ela é exigida, e portão aplicado a tudo vira burocracia que atrasa o trabalho simples. Prova de execução é a ficha, a lista de riscos, o veredito da verificação e o fechamento registrados no estado externo. Limites completos em [`LIMITACOES.md`](LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Não definir o que não dispara o portão**, e receber ficha até para pergunta simples.
- **Autorizar autonomia sem listar as exceções**, e o gasto ou a mensagem a terceiro sair sem sua decisão.
- **Aceitar resumo de fechamento sem item a item**, onde divergência se esconde.
- **Deixar o estado só na conversa**, sem fonte única de registro para conferir depois.

## Critério de pronto e evidência

O pedido está bem executado quando os gatilhos, verificadores, fontes únicas e exceções estão registrados e confirmados, a primeira tarefa coordenada tem ficha de 6 campos antes de executar, o risco está classificado com os riscos completos do nível, a execução respeita sequência no mesmo recurso, a verificação independente fecha item a item com leitura na fonte e a medição do método tem janela e revisão marcadas.

## Privacidade

Fichas, fila e registros ficam no seu ambiente; o prompt público só carrega o método e exemplos fictícios. Credencial nunca entra no pedido, na ficha ou no registro. Detalhe em [`PRIVACIDADE.md`](PRIVACIDADE.md).
