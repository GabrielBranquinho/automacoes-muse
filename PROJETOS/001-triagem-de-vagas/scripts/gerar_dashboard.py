#!/usr/bin/env python3
"""Gera um dashboard Markdown agregado a partir do registro de vagas.

O que é: transforma a tabela do registro em contagens com denominador
explícito (total, faixas, distribuição de dez em dez), para você enxergar o
funil sem reler linha a linha. Só entram números agregados: nenhuma empresa,
vaga ou local é copiado para o dashboard.

Como usar (biblioteca padrão do Python 3.12):
    python3 scripts/gerar_dashboard.py --check     # confere e imprime, sem escrever
    python3 scripts/gerar_dashboard.py --saida <seu-dashboard.md>

Limite: dashboard derivado nunca se corrige na mão. Se o número parecer
errado, o defeito está no registro ou no critério; corrija a fonte e gere
de novo, senão a próxima geração desfaz o conserto e ninguém sabe qual vale.
"""

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pontuacao import LEDGER_PADRAO, carregar_config, estatisticas, parse_ledger, verificar


def renderizar(stats, config):
    total = stats["total"]
    def pct(parte):
        return f"{(100 * parte / total):.1f}%" if total else "sem denominador"
    linhas = [
        "# Dashboard da triagem (agregado)",
        "",
        f"Denominador: {total} vaga(s) no registro conferido.",
        "",
        "| Etapa | Contagem | % do total |",
        "|---|---:|---:|",
        f"| Candidatar (nota >= {config['corte_candidatura']}) | {stats['candidatar']} | {pct(stats['candidatar'])} |",
        f"| Registrar ({config['faixa_registrar']}-{config['corte_candidatura'] - 1}) | {stats['registrar']} | {pct(stats['registrar'])} |",
        f"| Descartadas (< {config['faixa_registrar']}) | {stats['descartada']} | {pct(stats['descartada'])} |",
        f"| Total | {total} | 100.0% |" if total else "| Total | 0 | sem denominador |",
        "",
        "## Distribuição das notas",
        "",
        "| Faixa | Vagas |",
        "|---|---:|",
    ]
    for faixa_nome in sorted(stats["distribuicao"], reverse=True):
        linhas.append(f"| {faixa_nome} | {stats['distribuicao'][faixa_nome]} |")
    linhas += ["", "Gerado por `scripts/gerar_dashboard.py` a partir do registro; "
                   "não editar à mão.", ""]
    return "\n".join(linhas)


def main(argv=None):
    parser = argparse.ArgumentParser(description="Gera dashboard agregado do registro de vagas.")
    parser.add_argument("--check", action="store_true", help="conferir e imprimir, sem escrever")
    parser.add_argument("--ledger", default=str(LEDGER_PADRAO))
    parser.add_argument("--config", default=None)
    parser.add_argument("--saida", default=None, help="arquivo Markdown de saída")
    args = parser.parse_args(argv)
    config = carregar_config(args.config)
    linhas = parse_ledger(args.ledger)
    problemas = verificar(linhas, config)
    if problemas:
        print(f"Registro com {len(problemas)} problema(s); dashboard não gerado:")
        for problema in problemas:
            print(f"  - {problema}")
        return 1
    texto = renderizar(estatisticas(linhas, config), config)
    if args.check or not args.saida:
        print(texto)
        print("OK: dashboard recalculado do registro; nada escrito.")
        return 0
    Path(args.saida).write_text(texto, encoding="utf-8")
    print(f"Dashboard escrito em {args.saida}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
