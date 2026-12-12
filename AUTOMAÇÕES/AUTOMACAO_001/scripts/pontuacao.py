#!/usr/bin/env python3
"""Automação 001 — Pontuação, classificação e dedup de vagas.

Somente biblioteca padrão do Python 3.12 (argparse, re, sys, pathlib).

Fonte de dados: dados/vagas-avaliadas.md (ledger de dedup).
Critérios (ver FUNCIONAMENTO.md):
  função 0-30, experiência 0-20, local 0-15, salário 0-15,
  formação 0-10, risco 0-10 (subpontuação registrada no ledger).
Corte de candidatura: 80+.

Uso:
  python3 scripts/pontuacao.py --check   # verifica o ledger, sem escrever
  python3 scripts/pontuacao.py           # imprime o resumo do ledger
"""

import argparse
import re
import sys
from pathlib import Path

# Tetos por componente, conforme FUNCIONAMENTO.md e config.yaml.
TETOS = {
    "funcao": 30,
    "experiencia": 20,
    "local": 15,
    "salario": 15,
    "formacao": 10,
    "risco": 10,
}

CORTE_CANDIDATURA = 80
FAIXA_REGISTRAR = 70

# Valores esperados do ledger sincronizado até a checagem de
# 2026-12-12 08h32 (32 checagens, de 04/12 20h32 a 12/12 08h32;
# + 3 pré-monitoramento; contagens só das checagens,
# pré-monitoramento separado em "pre_monitoramento").
# Histórico: o snapshot anterior era o da consolidação de
# 2026-12-09 20h04 (21 checagens, 122 nas checagens), congelado
# durante a validação. A revisão de 12/12/2026 aprovou o fim do
# baseline congelado e liberou o sync do ledger; este ESPERADO é a
# consequência desse sync, derivado executando este script sobre o
# ledger sincronizado e conferido contra os totais registrados no
# próprio ledger (190 pontuadas = 187 nas checagens + 3 pré;
# 80+ = 2; 70-79 = 19 nas checagens + 1 pré = 20; descartadas =
# 166 + 2 pré = 168; candidaturas = 4).
# Correção de causa raiz em 2026-12-08: o split de células da tabela
# passou a respeitar o escape "\|" do markdown (linha Smart Fit,
# jk aefa091dd6cf1f15, cujo título contém "|"), que antes quebrava
# o parse e derrubava a nota dessa linha.
# Candidaturas (4): SILIMED (05/12, fora das checagens), AGR RH
# (08/12, na checagem das 14h32), Caderno Nacional (11/12 15:19,
# célula "Candidatada em ...") e FLEXPOLI Mecânico (11/12 15:26,
# vaga pré-monitoramento, registrada em prosa no ledger).
# Respostas (2): mensagens da AGR RH registradas nas consolidações
# do ledger — 09/12 15:03:55 e 10/12 09:01:11. Os e-mails são só
# notificações do Indeed; conteúdo, etapa e a entrevista de 10/12
# (informada por Gabriel, sem convite no Gmail) NÃO são verificáveis
# pelo script — ver aviso em verificar().
ESPERADO = {
    "total_checagens": 187,
    "por_checagem": [9, 5, 12, 17, 1, 2, 3, 3, 0, 0, 1, 0, 9, 5, 7, 5, 1, 30,
                     3, 3, 6, 9, 10, 3, 8, 12, 10, 0, 5, 5, 2, 1],
    "notas_80_mais": 2,
    "notas_70_79": 19,
    "descartadas": 166,
    "enviadas": 4,
    "respostas": 2,
    "pre_monitoramento": 3,
    "distribuicao": {"80-89": 2, "70-79": 19, "60-69": 47,
                     "50-59": 75, "40-49": 30, "30-39": 13, "20-29": 1},
    "sem_jk_checagem_3": 5,
}

LEDGER = Path(__file__).resolve().parent.parent / "dados" / "vagas-avaliadas.md"

# Nota com componentes, ex.: "83 (27/17/10/11/9/9)".
_RE_NOTA = re.compile(
    r"(\d+)\s*\((\d+)/(\d+)/(\d+)/(\d+)/(\d+)/(\d+)\)")
