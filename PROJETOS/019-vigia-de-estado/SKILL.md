---
name: vigia-de-estado
description: Vigia local que detecta mudança de estado numa tela ou painel (autorização, aprovação, formulário, status) e acorda o agente para executar, sem depender de a pessoa mandar mensagem — o vidro no vértice do corredor em L.
---

# Vigia de estado — o vidro no vértice do L

Arquivo autossuficiente: baixe este `.md`, coloque na sua IA (Muse, Claude Code ou outra) e peça para executar. A IA deve fazer a entrevista de adaptação antes de começar e nunca presumir os dados do autor original.

## A analogia
Duas pessoas nas pontas de um corredor em L tentam ver o gesto uma da outra, mas a parede do vértice bloqueia a visão. A solução não é gritar mais alto nem passar pelo corredor toda hora: é instalar um vidro (espelho) no vértice, para uma enxergar o gesto da outra no momento em que ele acontece.

Com agente de IA é igual. A pessoa age numa tela — clica em autorizar, aprova um item, responde um formulário, muda um status. O agente, do outro lado, só acorda quando é chamado: uma mensagem no chat ou um agendamento que passa de tempos em tempos. O gesto aconteceu, mas ninguém viu.

## Problema
- A pessoa autoriza e nada acontece: o item fica parado (ex.: 0%) até ela reclamar no chat. Quem disparou a execução foi a reclamação, não o clique.
- Coleta agendada frequente resolve pela metade: acorda o agente a cada passagem, mudando algo ou não, gastando token à toa.
- Conferir "ao início de cada turno" também é meia solução: depende de a pessoa mandar mensagem.
- O problema não é de um projeto só: acontece em qualquer superfície onde a pessoa age e o agente precisa reagir — checklist de projeto, fila de aprovações, formulário respondido, status alterado, decisão registrada num painel.

## Solução
Um **script local** (bash, modelo em `TEMPLATES/vigia-modelo.sh`), pequeno e barato, instalado no vértice. Em linguagem simples: ele olha de tempos em tempos se algo mudou e, se mudou, acorda o agente. O detalhe técnico está em "Como funciona tecnicamente" abaixo.

1. **Assina o conteúdo por hash** (sha256) dos arquivos de estado da superfície: só o hash é guardado, o conteúdo não sai do script nem é registrado. Ler e interpretar o conteúdo continua sendo trabalho do agente, pelas vias oficiais da superfície (ações, API, leitura do painel). A primeira versão observava só metadados (data de modificação + tamanho); um comentário técnico de plugandship no TabNews (17/12/2026) apontou o furo: duas gravações no mesmo segundo com o mesmo tamanho passam batido — trocar "fazer" por "feito" num campo, por exemplo. Hash resolve sem expor conteúdo.
2. **Compara com a linha de base** registrada na passagem anterior. Sem mudança: silêncio, custo zero.
3. **Mudou: acorda o agente** no chat/canal do projeto, com uma instrução curta e fixa: ler o estado pela via oficial, procurar o que foi autorizado/alterado e agir.
4. **Reivindicação anti-duplicação:** antes de executar, o agente marca que pegou o item (ex.: progressão 5% + nota "executando") e relê o estado. Se outro despertar já pegou, encerra em silêncio.
5. **Progressão visível durante a execução**, não só no fim — a pessoa vê no painel que o gesto dela foi visto.
6. **Cooldown entre despertares** (ex.: 10 min): várias mudanças juntas geram um despertar só; mudança dentro do cooldown fica pendente e dispara na janela seguinte. Nada se perde, nada acorda em rajada.
7. **Sem item pendente, encerra em silêncio.** Despertar vazio é esperado (a própria progressão do agente muda o estado) e precisa ser barato e mudo.

## Como funciona tecnicamente (o script)
O vigia **é um script** — não é um agente, não chama modelo nenhum e não expõe o conteúdo do estado (só o hash dele é guardado). Passo a passo do que ele faz a cada passagem:

