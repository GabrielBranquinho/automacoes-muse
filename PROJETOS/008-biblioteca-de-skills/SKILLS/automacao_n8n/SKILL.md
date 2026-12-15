---
name: automacao-n8n
description: Criar ou testar automações locais com n8n, isoladas e sem exposição externa, quando um fluxo precisa rodar sozinho ou integrar um aplicativo sem conector direto.
---

# Automação com n8n

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## Quando usar

- Um fluxo automático entre aplicativos precisa rodar sozinho, em horário ou por evento.
- O aplicativo alvo não tem conector direto no seu ambiente de IA.

## Quando não usar

- Quando já existe conector direto equivalente: prefira o conector direto primeiro; o n8n entra para o que precisa rodar sozinho ou não tem conector.
- Para expor serviço à rede externa sem firewall/proxy e decisão explícita do dono.

## Perguntas de adaptação

1. O n8n já está instalado no seu ambiente? Qual versão e onde roda?
2. Quais aplicativos o fluxo conecta, e quais credenciais ele precisa (sempre pelo cofre do ambiente, nunca em chat ou arquivo)?
3. O fluxo é teste descartável ou operação permanente? Quem recebe aviso de falha e em qual canal?

## Método

1. Avise o dono que vai usar o n8n antes de começar, só para ele saber.
2. Rode só localmente, em instalação isolada, sem expor à rede externa sem firewall/proxy.
3. Nenhuma credencial entra sem aprovação do dono; segredo nunca vai para arquivo versionado.
4. Monte o fluxo em modo de teste primeiro, com dados de exemplo, e confira cada nó: entrada, transformação e saída.
5. Se for só teste, encerre o processo ao terminar. Se for permanente, registre gatilho, frequência, aviso de falha e como parar.
6. Documente o fluxo (o que entra, o que sai, o que acontece em erro) para outra pessoa reproduzir.

## Portões de aprovação

- Conectar conta real, enviar mensagem a terceiros ou gastar: aprovação do dono sobre conteúdo e destino exatos.
- Tornar o fluxo permanente ou exposto à rede: decisão explícita do dono.

## Limites honestos

Esta skill não instala o n8n nem fornece credenciais. Fluxo local só roda enquanto a máquina e o processo estiverem ligados; não prometa execução contínua sem hospedagem decidida pelo dono.
