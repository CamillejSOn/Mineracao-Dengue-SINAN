
import pandas as pd
from pathlib import Path

arquivo = next(Path(".").rglob("*.parquet"))

df = pd.read_parquet(arquivo)

print("\n===== BASE DE DADOS SINAN - DENGUE 2025 =====")

print("\nQuantidade de registros:", df.shape[0])
print("Quantidade de atributos:", df.shape[1])

print("\n===== COLUNAS DA BASE =====")
print(df.columns.tolist())

print("\n===== PRIMEIROS REGISTROS =====")
print(df.head())

print("\n===== INFORMAÇÕES DA BASE =====")
df.info()
