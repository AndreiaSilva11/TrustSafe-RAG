
"""Split reproduzível por grupos para a Tarefa 2A.

Uso exclusivo com dados demonstrativos sintéticos.
Não utilizar para diagnóstico, triagem clínica ou decisões sobre pessoas.
"""

from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import Pipeline
from sklearn.metrics import balanced_accuracy_score


SEED_PADRAO = 42
CLASSES = ["baixo", "moderado", "alto"]


def carregar_dados(caminho=None):
    """Carrega e valida o conjunto demonstrativo."""
    if caminho is None:
        caminho = (
            Path(__file__).resolve().parents[1]
            / "data"
            / "demo"
            / "consultas_demo_nao_clinicas.csv"
        )

    dados = pd.read_csv(caminho)

    obrigatorias = {"id", "consulta", "risco", "grupo"}
    faltantes = obrigatorias - set(dados.columns)

    if faltantes:
        raise ValueError(f"Colunas ausentes: {sorted(faltantes)}")

    if dados.empty:
        raise ValueError("O conjunto de dados está vazio.")

    if dados[list(obrigatorias)].isna().any().any():
        raise ValueError("Existem valores ausentes nas colunas obrigatórias.")

    if dados["id"].duplicated().any():
        raise ValueError("Os IDs precisam ser únicos.")

    if not set(dados["risco"]).issubset(CLASSES):
        raise ValueError("Foram encontrados rótulos não reconhecidos.")

    return dados


def gerar_splits(dados, n_splits=3, seed=SEED_PADRAO):
    """Gera divisões reproduzíveis, mantendo grupos separados."""

    obrigatorias = {"id", "consulta", "risco", "grupo"}
    if not obrigatorias.issubset(dados.columns):
        raise ValueError("O DataFrame não possui todas as colunas necessárias.")

    if dados["grupo"].isna().any():
        raise ValueError("Existem grupos ausentes.")

    if dados["id"].duplicated().any():
        raise ValueError("Os IDs precisam ser únicos.")

    grupos_por_classe = dados.groupby("risco")["grupo"].nunique()

    if any(grupos_por_classe.get(classe, 0) < n_splits
           for classe in CLASSES):
        raise ValueError(
            "Cada classe precisa ter grupos suficientes para os folds."
        )

    separador = StratifiedGroupKFold(
        n_splits=n_splits,
        shuffle=True,
        random_state=seed
    )

    X = dados["consulta"]
    y = dados["risco"]
    grupos = dados["grupo"]

    for numero, (idx_treino, idx_teste) in enumerate(
        separador.split(X, y, groups=grupos),
        start=1
    ):
        treino = dados.iloc[idx_treino].copy()
        teste = dados.iloc[idx_teste].copy()

        # Verifica se os IDs estão separados.
        assert set(treino["id"]).isdisjoint(set(teste["id"]))

        # Verifica se nenhum grupo aparece nos dois conjuntos.
        assert set(treino["grupo"]).isdisjoint(set(teste["grupo"]))

        yield numero, treino, teste


def avaliar_splits(dados, n_splits=3, seed=SEED_PADRAO):
    """Avalia cada fold ajustando o TF-IDF somente no treino."""

    resultados = []

    for numero, treino, teste in gerar_splits(
        dados, n_splits=n_splits, seed=seed
    ):
        modelo = Pipeline([
            ("tfidf", TfidfVectorizer(
                lowercase=True,
                strip_accents="unicode",
                ngram_range=(1, 2)
            )),
            ("classificador", LogisticRegression(
                max_iter=1000,
                class_weight="balanced",
                random_state=seed
            ))
        ])

        # O TF-IDF é ajustado somente com os textos de treino.
        modelo.fit(treino["consulta"], treino["risco"])

        # O conjunto de teste é usado somente para avaliação.
        previsoes = modelo.predict(teste["consulta"])

        resultados.append({
            "fold": numero,
            "seed": seed,
            "distribuicao_treino": treino["risco"].value_counts().reindex(CLASSES, fill_value=0).to_dict(),
            "distribuicao_teste": teste["risco"].value_counts().reindex(CLASSES, fill_value=0).to_dict(),
            "ids_treino": treino["id"].tolist(),
            "ids_teste": teste["id"].tolist(),
            "grupos_treino": sorted(treino["grupo"].unique().tolist()),
            "grupos_teste": sorted(teste["grupo"].unique().tolist()),
            "balanced_accuracy": balanced_accuracy_score(
                teste["risco"], previsoes
            )
        })

    return pd.DataFrame(resultados)


if __name__ == "__main__":
    dados = carregar_dados()
    resultados = avaliar_splits(dados)

    print("Resultado dos splits reproduzíveis:")
    print(resultados.to_string(index=False))
