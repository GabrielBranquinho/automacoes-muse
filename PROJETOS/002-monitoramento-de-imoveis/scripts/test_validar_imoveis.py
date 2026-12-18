#!/usr/bin/env python3
"""Testes do validador de imóveis, só com dados fictícios.

Rodar: python3 -m unittest discover -s scripts -p "test_*.py" -v
(a partir da pasta do projeto 002)
"""

import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from validar_imoveis import carregar_config, classificar, validar

CONFIG = carregar_config()
EXEMPLO = Path(__file__).resolve().parent.parent / "dados-exemplo" / "imoveis-exemplo.md"


class TestExemplo(unittest.TestCase):
    def test_exemplo_confere_sem_problema(self):
        contagens, situacoes, problemas = validar(EXEMPLO, CONFIG)
        self.assertEqual(problemas, [])
        self.assertEqual(sum(contagens.values()), 6)
        self.assertEqual(situacoes.get("dentro_do_teto"), 1)
        self.assertEqual(situacoes.get("a_confirmar"), 1)
        self.assertEqual(situacoes.get("acima_do_teto"), 4)


class TestClassificar(unittest.TestCase):
    def test_custo_incompleto_nao_classifica(self):
        achado = {"preco": 650, "condominio": None, "iptu": 40}
        self.assertEqual(classificar(achado, CONFIG), "a_confirmar")

    def test_soma_conhecida_baixa_nao_vira_dentro_do_teto(self):
        # 650 + 40 = 690 conhecidos, mas sem condomínio não há custo total.
        achado = {"preco": 650, "condominio": None, "iptu": 40}
        self.assertNotEqual(classificar(achado, CONFIG), "dentro_do_teto")


class TestProblemas(unittest.TestCase):
    def _validar_texto(self, texto):
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False,
                                         encoding="utf-8") as arquivo:
            arquivo.write(texto)
            caminho = arquivo.name
        try:
            return validar(caminho, dict(CONFIG, contagens_esperadas=None))
        finally:
            Path(caminho).unlink()

    def test_sem_link_reprova(self):
        _, _, problemas = self._validar_texto(
            "- [ALUGUEL-01] Fictício | preco: 800 | condominio: 100 | iptu: 50\n")
        self.assertTrue(any("sem link" in p for p in problemas))

    def test_id_duplicado_reprova(self):
        linha = ("- [ALUGUEL-01] Fictício | preco: 800 | condominio: 100 | iptu: 50 "
                 "| link: https://exemplo.invalid/a\n")
        _, _, problemas = self._validar_texto(linha + linha)
        self.assertTrue(any("duplicado" in p for p in problemas))


if __name__ == "__main__":
    unittest.main()
