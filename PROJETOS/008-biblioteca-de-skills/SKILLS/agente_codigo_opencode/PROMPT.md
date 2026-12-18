# Prompt pronto — Agente de Código OpenCode

## Para que serve este arquivo, em linguagem simples

Este arquivo traz um **pedido pronto para colar no seu agente de IA** pedindo o uso do OpenCode — um segundo agente de código, programa de linha de comando que lê e escreve código usando um modelo de IA — como executor alternativo isolado, sob orquestração do seu agente principal. Pense num revisor externo chamado para uma tarefa específica: o agente principal define a tarefa por escrito, entrega num ambiente separado, recebe a lista de alterações (o *diff*), confere linha por linha e só então aplica ou descarta. Nada do segundo agente entra no projeto sem essa conferência.

O prompt já carrega as regras que não podem ficar de fora: aviso antes, pedido fechado, ambiente isolado, credencial só pelo cofre, leitura integral do diff, testes combinados e decisão registrada com motivo. Você só troca os espaços entre `< >` pelos seus valores. A regra completa está em [`SKILL.md`](SKILL.md), na mesma pasta.

## Como usar, passo a passo

1. **Baixe o [`SKILL.md`](SKILL.md) desta pasta** e anexe ao seu agente de IA, ou cole o prompt abaixo pedindo a entrevista de adaptação primeiro: as perguntas da skill vêm antes da execução, e as respostas ficam registradas na configuração dela.
2. **Troque os placeholders** pelos seus valores, usando a tabela abaixo. Placeholder sem resposta conhecida vira pergunta para você, nunca presunção do agente.
3. **Confira a entrega contra a lista "Como conferir"** antes de aprovar qualquer publicação, envio ou gasto: é a evidência de que o método foi seguido, não só o resultado bonito.
4. **Guarde o registro da execução** onde a configuração definir, para a próxima rodada repetir o mesmo escopo sem depender da memória de ninguém.

## O que cada placeholder significa

| Placeholder | O que é | Exemplo de valor (fictício) |
|---|---|---|
| `<TAREFA_E_MOTIVO>` | A tarefa de código e por que chamar o segundo agente: pedido seu explícito ou comparação de abordagens. | comparar duas formas de corrigir a ordenação da lista de encomendas da minha loja fictícia de cerâmica, porque a abordagem certa não é óbvia |
| `<INSTALACAO>` | Se o OpenCode já está instalado no seu ambiente, em qual caminho e versão conferidos. | instalado e versão conferida no meu ambiente antes da tarefa |
| `<PROVEDOR_E_CREDENCIAL>` | Provedor e modelo escolhidos por você, e a referência ao cofre — nunca o valor da chave. | provedor e modelo que eu já configurei, com a credencial guardada no cofre do ambiente e só referenciada, nunca colada |
| `<AMBIENTE_ISOLADO>` | Se a execução roda isolada, com HOME próprio e sem acesso ao perfil pessoal. | sim, ambiente isolado com HOME próprio, sem enxergar meu perfil pessoal |
| `<QUANDO_CHAMAR>` | Em quais situações o segundo agente pode ser chamado: só a seu pedido ou também para comparar. | só quando eu pedir explicitamente ou quando comparar abordagens valer a pena e você me avisar antes |
| `<ONDE_REGISTROS>` | Onde ficam pedido, resultado, testes e decisão de aproveitar ou rejeitar. | na pasta de registros do projeto, um registro por tarefa |

Os valores da coluna de exemplo são fictícios e aparecem preenchidos no exemplo integral abaixo; os seus dados reais entram só na sua cópia, nunca neste arquivo publicado.

## O prompt (copie e troque os placeholders)

```text
Quero executar a skill "Agente de Código OpenCode" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Tarefa e motivo: <TAREFA_E_MOTIVO>
- Instalação: <INSTALACAO>
- Provedor e credencial: <PROVEDOR_E_CREDENCIAL>
- Ambiente isolado: <AMBIENTE_ISOLADO>
- Quando chamar: <QUANDO_CHAMAR>
- Onde ficam os registros: <ONDE_REGISTROS>

Regras da execução:
- Avise antes de chamar o OpenCode: para qual tarefa e por quê, sem
  transformar o aviso em burocracia. Nunca troque o agente principal pelo
  segundo em silêncio; o principal continua orquestrador e responsável pelo
  estado final.
- Defina a tarefa por escrito e de forma fechada: o que fazer, em quais
  arquivos, o que não tocar e como o resultado será conferido (teste que
  deve passar, comportamento esperado). Pedido aberto devolve refatoração
  gigante impossível de conferir com segurança.
- Rode em ambiente isolado, com HOME próprio, sem misturar configuração e
  credenciais do perfil pessoal. Nenhum provedor ou credencial vem pré-
  configurado: instalar, configurar provedor ou gastar crédito de API exige
  decisão minha.
- A credencial nunca aparece em chat, arquivo ou registro: o processo a
  recebe pelo cofre do ambiente e o registro guarda só a referência, nunca o
  valor.
- Receba e confira o diff inteiro, rode os testes combinados e compare com o
  pedido. Código que ninguém leu não entra, mesmo com teste verde: teste
  verde não cobre arquivo alterado fora do escopo.
- Aplique só o conteúdo exato conferido, aproveite em parte ou descarte —
  sempre com o motivo registrado, inclusive na rejeição, para a mesma
  proposta ruim não voltar na próxima comparação.
- Se o OpenCode não estiver instalado ou o provedor não estiver configurado
  por mim, declare isso e pare: não finja uma comparação que não aconteceu.
- Se faltar informação essencial, pergunte antes de executar. Nunca complete
  lacuna apresentando presunção como fato.
```

