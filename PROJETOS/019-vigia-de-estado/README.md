# 019 — Vigia de estado — o vidro no vértice do L

Duas pessoas nas pontas de um corredor em L não enxergam o gesto uma da outra: a parede do vértice bloqueia a visão. Com agente de IA acontece o mesmo. Você clica em autorizar numa tela, aprova um item, responde um formulário — e o agente, do outro lado, só descobre quando você manda mensagem no chat ou um agendamento passa. O gesto aconteceu, mas ninguém viu, e o item fica parado até você reclamar.

Este projeto instala o vidro no vértice: um **script local pequeno e barato** que observa os arquivos de estado da tela ou painel, percebe quando algo muda e acorda o agente para executar, sem depender de você avisar. Ele guarda só a assinatura do conteúdo, nunca o conteúdo; sem mudança, silêncio e custo zero; mudou, o agente acorda, lê o estado pela via oficial, reivindica o item e executa com progressão visível. Serve para qualquer superfície onde o seu gesto é o comando — checklist de projeto, fila de aprovações, formulário respondido, status alterado — e o agente é quem executa.

- Categoria: automação local / observabilidade
- Dificuldade: alta (script local, agendador e instrução de despertar precisam casar)
- Estado: método documentado e reproduzível nesta pasta, com script modelo comentado e modo de teste sem acordar ninguém

## Como usar

1. Baixe [`SKILL.md`](SKILL.md) e copie para a pasta de skills do seu agente. Ela traz a analogia, o mecanismo técnico completo, as regras e o fluxo de instalação.
2. Identifique a superfície e onde o estado dela mora: arquivo, banco local ou pasta. Se o estado é só remoto e sem arquivo local, o vigia precisa observar outra coisa, como um endpoint leve — declare a adaptação em vez de fingir o mesmo desenho.
3. Copie [`TEMPLATES/vigia-modelo.sh`](TEMPLATES/vigia-modelo.sh) e troque os placeholders: pasta de estado, pasta de controle do vigia e comando que acorda o agente no seu ambiente. Ajuste o tempo de espera entre despertares.
4. Ajuste [`CONFIG.example.yaml`](CONFIG.example.yaml) aos seus limites: intervalo de observação, espera entre despertares, canal de entrega e exceções permanentes.
5. Use [`PROMPT.md`](PROMPT.md) como pedido inicial e teste em modo seco antes de habilitar: primeira passagem registra a linha de base sem acordar ninguém; passagem sem mudança fica em silêncio; mudança fora da espera dispara; mudança dentro da espera fica pendente.
6. Habilite no seu mecanismo de hooks ou agendamento local e faça o teste real: clique ou autorize de verdade e meça o tempo até a execução começar. Só esse teste prova o caminho inteiro.
7. Feche com [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) e meça com [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md): latência e despertares vazios com dado observado, sem inventar número.

## Exemplo de uso completo (fictício)

Painel, tempos e item abaixo são inventados para mostrar o caminho inteiro.

**Entrada.** Uma pessoa fictícia usa um painel de checklist de projeto; autorizar um item grava um arquivo de estado numa pasta local. O vigia observa essa pasta a cada 15 segundos, com espera de 10 minutos entre despertares.

**O que acontece.** Na primeira passagem, o script grava a assinatura dos arquivos como linha de base e sai sem acordar ninguém e sem iniciar a espera — o primeiro gesto real não espera à toa. Passagens seguintes sem mudança: silêncio, custo zero, nenhum modelo chamado. Às 10:00, a pessoa clica em autorizar o item "publicar a página de preços". O arquivo de estado muda; na passagem seguinte, a assinatura difere da linha de base, e o script espera a assinatura ficar igual em duas passagens seguidas para não acordar no meio de uma gravação em duas etapas. Confirmada a mudança fora da espera entre despertares, ele atualiza a linha de base, registra o horário e executa o comando que acorda o agente. O agente lê o painel pela via oficial, marca que pegou o item com progressão de 5% e nota "executando", relê o estado para não duplicar com outro despertar e executa com progressão visível. Latência total do exemplo: cerca de 30 segundos entre o clique e o início, somando o intervalo de observação e a confirmação de estabilidade.

Se um segundo clique acontecer 2 minutos depois, dentro da espera de 10 minutos, o script grava marca de mudança pendente e atualiza a linha de base: o gesto não se perde, ele dispara o despertar na primeira passagem após a espera vencer. E quando a própria progressão do agente muda o estado e acorda o vigia sem item pendente, o agente confere e encerra em silêncio — despertar vazio esperado, barato e mudo.

**Resultado entregue.** Autorização executada sem a pessoa precisar avisar no chat, com latência medida, nenhum gesto perdido na espera e nenhum conteúdo do estado exposto pelo vigia.

## O que tem dentro desta pasta

