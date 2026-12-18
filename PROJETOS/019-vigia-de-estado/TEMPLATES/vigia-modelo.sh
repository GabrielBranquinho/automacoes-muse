#!/usr/bin/env bash
# ============================================================================
# Vigia de estado — script modelo (o vidro no vértice do L)
# ============================================================================
#
# O QUE É, EM LINGUAGEM SIMPLES
# -----------------------------
# Você age numa tela ou painel — clica em autorizar, aprova um item, responde
# um formulário, muda um status — e o agente de IA, do outro lado, só descobre
# quando você manda mensagem ou um agendamento passa. Este script é o vidro
# no vértice do corredor em L: ele observa os arquivos de estado da superfície,
# percebe quando algo muda e acorda o agente para executar, sem você precisar
# avisar. Sem mudança: silêncio e custo zero, nenhum modelo é chamado.
#
# O QUE ELE FAZ A CADA PASSAGEM (MECANISMO TÉCNICO)
# -------------------------------------------------
# Quem chama este script de tempos em tempos é um agendador local (hook, cron
# ou equivalente); o intervalo de observação é do agendador, não do script.
# A cada passagem, o script:
#   1. monta a assinatura do estado: caminho + hash sha256 do conteúdo de
#      cada arquivo da pasta de estado, em ordem estável. Só o hash é
#      guardado; o conteúdo é lido localmente para hashear, não sai daqui
#      nem é registrado. Interpretar o conteúdo é trabalho do agente, pela
#      via oficial da superfície, nunca por este script;
#   2. compara a assinatura com a linha de base guardada na pasta de
#      controle. Igual e sem pendência: sai em silêncio;
#   3. se a assinatura é nova, guarda como candidata e espera a próxima
#      passagem confirmar o hash igual (debounce de estabilidade), para
#      gravação em duas etapas — arquivo temporário, depois renomeação —
#      não acordar o agente no meio, com o estado pela metade;
#   4. confirmada a mudança fora do cooldown (tempo mínimo entre
#      despertares), atualiza a linha de base, registra o horário e executa
#      o comando que acorda o agente. Dentro do cooldown, grava a marca de
#      mudança pendente e o despertar dispara na primeira passagem após a
#      janela vencer, mesmo sem mudança nova: nada se perde, nada acorda
#      em rajada.
# Na primeira passagem de todas, o script só registra a linha de base e sai
# sem acordar ninguém e sem iniciar o cooldown: o primeiro gesto real não
# espera à toa atrás de uma janela que ninguém pediu.
#
# POR QUE HASH, E NÃO SÓ DATA E TAMANHO
# -------------------------------------
# Observar só metadados (data de modificação + tamanho do arquivo) tem um
# furo concreto: duas gravações no mesmo segundo com o mesmo tamanho passam
# batido — trocar um campo de "fazer" para "feito", por exemplo, não muda o
# tamanho, e a autorização gravada some sem erro visível. O hash sha256 do
# conteúdo enxerga qualquer byte mudado, mesmo com mesmo tamanho e mesmo
# segundo. O trade-off é declarado: hashear lê os bytes localmente. Se nem
# isso for aceitável na sua superfície, metadados são a alternativa, com esse
# furo declarado — nunca escondido.
#
# POR QUE POLLING, E NÃO EVENTO DO SISTEMA
# ----------------------------------------
# Evento do sistema operacional (inotify no Linux, FSEvents no macOS) é a
# campainha ideal onde existe um serviço residente para escutá-la. Onde quem
# acorda o agente é um hook ou agendador que confere em intervalo, evento
# literal exige manter esse serviço vivo e não encurta o caminho sozinho;
# nesse caso, hash com debounce no polling é a solução eficiente dentro da
# arquitetura. Declare qual caso é o seu. Latência neste desenho nunca é
# zero: fora do cooldown, o despertar vem entre um e dois intervalos de
# observação depois do gesto (a primeira passagem detecta, o debounce
# confirma na segunda), mais o tempo de o comando entregar a instrução.
#
# COMO ADAPTAR (PLACEHOLDERS)
# ---------------------------
# Troque os valores entre < > no bloco de placeholders abaixo pelos seus:
# pasta de estado, pasta de controle e comando que acorda o agente. Ajuste
# COOLDOWN_SEGUNDOS se o ponto de partida (600s, 10 minutos) não servir.
# A pasta de controle fica FORA da pasta de estado, sempre: controle dentro
# do estado faz o vigia detectar a própria escrita e acordar em loop.
# Nenhum dado pessoal nem credencial entra neste arquivo: senha e token
# ficam no cofre ou variável do seu ambiente, nunca no comando de despertar.
#
# EXEMPLO PREENCHIDO (FICTÍCIO — NÃO SÃO DADOS DE NINGUÉM)
# -------------------------------------------------------
# Painel fictício de aprovações de biblioteca comunitária, um arquivo de
# estado por solicitação. Os valores ficariam assim (caminhos inventados,
# só para mostrar o formato; não copie como se fossem os seus):
#   PASTA_DE_ESTADO="/caminho/ficticio/estado-do-painel"
#   PASTA_DE_CONTROLE="/caminho/ficticio/controle-do-vigia"
#   COOLDOWN_SEGUNDOS=600
#   COMANDO_QUE_ACORDA_O_AGENTE="acordar-agente-ficticio --canal biblioteca"
# Com o agendador chamando o script a cada 15 segundos: aprovação às
# 10:00:00, passagem das 10:00:08 detecta a assinatura nova, passagem das
# 10:00:23 confirma o hash estável e acorda o agente. Um segundo gesto
# 2 minutos depois cai dentro do cooldown de 10 minutos: vira marca de
# pendente e dispara na primeira passagem após a janela, sem se perder.
#
# COMO TESTAR ANTES DE HABILITAR
# ------------------------------
# Rode em dry-run primeiro (DRY_RUN=1) com pastas de estado e de controle
# de TESTE, descartáveis — nunca a pasta de controle de produção. Atenção
# ao comportamento exato do dry-run neste modelo: quando uma mudança
# confirmada acordaria o agente, ele só imprime que acordaria, mas já
# atualizou a linha de base e o horário do último despertar. Simulação em
# pasta de produção consome a mudança de verdade. Simule, nesta ordem:
# sem mudança (silêncio), mudança fora do cooldown (um despertar só,
# inclusive troca de mesmo tamanho), mudança dentro do cooldown (pendente
# que dispara na janela seguinte) e despertar vazio (agente encerra em
# silêncio sem item pendente). Só declare pronto após o teste real com um
# gesto de verdade, medindo o tempo até a execução começar. Roteiro
# detalhado nos arquivos TESTES.md e WORKFLOW.md desta pasta de projeto.
#
# LIMITES DESTE MODELO (DECLARADOS, COM CASO CONCRETO)
# ----------------------------------------------------
# - Detecta mudança de estado, não o clique em si. Gesto que não grava nada
#   no estado observado não acorda ninguém; as redes de segurança
#   (conferência a cada turno, coleta periódica) continuam necessárias.
# - Pressupõe estado em arquivos locais e a ferramenta sha256sum disponível
#   (comum no Linux; em ambiente sem ela, adapte a função assinatura para o
#   equivalente local e declare a adaptação). Estado só remoto, sem arquivo
#   local, não tem o que assinar neste modelo.
# - A assinatura lista arquivos regulares da pasta de estado e subpastas.
#   Arquivo que muda sozinho dentro da pasta (rascunho, cache, log) gera
#   despertar vazio: estreite a pasta observada para o que o gesto muda.
#   Nome de arquivo com quebra de linha quebra o formato caminho + hash da
#   assinatura; renomeie ou adapte o formato antes de confiar.
# - Arquivos grandes custam leitura a cada passagem, porque hashear lê os
#   bytes. Estado com arquivo de centenas de megabytes pede assinatura mais
#   estreita ou intervalo maior, decidido com medição, não com chute.
# - O comando de despertar é executado com divisão simples de palavras
#   (veja o fim do arquivo): comando com aspas, pipe ou redirecionamento
#   não funciona direto aqui. Para comando complexo, aponte o placeholder
#   para um script seu, pequeno e revisado, que faz o trabalho.
# - O cooldown usa o relógio da máquina. Relógio ajustado para trás no meio
#   da janela estende a espera; para a frente, encurta. Em máquina com
#   relógio instável, trate o cooldown como aproximado e meça o efeito.
# - Este script não amplia autonomia: ele só acorda o agente. O que pode
#   executar continua sendo decisão registrada da pessoa, e gastar qualquer
#   valor e comercial/proposta/sensível nunca executam pelo despertar
#   automático — essa regra mora na instrução que o comando entrega.
#
# PRIVACIDADE
# -----------
# Só o hash é guardado, na pasta de controle local de quem instala. Linha de
# base, marca de pendente e horário do último despertar contam quando você
# agiu: são dado seu, ficam na sua máquina e nunca entram em arquivo
# público. O modelo público traz só placeholders e o exemplo fictício acima.
# ============================================================================
set -euo pipefail

