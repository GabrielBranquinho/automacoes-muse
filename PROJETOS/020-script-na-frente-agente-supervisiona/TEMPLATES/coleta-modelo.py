#!/usr/bin/env python3
"""Coleta mecânica modelo — script na frente, agente supervisiona.

O que este script faz (e só isso):
  1. Lê cada superfície declarada na configuração (arquivo local ou URL
     pública que você tem direito de consultar), com o tempo limite
     declarado em coleta.tempo_limite_segundos.
  2. Compara o valor encontrado com o esperado (fonte de verdade) ou com a
     passagem anterior, conforme a regra de cada superfície.
  3. Sem novidade: silêncio total na saída e código de saída 0 — nenhum
     modelo de linguagem é chamado, zero tokens gastos na passagem. A
     passagem silenciosa mesmo assim grava uma linha no arquivo de
     registro (coleta.onde_registro): silêncio para o agente não é
     ausência de evidência, e passagem sem linha seria indistinguível de
     coleta morta.
  4. Novidade ou divergência: imprime o fato coletado (superfície,
     esperado, encontrado), grava a linha de registro e sai com código 10.
  5. Falha de leitura (arquivo sumiu, página não respondeu, padrão não
     casou, configuração ou estado ilegíveis — inclusive superfície sem
     nome válido e valor anterior de contagem não numérico no estado):
     imprime a falha, grava a
     linha de registro quando o destino do registro é conhecido e sai com
     código 20. Falha NUNCA vira "tudo bem" por omissão. Se a mesma
     passagem tiver novidade e falha, os dois fatos são impressos e
     registrados, e o código de saída é 20: falha tem precedência sobre
     novidade, sem esconder nenhum dos dois.

Quem acorda o agente não é este script: é o hook ou agendador que o
executou, lendo o código de saída e a saída impressa (vazia em silêncio,
com fato em novidade/falha). O campo coleta.como_acorda_agente da
configuração documenta qual é esse hook/agendador no seu ambiente; o
script nunca executa esse comando — executar comando vindo de arquivo de
configuração seria uma porta de execução desnecessária. Campo vazio
significa que ninguém acorda automaticamente: o script registra e
imprime, e alguém (agente em rotina ou você) lê o registro.

Linha de base na estreia, por tipo de regra:
  - contagem-mudou: a primeira passagem grava o valor encontrado como
    linha de base e fica em silêncio — ainda não há "passagem anterior"
    com que comparar.
  - numero-igual, texto-contem e no-ar: já existe valor esperado (ou a
    exigência de responder), então a comparação vale desde a primeira
    passagem. Divergência ou falha na estreia acorda com o fato; isso é
    conferência funcionando, não falso alarme.

O script nunca decide significado e nunca executa ação externa: ele
coleta, compara, registra e imprime fato. Quem julga é o agente e o dono.

Como adaptar:
  - Copie este arquivo para o seu ambiente e crie a sua configuração JSON
    a partir do CONFIG.example.yaml deste projeto: o script lê a mesma
    estrutura documentada lá (coleta.* e superficies no topo), convertida
    para JSON. O CONFIG traz um exemplo JSON preenchido fictício com o
    formato exato aceito.
  - Troque cada placeholder <...> pelos seus valores reais. Configuração
    preenchida, estado e registros são operação sua: ficam fora de
    repositório público.
  - Credencial nunca entra neste arquivo nem na configuração. Se uma
    fonte exige segredo, ele mora no cofre/variável de ambiente do seu
    ambiente; aqui fica, no máximo, a referência a onde o segredo mora.

Uso:
  python3 coleta-modelo.py --config <sua-config.json>           # passagem real
  python3 coleta-modelo.py --config <sua-config.json> --dry-run # não grava estado nem registro
  python3 coleta-modelo.py --check                              # autoteste fictício

Modo seco (--dry-run) imprime os fatos e devolve o mesmo código 0/10/20
da passagem real, mas não grava estado nem linha de registro. Ele só
"não acorda ninguém" se rodar fora do hook/agendador (ou se o hook
ignorar execuções em modo seco): dentro do hook, saída com fato e código
10/20 acordam do mesmo jeito.

Somente biblioteca padrão do Python. Sem rede no autoteste.
"""

