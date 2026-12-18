#!/usr/bin/env python3
"""Pontuação, classificação e deduplicação de vagas registradas.

O que é, em linguagem simples: depois que você leu um anúncio inteiro e
registrou a vaga numa tabela, este script confere a conta da nota, diz em
que faixa ela cai e aponta registro duplicado. Ele não busca vaga, não lê
portal e não envia candidatura.

Como usar (somente biblioteca padrão do Python 3.12):
    python3 scripts/pontuacao.py --check
    python3 scripts/pontuacao.py --ledger <seu-registro.md> --config <sua-config.json>

Sem --ledger, usa o exemplo fictício em ../dados-exemplo/vagas-exemplo.md.
Sem --config, usa os padrões de config-exemplo.json ao lado deste script.
O modo --check só lê e confere; nada é escrito.

Formato de cada linha do registro (tabela Markdown):
    | id | empresa | vaga | local | nota | componentes | decisao |
    | V-001 | Empresa Exemplo | Analista Exemplo | Cidade Exemplo | 83 | 27/17/10/11/9/9 | candidatar |

Os seis componentes são, nesta ordem: função, experiência, local, salário,
formação e risco. A soma deles precisa bater com a nota registrada.

Limites honestos: nota mede encaixe com o critério que você configurou, não
probabilidade de contratação. Deduplicação por empresa+vaga+local normalizados
não prova unicidade quando o anúncio não traz identificador estável: duas
vagas diferentes com o mesmo título na mesma empresa e cidade colidem, e o
script aponta a colisão para você decidir, sem apagar nada sozinho.
"""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

AQUI = Path(__file__).resolve().parent
LEDGER_PADRAO = AQUI.parent / "dados-exemplo" / "vagas-exemplo.md"
CONFIG_PADRAO = AQUI / "config-exemplo.json"
COMPONENTES = ("funcao", "experiencia", "local", "salario", "formacao", "risco")


def carregar_config(caminho=None):
    """Lê a configuração JSON; sem caminho, usa o exemplo versionado."""
    caminho = Path(caminho) if caminho else CONFIG_PADRAO
    config = json.loads(caminho.read_text(encoding="utf-8"))
    tetos = config["tetos"]
    if set(tetos) != set(COMPONENTES):
        raise ValueError("config: 'tetos' precisa ter exatamente os 6 componentes")
    if sum(tetos.values()) != 100:
        raise ValueError("config: a soma dos tetos precisa ser 100")
    if not 0 <= config["faixa_registrar"] <= config["corte_candidatura"] <= 100:
        raise ValueError("config: faixa_registrar <= corte_candidatura, entre 0 e 100")
    return config


def pontuar(componentes, config):
    """Soma os 6 componentes validando cada um contra o teto configurado."""
    if len(componentes) != len(COMPONENTES):
        raise ValueError(f"esperados {len(COMPONENTES)} componentes, vieram {len(componentes)}")
    for nome, valor in zip(COMPONENTES, componentes):
        teto = config["tetos"][nome]
        if not isinstance(valor, int) or not 0 <= valor <= teto:
            raise ValueError(f"componente {nome}={valor!r} fora do intervalo 0-{teto}")
    return sum(componentes)


def classificar(nota, config):
    """Faixa da nota: candidatar, registrar ou descartada, pelos cortes da config."""
    if nota >= config["corte_candidatura"]:
        return "candidatar"
    if nota >= config["faixa_registrar"]:
        return "registrar"
    return "descartada"


def faixa(nota):
    """Faixa de dez em dez para distribuição (80-89, 70-79, ...)."""
    if nota >= 100:
        return "100"
    base = (nota // 10) * 10
    return f"{base}-{base + 9}"


def _normalizar(texto):
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9]+", " ", sem_acento.lower()).strip()


def chave_dedup(linha):
    """Chave de deduplicação: empresa + vaga + local, normalizados."""
    return "|".join(_normalizar(linha[campo]) for campo in ("empresa", "vaga", "local"))


