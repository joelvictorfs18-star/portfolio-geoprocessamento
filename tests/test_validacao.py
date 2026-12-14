import unittest
from validar_vinculos import validar


class ValidadorTest(unittest.TestCase):
    def test_consistente(self):
        unidades = [{"id_unidade": "U1", "id_edificacao": "E1", "id_lote": "L1"}]
        edificacoes = [{"id_edificacao": "E1", "id_lote": "L1"}]
        self.assertEqual(validar(unidades, edificacoes)[0]["status"], "CONSISTENTE")

    def test_divergente(self):
        unidades = [{"id_unidade": "U1", "id_edificacao": "E1", "id_lote": "L2"}]
        edificacoes = [{"id_edificacao": "E1", "id_lote": "L1"}]
        self.assertEqual(validar(unidades, edificacoes)[0]["motivos"], "LOTE_DIVERGENTE")

    def test_inexistente_e_duplicado(self):
        unidades = [
            {"id_unidade": "U1", "id_edificacao": "E9", "id_lote": "L1"},
            {"id_unidade": "U1", "id_edificacao": "E1", "id_lote": "L1"},
        ]
        edificacoes = [{"id_edificacao": "E1", "id_lote": "L1"}] * 2
        resultados = validar(unidades, edificacoes)
        self.assertIn("EDIFICACAO_INEXISTENTE", resultados[0]["motivos"])
        self.assertIn("ID_EDIFICACAO_DUPLICADO", resultados[1]["motivos"])
        self.assertTrue(all("ID_UNIDADE_DUPLICADO" in r["motivos"] for r in resultados))


if __name__ == "__main__":
    unittest.main()
