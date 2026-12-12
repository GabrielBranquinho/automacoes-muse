#!/usr/bin/env python3
"""Testes unittest (somente biblioteca padrão) de pontuacao.py.

Cobrem apenas funções puras e o parser com ledger sintético em arquivo
temporário: pontuação/tetos, classificação pelo corte, faixa, chave de
dedup (jk e fallback), parse_ledger (incl. escape "\\|", nota
preliminar e os dois formatos da linha de candidaturas da checagem) e
os marcadores de candidatura enviada em estatisticas. Não leem nem
escrevem o ledger real.

Uso, a partir da raiz do repositório:
  python3 -m unittest discover -s "AUTOMAÇÕES/AUTOMACAO_001/scripts" -p "test_*.py" -v
"""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pontuacao


class TestPontuar(unittest.TestCase):
    def test_soma_componentes(self):
        self.assertEqual(pontuacao.pontuar(27, 17, 10, 11, 9, 9), 83)

    def test_tetos_maximos_somam_100(self):
        self.assertEqual(pontuacao.pontuar(30, 20, 15, 15, 10, 10), 100)

    def test_componente_acima_do_teto(self):
        with self.assertRaises(ValueError):
            pontuacao.pontuar(31, 0, 0, 0, 0, 0)

    def test_componente_negativo_e_nao_inteiro(self):
        with self.assertRaises(ValueError):
            pontuacao.pontuar(0, -1, 0, 0, 0, 0)
        with self.assertRaises(ValueError):
            pontuacao.pontuar(0, 0, 0, 0, 0, 1.5)


class TestClassificarEFaixa(unittest.TestCase):
    def test_cortes(self):
        self.assertEqual(pontuacao.classificar(80), "candidatar")
        self.assertEqual(pontuacao.classificar(79), "registrar")
        self.assertEqual(pontuacao.classificar(70), "registrar")
        self.assertEqual(pontuacao.classificar(69), "descartada")

    def test_faixa(self):
        self.assertEqual(pontuacao.faixa(83), "80-89")
        self.assertEqual(pontuacao.faixa(70), "70-79")
        self.assertEqual(pontuacao.faixa(69), "60-69")
        self.assertEqual(pontuacao.faixa(89), "80-89")

    def test_faixa_topo_inclui_nota_maxima(self):
        # Correção de 10/12/2026: faixa(100) retornava "90-99", rótulo
        # que exclui a própria nota máxima.
        self.assertEqual(pontuacao.faixa(90), "90-100")
        self.assertEqual(pontuacao.faixa(99), "90-100")
        self.assertEqual(pontuacao.faixa(100), "90-100")


class TestChaveDedup(unittest.TestCase):
    def _linha(self, jk, vaga="Soldador", empresa="Empresa X",
               local="Santa Cruz, RJ"):
        return {"jk": jk, "vaga": vaga, "empresa": empresa, "local": local}

    def test_usa_jk_quando_capturado(self):
        self.assertEqual(pontuacao.chave_dedup(self._linha("abc123")),
                         ("jk", "abc123"))

    def test_fallback_normalizado_sem_jk(self):
        a = pontuacao.chave_dedup(self._linha("sem jk capturado"))
        b = pontuacao.chave_dedup(self._linha(
            "sem jk capturado", vaga="  soldador ", empresa="EMPRESA X"))
        self.assertEqual(a[0], "fallback")
        self.assertEqual(a, b)

    def test_fallback_distingue_locais(self):
        a = pontuacao.chave_dedup(self._linha("sem jk capturado"))
        b = pontuacao.chave_dedup(
            self._linha("sem jk capturado", local="Cordovil, RJ"))
        self.assertNotEqual(a, b)


LEDGER_SINTETICO = """# Ledger sintético de teste

## Avaliadas antes desta checagem (pré-monitoramento)

| jk | Vaga | Empresa | Local | Salário | Nota | Classificação |
|---|---|---|---|---|---|---|
| pre1 | Vaga Pre | Empresa Pre | Santa Cruz, RJ | não informado | 74 (preliminar) | Registrar |

## Checagem 2026-12-05 08:32

Candidaturas feitas em 2026-12-05: 0
Respostas de recrutadores: nenhuma

| jk | Vaga | Empresa | Local | Salário | Nota | Classificação | CV | Candidatura |
|---|---|---|---|---|---|---|---|---|
| jk1 | Soldador \\| Turno | Empresa A | Santa Cruz, RJ | R$ 2.000 | 83 (27/17/10/11/9/9) | 80+ candidatar | C | Não candidatada |
| sem jk capturado | Ajudante | Empresa B | Cordovil, RJ | não informado | 60 (15/10/10/5/10/10) | Descartada | sem | Não candidatada |
"""