1. **Polling:** um agendador local (hook, cron ou equivalente) chama o script em intervalo fixo — 15s, 30s, 60s, ajuste seu. O intervalo é do agendador, não do script; é ele que define a latência típica entre o gesto e o despertar.
2. **Assinatura por hash:** o script lista os arquivos da pasta de estado e monta a assinatura com caminho + **sha256 do conteúdo** de cada arquivo (no modelo: `sha256sum`, ordenado). Só o hash é guardado; o conteúdo não sai do script nem é registrado. Metadados (mtime + tamanho) não bastam: duas gravações no mesmo segundo com o mesmo tamanho são invisíveis para eles, e visíveis para o hash. **Debounce de estabilidade:** mudança só confirma quando o hash fica igual em duas passagens seguidas — gravação em duas etapas (arquivo temporário, depois rename) não acorda o agente no meio. **Evento do sistema (inotify/FSEvents):** é a campainha ideal onde existe um serviço residente para escutá-la; onde quem acorda o agente é um hook/agendador que confere em intervalo, inotify literal exige manter esse serviço vivo e não encurta o caminho sozinho — nesse caso, hash + debounce no polling é a solução eficiente dentro da arquitetura. Declare qual caso é o seu.
3. **Linha de base:** na primeira passagem, a assinatura é gravada num arquivo de controle (`linha-de-base.txt`) e o script sai **sem acordar ninguém e sem iniciar o cooldown** — o primeiro gesto real não espera à toa.
4. **Comparação:** nas passagens seguintes, a assinatura atual é comparada com a linha de base. Igual e sem pendência: silêncio, saída imediata, custo zero.
5. **Cooldown e pendente:** se mudou mas o último despertar foi há menos que o cooldown (ex.: 600s), o script grava uma marca de **mudança pendente** (`mudanca-pendente.txt`), atualiza a linha de base e sai. A mudança não se perde: na primeira passagem após o cooldown vencer, ela dispara o despertar mesmo sem mudança nova.
6. **Despertar:** fora do cooldown, o script atualiza a linha de base, limpa a marca de pendente, registra o horário em `ultimo-despertar.txt` e executa o **comando que acorda o agente** (placeholder `<COMANDO_QUE_ACORDA_O_AGENTE>`: hook, CLI ou webhook local do seu ambiente), com a instrução fixa de ler o estado pela via oficial e agir.
7. **Reivindicação (lado do agente, não do script):** ao acordar, o agente lê o estado pela via oficial, marca que pegou o item (ex.: progressão 5% + nota) e relê antes de executar — anti-duplicação entre despertares. Sem item pendente, encerra em silêncio.
8. **Placeholders:** o modelo só tem espaços para preencher — `<PASTA_DE_ESTADO>` (onde o estado mora), `<PASTA_DE_CONTROLE_DO_VIGIA>` (linha de base, último despertar, pendente) e `<COMANDO_QUE_ACORDA_O_AGENTE>` — mais `COOLDOWN_SEGUNDOS` ajustável. Nenhum dado de ninguém vem no modelo.
9. **Dry-run:** com `DRY_RUN=1`, o script faz tudo igual, mas em vez de executar o comando de despertar só registra que acordaria. É assim que se testa linha de base, silêncio, pendente e despertar antes de habilitar de verdade.

Resumo técnico numa frase: polling com assinatura por hash sha256 → debounce de estabilidade (hash igual em duas passagens) → comparação com a linha de base → cooldown com marca de pendente → comando de despertar → agente reivindica e executa.

## Custo
- Vigia parado: **zero token**. É um script local de milissegundos por passagem; não chama modelo nenhum.
- Token só quando acorda: um despertar por mudança de estado, limitado pelo cooldown.
- Comparado a coleta agendada com agente (que acorda a cada passagem, mudando ou não), o vigia gasta só quando há gesto para ver.

## Latência e ajuste
- O intervalo de observação define a espera típica: observar a cada 60s → execução começa em até ~60s após o gesto; a cada 15s → até ~15s.
- Encurtar a observação quase não custa (script local), mas não zera a espera: sempre há o intervalo até a próxima olhada.
- O cooldown é o outro lado do ajuste: curto demais gera despertares vazios em rajada (token à toa); longo demais atrasa gesto legítimo que caiu dentro da janela. Comece com observação de 15–30s e cooldown de 10 min; meça e ajuste com dado, não com impressão.