import argparse
import json
import math
import re
import sys
import tempfile
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

# Códigos de saída: o hook/agendador decide acordar o agente por eles,
# sem precisar interpretar texto.
SAIDA_SILENCIO = 0    # nada mudou: ninguém acorda, zero tokens
SAIDA_NOVIDADE = 10   # divergência ou mudança: acordar com o fato
SAIDA_FALHA = 20      # falha de leitura/configuração: acordar dizendo o que falhou
# Precedência na mesma passagem: falha (20) sobre novidade (10), com os
# dois fatos impressos e registrados — nenhum esconde o outro.

TEMPO_LIMITE_PADRAO_SEGUNDOS = 15  # usado só se a configuração omitir o campo


def agora_iso():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def agora_registro():
    # Horário local de quem opera, no formato do modelo de registro.
    return datetime.now().astimezone().strftime("%Y-%m-%d %H:%M")


def _texto_obrigatorio(valor):
    return isinstance(valor, str) and bool(valor.strip())


def _numero_valido(valor):
    # bool é subclasse de int em Python, mas True/False no estado ou na
    # configuração não é contagem nem valor esperado: é dado ilegível.
    # NaN/infinito também não servem de linha de base nem de comparação.
    return (
        isinstance(valor, (int, float))
        and not isinstance(valor, bool)
        and math.isfinite(valor)
    )


def _formatar_numero(valor):
    """Formata número para o registro; valor não numérico vira repr.

    Nunca levanta exceção: detalhe de registro não pode derrubar a
    passagem justamente quando ela precisa deixar evidência da falha.
    """
    return f"{valor:g}" if _numero_valido(valor) else repr(valor)


def ler_superficie(fonte, tempo_limite_segundos):
    """Lê uma superfície (caminho local ou URL http/https).

    Levanta exceção em qualquer falha: quem chama transforma em novidade
    do tipo falha, nunca em silêncio.
    """
    if fonte.startswith(("http://", "https://")):
        pedido = urllib.request.Request(
            fonte, headers={"User-Agent": "coleta-mecanica-modelo/1.0"}
        )
        with urllib.request.urlopen(pedido, timeout=tempo_limite_segundos) as resp:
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
    numero = float(bruto)
    if not math.isfinite(numero):
        raise ValueError(f"número extraído não é finito: {bruto!r}")
    return numero