# Nota preliminar sem componentes, ex.: "74 (preliminar, ...)" ou "~55 (...)".
_RE_NOTA_SIMPLES = re.compile(r"~?(\d+)")


def pontuar(funcao, experiencia, local, salario, formacao, risco):
    """Soma os 6 componentes, validando cada um contra seu teto.

    Retorna a nota final (0-100). Levanta ValueError se algum
    componente estiver fora do intervalo permitido.
    """
    valores = {
        "funcao": funcao,
        "experiencia": experiencia,
        "local": local,
        "salario": salario,
        "formacao": formacao,
        "risco": risco,
    }
    for nome, valor in valores.items():
        teto = TETOS[nome]
        if not isinstance(valor, int) or not 0 <= valor <= teto:
            raise ValueError(
                f"componente {nome}={valor!r} fora do intervalo 0-{teto}")
    return sum(valores.values())


def classificar(nota):
    """Classificação pelo corte: 80+ candidatar, 70-79 registrar,
    abaixo de 70 descartada."""
    if nota >= CORTE_CANDIDATURA:
        return "candidatar"
    if nota >= FAIXA_REGISTRAR:
        return "registrar"
    return "descartada"


def _normalizar(texto):
    return re.sub(r"\s+", " ", texto.strip().lower())


def empresa_curta(empresa):
    """Abreviação usada no dashboard: 'Jobbol (IB NDT Engenharia ...)'
    -> 'IB NDT'; 'SILIMED - INDUSTRIA DE IMPLANTES LTDA' -> 'SILIMED';
    'Consultoria de RH (empresa não nomeada)' -> 'Consultoria de RH'."""
    m = re.search(r"\(([^)]+)\)", empresa)
    if m:
        dentro = m.group(1)
        if "empresa não nomeada" in dentro:
            return empresa.split("(")[0].strip()
        return " ".join(dentro.split()[:2])
    if " - " in empresa:
        return empresa.split(" - ")[0].strip()
    return empresa


def vaga_curta(vaga):
    """'SOLDADOR - Santa Cruz (IB NDT)' -> 'SOLDADOR'."""
    return re.sub(r"\s*-\s*Santa Cruz \(IB NDT\)$", "", vaga)


def local_curto(local):
    """'Santa Cruz, Rio de Janeiro, RJ' -> 'Santa Cruz, RJ'."""
    return local.replace(", Rio de Janeiro, RJ", ", RJ")


def chave_dedup(linha):
    """Chave de dedup: jk do Indeed quando capturado; senão o fallback
    título + empresa + local normalizados."""
    jk = linha["jk"]
    if jk and jk != "sem jk capturado":
        return ("jk", jk)
    return ("fallback", _normalizar(
        f"{linha['vaga']} | {linha['empresa']} | {linha['local']}"))