## Exemplo preenchido (fictício)

Pessoa, situação e valores abaixo são inventados para mostrar o nível de preenchimento esperado; não são dados de ninguém. Repare que o exemplo é o mesmo prompt, com cada placeholder trocado pelo valor fictício da tabela e as regras idênticas.

```text
Quero executar a skill "Agente de Código OpenCode" (SKILL.md desta pasta).
Leia a skill inteira antes de agir, faça as perguntas de
adaptação comigo antes de executar e registre minhas
respostas na configuração da própria skill, confirmada
por mim. Nunca presuma o ambiente nem as regras do autor
original da skill.

Meu ponto de partida (confirme e complete na entrevista):
- Tarefa e motivo: comparar duas formas de corrigir a ordenação da lista de
  encomendas da minha loja fictícia de cerâmica, porque a abordagem certa
  não é óbvia
- Instalação: instalado e versão conferida no meu ambiente antes da tarefa
- Provedor e credencial: provedor e modelo que eu já configurei, com a
  credencial guardada no cofre do ambiente e só referenciada, nunca colada
- Ambiente isolado: sim, ambiente isolado com HOME próprio, sem enxergar meu
  perfil pessoal
- Quando chamar: só quando eu pedir explicitamente ou quando comparar
  abordagens valer a pena e você me avisar antes
- Onde ficam os registros: na pasta de registros do projeto, um registro por tarefa

Regras da execução:
- Avise antes de chamar o OpenCode: para qual tarefa e por quê, sem
  transformar o aviso em burocracia. Nunca troque o agente principal pelo
  segundo em silêncio; o principal continua orquestrador e responsável pelo
  estado final.
- Defina a tarefa por escrito e de forma fechada: o que fazer, em quais
  arquivos, o que não tocar e como o resultado será conferido (teste que
  deve passar, comportamento esperado). Pedido aberto devolve refatoração
  gigante impossível de conferir com segurança.
- Rode em ambiente isolado, com HOME próprio, sem misturar configuração e
  credenciais do perfil pessoal. Nenhum provedor ou credencial vem pré-
  configurado: instalar, configurar provedor ou gastar crédito de API exige
  decisão minha.
- A credencial nunca aparece em chat, arquivo ou registro: o processo a
  recebe pelo cofre do ambiente e o registro guarda só a referência, nunca o
  valor.
- Receba e confira o diff inteiro, rode os testes combinados e compare com o
  pedido. Código que ninguém leu não entra, mesmo com teste verde: teste
  verde não cobre arquivo alterado fora do escopo.
- Aplique só o conteúdo exato conferido, aproveite em parte ou descarte —
  sempre com o motivo registrado, inclusive na rejeição, para a mesma
  proposta ruim não voltar na próxima comparação.
- Se o OpenCode não estiver instalado ou o provedor não estiver configurado
  por mim, declare isso e pare: não finja uma comparação que não aconteceu.
- Se faltar informação essencial, pergunte antes de executar. Nunca complete
  lacuna apresentando presunção como fato.
```

Resultado esperado desse pedido, em linguagem simples: o agente principal avisa, entrega o pedido fechado ao OpenCode isolado, lê o diff inteiro, roda os testes combinados e registra aplicar, aproveitar em parte ou descartar com motivo — sem nenhuma credencial no registro.

## Como conferir a resposta do agente

- **Aviso e pedido escrito:** você soube antes, e o pedido diz arquivos, limites e teste de conferência.
- **Isolamento real:** HOME próprio, perfil pessoal fora do alcance do segundo processo.
- **Diff lido inteiro:** nenhum arquivo fora do escopo entrou sem declaração.
- **Decisão com motivo:** aplicar, aproveitar em parte ou descartar, registrado — rejeição também.
- **Nenhum segredo no registro:** só a referência ao cofre, nunca o valor da chave.

## Limites deste prompt

O prompt pede a orquestração; ele não instala o OpenCode, não fornece credencial e não garante código melhor. Comparar custa o dobro — numa correção de uma linha já óbvia, o segundo agente gasta crédito e uma conferência inteira para confirmar o que já se sabia. O isolamento protege configuração e credencial, não o código da tarefa: se o pedido mandar editar arquivo sensível, ele edita; escopo fechado e leitura do diff são a proteção real. Limites completos em [`../../LIMITACOES.md`](../../LIMITACOES.md).

## Erros comuns ao usar este prompt

- **Aplicar sem ler o diff porque os testes passaram**, e deixar arquivo fora do escopo entrar junto.
- **Rodar no perfil pessoal só desta vez**, misturando configuração e expondo credencial.
- **Pedido aberto** do tipo "melhora esse módulo", que devolve mudança grande demais para conferir.
- **Colar a chave de API no chat ou em arquivo** para facilitar, em vez de usar o cofre.

## Critério de pronto e evidência

O pedido está bem executado quando você foi avisado antes, o pedido escrito existe, o diff devolvido foi lido inteiro pelo agente principal, os testes combinados rodaram com resultado registrado, a decisão está registrada com motivo e nenhum segredo aparece em registro ou arquivo — quem lê depois reconstrói o que aconteceu sem perguntar a ninguém.

## Privacidade

Registro guarda pedido, diff resumido, testes e decisão — nunca valor de credencial, token, senha ou dado pessoal de terceiros que esteja no código. Se a tarefa exigir dado real de cliente para reproduzir um erro, isso é decisão sua, com o dado mínimo e descarte registrado ao fim. Detalhe em [`../../PRIVACIDADE.md`](../../PRIVACIDADE.md).