def conferir(superficie, estado_anterior, tempo_limite_segundos):
    """Confere uma superfície. Devolve (classe, fato).

    classe: "igual", "diferente" ou "ilegivel".
    fato: dicionário com os dois lados da comparação, sem interpretação.
    """
    if not isinstance(superficie, dict):
        return "ilegivel", {
            "superficie": "<superfície inválida>",
            "falha": "superfície da configuração não é um objeto com nome/tipo/fonte",
        }
    nome = superficie.get("nome")
    if not _texto_obrigatorio(nome):
        # Sem nome válido não há chave de estado nem identificação do
        # fato: é configuração ilegível, falha tratada que acorda com
        # registro — nunca KeyError solto fora das três saídas.
        return "ilegivel", {
            "superficie": "<superfície sem nome>",
            "falha": f"campo 'nome' ausente ou inválido na configuração: {nome!r} (esperado texto não vazio)",
        }
    try:
        tipo = superficie["tipo"]
        if not _texto_obrigatorio(superficie.get("fonte")):
            raise ValueError(f"campo 'fonte' ausente ou inválido: {superficie.get('fonte')!r}")
        texto = ler_superficie(superficie["fonte"], tempo_limite_segundos)
    except Exception as erro:  # rede, arquivo, tempo limite, campo ausente: tudo é falha
        return "ilegivel", {"superficie": nome, "falha": f"{type(erro).__name__}: {erro}"}

    try:
        if tipo == "texto-contem":
            esperado = superficie["esperado"]
            if not isinstance(esperado, str):
                raise ValueError(f"campo 'esperado' de texto-contem não é texto: {esperado!r}")
            if esperado in texto:
                return "igual", {"superficie": nome, "valor": esperado}
            return "diferente", {
                "superficie": nome,
                "esperado_conter": esperado,
                "encontrado": "texto esperado ausente",
            }
        if tipo == "numero-igual":
            if not _texto_obrigatorio(superficie.get("padrao")):
                raise ValueError(f"campo 'padrao' ausente ou inválido: {superficie.get('padrao')!r}")
            encontrado = extrair_numero(texto, superficie["padrao"])
            if not _numero_valido(superficie.get("esperado")):
                raise ValueError(f"campo 'esperado' de numero-igual não é número válido: {superficie.get('esperado')!r}")
            esperado = float(superficie["esperado"])
            if encontrado == esperado:
                return "igual", {"superficie": nome, "valor": encontrado}
            return "diferente", {
                "superficie": nome,
                "esperado": esperado,
                "encontrado": encontrado,
            }
        if tipo == "contagem-mudou":
            if not _texto_obrigatorio(superficie.get("padrao")):
                raise ValueError(f"campo 'padrao' ausente ou inválido: {superficie.get('padrao')!r}")
            encontrado = extrair_numero(texto, superficie["padrao"])
            # Chave presente com valor null também é estado ilegível,
            # não estreia: estreia é a chave ainda não existir.
            anterior = estado_anterior.get(nome)
            if nome in estado_anterior and not _numero_valido(anterior):
                # Estado JSON válido com valor não numérico (ex.: "doze")
                # é estado ilegível para esta regra: falha tratada que
                # acorda com fato e registro, sem sobrescrever o valor
                # anterior — quem decide o conserto é o agente/dono.
                return "ilegivel", {
                    "superficie": nome,
                    "falha": f"valor anterior de contagem no arquivo de estado não é número válido: {anterior!r}; estado preservado sem sobrescrever",
                }
            if nome not in estado_anterior:
                # Estreia de contagem: linha de base, sem acordar ninguém.
                # (Divergência contra valor esperado, nos outros tipos,
                # acorda desde a primeira passagem: ver docstring.)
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


def _detalhe_fato(fato):
    """Resume um fato numa frase de registro, com os dois lados."""
    nome = fato.get("superficie", "coleta")
    if "falha" in fato:
        return f"{nome} não consegui ler ({fato['falha']})"
    if "passagem_anterior" in fato:
        return f"{nome} passagem anterior {_formatar_numero(fato['passagem_anterior'])}, encontrado {_formatar_numero(fato['encontrado'])}"
    if "esperado_conter" in fato:
        return f"{nome} esperado conter {fato['esperado_conter']!r}, encontrado: texto esperado ausente"
    if "esperado" in fato:
        return f"{nome} esperado {_formatar_numero(fato['esperado'])}, encontrado {_formatar_numero(fato['encontrado'])}"
    return f"{nome} {fato.get('tipo', 'fato')}"


def gravar_linha_registro(onde_registro, superficies_conferidas, resultado, detalhe):
    """Acrescenta a linha de passagem ao arquivo de registro.

    Formato do modelo em TEMPLATES/registro.md deste projeto. Levanta
    exceção se não conseguir gravar: quem chama transforma em falha que
    acorda, porque passagem sem evidência é o defeito que o registro
    existe para evitar.
    """
    caminho = Path(onde_registro)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    linha = (
        f"{agora_registro()} | passagem | superfícies: {superficies_conferidas} conferidas "
        f"| resultado: {resultado} | detalhe: {detalhe}\n"
    )
    with caminho.open("a", encoding="utf-8") as arquivo:
        arquivo.write(linha)


