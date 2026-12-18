#!/usr/bin/env python3
"""Coleta mecânica modelo — script na frente, agente supervisiona.

O que este script faz (e só isso):
  1. Lê cada superfície declarada na configuração (arquivo local ou URL
     pública que você tem direito de consultar).
  2. Compara o valor encontrado com o esperado (fonte de verdade) ou com a
     passagem anterior, conforme a regra de cada superfície.
  3. Sem novidade: silêncio total e código de saída 0 — nenhum modelo de
     linguagem é chamado, zero tokens gastos na passagem.
  4. Novidade ou divergência: imprime o fato coletado (superfície, esperado,
     encontrado) e sai com código 10, para o agendador/hook acordar o agente.
  5. Falha de leitura (arquivo sumiu, página não respondeu, padrão não
     casou): imprime a falha e sai com código 20. Falha NUNCA vira
     "tudo bem" por omissão.

O script nunca decide significado e nunca executa ação externa: ele coleta,
compara e, no máximo, acorda o agente. Quem julga é o agente e o dono.

Como adaptar:
  - Copie este arquivo para o seu ambiente e crie a sua configuração JSON
    a partir do exemplo comentado em CONFIG.example.yaml deste projeto.
  - Troque cada placeholder <...> pelos seus valores reais. Configuração
    preenchida, estado e registros são operação sua: ficam fora de
    repositório público.
  - Credencial nunca entra neste arquivo nem na configuração. Se uma fonte
    exige segredo, ele mora no cofre/variável de ambiente do seu ambiente;
    aqui fica, no máximo, a referência a onde o segredo mora.

Uso:
  python3 coleta-modelo.py --config <sua-config.json>           # passagem real
  python3 coleta-modelo.py --config <sua-config.json> --dry-run # não grava estado
  python3 coleta-modelo.py --check                              # autoteste fictício

Somente biblioteca padrão do Python. Sem rede no autoteste.
"""

import argparse
import json
import re
import sys
import tempfile
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

# Códigos de saída: o agendador/hook decide acordar o agente por eles,
# sem precisar interpretar texto.
SAIDA_SILENCIO = 0    # nada mudou: ninguém acorda, zero tokens
SAIDA_NOVIDADE = 10   # divergência ou mudança: acordar com o fato
SAIDA_FALHA = 20      # falha de leitura: acordar dizendo o que falhou

TEMPO_LIMITE_SEGUNDOS = 15  # ajuste à sua superfície; estourar é falha


def agora_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def ler_superficie(fonte):
    """Lê uma superfície (caminho local ou URL http/https).

    Levanta exceção em qualquer falha: quem chama transforma em novidade
    do tipo falha, nunca em silêncio.
    """
    if fonte.startswith(("http://", "https://")):
        pedido = urllib.request.Request(
            fonte, headers={"User-Agent": "coleta-mecanica-modelo/1.0"}
        )
        with urllib.request.urlopen(pedido, timeout=TEMPO_LIMITE_SEGUNDOS) as resp:
            return resp.read().decode("utf-8", errors="replace")
    return Path(fonte).read_text(encoding="utf-8", errors="replace")


def extrair_numero(texto, padrao):
    """Extrai um número do texto pelo padrão declarado na configuração.

    Padrão que não casa levanta exceção (falha de leitura): nunca devolve
    zero inventado, porque zero falso parece conferência aprovada.
    """
    achado = re.search(padrao, texto)
    if not achado:
        raise ValueError(f"padrão de extração não casou: {padrao!r}")
    bruto = achado.group(1).replace(".", "").replace(",", ".")
    return float(bruto)


