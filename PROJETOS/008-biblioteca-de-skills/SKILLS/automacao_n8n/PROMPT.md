# Prompt pronto — Automação com n8n

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo a criação ou o teste de uma automação local com n8n — o programa que liga aplicativos em cadeia: quando algo acontece num lugar, ele executa uma sequência de passos em outros. Em linguagem simples: o fluxo nasce em modo de teste, com dados de exemplo, roda só na sua máquina e isolado, e só vira operação permanente com decisão sua.

O prompt já carrega as regras que não podem ficar de fora: conector direto primeiro quando ele existe, nada exposto à rede sem decisão, credencial só pelo cofre, conferência nó a nó com caso feio e aviso de falha registrado. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<FLUXO>` | O fluxo que você quer: o que acontece, onde e o que deve resultar. | cada encomenda nova do formulário da minha confeitaria fictícia gravada numa planilha, com aviso no meu celular |
| `<INSTALACAO>` | Se o n8n já está instalado no seu ambiente, qual versão e onde roda. | instalado localmente na máquina da loja, versão conferida no ambiente |
| `<APLICATIVOS_E_CREDENCIAIS>` | Quais aplicativos o fluxo conecta e quais credenciais ele precisa, sempre pelo cofre. | formulário de encomendas e planilha, com as credenciais referenciadas pelo cofre do ambiente, nunca coladas |
| `<TIPO_E_GATILHO>` | Se é teste descartável ou operação permanente, o gatilho exato e a frequência. | operação permanente, disparando a cada resposta nova do formulário |
| `<AVISO_DE_FALHA>` | Quem recebe aviso de falha e em qual canal. | eu recebo o aviso de falha no celular, no mesmo canal dos avisos de encomenda |
| `<ONDE_DOCUMENTACAO>` | Onde fica a documentação do fluxo, para outra pessoa reproduzir sem você. | numa página de documentação do projeto, com o desenho dos nós e o passo de como pausar |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Automação com n8n" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Fluxo: <FLUXO>
- Instalação: <INSTALACAO>
- Aplicativos e credenciais: <APLICATIVOS_E_CREDENCIAIS>
- Tipo e gatilho: <TIPO_E_GATILHO>
- Aviso de falha: <AVISO_DE_FALHA>
- Onde fica a documentação: <ONDE_DOCUMENTACAO>

Regras da execução:
- Avise antes que vai usar o n8n, para qual fluxo e por que não um conector
  direto. Se já existe conector direto equivalente, prefira o conector: o
  n8n entra para o que precisa rodar sozinho ou não tem conector. Tarefa
  única e manual se faz direto, sem construir fluxo.
- Rode só localmente, em instalação isolada, sem expor à rede externa sem
  firewall ou proxy e decisão explícita minha. Isolado quer dizer
  configuração e credenciais próprias, sem misturar com o perfil pessoal.
- Nenhuma credencial entra sem minha aprovação; segredo nunca vai para
  arquivo versionado e o fluxo referencia o cofre, nunca o valor.
- Monte em modo de teste primeiro, com dados de exemplo, e confira cada nó:
  o que entra, como transforma e o que sai. Inclua o caso feio — campo
  vazio, nome com acento, valor zero — porque é na fronteira entre nós que o
  fluxo grava lixo em silêncio.
- Decida o destino do fluxo comigo: teste descartável encerra o processo ao
  terminar; operação permanente registra gatilho, frequência, aviso de falha
  e como parar. Parar precisa ser um passo conhecido, não uma investigação.
- Documente o que entra, o que sai e o que acontece em erro, de um jeito que
  outra pessoa reproduza sem adivinhar.
- Conectar conta real, enviar mensagem a terceiros, gastar ou trocar dado de
  exemplo por dado real de cliente exige minha aprovação sobre conteúdo e
  destino exatos.
- Se o n8n não estiver instalado ou a credencial não estiver aprovada,
  declare isso e pare: não desenhe um fluxo imaginário como se tivesse
  rodado. Se faltar informação essencial, pergunte antes de executar.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Automação com n8n" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Fluxo: cada encomenda nova do formulário da minha confeitaria fictícia
  gravada numa planilha, com aviso no meu celular
- Instalação: instalado localmente na máquina da loja, versão conferida no
  ambiente
- Aplicativos e credenciais: formulário de encomendas e planilha, com as
  credenciais referenciadas pelo cofre do ambiente, nunca coladas
- Tipo e gatilho: operação permanente, disparando a cada resposta nova do
  formulário
- Aviso de falha: eu recebo o aviso de falha no celular, no mesmo canal dos
  avisos de encomenda
- Onde fica a documentação: numa página de documentação do projeto, com o desenho
  dos nós e o passo de como pausar

Regras da execução:
- Avise antes que vai usar o n8n, para qual fluxo e por que não um conector
  direto. Se já existe conector direto equivalente, prefira o conector: o
  n8n entra para o que precisa rodar sozinho ou não tem conector. Tarefa
  única e manual se faz direto, sem construir fluxo.
- Rode só localmente, em instalação isolada, sem expor à rede externa sem
  firewall ou proxy e decisão explícita minha. Isolado quer dizer
  configuração e credenciais próprias, sem misturar com o perfil pessoal.
- Nenhuma credencial entra sem minha aprovação; segredo nunca vai para
  arquivo versionado e o fluxo referencia o cofre, nunca o valor.
- Monte em modo de teste primeiro, com dados de exemplo, e confira cada nó:
  o que entra, como transforma e o que sai. Inclua o caso feio — campo
  vazio, nome com acento, valor zero — porque é na fronteira entre nós que o
  fluxo grava lixo em silêncio.
- Decida o destino do fluxo comigo: teste descartável encerra o processo ao
  terminar; operação permanente registra gatilho, frequência, aviso de falha
  e como parar. Parar precisa ser um passo conhecido, não uma investigação.
- Documente o que entra, o que sai e o que acontece em erro, de um jeito que
  outra pessoa reproduza sem adivinhar.
- Conectar conta real, enviar mensagem a terceiros, gastar ou trocar dado de
  exemplo por dado real de cliente exige minha aprovação sobre conteúdo e
  destino exatos.
- Se o n8n não estiver instalado ou a credencial não estiver aprovada,
  declare isso e pare: não desenhe um fluxo imaginário como se tivesse
  rodado. Se faltar informação essencial, pergunte antes de executar.
```

