---
name: automacao-n8n
description: Criar ou testar automações locais com n8n, isoladas e sem exposição externa, quando um fluxo precisa rodar sozinho ou integrar um aplicativo sem conector direto.
---

# Automação com n8n

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA e peça para executar. A IA deve fazer as perguntas de adaptação antes de começar e nunca presumir o ambiente do autor original.

## O que é, em linguagem simples

O n8n é um programa que liga aplicativos em cadeia: quando algo acontece num lugar (chegou um formulário, deu um horário, um arquivo mudou), ele executa uma sequência de passos em outros lugares (gravar numa planilha, mandar um aviso, criar uma tarefa). Cada passo é um "nó" do fluxo, e você enxerga a cadeia desenhada na tela.

Esta skill é o modo seguro de usar isso: o n8n roda só na sua máquina, isolado, sem ficar exposto à internet; o fluxo nasce em modo de teste, com dados de exemplo, e só vira operação permanente com decisão sua. Ela existe para dois casos: o fluxo precisa rodar sozinho (sem você pedir a cada vez) ou o aplicativo alvo não tem conector direto no seu ambiente de IA.

## Quando usar

- Um fluxo automático entre aplicativos precisa rodar sozinho, em horário ou por evento.
- O aplicativo alvo não tem conector direto no seu ambiente de IA.

## Quando não usar

- Quando já existe conector direto equivalente: prefira o conector direto primeiro; o n8n entra para o que precisa rodar sozinho ou não tem conector. Conector direto é menos peça para manter, menos credencial espalhada e menos processo rodando.
- Para expor serviço à rede externa sem firewall/proxy e decisão explícita do dono.
- Para tarefa única e manual: se você vai pedir uma vez só, a IA faz direto, sem construir fluxo.

## Perguntas de adaptação

Antes de começar, a IA pergunta e registra as respostas na configuração abaixo:

1. O n8n já está instalado no seu ambiente? Qual versão e onde roda?
2. Quais aplicativos o fluxo conecta, e quais credenciais ele precisa (sempre pelo cofre do ambiente, nunca em chat ou arquivo)?
3. O fluxo é teste descartável ou operação permanente? Quem recebe aviso de falha e em qual canal?
4. Qual é o gatilho exato (horário, evento, formulário) e com que frequência ele dispara?
5. Onde fica a documentação do fluxo, para outra pessoa reproduzir sem você?

## Configuração de exemplo (placeholders)

```yaml
n8n:
  instalado: "<sim ou nao; se nao, parar e perguntar ao dono>"
  versao_e_onde_roda: "<versao conferida e maquina/pasta da instalacao isolada>"
  aplicativos_do_fluxo: "<lista: origem, destino e o que passa entre eles>"
  credenciais: "<referencias ao cofre do ambiente; nunca os valores>"
  tipo: "<teste descartavel | operacao permanente>"
  gatilho_e_frequencia: "<horario ou evento exato que dispara o fluxo>"
  aviso_de_falha: "<quem recebe, em qual canal>"
  onde_documentacao: "<arquivo ou pasta com o desenho do fluxo e como parar>"
```

## Passo a passo

1. **Avise antes.** Diga ao dono que vai usar o n8n, para qual fluxo e por que não um conector direto — só para ele saber.
2. **Rode só localmente.** Instalação isolada, sem expor à rede externa sem firewall/proxy e decisão do dono. Isolado quer dizer: configuração e credenciais próprias, sem misturar com o perfil pessoal.
3. **Credencial só com aprovação.** Nenhuma credencial entra sem aprovação do dono; segredo nunca vai para arquivo versionado, e o fluxo referencia o cofre, nunca o valor.
4. **Monte em modo de teste primeiro.** Com dados de exemplo, confira cada nó: o que entra, como transforma e o que sai. Nó que você não conferiu é nó que pode mandar dado errado para o lugar errado.
5. **Decida o destino do fluxo.** Se for só teste, encerre o processo ao terminar. Se for permanente, registre gatilho, frequência, aviso de falha e como parar — parar precisa ser um passo conhecido, não uma investigação.
6. **Documente.** O que entra, o que sai e o que acontece em erro, de um jeito que outra pessoa reproduza sem adivinhar.

## Mecanismo técnico

Um fluxo do n8n é um grafo de nós: um nó de gatilho (relógio, webhook, leitura de caixa de entrada) produz itens de dados; cada nó seguinte recebe itens, transforma ou chama um aplicativo e passa adiante. O erro mais comum mora nas fronteiras: o formato que um nó entrega não é o que o próximo espera (data como texto num, como número no outro), e o fluxo "funciona" gravando lixo silenciosamente. Por isso a conferência é nó a nó, com dado de exemplo parecido com o real — inclusive o caso feio: campo vazio, nome com acento, valor zero.

