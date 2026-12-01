
import pandas as pd
from pathlib import Path

arquivo = next(Path(".").rglob("*.parquet"))

colunas = [
    "SG_UF", "NU_ANO", "NU_IDADE_N", "CS_SEXO",
    "FEBRE", "MIALGIA", "CEFALEIA", "EXANTEMA",
    "VOMITO", "NAUSEA", "DOR_COSTAS", "CONJUNTVIT",
    "ARTRITE", "ARTRALGIA", "PETEQUIA_N",
    "LEUCOPENIA", "DOR_RETRO",
    "DIABETES", "HEMATOLOG", "HEPATOPAT",
    "RENAL", "HIPERTENSA", "AUTO_IMUNE",
    "HOSPITALIZ", "CLASSI_FIN", "EVOLUCAO"
]

df = pd.read_parquet(arquivo, columns=colunas)

print("Registros originais:", len(df))

df = df[df["SG_UF"].astype(str).str.strip() == "31"].copy()
df = df[df["NU_ANO"].astype(str).str.strip() == "2025"].copy()

print("\n===== BASE FILTRADA =====")
print("Registros de Minas Gerais:", len(df))
print("Quantidade de atributos:", len(df.columns))

df = df.replace(r"^\s*$", pd.NA, regex=True)

print("\n===== CLASSIFICACAO FINAL =====")
print(df["CLASSI_FIN"].value_counts(dropna=False))

print("\n===== HOSPITALIZACAO =====")
print(df["HOSPITALIZ"].value_counts(dropna=False))

print("\n===== EVOLUCAO =====")
print(df["EVOLUCAO"].value_counts(dropna=False))

df = df[df["CLASSI_FIN"].isin(["10", "11", "12"])].copy()

print("\n===== BASE APOS LIMPEZA =====")
print("Registros selecionados:", len(df))

print("\n===== VALORES AUSENTES REAIS (%) =====")
print((df.isna().mean() * 100).round(2))

print("\n===== IDADE =====")
print(df["NU_IDADE_N"].value_counts().head(15))

print("\n===== SEXO =====")
print(df["CS_SEXO"].value_counts(dropna=False))

print("\n===== FEBRE =====")
print(df["FEBRE"].value_counts(dropna=False))

print("\n===== DIABETES =====")
print(df["DIABETES"].value_counts(dropna=False))
