# 019 — Vigia de estado — o vidro no vértice do L

Duas pessoas nas pontas de um corredor em L não enxergam o gesto uma da outra. Com agente de IA acontece o mesmo: a pessoa clica em autorizar numa tela, e o agente só descobre quando ela manda mensagem ou um agendamento passa. Este projeto instala o vidro no vértice: um vigia local que percebe a mudança de estado e acorda o agente para executar.

## Problema
Autorização registrada e nada acontece — item parado até a pessoa reclamar. Coleta agendada frequente acorda o agente mudando algo ou não, gastando token à toa. Vale para checklist, aprovação, formulário, status: qualquer superfície onde o gesto da pessoa é o comando.

## Solução
Script local assina os arquivos de estado por hash sha256 (só o hash é guardado, conteúdo não sai nem é registrado), com debounce de estabilidade: só acorda quando o hash fica igual em duas passagens seguidas. A versão por metadados (data + tamanho) perdia duas gravações no mesmo segundo com o mesmo tamanho — furo apontado por plugandship no TabNews em 17/12/2026. Mudou, acorda o agente com instrução fixa: ler pela via oficial, reivindicar o item (anti-duplicação), executar com progressão visível. Cooldown entre despertares evita rajada; sem item pendente, silêncio. Custo zero parado; token só no despertar. Latência típica é o intervalo de observação (15s, 30s, 60s — ajuste seu), até o cooldown se o gesto cair na janela.

## Como funciona tecnicamente
É um **script** local (bash, modelo em `TEMPLATES/vigia-modelo.sh`), chamado em **polling** por um agendador a cada 15s/30s/60s. A cada passagem ele monta uma **assinatura** por hash — caminho + **sha256** de cada arquivo de estado, guardando só o hash —, espera o hash ficar **estável em duas passagens** (debounce, para não acordar no meio de gravação em duas etapas) e compara com a **linha de base** gravada. Inotify/FSEvents literal exige serviço residente; onde quem acorda o agente é um hook que confere em intervalo, hash + debounce é a solução eficiente dentro da arquitetura. Sem mudança: silêncio. Mudou dentro do **cooldown**: grava marca de **pendente** e dispara na janela seguinte. Mudou fora do cooldown: atualiza a base, registra o despertar e executa o comando que acorda o agente; o agente então lê pela via oficial, **reivindica** o item (anti-duplicação) e executa com progressão. O modelo só tem **placeholders** para preencher e um modo **dry-run** (`DRY_RUN=1`) para testar sem acordar ninguém. Detalhe completo na seção técnica da `SKILL.md`.

## Como reproduzir
1. Copie `SKILL.md` para a pasta de skills do seu agente.
2. Copie `TEMPLATES/vigia-modelo.sh` e troque os placeholders (`<PASTA_DE_ESTADO>`, `<COMANDO_QUE_ACORDA_O_AGENTE>` etc.).
3. Ajuste `CONFIG.example.yaml` (intervalo, cooldown, exceções permanentes).
4. Use `PROMPT.md` como pedido inicial, teste em dry-run e simulação antes de habilitar, e feche com `CHECKLISTS/pronto-quando.md`.
5. Meça com `ANALISE/METODOLOGIA.md` — latência e despertares vazios com dado observado, sem inventar número.

## Arquivos
`SKILL.md` (regra completa), `WORKFLOW.md` (fluxo), `PROMPT.md`, `CONFIG.example.yaml`, `TEMPLATES/vigia-modelo.sh` (script modelo comentado em português, só placeholders), `TEMPLATES/registro.md` (modelo de registro de despertar, linguagem fácil + técnica, com exemplo preenchido), `CHECKLISTS/pronto-quando.md`, `ANALISE/METODOLOGIA.md`, `TESTES.md`, `LIMITACOES.md`, `PRIVACIDADE.md`.