def conferir(superficie, estado_anterior):
    """Confere uma superfície. Devolve (classe, fato).

    classe: "igual", "diferente" ou "ilegivel".
    fato: dicionário com os dois lados da comparação, sem interpretação.
    """
    nome = superficie["nome"]
    tipo = superficie["tipo"]
    try:
        texto = ler_superficie(superficie["fonte"])
    except Exception as erro:  # rede, arquivo, tempo limite: tudo é falha
        return "ilegivel", {"superficie": nome, "falha": f"{type(erro).__name__}: {erro}"}

    try:
        if tipo == "texto-contem":
            esperado = superficie["esperado"]
            if esperado in texto:
                return "igual", {"superficie": nome, "valor": esperado}
            return "diferente", {
                "superficie": nome,
                "esperado_conter": esperado,
                "encontrado": "texto esperado ausente",
            }
        if tipo == "numero-igual":
            encontrado = extrair_numero(texto, superficie["padrao"])
            esperado = float(superficie["esperado"])
            if encontrado == esperado:
                return "igual", {"superficie": nome, "valor": encontrado}
            return "diferente", {
                "superficie": nome,
                "esperado": esperado,
                "encontrado": encontrado,
            }
        if tipo == "contagem-mudou":
            encontrado = extrair_numero(texto, superficie["padrao"])
            anterior = estado_anterior.get(nome)
            if anterior is None:
                # Primeira passagem: linha de base, sem acordar ninguém.
                return "igual", {"superficie": nome, "valor": encontrado, "linha_de_base": True}
            if encontrado == anterior:
                return "igual", {"superficie": nome, "valor": encontrado}
            # "valor" atualiza a linha de base: a mudança já foi entregue
            # uma vez; acordar de novo pelo mesmo fato vira ruído. Já a
            # divergência contra valor esperado (numero-igual/texto-contem)
            # persiste a cada passagem até o desfecho — corrigir a
            # superfície ou atualizar a fonte de verdade com registro.
            return "diferente", {
                "superficie": nome,
                "passagem_anterior": anterior,
                "encontrado": encontrado,
                "valor": encontrado,
            }
        if tipo == "no-ar":
            # Ler sem exceção já prova que respondeu; conteúdo não é julgado.
            return "igual", {"superficie": nome, "valor": "respondeu"}
        raise ValueError(f"tipo de regra desconhecido: {tipo!r}")
    except Exception as erro:
        return "ilegivel", {"superficie": nome, "falha": f"{type(erro).__name__}: {erro}"}


def executar_passagem(config, dry_run=False):
    """Roda uma passagem completa. Devolve (codigo_saida, fatos, novo_estado)."""
    caminho_estado = Path(config["arquivo_estado"])
    estado_anterior = {}
    if caminho_estado.exists():
        estado_anterior = json.loads(caminho_estado.read_text(encoding="utf-8"))

    fatos = []
    novo_estado = dict(estado_anterior)
    houve_falha = False
    houve_novidade = False

    for superficie in config["superficies"]:
        classe, fato = conferir(superficie, estado_anterior)
        if classe == "diferente":
            houve_novidade = True
            fatos.append({"tipo": "novidade", **fato})
        elif classe == "ilegivel":
            houve_falha = True
            fatos.append({"tipo": "falha_de_leitura", **fato})
        # Atualiza a linha de base só com leitura válida: valor de falha
        # nunca substitui o último valor conhecido.
        if classe != "ilegivel" and isinstance(fato.get("valor"), (int, float)):
            novo_estado[superficie["nome"]] = fato["valor"]

    if not dry_run:
        caminho_estado.parent.mkdir(parents=True, exist_ok=True)
        caminho_estado.write_text(
            json.dumps(novo_estado, ensure_ascii=False, indent=2), encoding="utf-8"
        )

    if houve_falha:
        return SAIDA_FALHA, fatos, novo_estado
    if houve_novidade:
        return SAIDA_NOVIDADE, fatos, novo_estado
    return SAIDA_SILENCIO, fatos, novo_estado