# --- Placeholders: troque pelos seus ---------------------------------------
# Pasta onde os arquivos de estado da superfície moram e mudam quando a
# pessoa age. Pasta errada observa arquivo que nunca muda e o clique real
# passa despercebido para sempre: confira com uma mudança de teste.
PASTA_DE_ESTADO="<PASTA_DE_ESTADO>"
# Pasta do vigia: linha de base, último despertar, marca de pendente e
# assinatura candidata. FORA da pasta de estado, sempre — controle dentro
# do estado faz o vigia detectar a própria escrita e acordar em loop.
PASTA_DE_CONTROLE="<PASTA_DE_CONTROLE_DO_VIGIA>"
# Tempo mínimo entre despertares, em segundos. 600 (10 minutos) é o ponto
# de partida do método: curto demais gera despertares vazios em rajada e
# gasta token; longo demais atrasa gesto legítimo que caiu na janela.
# Ajuste com dado medido (latência, vazios, custo, falhas), não com chute.
COOLDOWN_SEGUNDOS=600
# Comando que acorda o agente no seu ambiente (hook, CLI, webhook local).
# Ele entrega a instrução fixa: ler o estado pela via oficial, reivindicar
# o item autorizado/alterado antes de executar, executar com progressão
# visível, encerrar em silêncio sem item pendente e respeitar as exceções
# permanentes (gastar e comercial/sensível nunca executam pelo despertar).
# Nunca coloque credencial neste comando: segredo fica no cofre ou variável
# do ambiente. Comando com aspas, pipe ou redirecionamento não funciona com
# a divisão simples de palavras do fim deste arquivo; nesse caso, aponte
# para um script seu, pequeno e revisado.
COMANDO_QUE_ACORDA_O_AGENTE="<COMANDO_QUE_ACORDA_O_AGENTE>"
# 1 = modo seco de teste: imprime que acordaria, sem executar o comando.
# Atenção: o dry-run já atualiza linha de base e último despertar ao
# simular o despertar; use pastas de teste descartáveis, nunca produção.
DRY_RUN="${DRY_RUN:-0}"
# ----------------------------------------------------------------------------