def executar_passagem(config, dry_run=False):
    """Roda uma passagem completa. Devolve (codigo_saida, fatos, novo_estado).

    Lê a estrutura documentada no CONFIG.example.yaml: coleta.* (estado,
    registro, tempo limite) e superficies no topo. Configuração ou estado
    ilegíveis viram fato de falha com código 20 — nunca traceback e nunca
    silêncio. Passagem real grava estado e uma linha de registro,
    inclusive em silêncio; modo seco não grava nenhum dos dois.
    """
    coleta = config.get("coleta") if isinstance(config, dict) else None
    superficies = config.get("superficies") if isinstance(config, dict) else None
    onde_registro = coleta.get("onde_registro") if isinstance(coleta, dict) else None

    def falhar(mensagem, superficies_conferidas=0):
        fato = {"tipo": "falha_de_configuracao", "superficie": "coleta", "falha": mensagem}
        if not dry_run and _texto_obrigatorio(onde_registro):
            try:
                gravar_linha_registro(onde_registro, superficies_conferidas, "falha", _detalhe_fato(fato))
            except Exception:
                pass  # a falha original já acorda; não mascarar com outra
        return SAIDA_FALHA, [fato], {}

    if not isinstance(coleta, dict):
        return falhar("configuração sem o bloco 'coleta' documentado no CONFIG.example.yaml")
    if not _texto_obrigatorio(coleta.get("arquivo_estado")):
        return falhar("coleta.arquivo_estado ausente ou vazio")
    if not _texto_obrigatorio(onde_registro):
        return falhar("coleta.onde_registro ausente ou vazio: sem registro, passagem silenciosa não deixa evidência")
    if not isinstance(superficies, list) or not superficies:
        return falhar("superficies ausente ou vazia: nada para conferir não é silêncio, é configuração incompleta")
    tempo_limite = coleta.get("tempo_limite_segundos", TEMPO_LIMITE_PADRAO_SEGUNDOS)
    if not _numero_valido(tempo_limite) or tempo_limite <= 0:
        return falhar(f"coleta.tempo_limite_segundos inválido: {tempo_limite!r} (esperado número positivo de segundos)")

    caminho_estado = Path(coleta["arquivo_estado"])
    estado_anterior = {}
    if caminho_estado.exists():
        try:
            estado_anterior = json.loads(caminho_estado.read_text(encoding="utf-8"))
            if not isinstance(estado_anterior, dict):
                raise ValueError("arquivo de estado não é um objeto JSON")
        except Exception as erro:
            # Estado corrompido não é sobrescrito em silêncio: acorda como
            # falha e preserva o arquivo para o agente/dono decidir.
            return falhar(f"arquivo de estado ilegível ({type(erro).__name__}: {erro}); estado preservado sem sobrescrever")

    fatos = []
    novo_estado = dict(estado_anterior)
    houve_falha = False
    houve_novidade = False

    for superficie in superficies:
        classe, fato = conferir(superficie, estado_anterior, tempo_limite)
        if classe == "diferente":
            houve_novidade = True
            fatos.append({"tipo": "novidade", **fato})
        elif classe == "ilegivel":
            houve_falha = True
            fatos.append({"tipo": "falha_de_leitura", **fato})
        # Atualiza a linha de base só com leitura válida: valor de falha
        # nunca substitui o último valor conhecido.
        if classe != "ilegivel" and _numero_valido(fato.get("valor")):
            # fato["superficie"] já é o nome validado em conferir():
            # superfície sem nome válido é "ilegivel" e nunca chega aqui.
            novo_estado[fato["superficie"]] = fato["valor"]

    if houve_falha and houve_novidade:
        resultado = "falha+novidade"
    elif houve_falha:
        resultado = "falha"
    elif houve_novidade:
        resultado = "novidade"
    else:
        resultado = "silêncio"
    detalhe = "; ".join(_detalhe_fato(f) for f in fatos) if fatos else "nada mudou"

    if not dry_run:
        try:
            caminho_estado.parent.mkdir(parents=True, exist_ok=True)
            caminho_estado.write_text(
                json.dumps(novo_estado, ensure_ascii=False, indent=2), encoding="utf-8"
            )
            gravar_linha_registro(onde_registro, len(superficies), resultado, detalhe)
        except Exception as erro:
            # Não conseguir gravar estado/registro é falha que acorda:
            # a passagem aconteceu, mas sem evidência ela não prova nada.
            fatos.append({
                "tipo": "falha_de_registro",
                "superficie": "coleta",
                "falha": f"{type(erro).__name__}: {erro}",
            })
            houve_falha = True

    if houve_falha:
        return SAIDA_FALHA, fatos, novo_estado
    if houve_novidade:
        return SAIDA_NOVIDADE, fatos, novo_estado
    return SAIDA_SILENCIO, fatos, novo_estado