def autoteste():
    """Autoteste sobre dados fictícios, sem rede e sem acordar ninguém.

    Prova as três saídas do desenho: linha de base em silêncio, silêncio
    sem mudança, novidade com fato na divergência e falha de leitura
    tratada como novidade. Devolve 0 se tudo passar.
    """
    with tempfile.TemporaryDirectory() as pasta:
        base = Path(pasta)
        precos = base / "precos.html"
        precos.write_text("<p>Revisão completa: R$ 180</p>", encoding="utf-8")
        pedidos = base / "pedidos.txt"
        pedidos.write_text("Total de respostas: 12", encoding="utf-8")
        status = base / "status.txt"
        status.write_text("operacional", encoding="utf-8")

        config = {
            "arquivo_estado": str(base / "estado.json"),
            "superficies": [
                {"nome": "pagina-de-precos", "tipo": "numero-igual",
                 "fonte": str(precos), "padrao": r"R\$\s*([\d.,]+)", "esperado": 180},
                {"nome": "formulario-de-pedidos", "tipo": "contagem-mudou",
                 "fonte": str(pedidos), "padrao": r"respostas:\s*(\d+)"},
                {"nome": "status-do-fornecedor", "tipo": "texto-contem",
                 "fonte": str(status), "esperado": "operacional"},
            ],
        }

        # 1. Primeira passagem: linha de base, silêncio.
        codigo, fatos, _ = executar_passagem(config)
        assert codigo == SAIDA_SILENCIO and not fatos, (codigo, fatos)

        # 2. Sem mudança: silêncio de novo (zero tokens).
        codigo, fatos, _ = executar_passagem(config)
        assert codigo == SAIDA_SILENCIO and not fatos, (codigo, fatos)

        # 3. Divergência de preço + pedidos novos: novidade com fato.
        precos.write_text("<p>Revisão completa: R$ 195</p>", encoding="utf-8")
        pedidos.write_text("Total de respostas: 16", encoding="utf-8")
        codigo, fatos, _ = executar_passagem(config)
        assert codigo == SAIDA_NOVIDADE, (codigo, fatos)
        por_nome = {f["superficie"]: f for f in fatos}
        assert por_nome["pagina-de-precos"]["esperado"] == 180
        assert por_nome["pagina-de-precos"]["encontrado"] == 195
        assert por_nome["formulario-de-pedidos"]["passagem_anterior"] == 12
        assert por_nome["formulario-de-pedidos"]["encontrado"] == 16

        # 4. Falha de leitura: arquivo some e vira novidade, nunca silêncio.
        status.unlink()
        codigo, fatos, _ = executar_passagem(config)
        assert codigo == SAIDA_FALHA, (codigo, fatos)
        assert any(f["tipo"] == "falha_de_leitura" for f in fatos), fatos

        # 5. Modo seco não grava estado.
        estado_antes = Path(config["arquivo_estado"]).read_text(encoding="utf-8")
        executar_passagem(config, dry_run=True)
        assert Path(config["arquivo_estado"]).read_text(encoding="utf-8") == estado_antes

    print("OK: autoteste fictício passou (linha de base, silêncio, novidade com fato, falha como novidade, modo seco).")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Coleta mecânica modelo (script na frente).")
    parser.add_argument("--config", help="caminho da sua configuração JSON")
    parser.add_argument("--dry-run", action="store_true",
                        help="não grava o arquivo de estado")
    parser.add_argument("--check", action="store_true",
                        help="roda o autoteste fictício e sai")
    args = parser.parse_args(argv)

    if args.check:
        return autoteste()
    if not args.config:
        parser.error("informe --config <sua-config.json> ou use --check")

    config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    codigo, fatos, _ = executar_passagem(config, dry_run=args.dry_run)

    if codigo == SAIDA_SILENCIO:
        return SAIDA_SILENCIO  # silêncio: nenhuma saída, ninguém acorda

    # Saída com fato, uma linha JSON por novidade/falha, para o agendador
    # anexar ao despertar do agente. Fato, não interpretação.
    for fato in fatos:
        print(json.dumps({"quando": agora_iso(), **fato}, ensure_ascii=False))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
