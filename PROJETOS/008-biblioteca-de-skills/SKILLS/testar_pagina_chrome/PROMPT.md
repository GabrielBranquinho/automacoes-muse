# Prompt pronto — Testar Página no Chrome

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a inspeção técnica de uma página web com Chrome DevTools MCP. Em linguagem simples: abrir a página num Chrome de laboratório — isolado, sem o seu perfil, sem contas logadas, sem janela visível — e ler o que acontece por dentro: erros no console, requisições de rede e desempenho de carregamento, com evidência medida em vez de achismo.

O prompt já carrega as regras que não podem ficar de fora: modo isolado e headless sempre, evidência com URL e momento, fato separado de interpretação e página que exigiu login reportada como não verificada. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<PAGINA_E_OBJETIVO>` | Qual página testar e o que exatamente verificar: console, rede, desempenho ou um erro específico. | a página pública de produtos da minha loja fictícia de cerâmica, que abre em branco para alguns visitantes; verificar console, rede e desempenho |
| `<DEVTOOLS_MCP>` | Se o Chrome DevTools MCP já está instalado no seu ambiente, e a versão. | instalado no ambiente, versão conferida antes do teste |
| `<EXIGE_LOGIN>` | Se a página exige login e, se exigir, o procedimento combinado sem expor credencial. | a página testada é pública e não exige login; área logada fica fora e é reportada como não verificada |
| `<ONDE_REGISTRO>` | Onde fica o registro da inspeção, com URL, momento e evidências. | no arquivo de relatório da inspeção do projeto |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Testar Página no Chrome" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Página e objetivo: <PAGINA_E_OBJETIVO>
- Chrome DevTools MCP: <DEVTOOLS_MCP>
- Exige login: <EXIGE_LOGIN>
- Onde ficam registro e frames: <ONDE_REGISTRO>

Regras da execução:
- Avise antes que vai usar o Chrome DevTools MCP, em qual página e para
  verificar o quê.
- Rode isolado e headless, sempre sem perfil pessoal e sem coleta de
  estatísticas de uso ou de desempenho externo. Isolado quer dizer perfil
  descartável: nada da minha navegação pessoal entra, nada da inspeção fica.
- Capture a evidência — mensagens de console, requisições relevantes e
  métricas — com a URL e o momento do teste. Evidência sem URL e sem horário
  não se reproduz depois.
- Separe fato de interpretação: fato medido é o que a ferramenta leu;
  interpretação é a explicação do porquê. Página que não carregou ou exigiu
  login é reportada como não verificada, não como aprovada.
- Nunca use esta inspeção para navegar e agir como usuário — login,
  formulário e compra são trabalho do navegador principal do meu ambiente,
  com a minha sessão e o meu controle.
- Testar página que exige credencial ou dado pessoal só com minha decisão e
  sem registrar segredo. Publicar o relatório nomeando site de terceiros
  também é decisão minha, com fato e interpretação separados.
- Desempenho medido em laboratório vale para comparar antes e depois de uma
  correção no mesmo ambiente, não como promessa do que cada visitante sente
  no aparelho real.
- Se o Chrome DevTools MCP não estiver no ambiente, declare isso em vez de
  fingir uma inspeção. Se faltar informação essencial, pergunte antes de
  executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Testar Página no Chrome" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Página e objetivo: a página pública de produtos da minha loja fictícia de
  cerâmica, que abre em branco para alguns visitantes; verificar console,
  rede e desempenho
- Chrome DevTools MCP: instalado no ambiente, versão conferida antes do teste
- Exige login: a página testada é pública e não exige login; área logada
  fica fora e é reportada como não verificada
- Onde ficam registro e frames: no arquivo de relatório da inspeção do projeto

Regras da execução:
- Avise antes que vai usar o Chrome DevTools MCP, em qual página e para
  verificar o quê.
- Rode isolado e headless, sempre sem perfil pessoal e sem coleta de
  estatísticas de uso ou de desempenho externo. Isolado quer dizer perfil
  descartável: nada da minha navegação pessoal entra, nada da inspeção fica.
- Capture a evidência — mensagens de console, requisições relevantes e
  métricas — com a URL e o momento do teste. Evidência sem URL e sem horário
  não se reproduz depois.
- Separe fato de interpretação: fato medido é o que a ferramenta leu;
  interpretação é a explicação do porquê. Página que não carregou ou exigiu
  login é reportada como não verificada, não como aprovada.
- Nunca use esta inspeção para navegar e agir como usuário — login,
  formulário e compra são trabalho do navegador principal do meu ambiente,
  com a minha sessão e o meu controle.
- Testar página que exige credencial ou dado pessoal só com minha decisão e
  sem registrar segredo. Publicar o relatório nomeando site de terceiros
  também é decisão minha, com fato e interpretação separados.
- Desempenho medido em laboratório vale para comparar antes e depois de uma
  correção no mesmo ambiente, não como promessa do que cada visitante sente
  no aparelho real.
- Se o Chrome DevTools MCP não estiver no ambiente, declare isso em vez de
  fingir uma inspeção. Se faltar informação essencial, pergunte antes de
  executar.
```

Resultado esperado desse pedido, em linguagem simples: a página é inspecionada em laboratório isolado, com console, rede e desempenho medidos, fato separado de interpretação e o que exige login declarado como não verificado.

## Como conferir a resposta do agente

- **Aviso dado** com página e objetivo da inspeção.
- **Modo isolado e headless** confirmado, sem perfil pessoal.
- **Evidência com URL e momento**, reproduzível depois.
- **Fato, interpretação e não verificado separados** no relatório.
- **Nenhum segredo registrado:** sem token, cookie ou dado pessoal trafegado.

## Limites deste prompt

O prompt pede a inspeção; ele não instala o Chrome DevTools MCP. Inspeção headless não reproduz tudo que um usuário real vê — página que só quebra no celular com rede móvel lenta pode passar limpa no laboratório. Erro intermitente pode não aparecer na janela do teste: três carregamentos limpos provam que ele não ocorreu naquelas três vezes, naquele ambiente. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Inspecionar com o perfil pessoal** para já estar logado, misturando sessão e cache no resultado.
- **Reportar página que exigiu login como sem erros**, quando ela foi barrada, não verificada.
- **Misturar interpretação com fato** sobre a causa do erro.
- **Copiar requisição inteira com token** para o relatório.

## Critério de pronto e evidência

O pedido está bem executado quando você foi avisado, a inspeção rodou isolada e headless sem perfil pessoal, console, rede e métricas foram capturados com URL e momento, fato medido, interpretação e não verificado estão separados e nenhum segredo ou dado pessoal foi registrado.

## Privacidade

A inspeção roda sem perfil pessoal justamente para não tocar em conta, histórico e sessão seus. O relatório registra o necessário ao diagnóstico e nunca credencial, token, cookie ou dado pessoal que a página trafegue; página com login só entra com a sua decisão e procedimento sem exposição de segredo. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
