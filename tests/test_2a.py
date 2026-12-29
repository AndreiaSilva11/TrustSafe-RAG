import unittest
import tempfile
import os
import pandas as pd

from src.avaliacao import (
    avaliar_modelo,
    exportar_relatorio_previsoes,
    dividir_indices,
    exigir_base_revisada
)


class TestSemana3(unittest.TestCase):

    def test_matriz_confusao_3x3(self):
        resultado = avaliar_modelo(
            ["A", "A", "B", "B", "C", "C"],
            ["A", "B", "B", "B", "A", "C"]
        )
        self.assertEqual(resultado["matriz_confusao"].shape, (3, 3))

    def test_classe_ausente(self):
        resultado = avaliar_modelo(
            ["A", "A", "B", "B"],
            ["A", "B", "B", "B"]
        )
        self.assertEqual(len(resultado["recall_por_classe"]), 3)

    def test_exportacao_relatorio(self):
        dados = pd.DataFrame({
            "ID": ["T001"],
            "seed_group": ["G1"],
            "y_true": ["A"],
            "y_pred": ["A"],
            "modelo": ["modelo_demo_v1"],
            "particao": ["teste"],
            "semente": [42],
            "versao": ["semana3_v1"]
        })

        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "relatorio.csv")
            exportar_relatorio_previsoes(dados, caminho)
            self.assertTrue(os.path.exists(caminho))
            
    def test_bloqueia_id_nao_toy(self):
        dados = pd.DataFrame({
            "ID": ["Q001"],
            "seed_group": ["G1"],
            "y_true": ["A"],
            "y_pred": ["A"],
            "modelo": ["modelo_demo_v1"],
            "particao": ["teste"],
            "semente": [42],
            "versao": ["semana3_v1"]
        })

        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, "relatorio.csv")
            with self.assertRaises(ValueError):
                exportar_relatorio_previsoes(dados, caminho)
    def test_divisao_reprodutivel(self):
        treino1, teste1 = dividir_indices(20, seed=42)
        treino2, teste2 = dividir_indices(20, seed=42)
        self.assertEqual(treino1, treino2)
        self.assertEqual(teste1, teste2)

    def test_bloqueia_base_nao_revisada(self):
        with self.assertRaises(PermissionError):
            exigir_base_revisada(["REVISADO", "PENDENTE"])

    def test_permite_base_revisada(self):
        self.assertTrue(
            exigir_base_revisada(["REVISADO", "REVISADO"])
        )


if __name__ == "__main__":
    unittest.main()
