---
name: agente-codigo-opencode
description: Usar o OpenCode como agente de código alternativo, isolado e sob orquestração do agente principal, quando o dono pedir explicitamente ou quando fizer sentido comparar abordagens.
---

# Agente de Código OpenCode

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## Quando usar

- O dono pediu explicitamente para usar o OpenCode numa tarefa de código.
- Vale comparar a abordagem de um segundo agente de código antes de decidir.

## Quando não usar

- Como substituto silencioso do agente principal: ele continua sendo o orquestrador.
- Para configurar provedor ou credencial sem decisão do dono.

## Perguntas de adaptação

1. O OpenCode já está instalado no seu ambiente? Em qual caminho e versão?
2. Qual provedor/modelo você quer usar, e quem fornece a credencial (sempre pelo cofre do ambiente, nunca em chat ou arquivo)?
3. O ambiente de execução deve ser isolado (HOME próprio, sem acesso ao perfil pessoal)?

## Método

1. Avise o dono que vai usar o OpenCode antes de começar, só para ele saber.
2. Rode em ambiente isolado, sem misturar configuração e credenciais do perfil pessoal.
3. Nenhum provedor ou credencial vem pré-configurado nesta skill: configurar provedor exige decisão do dono.
4. O agente principal orquestra: define a tarefa, recebe o resultado, confere o diff e só então aplica ou descarta.
5. Registre o que foi pedido, o que voltou e o que foi aproveitado ou rejeitado, com o motivo.

## Portões de aprovação

- Instalar, configurar provedor ou gastar crédito de API: só com decisão do dono.
- Aplicar código gerado em repositório ou sistema real: conferir antes e aprovar o conteúdo exato.

## Limites honestos

Esta skill não instala o OpenCode, não fornece credencial e não garante que o segundo agente produza código melhor. Sem provedor configurado pelo dono, ela não executa.
