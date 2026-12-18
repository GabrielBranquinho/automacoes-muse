#!/usr/bin/env bash
# Vigia de estado — script modelo (o vidro no vértice do L)
#
# O que faz: assina os arquivos de estado de uma superfície por hash sha256
# (só o hash é guardado; o conteúdo não sai daqui nem é registrado), com
# debounce de estabilidade: mudança só confirma quando o hash fica igual em
# duas passagens seguidas, para não acordar no meio de gravação em duas
# etapas (arquivo temporário, depois rename). Se mudou desde a linha de base
# e o cooldown já venceu, chama o comando que acorda o agente. Sem mudança:
# silêncio, custo zero (não chama modelo nenhum).
#
# Por que hash e não metadados: data de modificação + tamanho perdem duas
# gravações no mesmo segundo com o mesmo tamanho (ex.: trocar "fazer" por
# "feito" num campo) — furo apontado por plugandship no TabNews, 17/12/2026.
# Inotify/FSEvents literal exige serviço residente escutando o evento; onde
# quem acorda o agente é um hook/agendador que confere em intervalo, hash +
# debounce é a solução eficiente dentro da arquitetura.
#
# Como adaptar: troque os placeholders abaixo pelos seus valores.
# Rode em dry-run primeiro (DRY_RUN=1) e simule os casos antes de habilitar.
set -euo pipefail

# --- Placeholders: troque pelos seus ---------------------------------------
PASTA_DE_ESTADO="<PASTA_DE_ESTADO>"                 # onde o estado da superfície mora
PASTA_DE_CONTROLE="<PASTA_DE_CONTROLE_DO_VIGIA>"    # linha de base + último despertar
COOLDOWN_SEGUNDOS=600                               # 10 min entre despertares
# Comando que acorda o agente no seu ambiente (hook, CLI, webhook local...).
# Ele recebe a instrução fixa: ler o estado pela via oficial, reivindicar o
# item autorizado/alterado, executar com progressão, silêncio se nada pendente.
COMANDO_QUE_ACORDA_O_AGENTE="<COMANDO_QUE_ACORDA_O_AGENTE>"
DRY_RUN="${DRY_RUN:-0}"                             # 1 = só registra, não acorda
# ----------------------------------------------------------------------------

mkdir -p "$PASTA_DE_CONTROLE"
ARQUIVO_BASE="$PASTA_DE_CONTROLE/linha-de-base.txt"
ARQUIVO_ULTIMO="$PASTA_DE_CONTROLE/ultimo-despertar.txt"
ARQUIVO_PENDENTE="$PASTA_DE_CONTROLE/mudanca-pendente.txt"
ARQUIVO_CANDIDATA="$PASTA_DE_CONTROLE/assinatura-candidata.txt"

# Assinatura do estado: caminho + sha256 do conteúdo de cada arquivo.
# Só o hash sai daqui; interpretar conteúdo é trabalho do agente, via oficial.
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

if [[ "$ASSINATURA_ATUAL" == "$(cat "$ARQUIVO_BASE")" && ! -f "$ARQUIVO_PENDENTE" ]]; then
  rm -f "$ARQUIVO_CANDIDATA"
  echo "sem mudança; silêncio"
  exit 0
fi

# Debounce: primeira vez que esta assinatura aparece, guarda como candidata
# e espera a próxima passagem confirmar estabilidade.
if [[ ! -f "$ARQUIVO_PENDENTE" ]]; then
  if [[ ! -f "$ARQUIVO_CANDIDATA" || "$ASSINATURA_ATUAL" != "$(cat "$ARQUIVO_CANDIDATA")" ]]; then
    printf '%s\n' "$ASSINATURA_ATUAL" > "$ARQUIVO_CANDIDATA"
    echo "mudança detectada; aguardando hash estável (debounce)"
    exit 0
  fi
fi

# Hash estável em duas passagens seguidas (ou mudança pendente confirmada).
ULTIMO=0
[[ -f "$ARQUIVO_ULTIMO" ]] && ULTIMO="$(cat "$ARQUIVO_ULTIMO")"

if (( AGORA - ULTIMO < COOLDOWN_SEGUNDOS )); then
  # Dentro do cooldown: marca pendente e espera a próxima janela.
  # Nada se perde; nada acorda em rajada.
  touch "$ARQUIVO_PENDENTE"
  printf '%s\n' "$ASSINATURA_ATUAL" > "$ARQUIVO_BASE"
  rm -f "$ARQUIVO_CANDIDATA"
  echo "mudança dentro do cooldown; pendente para a próxima janela"
  exit 0
fi

# Fora do cooldown: atualiza base, limpa marcas, registra o despertar e acorda.
printf '%s\n' "$ASSINATURA_ATUAL" > "$ARQUIVO_BASE"
rm -f "$ARQUIVO_PENDENTE" "$ARQUIVO_CANDIDATA"
printf '%s\n' "$AGORA" > "$ARQUIVO_ULTIMO"

if [[ "$DRY_RUN" == "1" ]]; then
  echo "dry-run: acordaria o agente agora"
  exit 0
fi

echo "mudança detectada; acordando o agente"
# shellcheck disable=SC2086
$COMANDO_QUE_ACORDA_O_AGENTE