## Regras
- Vigia guarda só o hash do conteúdo, nunca o conteúdo — conteúdo se lê e se interpreta pela via oficial da superfície, com as permissões dela. Trade-off declarado: hashear lê os bytes localmente; se nem isso for aceitável na sua superfície, metadados são a alternativa, com o furo de mesmo tamanho/mesmo segundo declarado.
- Autorização registrada é ordem de execução imediata, com progressão dinâmica; se não puder executar, o agente avisa o motivo exato no mesmo turno, nunca deixa parado sem aviso.
- Exceções permanentes continuam valendo dentro da instrução do vigia: gastar qualquer valor e comercial/proposta/sensível nunca executam pelo despertar automático — viram proposta para decisão da pessoa.
- Um vigia por superfície/projeto; superfície nova que nasce com gesto da pessoa ganha vigia equivalente no mesmo ciclo em que é criada.
- Redes de segurança anteriores continuam: conferência ao início de cada turno e coleta periódica. O vigia encurta a espera; não é a única linha de defesa.
- Testar antes de habilitar: dry-run, simulação dos casos (sem mudança / mudança no cooldown / mudança fora do cooldown / despertar vazio) e só depois ligar. Defeito achado em simulação se corrige antes de produção, não depois da reclamação.

## Fluxo de instalação/adaptação
1. Identifique a superfície e onde o estado dela mora (arquivo, banco local, pasta). Se o estado é só remoto e sem arquivo local, o vigia precisa observar outra coisa (ex.: um endpoint leve) — declare a adaptação.
2. Copie `TEMPLATES/vigia-modelo.sh`, troque os placeholders `<PASTA_DE_ESTADO>`, `<PASTA_DE_CONTROLE_DO_VIGIA>` e `<COMANDO_QUE_ACORDA_O_AGENTE>`, e ajuste `COOLDOWN_SEGUNDOS` no script (o intervalo de observação é do agendador que chama o script, não do script).
3. Ajuste `CONFIG.example.yaml` aos seus limites (intervalo, cooldown, canal de entrega, exceções).
4. Rode em dry-run: primeira passagem registra a linha de base sem acordar ninguém; passagem seguinte sem mudança fica em silêncio.
5. Simule uma mudança fora do cooldown e confirme o despertar; simule dentro do cooldown e confirme que fica pendente.
6. Habilite no seu mecanismo de hooks/agendamento local com o intervalo escolhido.
7. Faça o teste real: a pessoa clica/autoriza de verdade e mede o tempo até a execução começar. Só esse teste prova o caminho inteiro.
8. Registre a regra no projeto: superfície nova ganha vigia no mesmo ciclo.

## Aplicações
- **Checklist de projeto:** pessoa autoriza item no painel → agente executa com progressão, sem ela precisar avisar no chat.
- **Fila de aprovações:** aprovação registrada dispara a próxima etapa do fluxo.
- **Formulário respondido:** resposta nova acorda o agente para triar e preparar o próximo passo.
- **Status alterado:** mudança de status num painel/quadro dispara a ação correspondente.
- Qualquer tela onde o gesto da pessoa é o comando e o agente é quem executa.

## Limites honestos
- O vigia detecta **mudança de estado, não o clique em si**. Com hash, gravação que muda qualquer byte é detectada, mesmo com mesmo tamanho e mesmo segundo; o que ainda pode passar é gesto que não grava nada no estado observado — por isso as redes de segurança continuam.
- Despertares vazios acontecem: a progressão do próprio agente muda o estado e pode acordá-lo de novo. Cooldown + encerrar em silêncio sem item pendente mantêm o custo pequeno, não zero.
- A reivindicação anti-duplicação **não é atômica**: dois despertares simultâneos podem ler o estado antes da marca um do outro. Cooldown e reler após reivindicar tornam a janela mínima, não inexistente.
- Latência nunca é zero: é o intervalo de observação, e até o cooldown se o gesto cair dentro da janela.
- O vigia não amplia autonomia: ele só encurta o caminho entre o gesto já autorizado e a execução. O que pode executar continua sendo decisão registrada da pessoa, com exceções permanentes.
