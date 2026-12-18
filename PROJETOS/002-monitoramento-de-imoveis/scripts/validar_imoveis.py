#!/usr/bin/env python3
"""Valida o registro de imóveis: contagens, custo total, preço e link.

O que é, em linguagem simples: você anotou anúncios numa lista; este script
confere se cada achado tem preço e link (ou a marcação honesta de "não
informado"), soma o custo total (aluguel + condomínio + IPTU) quando os três
valores existem e classifica em relação ao teto que você configurou. Item
com custo incompleto fica "a confirmar": soma conhecida não é custo, e o
script se recusa a classificar no escuro.

Como usar (somente biblioteca padrão do Python 3.12):
    python3 scripts/validar_imoveis.py --check
    python3 scripts/validar_imoveis.py --arquivo <seu-registro.md> --config <sua-config.json>

Sem argumentos, valida o exemplo fictício em ../dados-exemplo/. Nada é
escrito em nenhum modo; o script só lê, conta e aponta divergência.

Formato de cada achado (uma linha):
    - [ALUGUEL-01] Título fictício | preco: 800 | condominio: 100 | iptu: 50 | link: https://exemplo.invalid/anuncio-1

Categorias aceitas vêm da configuração (padrão: ALUGUEL, APTO, CASA,
TERRENO). Valor ausente se escreve "nao informado", nunca zero: zero é um
preço, ausência é outra coisa, e misturar os dois derruba qualquer média.

Limites: o script confere o registro, não o anúncio. Preço pode ter mudado,
imóvel pode ter saído do ar e link pode estar morto sem o script saber;
reverificar no portal continua sendo parte da rodada (ver ../WORKFLOW.md).
"""

import argparse
import json
import re
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ARQUIVO_PADRAO = AQUI.parent / "dados-exemplo" / "imoveis-exemplo.md"
CONFIG_PADRAO = AQUI / "config-exemplo.json"

# Padrões que nunca devem aparecer num registro compartilhável.
PADROES_BLOQUEADOS = [
    ("documento formatado", re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")),
    ("telefone formatado", re.compile(r"\(\d{2}\)\s?9\d{4}-\d{4}\b")),
]
RE_ACHADO = re.compile(r"^-\s*\[([A-Z]+)-(\d+)\]\s*(.*)$")
RE_CAMPO = re.compile(r"(preco|condominio|iptu):\s*([^|]+)")
RE_LINK = re.compile(r"link:\s*(\S+)")


def carregar_config(caminho=None):
    caminho = Path(caminho) if caminho else CONFIG_PADRAO
    config = json.loads(caminho.read_text(encoding="utf-8"))
    if not config.get("categorias"):
        raise ValueError("config: 'categorias' não pode ser vazia")
    return config


def _valor(texto):
    texto = texto.strip().lower()
    if texto in ("nao informado", "não informado", "-"):
        return None
    return float(texto.replace(".", "").replace(",", "."))


def parse_registro(caminho, config):
    """Lê os achados; devolve (achados, problemas de formato)."""
    achados, problemas = [], []
    texto = Path(caminho).read_text(encoding="utf-8")
    for nome, padrao in PADROES_BLOQUEADOS:
        if padrao.search(texto):
            problemas.append(f"padrão bloqueado no arquivo: {nome}")
    for numero, linha in enumerate(texto.splitlines(), 1):
        m = RE_ACHADO.match(linha.strip())
        if not m:
            continue
        categoria, indice, resto = m.group(1), m.group(2), m.group(3)
        if categoria not in config["categorias"]:
            problemas.append(f"linha {numero}: categoria {categoria} fora da configuração")
            continue
        campos = dict(RE_CAMPO.findall(resto))
        link_match = RE_LINK.search(resto)
        achado = {"id": f"{categoria}-{indice}", "categoria": categoria, "linha": numero,
                  "link": link_match.group(1) if link_match else None}
        for campo in ("preco", "condominio", "iptu"):
            bruto = campos.get(campo)
            if bruto is None:
                problemas.append(f"{achado['id']} (linha {numero}): falta o campo {campo}")
                achado[campo] = None
                continue
            try:
                achado[campo] = _valor(bruto)
            except ValueError:
                problemas.append(f"{achado['id']} (linha {numero}): {campo} não numérico: {bruto!r}")
                achado[campo] = None
        achados.append(achado)
    return achados, problemas


def classificar(achado, config):
    """dentro_do_teto, acima_do_teto ou a_confirmar (custo incompleto)."""
    valores = [achado[c] for c in ("preco", "condominio", "iptu")]
    if any(v is None for v in valores):
        return "a_confirmar"
    teto = config.get("teto_custo_total")
    if teto is None:
        return "sem_teto_configurado"
    return "dentro_do_teto" if sum(valores) <= teto else "acima_do_teto"


def validar(caminho, config):
    """Devolve (contagens por categoria, situações, problemas)."""
    achados, problemas = parse_registro(caminho, config)
    contagens = {categoria: 0 for categoria in config["categorias"]}
    situacoes = {}
    ids_vistos = set()
    for achado in achados:
        contagens[achado["categoria"]] += 1
        situacao = classificar(achado, config)
        situacoes[situacao] = situacoes.get(situacao, 0) + 1
        if achado["id"] in ids_vistos:
            problemas.append(f"id duplicado: {achado['id']}")
        ids_vistos.add(achado["id"])
        if not achado["link"] or not achado["link"].startswith("http"):
            problemas.append(f"{achado['id']} (linha {achado['linha']}): sem link válido")
        if achado["preco"] is None:
            problemas.append(f"{achado['id']} (linha {achado['linha']}): preço não informado "
                             "precisa de confirmação antes de qualquer classificação")
    esperado = config.get("contagens_esperadas")
    if esperado:
        for categoria, quantidade in esperado.items():
            if contagens.get(categoria) != quantidade:
                problemas.append(f"contagem de {categoria}: esperadas {quantidade}, "
                                 f"encontradas {contagens.get(categoria)}")
    return contagens, situacoes, problemas


def main(argv=None):
    parser = argparse.ArgumentParser(description="Valida o registro de imóveis.")
    parser.add_argument("--check", action="store_true", help="só conferir (padrão); nada é escrito")
    parser.add_argument("--arquivo", default=str(ARQUIVO_PADRAO))
    parser.add_argument("--config", default=None)
    args = parser.parse_args(argv)
    config = carregar_config(args.config)
    contagens, situacoes, problemas = validar(args.arquivo, config)
    total = sum(contagens.values())
    print(f"Achados no registro: {total}")
    for categoria in config["categorias"]:
        print(f"  {categoria}: {contagens[categoria]}")
    for situacao in sorted(situacoes):
        print(f"  {situacao}: {situacoes[situacao]}")
    if problemas:
        print(f"\n{len(problemas)} problema(s):")
        for problema in problemas:
            print(f"  - {problema}")
        return 1
    print("OK: contagens, custo total, preço e link conferidos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
