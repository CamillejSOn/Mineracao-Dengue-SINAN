
import pandas as pd
import numpy as np
import time
from mlxtend.frequent_patterns import (
    apriori, fpgrowth, association_rules
)

df = pd.read_csv("base_tratada.csv")

colunas = [
    "FEBRE", "MIALGIA", "CEFALEIA", "EXANTEMA",
    "VOMITO", "NAUSEA", "DOR_COSTAS", "CONJUNTVIT",
    "ARTRITE", "ARTRALGIA", "PETEQUIA_N",
    "LEUCOPENIA", "DOR_RETRO", "DIABETES",
    "HEMATOLOG", "HEPATOPAT", "RENAL",
    "HIPERTENSA", "AUTO_IMUNE"
]

df = df.dropna(
    subset=colunas + ["CS_SEXO", "FAIXA_ETARIA"]
).copy()

transacoes = pd.concat([
    df[colunas].eq(1),
    pd.get_dummies(
        df[["CS_SEXO", "FAIXA_ETARIA"]],
        dtype=bool
    )
], axis=1)

def executar_algoritmo(nome):
    inicio = time.perf_counter()

    if nome == "Apriori":
        itemsets = apriori(
            transacoes,
            min_support=0.01,
            use_colnames=True,
            max_len=3,
            low_memory=True
        )
    else:
        itemsets = fpgrowth(
            transacoes,
            min_support=0.01,
            use_colnames=True,
            max_len=3
        )

    regras = association_rules(
        itemsets,
        metric="confidence",
        min_threshold=0.5
    )

    tempo = time.perf_counter() - inicio

    regras = regras[regras["lift"] > 1].copy()

    return tempo, itemsets, regras

resultados = []

for nome in ["Apriori", "FP-Growth"]:
    executar_algoritmo(nome)

for i in range(5):
    print(f"\n===== EXECUCAO {i + 1} =====")

    ordem = (
        ["Apriori", "FP-Growth"]
        if i % 2 == 0
        else ["FP-Growth", "Apriori"]
    )

    for nome in ordem:
        tempo, itemsets, regras = executar_algoritmo(nome)

        resultados.append({
            "Algoritmo": nome,
            "Execucao": i + 1,
            "Tempo": tempo,
            "Itemsets": len(itemsets),
            "Regras": len(regras)
        })

        print(f"{nome}: {tempo:.4f} segundos")

resultados = pd.DataFrame(resultados)

resumo = resultados.groupby("Algoritmo").agg(
    Tempo_Medio=("Tempo", "mean"),
    Desvio_Padrao=("Tempo", "std"),
    Tempo_Minimo=("Tempo", "min"),
    Tempo_Maximo=("Tempo", "max"),
    Itemsets=("Itemsets", "first"),
    Regras=("Regras", "first")
).reset_index()

print("\n===== COMPARACAO FINAL =====")
print(resumo.round(4).to_string(index=False))

ap = pd.read_csv("regras_apriori.csv")
fp = pd.read_csv("regras_fpgrowth.csv")

chaves = ["antecedents", "consequents"]

ap = ap.sort_values(chaves).reset_index(drop=True)
fp = fp.sort_values(chaves).reset_index(drop=True)

mesmas_regras = ap[chaves].equals(fp[chaves])

metricas = ["support", "confidence", "lift"]

mesmas_metricas = mesmas_regras and np.allclose(
    ap[metricas].to_numpy(),
    fp[metricas].to_numpy(),
    rtol=1e-9,
    atol=1e-12
)

print("\n===== VALIDACAO DOS RESULTADOS =====")
print("Regras identicas:", mesmas_regras)
print("Metricas equivalentes:", mesmas_metricas)

resultados.to_csv(
    "tempos_execucao.csv",
    index=False,
    encoding="utf-8-sig"
)

resumo.to_csv(
    "comparacao_algoritmos.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nComparacao salva com sucesso!")
