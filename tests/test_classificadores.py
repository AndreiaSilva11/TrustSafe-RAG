
import unittest
import pandas as pd
from sklearn.metrics import balanced_accuracy_score

from src.avaliacao import avaliar_modelo, exportar_relatorio_previsoes
from src.classificadores import (
    carregar_dados_demo, dividir_por_grupos, avaliar_classificadores
)

class TestMetricasCorrigidas(unittest.TestCase):
    def test_balanced_accuracy_ignora_classe_ausente_no_real(self):
        resultado = avaliar_modelo(
            ["baixo", "baixo", "moderado", "moderado"],
            ["baixo", "moderado", "moderado", "moderado"],
            classes=("baixo", "moderado", "alto"),
        )
        self.assertAlmostEqual(resultado["balanced_accuracy"], 0.75)

    def test_balanced_accuracy_com_tres_classes(self):
        resultado = avaliar_modelo(
            ["baixo", "baixo", "moderado", "moderado", "alto", "alto"],
            ["baixo", "moderado", "moderado", "moderado", "baixo", "alto"],
        )
        self.assertAlmostEqual(resultado["balanced_accuracy"], 2 / 3)

    def test_balanced_accuracy_corresponde_ao_sklearn(self):
        casos = [
            (
                ["baixo", "baixo", "moderado", "moderado"],
                ["baixo", "moderado", "moderado", "moderado"],
                ["baixo", "moderado", "alto"],
            ),
            (
                ["baixo", "baixo", "moderado", "moderado", "alto", "alto"],
                ["baixo", "moderado", "moderado", "moderado", "baixo", "alto"],
                ["baixo", "moderado", "alto"],
            ),
        ]

        for y_real, y_previsto, classes in casos:
            resultado = avaliar_modelo(
                y_real,
                y_previsto,
                classes=classes,
            )

            esperado = balanced_accuracy_score(y_real, y_previsto)

            self.assertAlmostEqual(
                resultado["balanced_accuracy"],
                esperado,
            )
class TestClassificadores(unittest.TestCase):
    def setUp(self):
        self.dados = carregar_dados_demo()

    def test_dataset_demo_tem_tres_classes(self):
        self.assertEqual(set(self.dados["risco"]), {"baixo", "moderado", "alto"})
        self.assertTrue(self.dados["id"].is_unique)

    def test_grupos_nao_vazam_entre_particoes(self):
        treino, teste = dividir_por_grupos(self.dados, seed=42)
        self.assertFalse(set(treino["grupo"]) & set(teste["grupo"]))

    def test_divisao_reproduzivel(self):
        treino1, teste1 = dividir_por_grupos(self.dados, seed=42)
        treino2, teste2 = dividir_por_grupos(self.dados, seed=42)
        self.assertEqual(treino1["id"].tolist(), treino2["id"].tolist())
        self.assertEqual(teste1["id"].tolist(), teste2["id"].tolist())

    def test_tres_modelos_geram_metricas_e_previsoes(self):
        resultado = avaliar_classificadores(self.dados, seed=42)
        self.assertEqual(len(resultado["metricas"]), 3)
        self.assertEqual(len(resultado["previsoes"]), 3 * len(resultado["teste"]))
        for metricas in resultado["metricas"].values():
            self.assertEqual(metricas["matriz_confusao"].shape, (3, 3))
            self.assertGreaterEqual(metricas["balanced_accuracy"], 0)
            self.assertLessEqual(metricas["balanced_accuracy"], 1)

    def test_exportacao_tem_colunas_padronizadas(self):
        import tempfile
        from pathlib import Path

        resultado = avaliar_classificadores(self.dados, seed=42)
        previsoes = resultado["previsoes"]

        with tempfile.TemporaryDirectory() as pasta:
            caminho = Path(pasta) / "previsoes.csv"
            exportar_relatorio_previsoes(previsoes, caminho)

            arquivo = pd.read_csv(caminho)

        colunas_esperadas = [
            "ID", "seed_group", "y_true", "y_pred",
            "modelo", "particao", "semente", "versao"
        ]

        self.assertEqual(arquivo.columns.tolist(), colunas_esperadas)
        self.assertEqual(len(arquivo), len(previsoes))

    def test_exportacao_rejeita_id_nao_toy(self):
        resultado = avaliar_classificadores(self.dados, seed=42)
        previsoes = resultado["previsoes"].copy()
        previsoes.loc[previsoes.index[0], "ID"] = "Q001"

        with self.assertRaises(ValueError):
            exportar_relatorio_previsoes(previsoes, "previsoes.csv")


if __name__ == "__main__":
    unittest.main()
