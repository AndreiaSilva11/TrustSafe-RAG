"""Treinamento e avaliação demonstrativa dos classificadores do TrustSafe-RAG.

Uso exclusivo com dados demonstrativos sintéticos. Não utilizar para diagnóstico,
triagem clínica ou decisões sobre pessoas.
"""
from pathlib import Path

import pandas as pd
from sklearn.dummy import DummyClassifier
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import StratifiedGroupKFold
from sklearn.pipeline import Pipeline
from sklearn.svm import LinearSVC

from src.avaliacao import avaliar_modelo, exportar_relatorio_previsoes

CLASSES = ["baixo", "moderado", "alto"]
SEED_PADRAO = 42


def carregar_dados_demo(caminho=None):
    if caminho is None:
        caminho = (
            Path(__file__).resolve().parents[1]
            / "data" / "demo" / "consultas_demo_nao_clinicas.csv"
        )
    dados = pd.read_csv(caminho)

    obrigatorias = {"id", "consulta", "risco", "grupo"}
    faltantes = obrigatorias - set(dados.columns)
    if faltantes:
        raise ValueError(f"Colunas ausentes no CSV: {sorted(faltantes)}")
    if dados.empty:
        raise ValueError("O conjunto demonstrativo está vazio.")
    if dados[list(obrigatorias)].isna().any().any():
        raise ValueError("Há valores ausentes nas colunas obrigatórias.")
    if not set(dados["risco"]).issubset(CLASSES):
        raise ValueError(f"Os rótulos devem ser: {CLASSES}")
    if dados["id"].duplicated().any():
        raise ValueError("Os IDs devem ser únicos.")
    return dados


def dividir_por_grupos(dados, n_splits=3, fold_teste=0, seed=SEED_PADRAO):
    """Split estratificado por grupos: um grupo nunca aparece nos dois lados."""
    obrigatorias = {"risco", "grupo"}
    if not obrigatorias.issubset(dados.columns):
        raise ValueError("O DataFrame precisa ter as colunas risco e grupo.")
    if dados["grupo"].isna().any():
        raise ValueError("Existem grupos ausentes.")
    if not 0 <= fold_teste < n_splits:
        raise ValueError("fold_teste deve estar entre 0 e n_splits - 1.")

    grupos_por_classe = dados.groupby("risco")["grupo"].nunique()
    if any(grupos_por_classe.get(c, 0) < n_splits for c in CLASSES):
        raise ValueError(
            "Cada classe precisa ter pelo menos n_splits grupos distintos."
        )

    splitter = StratifiedGroupKFold(
        n_splits=n_splits, shuffle=True, random_state=seed
    )
    X = dados["consulta"] if "consulta" in dados else dados["risco"]
    y = dados["risco"]
    grupos = dados["grupo"]

    for numero, (idx_treino, idx_teste) in enumerate(
        splitter.split(X, y, groups=grupos)
    ):
        if numero == fold_teste:
            treino = dados.iloc[idx_treino].copy()
            teste = dados.iloc[idx_teste].copy()
            if set(treino["grupo"]) & set(teste["grupo"]):
                raise RuntimeError("Vazamento: grupo presente em treino e teste.")
            return treino, teste

    raise RuntimeError("Não foi possível gerar a divisão solicitada.")


def criar_classificadores(seed=SEED_PADRAO):
    """Retorna os três pipelines solicitados."""
    return {
        "DummyClassifier": DummyClassifier(strategy="most_frequent"),
        "TF-IDF + Regressão Logística": Pipeline([
            ("tfidf", TfidfVectorizer(
                lowercase=True, strip_accents="unicode", ngram_range=(1, 2)
            )),
            ("classificador", LogisticRegression(
                max_iter=1000, class_weight="balanced", random_state=seed
            )),
        ]),
        "TF-IDF + SVM linear": Pipeline([
            ("tfidf", TfidfVectorizer(
                lowercase=True, strip_accents="unicode", ngram_range=(1, 2)
            )),
            ("classificador", LinearSVC(class_weight="balanced", random_state=seed)),
        ]),
    }


def avaliar_classificadores(dados=None, seed=SEED_PADRAO, fold_teste=0):
    """Treina, prevê e retorna métricas, matrizes e previsões dos três modelos."""
    if dados is None:
        dados = carregar_dados_demo()

    treino, teste = dividir_por_grupos(
        dados, n_splits=3, fold_teste=fold_teste, seed=seed
    )
    resultados = {}
    previsoes = []

    for nome, modelo in criar_classificadores(seed).items():
        modelo.fit(treino["consulta"], treino["risco"])
        predicoes = modelo.predict(teste["consulta"]).tolist()

        metricas = avaliar_modelo(
            teste["risco"].tolist(), predicoes, classes=CLASSES
        )
        metricas["matriz_confusao"] = confusion_matrix(
            teste["risco"], predicoes, labels=CLASSES
        )
        resultados[nome] = metricas

        for (_, linha), predicao in zip(teste.iterrows(), predicoes):
            previsoes.append({
                "ID": linha["id"],
                "seed_group": linha["grupo"],
                "y_true": linha["risco"],
                "y_pred": predicao,
                "modelo": nome,
                "particao": "teste",
                "semente": seed,
                "versao": "classificadores_demo_v1",
            })

    return {
        "treino": treino,
        "teste": teste,
        "metricas": resultados,
        "previsoes": pd.DataFrame(previsoes),
    }


if __name__ == "__main__":
    resultado = avaliar_classificadores()
    for nome, metricas in resultado["metricas"].items():
        print(f"\n{nome}")
        print(f"Balanced accuracy: {metricas['balanced_accuracy']:.4f}")
        print(f"Macro-F1: {metricas['macro_f1']:.4f}")
        print("Matriz de confusão:")
        print(metricas["matriz_confusao"])
    saida = Path("data/processed/previsoes_classificadores_demo.csv")
    saida.parent.mkdir(parents=True, exist_ok=True)
    exportar_relatorio_previsoes(resultado["previsoes"], saida)
    print(f"\nPrevisões salvas em: {saida}")