def autoteste():
    """Autoteste sobre dados fictícios, sem rede e sem acordar ninguém.

    Prova as saídas do desenho na estrutura de configuração documentada:
    linha de base de contagem em silêncio (com linha de registro gravada),
    silêncio sem mudança, novidade com fato na divergência, divergência
    contra esperado já na estreia acordando, falha de leitura como
    novidade, configuração ilegível como falha tratada (inclusive
    superfície sem nome válido), estado com valor anterior de contagem
    não numérico como falha tratada com registro e modo seco sem gravar
    estado nem registro. Devolve 0 se tudo passar.
    """
    with tempfile.TemporaryDirectory() as pasta:
        base = Path(pasta)
        precos = base / "precos.html"
        precos.write_text("<p>Revisão completa: R$ 180</p>", encoding="utf-8")
        pedidos = base / "pedidos.txt"
        pedidos.write_text("Total de respostas: 12", encoding="utf-8")
        status = base / "status.txt"
        status.write_text("operacional", encoding="utf-8")
        registro = base / "registro.md"

        # Mesma estrutura do CONFIG.example.yaml, convertida para JSON.
        config = {
            "coleta": {
                "cadencia": "1x/dia às 08:00",
                "onde_registro": str(registro),
                "arquivo_estado": str(base / "estado.json"),
                "como_acorda_agente": "",
                "tempo_limite_segundos": 15,
            },
            "superficies": [
                {"nome": "pagina-de-precos", "tipo": "numero-igual",
                 "fonte": str(precos), "padrao": r"R\$\s*([\d.,]+)", "esperado": 180,
                 "fonte_de_verdade": "arquivo local de preços fictício"},
                {"nome": "formulario-de-pedidos", "tipo": "contagem-mudou",
                 "fonte": str(pedidos), "padrao": r"respostas:\s*(\d+)",
                 "fonte_de_verdade": "passagem anterior no arquivo de estado"},
                {"nome": "status-do-fornecedor", "tipo": "texto-contem",
                 "fonte": str(status), "esperado": "operacional",
                 "fonte_de_verdade": "texto combinado com o fornecedor fictício"},
            ],
        }

        def linhas_registro():
            return registro.read_text(encoding="utf-8").strip().splitlines() if registro.exists() else []

        # 1. Primeira passagem: contagem grava linha de base; preço e
        #    status já conferem contra o esperado e batem. Silêncio na
        #    saída, mas com linha de registro gravada.
        codigo, fatos, _ = executar_passagem(config)
        assert codigo == SAIDA_SILENCIO and not fatos, (codigo, fatos)
        assert len(linhas_registro()) == 1 and "resultado: silêncio" in linhas_registro()[0], linhas_registro()

        # 2. Sem mudança: silêncio de novo (zero tokens), nova linha.
        codigo, fatos, _ = executar_passagem(config)
        assert codigo == SAIDA_SILENCIO and not fatos, (codigo, fatos)
        assert len(linhas_registro()) == 2, linhas_registro()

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
        assert "resultado: novidade" in linhas_registro()[-1], linhas_registro()

        # 4. Falha de leitura: arquivo some e vira novidade, nunca
        #    silêncio. Preço continua divergente: falha (20) tem
        #    precedência, com os dois fatos presentes.
        status.unlink()
        codigo, fatos, _ = executar_passagem(config)
        assert codigo == SAIDA_FALHA, (codigo, fatos)
        assert any(f["tipo"] == "falha_de_leitura" for f in fatos), fatos
        assert any(f["tipo"] == "novidade" for f in fatos), fatos
        assert "resultado: falha+novidade" in linhas_registro()[-1], linhas_registro()

        # 5. Modo seco não grava estado nem registro (mas devolve o
        #    código da passagem: fora do hook, não acorda ninguém).
        estado_antes = Path(config["coleta"]["arquivo_estado"]).read_text(encoding="utf-8")
        linhas_antes = linhas_registro()
        codigo, _, _ = executar_passagem(config, dry_run=True)
        assert codigo == SAIDA_FALHA, codigo
        assert Path(config["coleta"]["arquivo_estado"]).read_text(encoding="utf-8") == estado_antes
        assert linhas_registro() == linhas_antes

        # 6. Estreia com divergência contra esperado acorda já na
        #    primeira passagem: linha de base silenciosa é só para
        #    contagem-mudou, que ainda não tem passagem anterior.
        config_estreia = {
            "coleta": {
                "onde_registro": str(base / "registro-estreia.md"),
                "arquivo_estado": str(base / "estado-estreia.json"),
                "como_acorda_agente": "",
                "tempo_limite_segundos": 15,
            },
            "superficies": [
                {"nome": "pagina-de-precos", "tipo": "numero-igual",
                 "fonte": str(precos), "padrao": r"R\$\s*([\d.,]+)", "esperado": 180},
            ],
        }
        codigo, fatos, _ = executar_passagem(config_estreia)
        assert codigo == SAIDA_NOVIDADE and fatos[0]["encontrado"] == 195, (codigo, fatos)

        # 7. Configuração fora da estrutura documentada é falha tratada
        #    (código 20 com fato), não traceback fora das três saídas.
        codigo, fatos, _ = executar_passagem({"arquivo_estado": "x", "superficies": []})
        assert codigo == SAIDA_FALHA and fatos[0]["tipo"] == "falha_de_configuracao", (codigo, fatos)

        # 8. Superfície sem o campo nome (ou com nome inválido) é
        #    configuração ilegível: código 20 com fato impresso e linha
        #    de registro, nunca KeyError fora das três saídas.
        registro_sem_nome = base / "registro-sem-nome.md"
        config_sem_nome = {
            "coleta": {
                "onde_registro": str(registro_sem_nome),
                "arquivo_estado": str(base / "estado-sem-nome.json"),
                "como_acorda_agente": "",
                "tempo_limite_segundos": 15,
            },
            "superficies": [
                {"tipo": "contagem-mudou", "fonte": str(pedidos),
                 "padrao": r"respostas:\s*(\d+)"},
                {"nome": "  ", "tipo": "numero-igual", "fonte": str(precos),
                 "padrao": r"R\$\s*([\d.,]+)", "esperado": 180},
            ],
        }
        codigo, fatos, _ = executar_passagem(config_sem_nome)
        assert codigo == SAIDA_FALHA, (codigo, fatos)
        assert len(fatos) == 2 and all("nome" in f["falha"] for f in fatos), fatos
        linhas_sem_nome = registro_sem_nome.read_text(encoding="utf-8").strip().splitlines()
        assert len(linhas_sem_nome) == 1 and "resultado: falha" in linhas_sem_nome[0], linhas_sem_nome

        # 9. Estado JSON válido com valor anterior de contagem não
        #    numérico é estado ilegível: código 20 com fato e linha de
        #    registro, sem ValueError ao formatar e sem sobrescrever o
        #    valor anterior guardado.
        registro_estado = base / "registro-estado.md"
        estado_ruim = base / "estado-ruim.json"
        estado_ruim.write_text(json.dumps({"formulario-de-pedidos": "doze"}), encoding="utf-8")
        config_estado = {
            "coleta": {
                "onde_registro": str(registro_estado),
                "arquivo_estado": str(estado_ruim),
                "como_acorda_agente": "",
                "tempo_limite_segundos": 15,
            },
            "superficies": [
                {"nome": "formulario-de-pedidos", "tipo": "contagem-mudou",
                 "fonte": str(pedidos), "padrao": r"respostas:\s*(\d+)"},
            ],
        }
        codigo, fatos, _ = executar_passagem(config_estado)
        assert codigo == SAIDA_FALHA, (codigo, fatos)
        assert "não é número válido" in fatos[0]["falha"] and "doze" in fatos[0]["falha"], fatos
        linhas_estado = registro_estado.read_text(encoding="utf-8").strip().splitlines()
        assert len(linhas_estado) == 1 and "resultado: falha" in linhas_estado[0], linhas_estado
        assert json.loads(estado_ruim.read_text(encoding="utf-8")) == {"formulario-de-pedidos": "doze"}
        # Valor null guardado também é estado ilegível, não estreia:
        # estreia é a chave ainda não existir no estado.
        estado_ruim.write_text(json.dumps({"formulario-de-pedidos": None}), encoding="utf-8")
        codigo, fatos, _ = executar_passagem(config_estado)
        assert codigo == SAIDA_FALHA and "não é número válido" in fatos[0]["falha"], (codigo, fatos)

    print("OK: autoteste fictício passou (linha de base de contagem em silêncio com registro, silêncio com registro, novidade com fato, estreia divergente acordando, falha como novidade com precedência, configuração ilegível tratada inclusive superfície sem nome, estado com contagem anterior não numérica tratado com registro, modo seco sem gravar).")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Coleta mecânica modelo (script na frente).")
    parser.add_argument("--config", help="caminho da sua configuração JSON (estrutura do CONFIG.example.yaml)")
    parser.add_argument("--dry-run", action="store_true",
                        help="não grava estado nem registro; imprime fatos e devolve o código da passagem")
    parser.add_argument("--check", action="store_true",
                        help="roda o autoteste fictício e sai")
    args = parser.parse_args(argv)

    if args.check:
        return autoteste()
    if not args.config:
        parser.error("informe --config <sua-config.json> ou use --check")

    try:
        config = json.loads(Path(args.config).read_text(encoding="utf-8"))
    except Exception as erro:
        # Sem configuração legível não se sabe nem onde fica o registro:
        # a falha sai impressa com código 20 para o hook acordar o agente.
        fato = {"quando": agora_iso(), "tipo": "falha_de_configuracao",
                "superficie": "coleta", "falha": f"{type(erro).__name__}: {erro}"}
        print(json.dumps(fato, ensure_ascii=False))
        return SAIDA_FALHA

    codigo, fatos, _ = executar_passagem(config, dry_run=args.dry_run)

    if codigo == SAIDA_SILENCIO:
        return SAIDA_SILENCIO  # silêncio na saída: ninguém acorda (a linha de registro já foi gravada)

    # Saída com fato, uma linha JSON por novidade/falha, para o hook ou
    # agendador anexar ao despertar do agente. Fato, não interpretação.
    for fato in fatos:
        print(json.dumps({"quando": agora_iso(), **fato}, ensure_ascii=False))
    return codigo


if __name__ == "__main__":
    sys.exit(main())
