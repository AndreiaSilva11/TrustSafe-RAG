
"""Testes automatizados dos classificadores demonstrativos do TrustSafe-RAG."""

import unittest
import pandas as pd

from sklearn.dummy import DummyClassifier
from sklearn.pipeline import Pipeline

from src.classificadores import (
    CLASSES,
    carregar_dados_demo,
    dividir_por_grupos,
    criar_classificadores,
    avaliar_classificadores,
)
from src.avaliacao import avaliar_modelo


class TestClassificadores(unittest.TestCase):

    def setUp(self):
        self.dados = carregar_dados_demo()

    def test_carregar_base_demo(self):
        """Verifica a estrutura e o conteúdo da base demonstrativa."""
        self.assertEqual(len(self.dados), 18)
        self.assertTrue(
            {"id", "consulta", "risco", "grupo"}.issubset(self.dados.columns)
        )
        self.assertFalse(self.dados.isnull().any().any())
        self.assertTrue(self.dados["id"].is_unique)
        self.assertEqual(set(self.dados["risco"]), set(CLASSES))

    def test_divisao_sem_vazamento_de_grupos(self):
        """Um mesmo grupo não pode aparecer no treino e no teste."""
        treino, teste = dividir_por_grupos(self.dados)

        grupos_treino = set(treino["grupo"])
        grupos_teste = set(teste["grupo"])

        self.assertTrue(grupos_treino.isdisjoint(grupos_teste))
        self.assertGreater(len(treino), 0)
        self.assertGreater(len(teste), 0)

    def test_divisao_reprodutivel(self):
        """A mesma semente deve gerar a mesma divisão."""
        treino1, teste1 = dividir_por_grupos(self.dados, seed=42)
        treino2, teste2 = dividir_por_grupos(self.dados, seed=42)

        self.assertEqual(
            treino1["id"].tolist(), treino2["id"].tolist()
        )
        self.assertEqual(
            teste1["id"].tolist(), teste2["id"].tolist()
        )

    def test_divisao_com_semente_diferente(self):
        """Verifica que a função aceita outra semente."""
        treino, teste = dividir_por_grupos(self.dados, seed=10)

        self.assertGreater(len(treino), 0)
        self.assertGreater(len(teste), 0)
        self.assertTrue(
            set(treino["grupo"]).isdisjoint(set(teste["grupo"]))
        )

    def test_criacao_dos_tres_classificadores(self):
        """Confere a existência dos três modelos solicitados."""
        modelos = criar_classificadores()

        esperados = {
            "DummyClassifier",
            "TF-IDF + Regressão Logística",
            "TF-IDF + SVM linear",
        }

        self.assertEqual(set(modelos.keys()), esperados)
        self.assertIsInstance(
            modelos["DummyClassifier"], DummyClassifier
        )
        self.assertIsInstance(
            modelos["TF-IDF + Regressão Logística"], Pipeline
        )
        self.assertIsInstance(
            modelos["TF-IDF + SVM linear"], Pipeline
        )

    def test_avaliacao_dos_classificadores(self):
        """Verifica treinamento, previsões e métricas."""
        resultado = avaliar_classificadores(self.dados)

        self.assertEqual(
            len(resultado["metricas"]), 3
        )
        self.assertIsInstance(
            resultado["previsoes"], pd.DataFrame
        )

        colunas = {
            "id", "grupo", "classe_referencia_toy",
            "predicao", "modelo", "particao", "seed",
            "versao_experimento",
        }
        self.assertTrue(
            colunas.issubset(resultado["previsoes"].columns)
        )

        for metricas in resultado["metricas"].values():
            self.assertIn("balanced_accuracy", metricas)
            self.assertIn("macro_f1", metricas)
            self.assertEqual(
                metricas["matriz_confusao"].shape, (3, 3)
            )

    def test_previsoes_utilizam_classes_validas(self):
        """As previsões devem utilizar apenas os três rótulos."""
        resultado = avaliar_classificadores(self.dados)

        previsoes = set(resultado["previsoes"]["predicao"])

        self.assertTrue(previsoes.issubset(set(CLASSES)))

    def test_balanced_accuracy(self):
        """Confere o cálculo da média dos recalls por classe."""
        reais = [
            "baixo", "baixo",
            "moderado", "moderado",
            "alto", "alto",
        ]
        previstos = [
            "baixo", "moderado",
            "moderado", "alto",
            "alto", "baixo",
        ]

        resultado = avaliar_modelo(
            reais, previstos, classes=CLASSES
        )

        self.assertAlmostEqual(
            resultado["balanced_accuracy"], 0.5
        )

    def test_balanced_accuracy_perfeita(self):
        """Uma previsão totalmente correta deve ter valor 1."""
        reais = ["baixo", "moderado", "alto"]
        resultado = avaliar_modelo(
            reais, reais, classes=CLASSES
        )

        self.assertEqual(resultado["balanced_accuracy"], 1.0)
        self.assertEqual(resultado["macro_f1"], 1.0)

    def test_avaliacao_rejeita_tamanhos_diferentes(self):
        """Não deve aceitar listas de tamanhos diferentes."""
        with self.assertRaises(ValueError):
            avaliar_modelo(
                ["baixo", "alto"],
                ["baixo"],
                classes=CLASSES,
            )

    def test_avaliacao_rejeita_classe_invalida(self):
        """Não deve aceitar rótulos fora das classes cadastradas."""
        with self.assertRaises(ValueError):
            avaliar_modelo(
                ["baixo", "invalido"],
                ["baixo", "alto"],
                classes=CLASSES,
            )

    def test_avaliacao_rejeita_dados_vazios(self):
        """Não deve calcular métricas com listas vazias."""
        with self.assertRaises(ValueError):
            avaliar_modelo([], [], classes=CLASSES)

    def test_avaliacao_rejeita_classes_repetidas(self):
        """Não deve aceitar classes duplicadas."""
        with self.assertRaises(ValueError):
            avaliar_modelo(
                ["baixo"], ["baixo"],
                classes=["baixo", "baixo"],
            )


if __name__ == "__main__":
    unittest.main()