class TestParseLedger(unittest.TestCase):
    def _parse(self):
        with tempfile.NamedTemporaryFile(
                "w", suffix=".md", encoding="utf-8", delete=False) as f:
            f.write(LEDGER_SINTETICO)
            caminho = f.name
        self.addCleanup(lambda: Path(caminho).unlink(missing_ok=True))
        return pontuacao.parse_ledger(caminho)

    def test_checagens_e_pre(self):
        checagens, pre = self._parse()
        self.assertEqual(len(checagens), 1)
        self.assertEqual(checagens[0]["rotulo"], "2026-12-05 08h32")
        self.assertEqual(checagens[0]["candidaturas_feitas"], 0)
        self.assertEqual(len(checagens[0]["linhas"]), 2)
        self.assertEqual(len(pre), 1)
        self.assertEqual(pre[0]["nota"], 74)
        self.assertIsNone(pre[0]["componentes"])

    def test_escape_pipe_e_componentes(self):
        checagens, _ = self._parse()
        linha = checagens[0]["linhas"][0]
        self.assertEqual(linha["vaga"], "Soldador | Turno")
        self.assertEqual(linha["nota"], 83)
        self.assertEqual(linha["componentes"], (27, 17, 10, 11, 9, 9))
        self.assertEqual(pontuacao.pontuar(*linha["componentes"]), 83)

    def test_formato_novo_candidaturas_nesta_checagem(self):
        # Formato usado no ledger a partir de 11/12/2026 20h32.
        ledger = """# Ledger sintético

## Checagem 2026-12-11 20:32

Respostas de recrutadores: nenhuma nova.
Candidaturas nesta checagem: 0 (total 4 — A, B, C, D).

| jk | Vaga | Empresa | Local | Salário | Nota | Classificação | CV | Candidatura |
|---|---|---|---|---|---|---|---|---|
| jk9 | Auxiliar | Empresa C | Rio de Janeiro, RJ | R$ 1.851,90 | 74 (25/18/6/10/8/7) | 70-79 registrar | B | Candidatada em 11/12/2026 15:19 |
| jk8 | Soldador | Empresa D | Cordovil, RJ | R$ 1.887,60 | 81 (26/18/10/11/9/7) | 80+ candidatar | C | ENVIADA em 2026-12-08 via Indeed |
"""
        with tempfile.NamedTemporaryFile(
                "w", suffix=".md", encoding="utf-8", delete=False) as f:
            f.write(ledger)
            caminho = f.name
        self.addCleanup(lambda: Path(caminho).unlink(missing_ok=True))
        checagens, pre = pontuacao.parse_ledger(caminho)
        self.assertEqual(checagens[0]["candidaturas_feitas"], 0)
        # "Candidatada em" e "ENVIADA" contam como enviadas nas tabelas.
        stats = pontuacao.estatisticas(checagens, pre)
        self.assertEqual(stats["enviadas"], 2)

    def test_cabecalho_fonte_id_linkedin(self):
        # Tabela do LinkedIn (12/12/2026 14h32): cabeçalho "Fonte/ID"
        # em vez de "jk"; a linha de cabeçalho não é uma vaga.
        ledger = """# Ledger sintético

## Checagem 2026-12-12 14:32

Candidaturas nesta checagem: 0 (total 4).

| Fonte/ID | Vaga | Empresa | Local | Salário | Nota (F/E/L/S/Fo/R) | Classificação / motivo | CV | Candidatura |
|----|------|---------|-------|---------|---------------------|------------------------|----|-------------|
| LinkedIn 4501575304 | Mecânico Industrial | Megalabs Brasil | Turiaçu, Rio de Janeiro, RJ | não informado | 71 (28/12/11/5/8/7) | 70-79 — só registrar | B | Não candidatada |
"""
        with tempfile.NamedTemporaryFile(
                "w", suffix=".md", encoding="utf-8", delete=False) as f:
            f.write(ledger)
            caminho = f.name
        self.addCleanup(lambda: Path(caminho).unlink(missing_ok=True))
        checagens, _ = pontuacao.parse_ledger(caminho)
        self.assertEqual(len(checagens[0]["linhas"]), 1)
        self.assertEqual(checagens[0]["linhas"][0]["jk"],
                         "LinkedIn 4501575304")
        self.assertEqual(checagens[0]["linhas"][0]["nota"], 71)

    def test_verificar_dedup_sem_jk(self):
        checagens, _ = self._parse()
        dedup = pontuacao.verificar_dedup(checagens)
        self.assertEqual(dedup["linhas"], 2)
        self.assertEqual(dedup["sem_jk"], 1)
        self.assertEqual(dedup["chaves_unicas"], 2)
        self.assertEqual(dedup["duplicadas_por_chave"], {})


if __name__ == "__main__":
    unittest.main()
