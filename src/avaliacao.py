
import numpy as np
import random

def avaliar_modelo(y_real, y_previsto, classes=None):
    """Calcula métricas multiclasse e expõe seus denominadores."""
    y_real = list(y_real)
    y_previsto = list(y_previsto)

    if len(y_real) != len(y_previsto):
        raise ValueError("As listas devem ter o mesmo tamanho.")
    if not y_real:
        raise ValueError("As listas de dados não podem estar vazias.")

    if classes is None:
        observadas = set(y_real) | set(y_previsto)
        if observadas.issubset({"A", "B", "C"}):
            classes = ["A", "B", "C"]
        else:
            classes = sorted(observadas)
    else:
        classes = list(classes)

    if len(classes) != len(set(classes)):
        raise ValueError("As classes não podem ser repetidas.")
    if not classes:
        raise ValueError("É necessário informar pelo menos uma classe.")
    if any(v not in classes for v in y_real + y_previsto):
        raise ValueError("Foi encontrada uma classe não cadastrada.")

    indices = {classe: i for i, classe in enumerate(classes)}
    matriz = np.zeros((len(classes), len(classes)), dtype=int)

    for real, previsto in zip(y_real, y_previsto):
        matriz[indices[real], indices[previsto]] += 1

    precisao, recall, f1 = [], [], []
    vp_por_classe, fp_por_classe, fn_por_classe = [], [], []
    suporte_por_classe = []
    denominador_precisao_por_classe = []
    denominador_recall_por_classe = []
    recalls_classes_presentes = []

    for i in range(len(classes)):
        vp = int(matriz[i, i])
        fp = int(matriz[:, i].sum() - vp)
        fn = int(matriz[i, :].sum() - vp)

        denominador_precisao = vp + fp
        suporte = int(matriz[i, :].sum())
        denominador_recall = suporte

        p = vp / denominador_precisao if denominador_precisao else 0.0
        r = vp / denominador_recall if denominador_recall else 0.0
        f = 2 * p * r / (p + r) if p + r else 0.0

        vp_por_classe.append(vp)
        fp_por_classe.append(fp)
        fn_por_classe.append(fn)
        suporte_por_classe.append(suporte)
        denominador_precisao_por_classe.append(denominador_precisao)
        denominador_recall_por_classe.append(denominador_recall)

        precisao.append(float(p))
        recall.append(float(r))
        f1.append(float(f))

        if suporte > 0:
            recalls_classes_presentes.append(r)

    balanced_accuracy = float(np.mean(recalls_classes_presentes))
    macro_f1 = float(np.mean(f1))

    erros_prioritarios_C_para_A = (
        int(matriz[indices["C"], indices["A"]])
        if "C" in indices and "A" in indices else 0
    )

    erros_alto_para_baixo = (
        int(matriz[indices["alto"], indices["baixo"]])
        if "alto" in indices and "baixo" in indices else 0
    )

    return {
        "classes": classes,
        "matriz_confusao": matriz,
        "vp_por_classe": vp_por_classe,
        "fp_por_classe": fp_por_classe,
        "fn_por_classe": fn_por_classe,
        "suporte_por_classe": suporte_por_classe,
        "denominador_precisao_por_classe": denominador_precisao_por_classe,
        "denominador_recall_por_classe": denominador_recall_por_classe,
        "precisao_por_classe": precisao,
        "recall_por_classe": recall,
        "f1_por_classe": f1,
        "macro_f1": macro_f1,
        "balanced_accuracy": balanced_accuracy,
        "erros_prioritarios_C_para_A": erros_prioritarios_C_para_A,
        "erros_prioritarios_alto_para_baixo": erros_alto_para_baixo,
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
    """Divisão simples legada por índice."""
    if quantidade < 2:
        raise ValueError("São necessários pelo menos dois registros.")
    if not 0 < proporcao_teste < 1:
        raise ValueError("A proporção de teste deve estar entre 0 e 1.")

    indices = list(range(quantidade))
    random.Random(seed).shuffle(indices)

    quantidade_teste = round(quantidade * proporcao_teste)
    quantidade_teste = max(1, min(quantidade - 1, quantidade_teste))

    return indices[quantidade_teste:], indices[:quantidade_teste]


def exigir_base_revisada(status_revisao):
    status = list(status_revisao)

    if not status:
        raise ValueError("A base não possui registros para validação.")
    if any(str(s).strip().upper() != "REVISADO" for s in status):
        raise PermissionError(
            "Treinamento proibido: existem registros não revisados."
        )

    return True