Rodar local tem uma consequência física: o fluxo só executa enquanto a máquina e o processo estiverem ligados. Gatilho de horário com a máquina desligada não dispara atrasado por mágica; dependendo do desenho, ele simplesmente não roda. Aviso de falha é o que transforma silêncio em informação: sem ele, fluxo quebrado e fluxo sem movimento são indistinguíveis.

## Portões de aprovação

- Conectar conta real, enviar mensagem a terceiros ou gastar: aprovação do dono sobre conteúdo e destino exatos.
- Tornar o fluxo permanente ou exposto à rede: decisão explícita do dono.
- Trocar dado de exemplo por dado real de cliente: decisão do dono, com o mínimo necessário.

## Exemplo preenchido (fictício, completo)

Situação fictícia: uma confeitaria fictícia recebe encomendas por formulário e quer cada pedido gravado numa planilha e um aviso no celular da dona.

- **Aviso:** "Vou montar isso no n8n local porque precisa rodar sozinho a cada encomenda nova; o formulário não tem conector direto aqui."
- **Fluxo em teste:** nó 1 lê respostas novas do formulário fictício "Encomendas da Ana"; nó 2 monta a linha (nome, telefone, bolo, data da entrega, valor); nó 3 grava na planilha fictícia "Encomendas 2026"; nó 4 envia o aviso "Nova encomenda: bolo de cenoura para sábado, R$ 180,00".
- **Conferência nó a nó com 3 pedidos de exemplo:** um normal, um sem telefone (o nó 2 marca "telefone não informado" em vez de gravar vazio) e um com data no formato dia/mês/ano (o nó 2 converte antes de gravar; sem a conversão, a planilha ordenava errado). Os 3 caíram certos na planilha e os 3 avisos chegaram.
- **Decisão registrada:** fluxo permanente, gatilho a cada resposta nova do formulário, aviso de falha para o celular da dona, documentação de uma página com o desenho dos 4 nós e o passo de como pausar. Credencial do formulário referenciada pelo cofre, sem valor em arquivo.
- **Limite declarado à dona:** com o computador da loja desligado à noite, encomenda da madrugada só entra na planilha quando a máquina ligar de manhã.

## Limites honestos

- Esta skill não instala o n8n nem fornece credenciais. Sem instalação e sem credencial aprovada, ela não executa — e a IA deve dizer isso em vez de desenhar um fluxo imaginário.
- Fluxo local só roda enquanto a máquina e o processo estiverem ligados; não prometa execução contínua sem hospedagem decidida pelo dono. Caso concreto: o relatório das 7h não existe se o computador dorme às 23h.
- Cada aplicativo conectado é uma credencial a mais para proteger e uma API que pode mudar sem avisar; fluxo permanente exige dono do aviso de falha, senão quebra em silêncio.
- Automação errada em escala erra rápido: um nó mal conferido pode mandar a mesma mensagem 200 vezes antes de alguém ver. Modo de teste e dado de exemplo existem por isso.

## Critério de pronto e evidência

Pronto quando: o dono foi avisado; o fluxo rodou em teste com dados de exemplo incluindo um caso feio; cada nó foi conferido (entrada, transformação, saída); o destino está decidido e registrado (descartável encerrado, ou permanente com gatilho, frequência, aviso de falha e como parar); a documentação permite reproduzir; nenhuma credencial aparece em arquivo ou registro. Evidência: a documentação do fluxo com o resultado do teste nó a nó e a decisão registrada.

## Erros comuns

- Construir direto em operação permanente "para economizar tempo": o primeiro erro acontece com dado real e plateia.
- Testar só com o caso bonito: campo vazio e formato diferente são onde o fluxo quebra na vida real.
- Expor o n8n à internet para "facilitar o webhook" sem firewall/proxy: é uma porta aberta com credenciais dentro.
- Colar credencial no fluxo ou num arquivo de configuração: referência ao cofre, nunca o valor.
- Fluxo permanente sem aviso de falha e sem como parar: quando quebra, ninguém sabe; quando precisa parar, ninguém acha o botão.

## Privacidade

O que nunca entra em arquivo versionado, documentação ou conversa: valor de credencial, token ou dado pessoal de cliente além do mínimo que o fluxo precisa mover. Dado de exemplo em teste é fictício; dado real só com decisão do dono. A documentação descreve o desenho do fluxo e os campos que passam, sem reproduzir conteúdo real de clientes. Se o fluxo move dado pessoal, registre onde ele fica gravado e quem enxerga.
