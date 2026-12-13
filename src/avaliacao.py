
import numpy as np
import random


def avaliar_modelo(y_real, y_previsto, classes=("A", "B", "C")):
    y_real = list(y_real)
    y_previsto = list(y_previsto)
    classes = list(classes)

    if len(y_real) != len(y_previsto):
        raise ValueError("As listas devem ter o mesmo tamanho.")

    if len(classes) != len(set(classes)):
        raise ValueError("As classes não podem ser repetidas.")

    if not y_real:
        raise ValueError("As listas de dados não podem estar vazias.")

    if any(valor not in classes for valor in y_real + y_previsto):
        raise ValueError("Foi encontrada uma classe não cadastrada.")

    n = len(classes)
    indices = {classe: i for i, classe in enumerate(classes)}
    matriz = np.zeros((n, n), dtype=int)

    for real, previsto in zip(y_real, y_previsto):
        matriz[indices[real], indices[previsto]] += 1

    precisao, recall, f1 = [], [], []

    for i in range(n):
        verdadeiros_positivos = matriz[i, i]
        falsos_positivos = matriz[:, i].sum() - verdadeiros_positivos
        falsos_negativos = matriz[i, :].sum() - verdadeiros_positivos

        p = (
            verdadeiros_positivos /
            (verdadeiros_positivos + falsos_positivos)
            if verdadeiros_positivos + falsos_positivos > 0 else 0.0
        )

        r = (
            verdadeiros_positivos /
            (verdadeiros_positivos + falsos_negativos)
            if verdadeiros_positivos + falsos_negativos > 0 else 0.0
        )

        f = 2 * p * r / (p + r) if p + r > 0 else 0.0

        precisao.append(p)
        recall.append(r)
        f1.append(f)

    macro_f1 = float(np.mean(f1))
    balanced_accuracy = float(np.mean(recall))

    # Compatibilidade com a Semana 3: classe C classificada como A.
    erros_prioritarios_C_para_A = (
        int(matriz[indices["C"], indices["A"]])
        if "C" in indices and "A" in indices else 0
    )

    # Métrica da Semana 4: classe alto classificada como baixo.
    erros_prioritarios_alto_para_baixo = (
        int(matriz[indices["alto"], indices["baixo"]])
        if "alto" in indices and "baixo" in indices else 0
    )

    return {
        "classes": classes,
        "matriz_confusao": matriz,
        "precisao_por_classe": precisao,
        "recall_por_classe": recall,
        "f1_por_classe": f1,
        "macro_f1": macro_f1,
        "balanced_accuracy": balanced_accuracy,
        "erros_prioritarios_C_para_A": erros_prioritarios_C_para_A,
        "erros_prioritarios_alto_para_baixo": erros_prioritarios_alto_para_baixo,
    }


def exportar_relatorio_previsoes(dados, caminho):
    import pandas as pd

    colunas = [
        "id", "grupo", "classe_referencia_toy", "predicao",
        "modelo", "particao", "seed", "versao_experimento"
    ]

    if not isinstance(dados, pd.DataFrame):
        raise TypeError("Os dados devem ser um DataFrame.")

    if not all(coluna in dados.columns for coluna in colunas):
        raise ValueError("Existem colunas obrigatórias ausentes.")

    if dados.empty:
        raise ValueError("O relatório não pode estar vazio.")

    if not dados["id"].astype(str).str.startswith("T").all():
        raise ValueError("O relatório deve utilizar somente IDs toy.")

    dados[colunas].to_csv(caminho, index=False, encoding="utf-8")
    return caminho


def dividir_indices(quantidade, proporcao_teste=0.2, seed=42):
    if quantidade < 2:
        raise ValueError("São necessários pelo menos dois registros.")

    if not 0 < proporcao_teste < 1:
        raise ValueError("A proporção de teste deve estar entre 0 e 1.")

    indices = list(range(quantidade))
    random.Random(seed).shuffle(indices)

    quantidade_teste = round(quantidade * proporcao_teste)
    quantidade_teste = max(1, min(quantidade - 1, quantidade_teste))

    teste = indices[:quantidade_teste]
    treino = indices[quantidade_teste:]

    return treino, teste


def exigir_base_revisada(status_revisao):
    status = list(status_revisao)

    if not status:
        raise ValueError("A base não possui registros para validação.")

    if any(str(s).strip().upper() != "REVISADO" for s in status):
        raise PermissionError(
            "Treinamento proibido: existem registros não revisados."
        )

    return True
