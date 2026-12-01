
import pandas as pd
from pathlib import Path

arquivo = Path("DENGBR25.parquet")

sintomas = [
    "FEBRE", "MIALGIA", "CEFALEIA", "EXANTEMA",
    "VOMITO", "NAUSEA", "DOR_COSTAS", "CONJUNTVIT",
    "ARTRITE", "ARTRALGIA", "PETEQUIA_N",
    "LEUCOPENIA", "DOR_RETRO"
]

comorbidades = [
    "DIABETES", "HEMATOLOG", "HEPATOPAT",
    "RENAL", "HIPERTENSA", "AUTO_IMUNE"
]

colunas = [
    "SG_UF", "NU_ANO", "NU_IDADE_N", "CS_SEXO",
    "CLASSI_FIN", "HOSPITALIZ", "EVOLUCAO"
] + sintomas + comorbidades

df = pd.read_parquet(arquivo, columns=colunas)

df = df.replace(r"^\s*$", pd.NA, regex=True)

df = df[
    (df["SG_UF"] == "31") &
    (df["NU_ANO"] == "2025") &
    (df["CLASSI_FIN"].isin(["10", "11", "12"]))
].copy()

def converter_idade(valor):
    if pd.isna(valor):
        return None

    valor = str(valor).strip()

    if len(valor) != 4 or not valor.isdigit():
        return None

    unidade = valor[0]
    idade = int(valor[1:])

    if unidade == "4" and idade <= 120:
        return idade
    if unidade == "3" and idade <= 11:
        return idade / 12
    if unidade == "2" and idade <= 31:
        return idade / 365.25
    if unidade == "1" and idade <= 23:
        return idade / 8766

    return None

df["IDADE"] = df["NU_IDADE_N"].apply(converter_idade)

df["FAIXA_ETARIA"] = pd.cut(
    df["IDADE"],
    bins=[0, 12, 18, 30, 45, 60, float("inf")],
    labels=[
        "0-11 anos",
        "12-17 anos",
        "18-29 anos",
        "30-44 anos",
        "45-59 anos",
        "60+ anos"
    ],
    right=False
)

df["CS_SEXO"] = df["CS_SEXO"].map({
    "F": "Feminino",
    "M": "Masculino"
})

for coluna in sintomas + comorbidades:
    df[coluna] = df[coluna].map({
        "1": 1,
        "2": 0
    }).astype("Int8")

df["HOSPITALIZ"] = df["HOSPITALIZ"].map({
    "1": 1,
    "2": 0
}).astype("Int8")

df["CLASSI_FIN"] = df["CLASSI_FIN"].map({
    "10": "Dengue",
    "11": "Dengue com sinais de alarme",
    "12": "Dengue grave"
})

df["EVOLUCAO"] = df["EVOLUCAO"].map({
    "1": "Cura",
    "2": "Obito por dengue",
    "3": "Obito por outras causas",
    "4": "Obito em investigacao"
})

df = df.drop(columns=[
    "SG_UF", "NU_ANO", "NU_IDADE_N"
])

print("\n===== BASE TRANSFORMADA =====")
print("Quantidade de registros:", len(df))
print("Quantidade de atributos:", len(df.columns))

print("\n===== FAIXAS ETARIAS =====")
print(df["FAIXA_ETARIA"].value_counts(dropna=False))

print("\n===== VALORES AUSENTES (%) =====")
print((df.isna().mean() * 100).round(2))

print("\n===== FREQUENCIA DOS SINTOMAS (%) =====")
print((df[sintomas].mean() * 100).sort_values(
    ascending=False
).round(2))

print("\n===== FREQUENCIA DAS COMORBIDADES (%) =====")
print((df[comorbidades].mean() * 100).sort_values(
    ascending=False
).round(2))

df.to_csv(
    "base_tratada.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nBase tratada salva com sucesso!")
