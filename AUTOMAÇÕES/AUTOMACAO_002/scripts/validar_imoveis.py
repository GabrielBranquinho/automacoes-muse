#!/usr/bin/env python3
"""Validar dados/imoveis.md da Automação 002.

Somente biblioteca padrão do Python 3.12. Lê dados/imoveis.md, conta os
achados por categoria, verifica que todo achado tem preço e link (ou a
marcação "não informado"), verifica que nenhum valor bloqueado aparece e
imprime os totais. Sai com código 0 se tudo confere, 1 se houver qualquer
divergência.

Uso, a partir de AUTOMAÇÕES/AUTOMACAO_002/:
    python3 scripts/validar_imoveis.py
    python3 scripts/validar_imoveis.py --check   # mesmo comportamento; não escreve nada
"""

import argparse
import re
import sys
from pathlib import Path

# Contagens esperadas da pesquisa inicial de 05/12/2026.
ESPERADO = {
    "ALUGUEL": 8,
    "APTO": 35,
    "CASA": 46,
    "TERRENO": 20,
}

# Valores que nunca podem aparecer nos arquivos do repositório.
BLOQUEADOS = [
    "Angelo",
    "Branquinho",
    "CPF",
    "data de nascimento",
]

# Padrões de telefone e CPF (formato brasileiro).
PADROES_BLOQUEADOS = [
    re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b"),  # CPF (formato com pontos e hífen)
    re.compile(r"\(?\d{2}\)?\s?9\d{4}[- ]?\d{4}\b"),  # celular (21) 9XXXX-XXXX
]

# Uma linha de achado começa com "- [PREFIXO-NN]".
RE_ACHADO = re.compile(r"^-\s*\[(ALUGUEL|APTO|CASA|TERRENO)-(\d+)\]\s*(.*)$")


def validar(caminho: Path) -> int:
    texto = caminho.read_text(encoding="utf-8")
    linhas = texto.splitlines()

    erros = []
    contagens = {prefixo: 0 for prefixo in ESPERADO}
    vistos = {prefixo: set() for prefixo in ESPERADO}

    for numero, linha in enumerate(linhas, start=1):
        m = RE_ACHADO.match(linha)
        if not m:
            continue
        prefixo, indice, resto = m.group(1), m.group(2), m.group(3)
        contagens[prefixo] += 1

        if indice in vistos[prefixo]:
            erros.append(f"linha {numero}: índice duplicado [{prefixo}-{indice}]")
        vistos[prefixo].add(indice)

        # Preço: aluguel usa "Aluguel:"; compra usa "Preço:".
        if "Aluguel:" not in resto and "Preço:" not in resto:
            erros.append(f"linha {numero}: [{prefixo}-{indice}] sem preço (Aluguel:/Preço:)")
        elif re.search(r"(Aluguel|Preço):\s*[^|]+", resto) is None:
            erros.append(f"linha {numero}: [{prefixo}-{indice}] preço vazio")

        # Link: URL ou marcação "não informado".
        m_link = re.search(r"Link:\s*(\S+)", resto)
        if m_link is None:
            erros.append(f"linha {numero}: [{prefixo}-{indice}] sem campo Link:")
        else:
            valor = m_link.group(1)
            if not (valor.startswith("http://") or valor.startswith("https://")):
                erros.append(
                    f"linha {numero}: [{prefixo}-{indice}] link inválido: {valor!r}"
                )

    # Contagens por categoria.
    for prefixo, esperado in ESPERADO.items():
        obtido = contagens[prefixo]
        if obtido != esperado:
            erros.append(
                f"categoria {prefixo}: esperado {esperado}, encontrado {obtido}"
            )

    # Valores bloqueados no arquivo inteiro. URLs são links públicos de
    # anúncios e contêm sequências longas de dígitos (IDs de anúncio/grupo);
    # por isso a checagem de telefone/CPF ignora o conteúdo das URLs.
    texto_sem_urls = re.sub(r"https?://\S+", "", texto)
    for termo in BLOQUEADOS:
        if termo in texto:
            erros.append(f"valor bloqueado presente no arquivo: {termo!r}")
    for padrao in PADROES_BLOQUEADOS:
        achado = padrao.search(texto_sem_urls)
        if achado:
            # Não imprimir o valor encontrado: só o padrão que casou.
            erros.append(
                f"valor bloqueado presente no arquivo (padrão {padrao.pattern!r})"
            )

    total = sum(contagens.values())
    print(f"Arquivo: {caminho}")
    for prefixo in ESPERADO:
        print(f"  {prefixo}: {contagens[prefixo]} (esperado {ESPERADO[prefixo]})")
    print(f"Total de achados: {total} (esperado {sum(ESPERADO.values())})")

    if erros:
        print(f"\nERROS ({len(erros)}):")
        for erro in erros:
            print(f"  - {erro}")
        print("FALHOU: dados/imoveis.md não confere.")
        return 1

    print("OK: dados/imoveis.md confere — contagens, preços, links e privacidade.")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true",
                        help="apenas verifica; não escreve nada")
    parser.add_argument("--arquivo", default=None,
                        help="caminho de dados/imoveis.md (padrão: ao lado de scripts/)")
    args = parser.parse_args(argv)

    if args.arquivo:
        caminho = Path(args.arquivo)
    else:
        caminho = Path(__file__).resolve().parent.parent / "dados" / "imoveis.md"

    if not caminho.is_file():
        print(f"ERRO: arquivo não encontrado: {caminho}", file=sys.stderr)
        return 1
    return validar(caminho)


if __name__ == "__main__":
    sys.exit(main())
