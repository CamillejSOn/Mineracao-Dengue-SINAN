
import pandas as pd
import time
from mlxtend.frequent_patterns import apriori, association_rules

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

transacoes = df[colunas].eq(1)

categorias = pd.get_dummies(
    df[["CS_SEXO", "FAIXA_ETARIA"]],
    dtype=bool
)

transacoes = pd.concat(
    [transacoes, categorias],
    axis=1
)

print("\n===== ALGORITMO APRIORI =====")
print("Quantidade de transacoes:", len(transacoes))
print("Quantidade de itens:", len(transacoes.columns))

inicio = time.perf_counter()

itemsets = apriori(
    transacoes,
    min_support=0.01,
    use_colnames=True,
    max_len=3,
    low_memory=True
)

regras = association_rules(
    itemsets,
    metric="confidence",
    min_threshold=0.5
)

tempo = time.perf_counter() - inicio

regras = regras[regras["lift"] > 1].copy()

regras = regras.sort_values(
    by=["lift", "confidence"],
    ascending=False
)

regras["antecedents"] = regras["antecedents"].apply(
    lambda x: ", ".join(sorted(x))
)

regras["consequents"] = regras["consequents"].apply(
    lambda x: ", ".join(sorted(x))
)

resultado = regras[
    ["antecedents", "consequents",
     "support", "confidence", "lift"]
]

print("\nItemsets frequentes:", len(itemsets))
print("Regras encontradas:", len(resultado))
print(f"Tempo de execucao: {tempo:.4f} segundos")

print("\n===== 20 MELHORES REGRAS =====")
print(resultado.head(20).to_string(index=False))

resultado.to_csv(
    "regras_apriori.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nResultados salvos com sucesso!")