def parse_ledger(caminho=LEDGER):
    """Lê o ledger e devolve (checagens, pre_monitoramento).

    checagens: lista de dicts {"rotulo": "2026-12-04 20:32", "linhas": [...]}.
    Cada linha: jk, vaga, empresa, local, salario, nota, componentes
    (tupla de 6 ints ou None), classificacao, cv, candidatura.
    """
    texto = Path(caminho).read_text(encoding="utf-8")
    checagens = []
    pre = []
    secao_atual = None  # ("checagem", rotulo) ou ("pre", None)

    for linha in texto.splitlines():
        titulo = re.match(r"##\s+(.*)", linha)
        if titulo:
            cab = titulo.group(1).strip()
            m = re.match(r"Checagem\s+(\d{4}-\d{2}-\d{2}\s+\d{2}:\d{2})", cab)
            if m:
                secao_atual = ("checagem", m.group(1))
                checagens.append({"rotulo": m.group(1).replace(":", "h"),
                                  "linhas": [], "candidaturas_feitas": None})
            elif cab.startswith("Avaliadas antes desta checagem"):
                secao_atual = ("pre", None)
            else:
                secao_atual = None
            continue
        if secao_atual is None:
            continue
        # "Candidaturas feitas em 2026-12-04: 0" — enviadas DURANTE a
        # checagem (a SILIMED foi enviada fora das checagens, pelo
        # navegador, e por isso conta 0 aqui e 1 no total de envios).
        # A partir de 11/12 20h32 o ledger usa o formato equivalente
        # "Candidaturas nesta checagem: 0 (total 4 — ...)".
        if secao_atual[0] == "checagem":
            m_feitas = re.match(
                r"Candidaturas (?:feitas em \d{4}-\d{2}-\d{2}|nesta checagem)"
                r": (\d+)", linha.strip())
            if m_feitas:
                checagens[-1]["candidaturas_feitas"] = int(m_feitas.group(1))
        if not linha.startswith("|"):
            continue
        celulas = [c.strip().replace("\\|", "|")
                   for c in re.split(r"(?<!\\)\|",
                                     linha.strip().strip("|"))]
        if len(celulas) < 7:
            continue
        if celulas[0].lower() == "jk" or set(celulas[0]) <= {"-", " "}:
            continue
        jk, vaga, empresa, local, salario = celulas[0:5]
        nota_txt = celulas[5]
        if len(celulas) >= 9:
            classificacao, cv, candidatura = celulas[6:9]
        else:
            # Tabela do pré-monitoramento: só 7 colunas (sem CV/Candidatura).
            classificacao = celulas[6]
            cv, candidatura = "—", "Não candidatada"
        m = _RE_NOTA.search(nota_txt)
        if m:
            nota = int(m.group(1))
            componentes = tuple(int(g) for g in m.groups()[1:])
        else:
            m2 = _RE_NOTA_SIMPLES.search(nota_txt)
            nota = int(m2.group(1)) if m2 else None
            componentes = None
        registro = {
            "jk": jk,
            "vaga": vaga,
            "empresa": empresa,
            "local": local,
            "salario": salario,
            "nota": nota,
            "componentes": componentes,
            "classificacao": classificacao,
            "cv": cv,
            "candidatura": candidatura,
        }
        if secao_atual[0] == "checagem":
            checagens[-1]["linhas"].append(registro)
        else:
            pre.append(registro)
    return checagens, pre


def faixa(nota):
    """Faixa de nota para a distribuição, ex. 83 -> '80-89'.

    A faixa do topo é '90-100': a nota máxima (100) pertence à própria
    faixa, e não a um rótulo '90-99' que a excluiria.
    """
    if nota >= 90:
        return "90-100"
    base = nota // 10 * 10
    return f"{base}-{base + 9}"


