#!/usr/bin/env python3
"""Gera gráficos SVG simples da distribuição de notas do registro.

O que é: dois desenhos em SVG (texto, sem biblioteca externa) a partir das
contagens agregadas — distribuição de dez em dez e funil das faixas. Serve
para enxergar onde as vagas se concentram; não prova qualidade da triagem.

Como usar (biblioteca padrão do Python 3.12):
    python3 scripts/gerar_graficos.py --check                 # confere, sem escrever
    python3 scripts/gerar_graficos.py --saida-dir <sua-pasta> # escreve os SVG

Limite: gráfico com denominador pequeno engana. Com 6 vagas, uma vaga a mais
muda a barra em cerca de 17 pontos percentuais; leia a contagem ao lado da
barra, não só o tamanho dela.
"""

import argparse
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pontuacao import LEDGER_PADRAO, carregar_config, estatisticas, parse_ledger, verificar

LARGURA, ALTURA, MARGEM = 640, 360, 48


def _barras(titulo, itens):
    """SVG de barras horizontais; itens = [(rótulo, contagem), ...]."""
    maior = max([contagem for _, contagem in itens], default=0) or 1
    altura_barra = (ALTURA - 2 * MARGEM) // max(len(itens), 1)
    partes = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{LARGURA}" height="{ALTURA}" '
              f'viewBox="0 0 {LARGURA} {ALTURA}">',
              f'<text x="{MARGEM}" y="28" font-family="sans-serif" font-size="16">'
              f'{html.escape(titulo)}</text>']
    for indice, (rotulo, contagem) in enumerate(itens):
        y = MARGEM + indice * altura_barra
        largura = int((LARGURA - 2 * MARGEM - 90) * contagem / maior)
        partes.append(f'<text x="{MARGEM}" y="{y + 16}" font-family="sans-serif" '
                      f'font-size="13">{html.escape(rotulo)}</text>')
        partes.append(f'<rect x="{MARGEM + 70}" y="{y + 2}" width="{largura}" '
                      f'height="{max(altura_barra - 8, 4)}" fill="#4a7ebb"/>')
        partes.append(f'<text x="{MARGEM + 78 + largura}" y="{y + 16}" '
                      f'font-family="sans-serif" font-size="13">{contagem}</text>')
    partes.append("</svg>")
    return "\n".join(partes) + "\n"


def gerar(stats, config):
    distribuicao = sorted(stats["distribuicao"].items(), reverse=True)
    funil = [(f">={config['corte_candidatura']}", stats["candidatar"]),
             (f"{config['faixa_registrar']}-{config['corte_candidatura'] - 1}", stats["registrar"]),
             (f"<{config['faixa_registrar']}", stats["descartada"])]
    return {
        "distribuicao-notas.svg": _barras(
            f"Distribuição das notas (total {stats['total']})", distribuicao),
        "funil.svg": _barras(f"Funil da triagem (total {stats['total']})", funil),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description="Gera SVG da distribuição de notas.")
    parser.add_argument("--check", action="store_true", help="conferir contagens, sem escrever")
    parser.add_argument("--ledger", default=str(LEDGER_PADRAO))
    parser.add_argument("--config", default=None)
    parser.add_argument("--saida-dir", default=None, help="pasta onde escrever os SVG")
    args = parser.parse_args(argv)
    config = carregar_config(args.config)
    linhas = parse_ledger(args.ledger)
    problemas = verificar(linhas, config)
    if problemas:
        print(f"Registro com {len(problemas)} problema(s); gráficos não gerados.")
        return 1
    stats = estatisticas(linhas, config)
    graficos = gerar(stats, config)
    soma = sum(stats["distribuicao"].values())
    if soma != stats["total"]:
        print(f"FALHA: distribuição soma {soma}, total é {stats['total']}")
        return 1
    if args.check or not args.saida_dir:
        print(f"OK: {len(graficos)} gráfico(s) recalculado(s) de {stats['total']} vaga(s); "
              "nada escrito.")
        return 0
    destino = Path(args.saida_dir)
    destino.mkdir(parents=True, exist_ok=True)
    for nome, texto in graficos.items():
        (destino / nome).write_text(texto, encoding="utf-8")
        print(f"Escrito {destino / nome}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
