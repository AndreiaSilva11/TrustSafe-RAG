
from pathlib import Path
import sys

import numpy as np
import pandas as pd
import sklearn

from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC


# Configurações do experimento demonstrativo
DEMO_ONLY = True
SEED_PADRAO = 42

VERSOES = {
    "python": sys.version.split()[0],
    "scikit_learn": sklearn.__version__,
    "pandas": pd.__version__,
    "numpy": np.__version__,
}

# Única fonte autorizada para este módulo
PROJETO = Path(__file__).resolve().parent.parent
ARQUIVO_DEMO = (
    PROJETO / "tests" / "fixtures" / "dados_demo.csv"
).resolve()


def validar_fonte_demo(caminho):
    """Aceita exclusivamente o fixture neutro autorizado."""
    if not DEMO_ONLY:
        raise PermissionError("O modo DEMO_ONLY precisa estar ativado.")

    caminho = Path(caminho).resolve()

    if caminho != ARQUIVO_DEMO:
        raise PermissionError(
            "Treinamento bloqueado: somente "
            "tests/fixtures/dados_demo.csv é permitido."
        )

    if not caminho.is_file():
        raise FileNotFoundError(
            f"Arquivo demonstrativo não encontrado: {caminho}"
        )

    return caminho


def carregar_dados_demo(caminho=ARQUIVO_DEMO):
    """Carrega e valida exclusivamente os dados demonstrativos."""
    caminho = validar_fonte_demo(caminho)
    dados = pd.read_csv(caminho)

    colunas_esperadas = {"id", "text", "label", "seed_group"}

    if not colunas_esperadas.issubset(dados.columns):
        raise ValueError("O CSV não possui todas as colunas esperadas.")

    if dados[list(colunas_esperadas)].isnull().any().any():
        raise ValueError("O conjunto demonstrativo possui valores ausentes.")

    if dados["id"].duplicated().any():
        raise ValueError("Existem IDs duplicados.")

    if not set(dados["label"]).issubset({"A", "B", "C"}):
        raise ValueError("Foram encontradas categorias não permitidas.")

    return dados


def criar_baselines(seed=SEED_PADRAO):
    """Cria os três classificadores com parâmetros explícitos."""

    modelos = {
        "E0_Dummy": DummyClassifier(
            strategy="most_frequent",
            random_state=seed
        ),

        "E1_Logistica": Pipeline([
            ("tfidf", TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 1),
                strip_accents=None
            )),
            ("classificador", LogisticRegression(
                C=1.0,
                max_iter=1000,
                class_weight=None,
                solver="lbfgs",
                random_state=seed
            ))
        ]),

        "E2_SVM": Pipeline([
            ("tfidf", TfidfVectorizer(
                lowercase=True,
                ngram_range=(1, 1),
                strip_accents=None
            )),
            ("classificador", LinearSVC(
                C=1.0,
                max_iter=1000,
                class_weight=None,
                random_state=seed
            ))
        ])
    }

    return modelos


def treinar_baselines(caminho=ARQUIVO_DEMO, seed=SEED_PADRAO):
    """
    Treina apenas com a fonte demonstrativa autorizada.
    A coluna text é a única entrada; label é o alvo.
    IDs e grupos não são usados como atributos.
    """
    dados = carregar_dados_demo(caminho)
    X = dados["text"]
    y = dados["label"]

    modelos = criar_baselines(seed)

    for modelo in modelos.values():
        modelo.fit(X, y)

    return modelos


if __name__ == "__main__":
    dados = carregar_dados_demo()
    modelos = treinar_baselines()

    print("Modo demonstrativo:", DEMO_ONLY)
    print("Registros:", len(dados))
    print("Distribuição:")
    print(dados["label"].value_counts().sort_index())
    print("\\nModelos treinados:")
    for nome in modelos:
        print("-", nome)

    print("\\nVersões do ambiente:")
    for biblioteca, versao in VERSOES.items():
        print(f"{biblioteca}: {versao}")
