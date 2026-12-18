#!/usr/bin/env python3
"""Testes dos scripts da triagem, só com dados fictícios.

Rodar: python3 -m unittest discover -s scripts -p "test_*.py" -v
(a partir da pasta do projeto 001)
"""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from gerar_dashboard import renderizar
from gerar_graficos import gerar
from pontuacao import (carregar_config, chave_dedup, classificar, estatisticas,
                       faixa, parse_ledger, pontuar, verificar)

CONFIG = carregar_config()
EXEMPLO = Path(__file__).resolve().parent.parent / "dados-exemplo" / "vagas-exemplo.md"


class TestPontuar(unittest.TestCase):
    def test_soma_componentes(self):
        self.assertEqual(pontuar([27, 17, 10, 11, 9, 9], CONFIG), 83)

    def test_componente_acima_do_teto_reprova(self):
        with self.assertRaises(ValueError):
            pontuar([31, 0, 0, 0, 0, 0], CONFIG)

    def test_quantidade_errada_reprova(self):
        with self.assertRaises(ValueError):
            pontuar([10, 10], CONFIG)


class TestClassificar(unittest.TestCase):
    def test_faixas(self):
        self.assertEqual(classificar(80, CONFIG), "candidatar")
        self.assertEqual(classificar(79, CONFIG), "registrar")
        self.assertEqual(classificar(70, CONFIG), "registrar")
        self.assertEqual(classificar(69, CONFIG), "descartada")
        self.assertEqual(faixa(83), "80-89")
        self.assertEqual(faixa(100), "100")


class TestRegistroExemplo(unittest.TestCase):
    def setUp(self):
        self.linhas = parse_ledger(EXEMPLO)

    def test_exemplo_confere_sem_problema(self):
        self.assertEqual(verificar(self.linhas, CONFIG), [])

    def test_conta_do_exemplo_fecha(self):
        stats = estatisticas(self.linhas, CONFIG)
        self.assertEqual(stats["total"], 6)
        self.assertEqual(
            (stats["candidatar"], stats["registrar"], stats["descartada"]), (2, 1, 3))

    def test_duplicata_e_apontada(self):
        duplicada = dict(self.linhas[0], id="V-999", linha=99)
        problemas = verificar(self.linhas + [duplicada], CONFIG)
        self.assertTrue(any("duplicata" in p for p in problemas))

    def test_soma_divergente_e_apontada(self):
        errada = dict(self.linhas[0], nota=90)
        problemas = verificar([errada], CONFIG)
        self.assertTrue(any("somam 83" in p for p in problemas))

    def test_chave_dedup_ignora_acento_e_caixa(self):
        a = {"empresa": "Empresa Exemplo", "vaga": "Analista", "local": "Cidade Exemplo"}
        b = {"empresa": "EMPRESA EXEMPLO", "vaga": "analista", "local": "cidade exemplo"}
        self.assertEqual(chave_dedup(a), chave_dedup(b))

    def test_dashboard_e_graficos_do_exemplo(self):
        stats = estatisticas(self.linhas, CONFIG)
        texto = renderizar(stats, CONFIG)
        self.assertIn("Denominador: 6", texto)
        graficos = gerar(stats, CONFIG)
        self.assertEqual(sorted(graficos), ["distribuicao-notas.svg", "funil.svg"])
        self.assertIn("<svg", graficos["funil.svg"])


if __name__ == "__main__":
    unittest.main()