def parse_ledger(caminho):
    """Lê as linhas da tabela do registro; ignora cabeçalho e separador."""
    linhas = []
    for numero, bruta in enumerate(Path(caminho).read_text(encoding="utf-8").splitlines(), 1):
        bruta = bruta.strip()
        if not bruta.startswith("|"):
            continue
        celulas = [c.strip() for c in bruta.strip("|").split("|")]
        if len(celulas) != 7 or celulas[0] in ("id", "---") or set(celulas[0]) <= {"-", ":"}:
            continue
        ident, empresa, vaga, local, nota, componentes, decisao = celulas
        try:
            nota_int = int(nota)
            comps = [int(parte) for parte in componentes.split("/")]
        except ValueError:
            raise ValueError(f"linha {numero}: nota/componentes não numéricos: {bruta!r}")
        linhas.append({"id": ident, "empresa": empresa, "vaga": vaga, "local": local,
                       "nota": nota_int, "componentes": comps, "decisao": decisao,
                       "linha": numero})
    return linhas


def estatisticas(linhas, config):
    """Contagens agregadas com denominador explícito (total de linhas)."""
    stats = {"total": len(linhas), "candidatar": 0, "registrar": 0, "descartada": 0,
             "distribuicao": {}}
    for linha in linhas:
        stats[classificar(linha["nota"], config)] += 1
        f = faixa(linha["nota"])
        stats["distribuicao"][f] = stats["distribuicao"].get(f, 0) + 1
    return stats


def verificar(linhas, config):
    """Devolve a lista de problemas; vazia significa registro conferido."""
    problemas = []
    ids_vistos = {}
    chaves_vistas = {}
    for linha in linhas:
        try:
            soma = pontuar(linha["componentes"], config)
        except ValueError as erro:
            problemas.append(f"{linha['id']} (linha {linha['linha']}): {erro}")
            continue
        if soma != linha["nota"]:
            problemas.append(
                f"{linha['id']} (linha {linha['linha']}): componentes somam {soma}, "
                f"nota registrada é {linha['nota']}")
        if linha["id"] in ids_vistos:
            problemas.append(f"id duplicado {linha['id']}: linhas "
                             f"{ids_vistos[linha['id']]} e {linha['linha']}")
        ids_vistos[linha["id"]] = linha["linha"]
        chave = chave_dedup(linha)
        if chave in chaves_vistas:
            problemas.append(f"possível duplicata de {chaves_vistas[chave]}: "
                             f"{linha['id']} tem a mesma empresa+vaga+local normalizados")
        chaves_vistas[chave] = linha["id"]
    stats = estatisticas(linhas, config)
    soma_faixas = stats["candidatar"] + stats["registrar"] + stats["descartada"]
    if soma_faixas != stats["total"]:
        problemas.append(f"conta não fecha: faixas somam {soma_faixas}, total é {stats['total']}")
    return problemas


def main(argv=None):
    parser = argparse.ArgumentParser(description="Confere pontuação e dedup do registro de vagas.")
    parser.add_argument("--check", action="store_true",
                        help="só conferir, sem escrever nada (comportamento padrão)")
    parser.add_argument("--ledger", default=str(LEDGER_PADRAO),
                        help="registro em tabela Markdown (padrão: exemplo fictício)")
    parser.add_argument("--config", default=None,
                        help="configuração JSON (padrão: config-exemplo.json)")
    args = parser.parse_args(argv)
    config = carregar_config(args.config)
    linhas = parse_ledger(args.ledger)
    problemas = verificar(linhas, config)
    stats = estatisticas(linhas, config)
    print(f"Vagas no registro: {stats['total']}")
    print(f"Candidatar (>={config['corte_candidatura']}): {stats['candidatar']}")
    print(f"Registrar ({config['faixa_registrar']}-{config['corte_candidatura'] - 1}): {stats['registrar']}")
    print(f"Descartadas (<{config['faixa_registrar']}): {stats['descartada']}")
    if problemas:
        print(f"\n{len(problemas)} problema(s):")
        for problema in problemas:
            print(f"  - {problema}")
        return 1
    print("OK: soma dos componentes, ids e dedup conferidos; conta das faixas fecha.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
