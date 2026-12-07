#!/usr/bin/env python3
"""Automação 001 — Gera os gráficos do dashboard como SVG puro.

Somente biblioteca padrão do Python 3.12 (argparse, html, sys, pathlib).
Sem matplotlib e sem nenhuma dependência externa: o SVG é montado
manualmente como texto.

Valores retirados SOMENTE de dados/vagas-avaliadas.md (ledger), via
scripts/pontuacao.py. Nenhum número é digitado à mão neste arquivo.

Gráficos:
  IMAGENS/distribuicao-notas.svg — barras por faixa de nota.
  IMAGENS/funil.svg — funil avaliadas -> 80+ -> enviadas -> respostas
    -> entrevistas.
  IMAGENS/linha-temporal.svg — avaliadas por checagem.

Uso:
  python3 scripts/gerar_graficos.py            # gera os 3 SVGs
  python3 scripts/gerar_graficos.py --check   # só verifica os valores
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from pontuacao import LEDGER, estatisticas, parse_ledger, verificar  # noqa: E402

BASE = Path(__file__).resolve().parent.parent
IMAGENS = BASE / "IMAGENS"

LARGURA = 640
ALTURA = 360
MARGEM_ESQ = 70
MARGEM_DIR = 30
MARGEM_TOPO = 40
MARGEM_BASE = 60
COR_BARRA = "#2f6f4f"
COR_BARRA_DESTAQUE = "#b7791f"
COR_TEXTO = "#222222"
COR_GRADE = "#cccccc"
FONTE = "font-family='sans-serif' font-size='13' fill='#222222'"
FONTE_TITULO = "font-family='sans-serif' font-size='16' font-weight='bold' fill='#222222'"
FONTE_PEQUENA = "font-family='sans-serif' font-size='11' fill='#555555'"


def _esc(texto):
    import html
    return html.escape(str(texto))


def _svg_cabecalho(titulo):
    return (
        f"<svg xmlns='http://www.w3.org/2000/svg' width='{LARGURA}' "
        f"height='{ALTURA}' viewBox='0 0 {LARGURA} {ALTURA}' role='img'>\n"
        f"<title>{_esc(titulo)}</title>\n"
        f"<rect width='100%' height='100%' fill='white'/>\n"
        f"<text x='{LARGURA // 2}' y='24' text-anchor='middle' {FONTE_TITULO}>"
        f"{_esc(titulo)}</text>\n")


def _svg_rodape(fonte):
    return (
        f"<text x='{MARGEM_ESQ}' y='{ALTURA - 12}' {FONTE_PEQUENA}>"
        f"Fonte: {_esc(fonte)}</text>\n</svg>\n")


def _area_grafico():
    return (MARGEM_ESQ, MARGEM_TOPO,
            LARGURA - MARGEM_ESQ - MARGEM_DIR,
            ALTURA - MARGEM_TOPO - MARGEM_BASE)


def grafico_distribuicao(stats):
    """Barras por faixa de nota."""
    ordem = ["80-89", "70-79", "60-69", "50-59", "40-49", "30-39", "20-29"]
    valores = [stats["distribuicao"][f] for f in ordem]
    x0, y0, largura, altura = _area_grafico()
    maximo = max(valores)
    n = len(ordem)
    largura_barra = largura / n * 0.6
    partes = [_svg_cabecalho(
        f"Distribuição das notas finais — {stats['total']} avaliadas")]
    for i in (0, 5, 10):
        y = y0 + altura - altura * i / maximo
        partes.append(
            f"<line x1='{x0}' y1='{y:.1f}' x2='{x0 + largura}' y2='{y:.1f}' "
            f"stroke='{COR_GRADE}' stroke-width='1'/>\n"
            f"<text x='{x0 - 8}' y='{y + 4:.1f}' text-anchor='end' {FONTE}>{i}</text>")
    for i, (faixa, valor) in enumerate(zip(ordem, valores)):
        centro = x0 + largura * (i + 0.5) / n
        altura_barra = altura * valor / maximo if maximo else 0
        y_barra = y0 + altura - altura_barra
        cor = COR_BARRA_DESTAQUE if faixa == "80-89" else COR_BARRA
        partes.append(
            f"<rect x='{centro - largura_barra / 2:.1f}' y='{y_barra:.1f}' "
            f"width='{largura_barra:.1f}' height='{altura_barra:.1f}' fill='{cor}'/>\n"
            f"<text x='{centro:.1f}' y='{y_barra - 6:.1f}' text-anchor='middle' {FONTE}>"
            f"{valor}</text>\n"
            f"<text x='{centro:.1f}' y='{y0 + altura + 20}' text-anchor='middle' {FONTE}>"
            f"{faixa}</text>")
    partes.append(
        f"<line x1='{x0}' y1='{y0 + altura}' x2='{x0 + largura}' "
        f"y2='{y0 + altura}' stroke='{COR_TEXTO}' stroke-width='1'/>")
    partes.append(_svg_rodape(
        "ledger dados/vagas-avaliadas.md, "
        f"{len(stats['por_checagem'])} checagens ("
        + ", ".join(c["rotulo"] for c in stats["por_checagem"]) + ")"))
    return "".join(partes)


def grafico_funil(stats):
    """Funil: avaliadas -> 80+ -> enviadas -> respostas -> entrevistas."""
    etapas = [
        ("Avaliadas", stats["total"]),
        ("Notas 80+", stats["n80"]),
        ("Candidaturas enviadas", stats["enviadas"]),
        ("Respostas de recrutadores", stats["respostas"]),
        ("Entrevistas", stats["entrevistas"]),
    ]
    x0, y0, largura, altura = _area_grafico()
    maximo = max(v for _, v in etapas)
    altura_linha = altura / len(etapas)
    partes = [_svg_cabecalho("Funil — avaliadas até entrevistas")]
    for i, (nome, valor) in enumerate(etapas):
        y = y0 + i * altura_linha + altura_linha * 0.15
        altura_barra = altura_linha * 0.7
        partes.append(
            f"<text x='{x0}' y='{y + altura_barra / 2 + 4:.1f}' {FONTE}>{nome}</text>\n")
        # Rótulo à esquerda ocupa ~190px; barra começa depois.
        x_barra = x0 + 190
        largura_disp = largura - 190
        # Largura mínima para o valor 1 continuar visível; 0 não tem barra.
        largura_barra = max(largura_disp * valor / maximo, 12) if valor else 0
        if valor:
            partes.append(
                f"<rect x='{x_barra}' y='{y:.1f}' width='{largura_barra:.1f}' "
                f"height='{altura_barra:.1f}' fill='{COR_BARRA}'/>\n")
        partes.append(
            f"<text x='{x_barra + largura_barra + 8:.1f}' "
            f"y='{y + altura_barra / 2 + 4:.1f}' {FONTE}>{valor}</text>\n")
    partes.append(_svg_rodape(
        "ledger dados/vagas-avaliadas.md; 1 envio não sustenta taxa"))
    return "".join(partes)


def grafico_linha_temporal(stats):
    """Avaliadas por checagem."""
    checagens = stats["por_checagem"]
    rotulos = [c["rotulo"] for c in checagens]
    valores = [c["total"] for c in checagens]
    x0, y0, largura, altura = _area_grafico()
    maximo = max(valores)
    n = len(rotulos)
    largura_barra = largura / n * 0.5
    partes = [_svg_cabecalho("Avaliadas por checagem")]
    for i in (0, 5, 10, 15):
        y = y0 + altura - altura * i / maximo
        partes.append(
            f"<line x1='{x0}' y1='{y:.1f}' x2='{x0 + largura}' y2='{y:.1f}' "
            f"stroke='{COR_GRADE}' stroke-width='1'/>\n"
            f"<text x='{x0 - 8}' y='{y + 4:.1f}' text-anchor='end' {FONTE}>{i}</text>")
    for i, (rotulo, valor) in enumerate(zip(rotulos, valores)):
        centro = x0 + largura * (i + 0.5) / n
        altura_barra = altura * valor / maximo if maximo else 0
        y_barra = y0 + altura - altura_barra
        partes.append(
            f"<rect x='{centro - largura_barra / 2:.1f}' y='{y_barra:.1f}' "
            f"width='{largura_barra:.1f}' height='{altura_barra:.1f}' fill='{COR_BARRA}'/>\n"
            f"<text x='{centro:.1f}' y='{y_barra - 6:.1f}' text-anchor='middle' {FONTE}>"
            f"{valor}</text>\n"
            f"<text x='{centro:.1f}' y='{y0 + altura + 20}' text-anchor='middle' {FONTE}>"
            f"{rotulo}</text>")
    partes.append(
        f"<line x1='{x0}' y1='{y0 + altura}' x2='{x0 + largura}' "
        f"y2='{y0 + altura}' stroke='{COR_TEXTO}' stroke-width='1'/>")
    partes.append(_svg_rodape(
        f"ledger dados/vagas-avaliadas.md; total {stats['total']} avaliadas "
        f"em {len(stats['por_checagem'])} checagens"))
    return "".join(partes)


def gerar(stats):
    return {
        "distribuicao-notas.svg": grafico_distribuicao(stats),
        "funil.svg": grafico_funil(stats),
        "linha-temporal.svg": grafico_linha_temporal(stats),
    }


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Gera os gráficos SVG da Automação 001 a partir do ledger.")
    parser.add_argument("--check", action="store_true",
                        help="só verifica os valores, sem escrever nada")
    parser.add_argument("--ledger", default=str(LEDGER),
                        help="caminho do ledger (padrão: dados/vagas-avaliadas.md)")
    args = parser.parse_args(argv)

    texto_ledger = Path(args.ledger).read_text(encoding="utf-8")
    checagens, pre = parse_ledger(args.ledger)
    erros, stats = verificar(checagens, pre, texto_ledger)
    if erros:
        print("DIVERGÊNCIA — números do ledger não conferem; nada foi escrito:")
        for erro in erros:
            print(f"  - {erro}")
        return 1

    graficos = gerar(stats)
    print(f"Distribuição: {stats['distribuicao']}")
    print(f"Funil: {stats['total']} avaliadas -> {stats['n80']} nota(s) 80+ "
          f"-> {stats['enviadas']} enviada(s) -> {stats['respostas']} "
          f"resposta(s) -> {stats['entrevistas']} entrevista(s)")
    print("Por checagem: " + ", ".join(
        f"{c['rotulo']}: {c['total']}" for c in stats["por_checagem"]))
    if args.check:
        print("Modo --check: nada foi escrito.")
        return 0
    IMAGENS.mkdir(parents=True, exist_ok=True)
    for nome, conteudo in graficos.items():
        caminho = IMAGENS / nome
        caminho.write_text(conteudo, encoding="utf-8")
        print(f"Escrito: {caminho} ({len(conteudo)} caracteres)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
