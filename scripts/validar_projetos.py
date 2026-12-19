#!/usr/bin/env python3
"""Valida a estrutura de PROJETOS/ do repositório projetos-muse.

Verificações (somente biblioteca padrão):
1. Cada pasta PROJETOS/NNN-*/ contém os 11 arquivos do padrão.
   Exceção declarada: pasta-ponte (006-inventario-de-skills, fundida ao
   008 em 18/12/2026) contém só README.md de redirecionamento.
2. Todo SKILL.md sob PROJETOS/ (projeto e skills individuais) tem
   frontmatter com name e description.
3. Links internos relativos nos arquivos .md de PROJETOS/ e nas
   vitrines da raiz (README.md, CATÁLOGO.md, ÍNDICE.md, DASHBOARD.md,
   PROJETOS/README.md e SKILL-COMPLETA/PROMPT.md) apontam para
   arquivos ou pastas existentes.
4. Nenhum arquivo de PROJETOS/ contém padrões proibidos óbvios:
   CPF formatado, telefone brasileiro formatado, caminho local
   absoluto do tipo /home/... ou caminho de workspace pessoal.

Uso: python3 scripts/validar_projetos.py [--check]
Sai com código 0 se tudo passar, 1 se houver qualquer falha.
"""

import re
import sys
import urllib.parse
from pathlib import Path

ARQUIVOS_PADRAO = [
    "SKILL.md",
    "README.md",
    "WORKFLOW.md",
    "PROMPT.md",
    "CONFIG.example.yaml",
    "TEMPLATES/registro.md",
    "CHECKLISTS/pronto-quando.md",
    "ANALISE/METODOLOGIA.md",
    "TESTES.md",
    "LIMITACOES.md",
    "PRIVACIDADE.md",
]

PADROES_PROIBIDOS = [
    ("CPF formatado", re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")),
    ("telefone brasileiro formatado",
     re.compile(r"\(\d{2}\)\s?9?\d{4}-\d{4}\b|\b\d{2}\s9\d{4}-\d{4}\b")),
    ("caminho local absoluto", re.compile(r"/home/[^\s)\]\"']+")),
    ("caminho de workspace pessoal", re.compile(r"~/workspace\b")),
]

LINK_RE = re.compile(r"\]\(([^)\s]+)\)")

# Pastas-ponte: redirecionamento declarado, só README.md (fusão 006+008
# em 18/12/2026). Qualquer outra pasta NNN-* segue o padrão de 11 arquivos.
PASTAS_PONTE = {"006-inventario-de-skills"}

# Vitrines cujos links internos também são conferidos (a vitrine é a
# primeira página que o visitante lê; link quebrado nela é defeito).
VITRINES = [
    "README.md",
    "CATÁLOGO.md",
    "ÍNDICE.md",
    "DASHBOARD.md",
    "PROJETOS/README.md",
    "SKILL-COMPLETA/PROMPT.md",
]
PASTA_PROJETO_RE = re.compile(r"^\d{3}-")


def frontmatter_ok(texto):
    if not texto.startswith("---\n"):
        return False
    fim = texto.find("\n---", 4)
    if fim == -1:
        return False
    bloco = texto[4:fim]
    tem_nome = re.search(r"^name:\s*\S", bloco, re.MULTILINE)
    tem_desc = re.search(r"^description:\s*\S", bloco, re.MULTILINE)
    return bool(tem_nome and tem_desc)


def main():
    raiz = Path(__file__).resolve().parent.parent
    projetos = raiz / "PROJETOS"
    falhas = []

    if not projetos.is_dir():
        print(f"FALHA: pasta PROJETOS não encontrada em {raiz}")
        return 1

    pastas = sorted(
        p for p in projetos.iterdir()
        if p.is_dir() and PASTA_PROJETO_RE.match(p.name)
    )
    if not pastas:
        falhas.append("nenhuma pasta PROJETOS/NNN-*/ encontrada")

    # 1. Arquivos do padrão por projeto (pasta-ponte: só README.md)
    for pasta in pastas:
        if pasta.name in PASTAS_PONTE:
            if not (pasta / "README.md").is_file():
                falhas.append(f"{pasta.name}: pasta-ponte sem README.md")
            continue
        for rel in ARQUIVOS_PADRAO:
            if not (pasta / rel).is_file():
                falhas.append(f"{pasta.name}: falta {rel}")

    arquivos = sorted(p for p in projetos.rglob("*") if p.is_file())
    textos = {}
    for arq in arquivos:
        try:
            textos[arq] = arq.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError) as erro:
            falhas.append(f"{arq.relative_to(raiz)}: não foi possível ler ({erro})")

    # 2. Frontmatter dos SKILL.md
    skills = [a for a in arquivos if a.name == "SKILL.md"]
    for arq in skills:
        if arq in textos and not frontmatter_ok(textos[arq]):
            falhas.append(
                f"{arq.relative_to(raiz)}: SKILL.md sem frontmatter "
                "com name e description"
            )

    # 3. Links internos relativos (PROJETOS/ + vitrines da raiz)
    for rel in VITRINES:
        vitrine = raiz / rel
        if not vitrine.is_file():
            falhas.append(f"vitrine não encontrada: {rel}")
            continue
        try:
            textos[vitrine] = vitrine.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError) as erro:
            falhas.append(f"{rel}: não foi possível ler ({erro})")
    arquivos_links = list(dict.fromkeys(arquivos + [raiz / rel for rel in VITRINES]))
    links_conferidos = 0
    for arq in arquivos_links:
        if arq.suffix != ".md" or arq not in textos:
            continue
        for bruto in LINK_RE.findall(textos[arq]):
            destino = urllib.parse.unquote(bruto.split("#")[0])
            if not destino or destino.startswith(("http://", "https://", "mailto:")):
                continue
            links_conferidos += 1
            if not (arq.parent / destino).exists():
                falhas.append(
                    f"{arq.relative_to(raiz)}: link quebrado -> {bruto}"
                )

    # 4. Padrões proibidos
    for arq, texto in textos.items():
        for nome, padrao in PADROES_PROIBIDOS:
            achado = padrao.search(texto)
            if achado:
                falhas.append(
                    f"{arq.relative_to(raiz)}: padrão proibido "
                    f"({nome}): {achado.group(0)!r}"
                )

    print(f"Projetos conferidos: {len(pastas)}")
    print(f"Arquivos em PROJETOS: {len(arquivos)}")
    print(f"SKILL.md com frontmatter conferido: {len(skills)}")
    print(f"Links internos conferidos: {links_conferidos}")
    if falhas:
        print(f"\n{len(falhas)} falha(s):")
        for falha in falhas:
            print(f"  - {falha}")
        return 1
    print("OK: estrutura de PROJETOS válida, sem padrões proibidos.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