def estatisticas(checagens, pre):
    """Calcula os números do dashboard a partir das linhas parseadas."""
    todas = [l for c in checagens for l in c["linhas"]]
    dist = {f: 0 for f in
            ["80-89", "70-79", "60-69", "50-59", "40-49", "30-39",
             "20-29"]}
    for linha in todas:
        dist[faixa(linha["nota"])] += 1
    por_checagem = []
    for c in checagens:
        linhas = c["linhas"]
        por_checagem.append({
            "rotulo": c["rotulo"],
            "total": len(linhas),
            "n80": sum(1 for l in linhas if l["nota"] >= 80),
            "n70": sum(1 for l in linhas if 70 <= l["nota"] < 80),
            "descartadas": sum(1 for l in linhas if l["nota"] < 70),
            "enviadas": c.get("candidaturas_feitas", 0) or 0,
            "vagas_80": [l for l in linhas if l["nota"] >= 80],
        })
    # Respostas/entrevistas são preenchidas em verificar(), a partir
    # dos registros em prosa do ledger (consolidações).
    # Agrupamentos da seção 5 do dashboard (contagens, não taxas).
    cv_n = {"A": 0, "B": 0, "C": 0, "D": 0, "sem": 0}
    cv_80 = {"A": 0, "B": 0, "C": 0, "D": 0, "sem": 0}
    for linha in todas:
        chave = linha["cv"] if linha["cv"] in ("A", "B", "C", "D") else "sem"
        cv_n[chave] += 1
        if linha["nota"] >= 80:
            cv_80[chave] += 1
    reg_n = {"Santa Cruz": 0, "Vigário Geral": 0, "Madureira": 0,
             "Cordovil": 0, "demais": 0}
    reg_80 = dict.fromkeys(reg_n, 0)
    for linha in todas:
        reg = "demais"
        for nome in ("Santa Cruz", "Vigário Geral", "Madureira", "Cordovil"):
            if nome in linha["local"]:
                reg = nome
                break
        reg_n[reg] += 1
        if linha["nota"] >= 80:
            reg_80[reg] += 1
    sal_n = {"nao_informado": 0, "entrevista": 0, "informado": 0, "piso": 0}
    sal_80_informado = 0
    for linha in todas:
        s = _normalizar(linha["salario"])
        if s == "não informado":
            sal_n["nao_informado"] += 1
        elif s in ("informado na entrevista", "a combinar"):
            sal_n["entrevista"] += 1
        else:
            sal_n["informado"] += 1
            if linha["salario"].strip() == "R$ 1.621":
                sal_n["piso"] += 1
            if linha["nota"] >= 80:
                sal_80_informado += 1
    return {
        "total": len(todas),
        "total_ledger": len(todas) + len(pre),
        "por_checagem": por_checagem,
        "n80": sum(1 for l in todas if l["nota"] >= 80),
        "n70": sum(1 for l in todas if 70 <= l["nota"] < 80),
        "descartadas": sum(1 for l in todas if l["nota"] < 70),
        # Marcadores de envio na coluna Candidatura: "ENVIADA em ..."
        # (SILIMED, AGR RH) e "Candidatada em ..." (Caderno Nacional).
        # A candidatura FLEXPOLI (vaga pré-monitoramento, sem coluna
        # Candidatura) está só em prosa e é somada em verificar().
        "enviadas": sum(1 for l in todas
                        if "ENVIADA" in l["candidatura"]
                        or "Candidatada em" in l["candidatura"]),
        "respostas": 0,
        "entrevistas": 0,
        "distribuicao": dist,
        "pre_monitoramento": len(pre),
        "linhas_70_79": [l for l in todas if 70 <= l["nota"] < 80],
        "linhas_80": [l for l in todas if l["nota"] >= 80],
        "cv_n": cv_n,
        "cv_80": cv_80,
        "reg_n": reg_n,
        "reg_80": reg_80,
        "sal_n": sal_n,
        "sal_80_informado": sal_80_informado,
        "todas": todas,
        "pre": pre,
    }


def verificar_dedup(checagens):
    """Dedup por jk (fallback título+empresa+local) e detecção do par
    duplicado conhecido (El Misti / V&D: mesmo anúncio, jk diferente).

    Retorna dict com chaves únicas, linhas sem jk e pares duplicados
    prováveis (mesma vaga, local, salário, nota e componentes, jk
    diferente). A unicidade NÃO é verificável enquanto houver linhas
    sem jk — ver D3 em ANALISE/QUALIDADE_DOS_DADOS.md.
    """
    todas = [l for c in checagens for l in c["linhas"]]
    chaves = {}
    sem_jk = 0
    for linha in todas:
        if linha["jk"] == "sem jk capturado":
            sem_jk += 1
        chaves.setdefault(chave_dedup(linha), []).append(linha)
    duplicadas_por_chave = {k: v for k, v in chaves.items() if len(v) > 1}
    # Pares com conteúdo idêntico mas jk diferente (anúncio republicado
    # por outra empresa com a descrição idêntica).
    por_conteudo = {}
    for linha in todas:
        if linha["componentes"] is None:
            continue
        chave = (_normalizar(linha["vaga"]), _normalizar(linha["local"]),
                 _normalizar(linha["salario"]), linha["nota"],
                 linha["componentes"])
        por_conteudo.setdefault(chave, []).append(linha)
    pares_conteudo = [v for v in por_conteudo.values()
                      if len(v) > 1
                      and len({l["jk"] for l in v}) > 1]
    return {
        "linhas": len(todas),
        "chaves_unicas": len(chaves),
        "sem_jk": sem_jk,
        "duplicadas_por_chave": duplicadas_por_chave,
        "pares_conteudo_identico": pares_conteudo,
    }