Resultado esperado desse pedido, em linguagem simples: o fluxo nasce em teste com dados de exemplo, cada nó é conferido inclusive no caso feio, e a decisão de tornar permanente vem registrada com gatilho, aviso de falha, como pausar e o limite da máquina desligada declarado.

## Como conferir a resposta do agente

- **Motivo do n8n declarado:** roda sozinho ou falta conector direto — senão, conector direto.
- **Teste nó a nó com caso feio:** campo vazio e formato diferente conferidos, não só o caso bonito.
- **Destino decidido:** descartável encerrado ou permanente com gatilho, aviso de falha e como parar.
- **Nenhuma credencial em arquivo:** só referência ao cofre.
- **Limite da máquina declarado:** o que acontece com o fluxo quando o computador desliga.

## Limites deste prompt

O prompt pede o fluxo; ele não instala o n8n nem fornece credenciais. Fluxo local só roda enquanto a máquina e o processo estiverem ligados — o relatório das 7h não existe se o computador dorme às 23h. Cada aplicativo conectado é uma credencial a mais e uma API que pode mudar sem avisar; sem dono do aviso de falha, o fluxo quebra em silêncio. Automação errada em escala erra rápido: um nó mal conferido pode mandar a mesma mensagem 200 vezes. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Construir direto em operação permanente** para economizar tempo, e o primeiro erro acontecer com dado real.
- **Testar só com o caso bonito**, deixando campo vazio e formato diferente quebrarem na vida real.
- **Expor o n8n à internet** para facilitar o webhook, sem firewall ou proxy.
- **Fluxo permanente sem aviso de falha e sem como parar.**

## Critério de pronto e evidência

O pedido está bem executado quando você foi avisado, o fluxo rodou em teste com dados de exemplo incluindo um caso feio, cada nó foi conferido, o destino está decidido e registrado, a documentação permite reproduzir e nenhuma credencial aparece em arquivo ou registro.

## Privacidade

Valor de credencial, token e dado pessoal de cliente além do mínimo que o fluxo move nunca entram em arquivo versionado, documentação ou conversa. Dado de exemplo em teste é fictício; dado real só com a sua decisão, registrando onde ele fica gravado e quem enxerga. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
