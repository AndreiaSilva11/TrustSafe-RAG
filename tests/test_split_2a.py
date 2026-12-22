
import pandas as pd
import pytest

from src.split_2a import (
    carregar_dados,
    gerar_splits,
    SEED_PADRAO,
)


def test_carregar_dados():
    dados = carregar_dados()

    assert not dados.empty
    assert dados["id"].is_unique
    assert dados["grupo"].notna().all()


def test_grupos_nao_se_repetem_entre_particoes():
    dados = carregar_dados()

    for _, treino, teste in gerar_splits(dados):
        assert set(treino["grupo"]).isdisjoint(set(teste["grupo"]))


def test_ids_nao_se_repetem_entre_particoes():
    dados = carregar_dados()

    for _, treino, teste in gerar_splits(dados):
        assert set(treino["id"]).isdisjoint(set(teste["id"]))


def test_split_e_reproduzivel():
    dados = carregar_dados()

    primeira = list(gerar_splits(dados, seed=SEED_PADRAO))
    segunda = list(gerar_splits(dados, seed=SEED_PADRAO))

    for (_, treino1, teste1), (_, treino2, teste2) in zip(
        primeira, segunda
    ):
        assert treino1["id"].tolist() == treino2["id"].tolist()
        assert teste1["id"].tolist() == teste2["id"].tolist()


def test_grupos_ausentes_geram_erro():
    dados = carregar_dados()
    dados.loc[0, "grupo"] = None

    with pytest.raises(ValueError, match="grupos ausentes"):
        list(gerar_splits(dados))


def test_ids_duplicados_geram_erro():
    dados = carregar_dados()
    dados.loc[1, "id"] = dados.loc[0, "id"]

    with pytest.raises(ValueError, match="IDs precisam ser únicos"):
        list(gerar_splits(dados))


def test_distribuicao_classes_por_fold():
    dados = carregar_dados()

    for _, treino, teste in gerar_splits(dados):
        distribuicao_treino = (
            treino["risco"].value_counts().reindex(
                ["baixo", "moderado", "alto"], fill_value=0
            )
        )
        distribuicao_teste = (
            teste["risco"].value_counts().reindex(
                ["baixo", "moderado", "alto"], fill_value=0
            )
        )

        assert distribuicao_treino.sum() == len(treino)
        assert distribuicao_teste.sum() == len(teste)
        assert all(distribuicao_treino > 0)
        assert all(distribuicao_teste > 0)
