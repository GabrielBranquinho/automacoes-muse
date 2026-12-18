---
name: agente-codigo-opencode
description: Usar o OpenCode como agente de código alternativo, isolado e sob orquestração do agente principal, quando o dono pedir explicitamente ou quando fizer sentido comparar abordagens.
---

# Agente de Código OpenCode

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## O que é, em linguagem simples

É o modo de chamar um segundo agente de código — o OpenCode, um programa de linha de comando que lê e escreve código usando um modelo de IA — sem perder o controle. Pense num revisor externo chamado para uma tarefa específica: o agente principal (a sua IA de sempre) continua sendo o chefe da obra. Ele define a tarefa, entrega ao OpenCode num ambiente separado, recebe o resultado, confere linha por linha o que mudou (o *diff*, a lista de alterações) e só então decide aplicar ou descartar. Nada do que o segundo agente produz entra no seu projeto sem passar por essa conferência.

Serve para duas situações: quando você pede explicitamente para usar o OpenCode, e quando vale comparar duas abordagens para o mesmo problema antes de decidir qual seguir.

## Quando usar

- O dono pediu explicitamente para usar o OpenCode numa tarefa de código.
- Vale comparar a abordagem de um segundo agente de código antes de decidir (por exemplo, duas formas de refatorar a mesma função).

## Quando não usar

- Como substituto silencioso do agente principal: ele continua sendo o orquestrador, e a troca nunca acontece sem o dono saber.
- Para configurar provedor ou credencial sem decisão do dono.
- Para tarefa que o agente principal já resolve bem sozinho, só por novidade: um segundo agente custa tempo, crédito de API e uma conferência a mais.

## Perguntas de adaptação

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. O OpenCode já está instalado no seu ambiente? Em qual caminho e versão?
2. Qual provedor/modelo você quer usar, e quem fornece a credencial (sempre pelo cofre do ambiente, nunca em chat ou arquivo)?
3. O ambiente de execução deve ser isolado (HOME próprio, sem acesso ao perfil pessoal)?
4. Em quais situações o segundo agente pode ser chamado: só quando você pedir, ou também quando o agente principal julgar que comparar vale a pena?
5. Onde ficam os registros do que foi pedido, do que voltou e do que foi aproveitado ou rejeitado?

## Configuração de exemplo (placeholders)

```yaml
opencode:
  instalado: "<sim ou nao; se nao, parar e perguntar ao dono>"
  caminho_e_versao: "<ex.: /usr/local/bin/opencode, versao conferida no ambiente>"
  provedor_e_modelo: "<provedor e modelo escolhidos pelo dono>"
  credencial: "<referencia ao cofre do ambiente; nunca o valor da chave>"
  ambiente_isolado: "<sim (HOME proprio) ou nao, com motivo registrado>"
  quando_chamar: "<so a pedido do dono | tambem para comparar abordagens>"
  onde_registros: "<pasta ou arquivo onde ficam pedido, resultado e decisao>"
```

## Passo a passo

1. **Avise antes.** Diga ao dono que vai usar o OpenCode, para qual tarefa e por quê — só para ele saber, sem transformar em burocracia.
2. **Defina a tarefa por escrito.** O agente principal escreve o pedido de forma fechada: o que fazer, em quais arquivos, o que não tocar e como o resultado será conferido (teste que deve passar, comportamento esperado).
3. **Rode isolado.** Execute o OpenCode em ambiente isolado, sem misturar configuração e credenciais do perfil pessoal. Nenhum provedor ou credencial vem pré-configurado nesta skill: configurar provedor exige decisão do dono.
4. **Receba e confira o diff.** O agente principal lê todas as alterações devolvidas, roda os testes combinados e compara com o pedido. Código que ninguém leu não entra.
5. **Aplique ou descarte, com motivo.** Aproveitado: aplica o conteúdo exato conferido. Rejeitado: descarta e registra por quê (erro, escopo maior que o pedido, abordagem pior).
6. **Registre.** Anote o que foi pedido, o que voltou e o que foi aproveitado ou rejeitado, com o motivo, no lugar definido na configuração.

## Mecanismo técnico

O isolamento é a peça central: um HOME próprio (a pasta de configuração do usuário que o processo enxerga) impede que o segundo agente leia configurações, históricos e credenciais do perfil pessoal, e impede que a configuração dele polua a do agente principal. A credencial do provedor nunca aparece em chat, arquivo ou registro: o processo a recebe pelo cofre do ambiente (o mecanismo seguro de segredos da sua plataforma), e o registro guarda só a referência ("credencial do provedor X, via cofre"), nunca o valor.

