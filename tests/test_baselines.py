
import unittest
from pathlib import Path

from sklearn.dummy import DummyClassifier
from sklearn.pipeline import Pipeline

from src.baselines import (
    DEMO_ONLY,
    carregar_dados_demo,
    criar_baselines,
    treinar_baselines,
)


class TestBaselines(unittest.TestCase):

    def test_modo_demo_ativado(self):
        self.assertTrue(DEMO_ONLY)

    def test_conjunto_tem_30_registros(self):
        dados = carregar_dados_demo()
        self.assertEqual(len(dados), 30)

    def test_categorias_equilibradas(self):
        dados = carregar_dados_demo()
        distribuicao = dados["label"].value_counts().to_dict()
        self.assertEqual(distribuicao, {"A": 10, "B": 10, "C": 10})

    def test_ids_unicos(self):
        dados = carregar_dados_demo()
        self.assertTrue(dados["id"].is_unique)

    def test_grupos_de_parafrase_nao_vazios(self):
        dados = carregar_dados_demo()
        self.assertFalse(dados["seed_group"].isnull().any())

    def test_criacao_dos_tres_baselines(self):
        modelos = criar_baselines()
        self.assertEqual(
            set(modelos),
            {"E0_Dummy", "E1_Logistica", "E2_SVM"}
        )
        self.assertIsInstance(modelos["E0_Dummy"], DummyClassifier)
        self.assertIsInstance(modelos["E1_Logistica"], Pipeline)
        self.assertIsInstance(modelos["E2_SVM"], Pipeline)

    def test_treinamento_e_previsao(self):
        dados = carregar_dados_demo()
        modelos = treinar_baselines()
        for modelo in modelos.values():
            previsoes = modelo.predict(dados["text"])
            self.assertEqual(len(previsoes), 30)
            self.assertTrue(set(previsoes).issubset({"A", "B", "C"}))

    def test_bloqueia_csv_de_180_consultas(self):
        arquivo_restrito = (
            Path(__file__).resolve().parent.parent
            / "data" / "raw" / "consultas_mental_v04.csv"
        )
        if arquivo_restrito.exists():
            with self.assertRaises(PermissionError):
                carregar_dados_demo(arquivo_restrito)


if __name__ == "__main__":
    unittest.main()