- [`SKILL.md`](SKILL.md) — a regra completa: analogia, mecanismo técnico do script, custo, latência, regras e fluxo de instalação.
- [`TEMPLATES/vigia-modelo.sh`](TEMPLATES/vigia-modelo.sh) — script modelo comentado em português, só com placeholders e modo seco de teste.
- [`WORKFLOW.md`](WORKFLOW.md) — o fluxo do gesto ao despertar e à execução reivindicada.
- [`PROMPT.md`](PROMPT.md) — pedido inicial reproduzível para a sua IA.
- [`CONFIG.example.yaml`](CONFIG.example.yaml) — intervalo, espera entre despertares, comando de despertar e exceções comentados.
- [`TEMPLATES/registro.md`](TEMPLATES/registro.md) — modelo de registro de despertar, com exemplo preenchido.
- [`CHECKLISTS/pronto-quando.md`](CHECKLISTS/pronto-quando.md) — fechamento da instalação e do teste real, item a item.
- [`ANALISE/METODOLOGIA.md`](ANALISE/METODOLOGIA.md) — como medir latência e despertares vazios sem inventar número.
- [`LIMITACOES.md`](LIMITACOES.md) — limites com caso concreto: gesto que não grava nada, reivindicação não atômica.
- [`TESTES.md`](TESTES.md) — roteiro de testes executável: sem mudança, mudança na espera, fora dela e despertar vazio.
- [`PRIVACIDADE.md`](PRIVACIDADE.md) — o vigia guarda só a assinatura, nunca o conteúdo; leitura é pela via oficial.

## Como funciona por dentro

O vigia **é um script local**, não um agente: não chama modelo nenhum e não expõe o conteúdo do estado. Um agendador chama o script em intervalo fixo — 15, 30 ou 60 segundos, ajuste seu; é esse intervalo que define a latência típica entre o gesto e o despertar. A cada passagem, o script monta uma **assinatura por hash sha256** do conteúdo de cada arquivo de estado e guarda só o hash. Observar só data de modificação e tamanho tem um furo concreto: duas gravações no mesmo segundo com o mesmo tamanho passam batido — trocar "fazer" por "feito" num campo, por exemplo. O hash enxerga qualquer byte mudado, mesmo com mesmo tamanho e mesmo segundo, sem registrar o conteúdo. **Debounce de estabilidade** confirma a mudança só quando o hash fica igual em duas passagens seguidas, para gravação em duas etapas não acordar o agente no meio. Evento do sistema operacional seria a campainha ideal onde existe serviço residente para escutá-la; onde quem acorda o agente é hook ou agendador que confere em intervalo, hash com debounce é a solução eficiente dentro dessa arquitetura — declare qual é o seu caso. Comparada a linha de base, mudança dentro da espera entre despertares vira marca de pendente e dispara na janela seguinte; fora dela, o script atualiza a base e executa o comando que acorda o agente, com instrução fixa de ler pela via oficial, reivindicar o item e executar com progressão. Vigia parado custa zero token; token só no despertar.

## Limites principais

- **O vigia detecta mudança de estado, não o clique em si.** Caso concreto: gesto que não grava nada no estado observado não acorda ninguém. Por isso as redes de segurança continuam: conferência ao início de cada conversa do projeto e coleta periódica.
- **Latência nunca é zero.** É o intervalo de observação, e até a espera entre despertares se o gesto cair dentro da janela. Encurtar a observação quase não custa, porque o script é local e rápido, mas não zera a espera.
- **Despertares vazios acontecem.** A progressão do próprio agente muda o estado e pode acordá-lo de novo; espera entre despertares e encerrar em silêncio sem item pendente mantêm o custo pequeno, não zero.
- **A reivindicação anti-duplicação não é atômica.** Dois despertares simultâneos podem ler o estado antes da marca um do outro; espera e reler após reivindicar tornam a janela mínima, não inexistente. E o vigia não amplia autonomia: gastar qualquer valor e assunto comercial, proposta ou sensível nunca executam pelo despertar automático — viram proposta para decisão da pessoa.

Detalhe em [`LIMITACOES.md`](LIMITACOES.md).

## Critério de pronto e evidência

A instalação está pronta quando: o modo seco provou linha de base sem despertar, silêncio sem mudança, pendente dentro da espera e despertar fora dela; o teste real com clique de verdade mediu o tempo até a execução começar; o agente reivindica antes de executar e encerra em silêncio sem item pendente; as exceções permanentes estão na instrução de despertar. A evidência é o registro de despertares em [`TEMPLATES/registro.md`](TEMPLATES/registro.md), com latência e despertares vazios contados do uso real.

## Privacidade

O vigia guarda só o hash do conteúdo, nunca o conteúdo — ler e interpretar o estado é trabalho do agente, pela via oficial da superfície, com as permissões dela. Credencial e token nunca entram no script modelo nem no registro. Regras completas em [`PRIVACIDADE.md`](PRIVACIDADE.md).
