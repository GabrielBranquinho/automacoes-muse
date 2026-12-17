# 019 — Vigia de estado — o vidro no vértice do L

Duas pessoas nas pontas de um corredor em L não enxergam o gesto uma da outra. Com agente de IA acontece o mesmo: a pessoa clica em autorizar numa tela, e o agente só descobre quando ela manda mensagem ou um agendamento passa. Este projeto instala o vidro no vértice: um vigia local que percebe a mudança de estado e acorda o agente para executar.

## Problema
Autorização registrada e nada acontece — item parado até a pessoa reclamar. Coleta agendada frequente acorda o agente mudando algo ou não, gastando token à toa. Vale para checklist, aprovação, formulário, status: qualquer superfície onde o gesto da pessoa é o comando.

## Solução
Script local observa só metadados (data de modificação + tamanho) dos arquivos de estado, sem ler conteúdo. Mudou, acorda o agente com instrução fixa: ler pela via oficial, reivindicar o item (anti-duplicação), executar com progressão visível. Cooldown entre despertares evita rajada; sem item pendente, silêncio. Custo zero parado; token só no despertar. Latência típica é o intervalo de observação (15s, 30s, 60s — ajuste seu), até o cooldown se o gesto cair na janela.

## Como funciona tecnicamente
É um **script** local (bash, modelo em `TEMPLATES/vigia-modelo.sh`), chamado em **polling** por um agendador a cada 15s/30s/60s. A cada passagem ele monta uma **assinatura** só de metadados — caminho + **mtime** + **tamanho** de cada arquivo de estado, sem abrir conteúdo — e compara com a **linha de base** gravada. Sem mudança: silêncio. Mudou dentro do **cooldown**: grava marca de **pendente** e dispara na janela seguinte. Mudou fora do cooldown: atualiza a base, registra o despertar e executa o comando que acorda o agente; o agente então lê pela via oficial, **reivindica** o item (anti-duplicação) e executa com progressão. O modelo só tem **placeholders** para preencher e um modo **dry-run** (`DRY_RUN=1`) para testar sem acordar ninguém. Detalhe completo na seção técnica da `SKILL.md`.

## Como reproduzir
1. Copie `SKILL.md` para a pasta de skills do seu agente.
2. Copie `TEMPLATES/vigia-modelo.sh` e troque os placeholders (`<PASTA_DE_ESTADO>`, `<COMANDO_QUE_ACORDA_O_AGENTE>` etc.).
3. Ajuste `CONFIG.example.yaml` (intervalo, cooldown, exceções permanentes).
4. Use `PROMPT.md` como pedido inicial, teste em dry-run e simulação antes de habilitar, e feche com `CHECKLISTS/pronto-quando.md`.
5. Meça com `ANALISE/METODOLOGIA.md` — latência e despertares vazios com dado observado, sem inventar número.

## Arquivos
`SKILL.md` (regra completa), `WORKFLOW.md` (fluxo), `PROMPT.md`, `CONFIG.example.yaml`, `TEMPLATES/vigia-modelo.sh` (script modelo comentado em português, só placeholders), `CHECKLISTS/pronto-quando.md`, `ANALISE/METODOLOGIA.md`, `TESTES.md`, `LIMITACOES.md`, `PRIVACIDADE.md`.