mkdir -p "$PASTA_DE_CONTROLE"
ARQUIVO_BASE="$PASTA_DE_CONTROLE/linha-de-base.txt"
ARQUIVO_ULTIMO="$PASTA_DE_CONTROLE/ultimo-despertar.txt"
ARQUIVO_PENDENTE="$PASTA_DE_CONTROLE/mudanca-pendente.txt"
ARQUIVO_CANDIDATA="$PASTA_DE_CONTROLE/assinatura-candidata.txt"

# Assinatura do estado: caminho + sha256 do conteúdo de cada arquivo
# regular da pasta de estado e subpastas, em ordem estável (ordenar evita
# que a ordem de listagem do sistema finja uma mudança que não houve).
# Só o hash é guardado; o conteúdo é lido localmente para hashear e não sai
# daqui nem é registrado. Interpretar conteúdo é trabalho do agente, pela
# via oficial. Pressupõe sha256sum disponível; sem ele, adapte esta função
# para o equivalente local e declare a adaptação. Nome de arquivo com
# quebra de linha quebra o formato caminho + hash: renomeie antes de usar.
assinatura() {
  find "$PASTA_DE_ESTADO" -type f -print0 2>/dev/null | sort -z | \
    while IFS= read -r -d '' arquivo; do
      printf '%s %s\n' "$arquivo" "$(sha256sum "$arquivo" | cut -d' ' -f1)"
    done
}

AGORA="$(date +%s)"
ASSINATURA_ATUAL="$(assinatura)"