def verificar(checagens, pre, texto_ledger):
    """Verifica o ledger contra os valores esperados. Retorna a lista
    de divergências (vazia = tudo certo)."""
    erros = []
    stats = estatisticas(checagens, pre)

    def confere(nome, obtido, esperado):
        if obtido != esperado:
            erros.append(f"{nome}: obtido {obtido!r}, esperado {esperado!r}")

    confere("total nas checagens", stats["total"],
            ESPERADO["total_checagens"])
    confere("linhas por checagem",
            [c["total"] for c in stats["por_checagem"]],
            ESPERADO["por_checagem"])
    confere("notas 80+", stats["n80"], ESPERADO["notas_80_mais"])
    confere("notas 70-79", stats["n70"], ESPERADO["notas_70_79"])
    confere("descartadas", stats["descartadas"], ESPERADO["descartadas"])
    # Enviadas: marcadores nas tabelas (estatisticas) + candidaturas
    # registradas só em prosa fora de tabela (FLEXPOLI, vaga
    # pré-monitoramento sem coluna Candidatura: "Candidatura enviada
    # pelo Indeed ...", 11/12 15:26). Linhas de tabela ficam fora
    # para não contar a confirmação citada dentro da célula SILIMED.
    enviadas_prosa = sum(
        1 for linha in texto_ledger.splitlines()
        if not linha.startswith("|")
        and re.search(r"(?<![\w])Candidatura enviada\b", linha))
    stats["enviadas"] += enviadas_prosa
    confere("enviadas", stats["enviadas"], ESPERADO["enviadas"])
    confere("pré-monitoramento", stats["pre_monitoramento"],
            ESPERADO["pre_monitoramento"])
    # Cada checagem registra as candidaturas feitas nela
    # ("Candidaturas feitas em ...: N" ou, desde 11/12 20h32,
    # "Candidaturas nesta checagem: N").
    for c in checagens:
        if c.get("candidaturas_feitas") is None:
            erros.append(f"checagem {c['rotulo']}: linha de candidaturas "
                         f"da checagem não encontrada no ledger")
    confere("distribuição", stats["distribuicao"],
            ESPERADO["distribuicao"])
    # Soma dos componentes tem que bater com a nota registrada.
    for c in checagens:
        for linha in c["linhas"]:
            if linha["componentes"] is not None:
                soma = pontuar(*linha["componentes"])
                if soma != linha["nota"]:
                    erros.append(
                        f"soma dos componentes != nota em "
                        f"{linha['vaga']} ({linha['empresa']}): "
                        f"{soma} != {linha['nota']}")
                # Classificação do ledger tem que bater com o corte.
                esperado_cls = classificar(linha["nota"])
                if esperado_cls == "candidatar" and "80+" not in linha["classificacao"]:
                    erros.append(f"classificação incoerente: {linha['vaga']}")
                if esperado_cls == "registrar" and "70-79" not in linha["classificacao"]:
                    erros.append(f"classificação incoerente: {linha['vaga']}")
                if esperado_cls == "descartada" and "Descartada" not in linha["classificacao"]:
                    erros.append(f"classificação incoerente: {linha['vaga']}")
    # Respostas: cada checagem declara o estado das respostas, mas
    # nem sempre na forma padrão "Respostas de recrutadores:
    # nenhuma" (28 das 32). As demais formas registradas são
    # "Respostas de recrutadores: 1 nova" (10/12 14h32),
    # "Respostas de recrutadores: AGR RH respondeu" (09/12 20h32) e
    # "nenhuma resposta de recrutador" em prosa (12/12 02h32 e
    # 08h32). Checagem sem nenhuma declaração reconhecida é
    # divergência; a quebra por forma é aviso declarado, porque a
    # contagem de respostas em si vem das consolidações (abaixo),
    # não dessas menções.
    formas = {"nenhuma (padrão)": 0, "nova/respondeu": 0,
              "nenhuma (prosa)": 0}
    secoes = re.split(r"^## Checagem ", texto_ledger, flags=re.M)[1:]
    for secao in secoes:
        rotulo = secao.splitlines()[0][:16].replace(":", "h")
        # Corta na próxima seção "## " (consolidação) e normaliza
        # espaços: nas checagens de 12/12 a frase quebra em duas
        # linhas ("nenhuma resposta\nde recrutador").
        secao = _normalizar(re.split(r"^## ", secao, flags=re.M)[0])
        if "respostas de recrutadores: nenhuma" in secao:
            formas["nenhuma (padrão)"] += 1
        elif re.search(r"respostas de recrutadores: (\d+ nova|[^.]*respondeu)",
                       secao):
            formas["nova/respondeu"] += 1
        elif "nenhuma resposta de recrutador" in secao:
            formas["nenhuma (prosa)"] += 1
        else:
            erros.append(f"checagem {rotulo}: declaração de respostas "
                         f"de recrutadores não encontrada no ledger")
    print(f"AVISO respostas: declarações por checagem = {formas} "
          f"({sum(formas.values())} de {len(checagens)} checagens); "
          f"conteúdo/etapa das mensagens NÃO verificáveis pelo "
          f"script (e-mails são só notificações do Indeed).")
    # Respostas contadas: mensagens de recrutador registradas nas
    # consolidações, identificadas pelo carimbo de data/hora nas
    # linhas "Resposta(s) de recrutador:" — carimbos distintos, para
    # a mesma mensagem citada em duas consolidações contar uma vez
    # (AGR RH: 2026-12-09 15:03:55 e 2026-12-10 09:01:11).
    carimbos = set()
    for linha in texto_ledger.splitlines():
        if re.search(r"Respostas? de recrutador:", linha):
            carimbos.update(re.findall(
                r"\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}", linha))
    confere("respostas", len(carimbos), ESPERADO["respostas"])
    stats["respostas"] = len(carimbos)
    # Dedup: 5 linhas sem jk na checagem de 05/12 08h32
    # (2 jks capturados depois, em 05/12 20h32).
    dedup = verificar_dedup(checagens)
    sem_jk_c3 = sum(1 for l in checagens[2]["linhas"]
                    if l["jk"] == "sem jk capturado") if len(checagens) >= 3 else 0
    confere("linhas sem jk na checagem 3", sem_jk_c3,
            ESPERADO["sem_jk_checagem_3"])
    if dedup["pares_conteudo_identico"]:
        nomes = [" / ".join(sorted({l["empresa"] for l in par}))
                 for par in dedup["pares_conteudo_identico"]]
        print(f"AVISO dedup: par(es) com conteúdo idêntico e jk "
              f"diferente (duplicata contada 2 vezes): {nomes}")
    if dedup["sem_jk"]:
        print(f"AVISO dedup: {dedup['sem_jk']} linha(s) sem jk — "
              f"unicidade NÃO VERIFICÁVEL (D3).")
    return erros, stats


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Pontuação e verificação do ledger da Automação 001.")
    parser.add_argument("--check", action="store_true",
                        help="só verifica o ledger, sem escrever nada")
    parser.add_argument("--ledger", default=str(LEDGER),
                        help="caminho do ledger (padrão: dados/vagas-avaliadas.md)")
    args = parser.parse_args(argv)

    texto = Path(args.ledger).read_text(encoding="utf-8")
    checagens, pre = parse_ledger(args.ledger)
    erros, stats = verificar(checagens, pre, texto)

    print(f"Ledger: {args.ledger}")
    print(f"Checagens: {len(checagens)} "
          f"({', '.join(str(c['total']) for c in stats['por_checagem'])})")
    print(f"Total nas checagens: {stats['total']}")
    print(f"Pré-monitoramento: {stats['pre_monitoramento']} linhas")
    print(f"Notas 80+: {stats['n80']} | 70-79: {stats['n70']} | "
          f"descartadas: {stats['descartadas']}")
    print(f"Enviadas: {stats['enviadas']} | Respostas: "
          f"{stats['respostas']} | Entrevistas: {stats['entrevistas']}")
    print("Distribuição: " + ", ".join(
        f"{k}:{v}" for k, v in stats["distribuicao"].items()))
    if erros:
        print("DIVERGÊNCIAS:")
        for erro in erros:
            print(f"  - {erro}")
        return 1
    print("OK: ledger confere com os valores esperados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