A orquestração é assimétrica de propósito: o OpenCode propõe, o agente principal dispõe. Isso mantém um único responsável pelo estado final do projeto — se algo quebra, sabe-se quem aprovou o quê. O diff é a fronteira de conferência: tudo o que o segundo agente fez aparece ali, e nada fora do diff (arquivo apagado sem aparecer, comando executado no sistema) é aceitável sem declaração explícita.

## Portões de aprovação

- Instalar o OpenCode, configurar provedor ou gastar crédito de API: só com decisão do dono.
- Aplicar código gerado em repositório ou sistema real: conferir antes e aprovar o conteúdo exato.
- Dar ao segundo agente acesso a pasta fora do escopo da tarefa: decisão do dono, registrada.

## Exemplo preenchido (fictício, completo)

Situação fictícia: a dona de uma loja virtual fictícia de papelaria pede para comparar duas formas de corrigir o cálculo de frete, que cobra a mais em pedidos leves.

- **Aviso:** "Vou chamar o OpenCode para propor uma correção alternativa do cálculo de frete e comparar com a minha antes de aplicar qualquer uma."
- **Pedido escrito ao OpenCode:** "Na função `calcular_frete` do arquivo `frete.py`, pedidos de até 500 g devem custar a tarifa mínima de R$ 12,00; acima disso, R$ 12,00 + R$ 2,50 por cada 500 g adicionais ou fração. Não altere outros arquivos. O teste `teste_frete.py` precisa passar inteiro."
- **Execução:** ambiente isolado, provedor e modelo já configurados pela dona via cofre; nenhum arquivo fora de `frete.py` foi tocado.
- **O que voltou:** diff de 14 linhas alteradas só em `frete.py`; os 9 testes de `teste_frete.py` passaram, incluindo o caso de 400 g cobrando R$ 12,00 e o de 1.200 g cobrando R$ 17,00 (12,00 + 2 × 2,50).
- **Conferência do agente principal:** leu o diff inteiro; achou a solução correta, mas mais longa que a própria proposta (14 linhas contra 9) por repetir a constante da tarifa em dois lugares.
- **Decisão registrada:** aproveitada a lógica do OpenCode para o arredondamento por fração, rejeitada a repetição da constante; aplicada a versão final conferida, com os 9 testes verdes. Registro guardado na pasta de registros do projeto, sem nenhuma credencial no texto.

## Limites honestos

- Esta skill não instala o OpenCode, não fornece credencial e não garante que o segundo agente produza código melhor. Sem provedor configurado pelo dono, ela não executa — e a IA deve dizer isso em vez de fingir uma comparação.
- Comparar custa o dobro: caso concreto, numa correção de uma linha já óbvia, chamar o segundo agente gasta crédito e uma conferência inteira para confirmar o que já se sabia. A comparação vale quando a abordagem é genuinamente incerta.
- O isolamento protege configuração e credencial, não o código da tarefa: se o pedido mandar editar um arquivo sensível, o segundo agente vai editá-lo. Escopo fechado no pedido e leitura do diff são a proteção real.
- O resultado varia com provedor e modelo escolhidos; trocar o modelo muda a qualidade da proposta, e esta skill não promete equivalência entre eles.

## Critério de pronto e evidência

Pronto quando: o dono foi avisado antes; o pedido escrito existe; o diff devolvido foi lido inteiro pelo agente principal; os testes combinados rodaram com resultado registrado; a decisão (aplicar, aproveitar em parte ou descartar) está registrada com motivo; nenhum segredo aparece em registro ou arquivo. Evidência: o registro da tarefa com pedido, resumo do diff, resultado dos testes e decisão — quem lê depois consegue reconstruir o que aconteceu sem perguntar a ninguém.

## Erros comuns

- Aplicar o código devolvido sem ler o diff porque "os testes passaram": teste verde não cobre arquivo alterado fora do escopo.
- Rodar no perfil pessoal "só desta vez": mistura configuração e expõe credencial do perfil ao segundo processo.
- Pedido aberto ("melhora esse módulo"): o segundo agente devolve uma refatoração gigante impossível de conferir com segurança. Pedido fechado, diff conferível.
- Colar a chave de API no chat ou num arquivo de configuração para "facilitar": credencial só pelo cofre, sempre.
- Não registrar a rejeição: sem o motivo anotado, a mesma proposta ruim volta na próxima comparação.

## Privacidade

O que nunca entra em registro, arquivo ou conversa: valor de credencial, token, senha ou dado pessoal de terceiros que por acaso esteja no código. O registro guarda pedido, diff resumido, testes e decisão — nunca segredo. O ambiente isolado não deve enxergar o perfil pessoal; se a tarefa exigir dado real de cliente para reproduzir um erro, isso é decisão do dono, com o dado mínimo necessário e descarte registrado ao fim.