# Primeira passagem: registra a linha de base e NÃO acorda ninguém.
# (E não inicia o cooldown: o primeiro gesto real não pode esperar à toa.)
if [[ ! -f "$ARQUIVO_BASE" ]]; then
  printf '%s\n' "$ASSINATURA_ATUAL" > "$ARQUIVO_BASE"
  echo "linha de base registrada; sem despertar"
  exit 0
fi

# Sem mudança e sem pendência: silêncio, custo zero, nenhum modelo chamado.
# A marca de pendente entra na condição porque mudança que caiu no cooldown
# já atualizou a linha de base: sem ela, o gesto pendente nunca dispararia.
if [[ "$ASSINATURA_ATUAL" == "$(cat "$ARQUIVO_BASE")" && ! -f "$ARQUIVO_PENDENTE" ]]; then
  rm -f "$ARQUIVO_CANDIDATA"
  echo "sem mudança; silêncio"
  exit 0
fi

# Debounce de estabilidade: primeira vez que esta assinatura nova aparece,
# guarda como candidata e espera a próxima passagem confirmar o hash igual.
# É o que impede acordar no meio de gravação em duas etapas (arquivo
# temporário, depois renomeação), com o estado ainda pela metade. Se a
# assinatura mudar de novo antes de estabilizar, a candidata é substituída
# e a contagem recomeça: só mudança estável acorda o agente.
if [[ ! -f "$ARQUIVO_PENDENTE" ]]; then
  if [[ ! -f "$ARQUIVO_CANDIDATA" || "$ASSINATURA_ATUAL" != "$(cat "$ARQUIVO_CANDIDATA")" ]]; then
    printf '%s\n' "$ASSINATURA_ATUAL" > "$ARQUIVO_CANDIDATA"
    echo "mudança detectada; aguardando hash estável (debounce)"
    exit 0
  fi
fi

# Hash estável em duas passagens seguidas, ou mudança pendente cuja janela
# está sendo conferida. Daqui em diante decide o cooldown: dentro da janela,
# marca pendente; fora dela, desperta.
ULTIMO=0
[[ -f "$ARQUIVO_ULTIMO" ]] && ULTIMO="$(cat "$ARQUIVO_ULTIMO")"

if (( AGORA - ULTIMO < COOLDOWN_SEGUNDOS )); then
  # Dentro do cooldown: marca pendente, atualiza a linha de base e espera a
  # próxima janela. Nada se perde — o despertar dispara na primeira
  # passagem após o cooldown vencer, mesmo sem mudança nova — e nada acorda
  # em rajada. Atualizar a base aqui é seguro justamente por causa da marca:
  # é ela, e não a diferença de assinatura, que carrega o gesto pendente.
  touch "$ARQUIVO_PENDENTE"
  printf '%s\n' "$ASSINATURA_ATUAL" > "$ARQUIVO_BASE"
  rm -f "$ARQUIVO_CANDIDATA"
  echo "mudança dentro do cooldown; pendente para a próxima janela"
  exit 0
fi

# Fora do cooldown: atualiza a linha de base, limpa as marcas de pendente e
# candidata, registra o horário do despertar e acorda o agente. Registrar o
# horário antes de executar o comando é o que faz o próximo gesto cair no
# cooldown certo mesmo se o comando demorar ou falhar.
printf '%s\n' "$ASSINATURA_ATUAL" > "$ARQUIVO_BASE"
rm -f "$ARQUIVO_PENDENTE" "$ARQUIVO_CANDIDATA"
printf '%s\n' "$AGORA" > "$ARQUIVO_ULTIMO"

# Dry-run: imprime que acordaria, sem executar o comando. Repare que linha
# de base e horário do último despertar já foram atualizados acima: o modo
# seco simula o caminho inteiro e consome a mudança. Por isso o teste se
# faz com pastas de estado e de controle de teste, descartáveis.
if [[ "$DRY_RUN" == "1" ]]; then
  echo "dry-run: acordaria o agente agora"
  exit 0
fi

echo "mudança detectada; acordando o agente"
# Divisão simples de palavras, de propósito e declarada: o placeholder é um
# comando com argumentos simples, sem aspas, pipe nem redirecionamento.
# Precisando de comando complexo, aponte o placeholder para um script seu,
# pequeno e revisado, em vez de complicar esta linha.
# shellcheck disable=SC2086
$COMANDO_QUE_ACORDA_O_AGENTE
