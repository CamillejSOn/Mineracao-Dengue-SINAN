
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

pasta = Path("graficos")
pasta.mkdir(exist_ok=True)

sns.set_theme(style="whitegrid", palette="deep")

plt.rcParams.update({
    "figure.dpi": 150,
    "savefig.dpi": 300,
    "font.size": 11,
    "axes.titlesize": 16,
    "axes.labelsize": 12,
    "axes.titleweight": "bold"
})

df = pd.read_csv("base_tratada.csv")
regras = pd.read_csv("regras_apriori.csv")
tempos = pd.read_csv("tempos_execucao.csv")
comparacao = pd.read_csv("comparacao_algoritmos.csv")

sintomas = {
    "FEBRE": "Febre",
    "MIALGIA": "Dor muscular",
    "CEFALEIA": "Dor de cabeça",
    "EXANTEMA": "Exantema",
    "VOMITO": "Vômito",
    "NAUSEA": "Náusea",
    "DOR_COSTAS": "Dor nas costas",
    "CONJUNTVIT": "Conjuntivite",
    "ARTRITE": "Artrite",
    "ARTRALGIA": "Dor articular",
    "PETEQUIA_N": "Petéquias",
    "LEUCOPENIA": "Leucopenia",
    "DOR_RETRO": "Dor retroorbital"
}

comorbidades = {
    "DIABETES": "Diabetes",
    "HEMATOLOG": "Doenças hematológicas",
    "HEPATOPAT": "Hepatopatias",
    "RENAL": "Doença renal",
    "HIPERTENSA": "Hipertensão",
    "AUTO_IMUNE": "Doenças autoimunes"
}

def salvar(nome):
    plt.tight_layout()
    plt.savefig(pasta / f"{nome}.png", bbox_inches="tight")
    plt.savefig(pasta / f"{nome}.pdf", bbox_inches="tight")
    plt.close()

def grafico_frequencia(dicionario, titulo, nome, cor):
    valores = (
        df[list(dicionario)]
        .mean()
        .mul(100)
        .rename(index=dicionario)
        .sort_values()
    )

    fig, ax = plt.subplots(figsize=(11, 7))

    barras = ax.barh(
        valores.index,
        valores.values,
        color=cor
    )

    ax.bar_label(
        barras,
        labels=[f"{v:.2f}%" for v in valores],
        padding=5
    )

    ax.set_xlim(0, valores.max() * 1.2)
    ax.set_title(titulo, pad=18)
    ax.set_xlabel("Frequência (%)")
    ax.set_ylabel("")

    salvar(nome)

grafico_frequencia(
    sintomas,
    "Frequência dos sintomas de dengue",
    "01_frequencia_sintomas",
    "#2878B5"
)

grafico_frequencia(
    comorbidades,
    "Frequência das comorbidades",
    "02_frequencia_comorbidades",
    "#168AAD"
)

ordem = [
    "0-11 anos",
    "12-17 anos",
    "18-29 anos",
    "30-44 anos",
    "45-59 anos",
    "60+ anos"
]

idades = df["FAIXA_ETARIA"].value_counts().reindex(ordem)

fig, ax = plt.subplots(figsize=(10, 6))

barras = ax.bar(
    idades.index,
    idades.values,
    color="#2878B5"
)

ax.bar_label(
    barras,
    labels=[
        f"{v:,}".replace(",", ".")
        for v in idades.values
    ],
    padding=4
)

ax.set_ylim(0, idades.max() * 1.2)
ax.set_title("Distribuição por faixa etária")
ax.set_xlabel("Faixa etária")
ax.set_ylabel("Quantidade de registros")

salvar("03_faixa_etaria")

sexo = df["CS_SEXO"].fillna("Ignorado").value_counts()

plt.figure(figsize=(8, 6))

plt.pie(
    sexo.values,
    labels=sexo.index,
    autopct="%1.1f%%",
    startangle=90,
    colors=["#E07A9F", "#2878B5", "#B0B0B0"],
    wedgeprops={"width": 0.45, "edgecolor": "white"}
)

plt.title("Distribuição dos registros por sexo")

salvar("04_distribuicao_sexo")

nomes = {
    **sintomas,
    **comorbidades,
    "CS_SEXO_Feminino": "Sexo feminino",
    "CS_SEXO_Masculino": "Sexo masculino",
    "FAIXA_ETARIA_0-11 anos": "0-11 anos",
    "FAIXA_ETARIA_12-17 anos": "12-17 anos",
    "FAIXA_ETARIA_18-29 anos": "18-29 anos",
    "FAIXA_ETARIA_30-44 anos": "30-44 anos",
    "FAIXA_ETARIA_45-59 anos": "45-59 anos",
    "FAIXA_ETARIA_60+ anos": "60+ anos"
}

def traduzir(valor):
    return " + ".join(
        nomes.get(item.strip(), item.strip())
        for item in valor.split(",")
    )

regras["Regra"] = (
    regras["antecedents"].apply(traduzir)
    + " → "
    + regras["consequents"].apply(traduzir)
)

top = regras.nlargest(10, "lift").sort_values("lift")

fig, ax = plt.subplots(figsize=(13, 8))

barras = ax.barh(
    top["Regra"],
    top["lift"],
    color="#168AAD"
)

ax.bar_label(
    barras,
    fmt="%.2f",
    padding=5
)

ax.set_xlim(0, top["lift"].max() * 1.2)
ax.set_title("Dez principais regras de associação por lift")
ax.set_xlabel("Lift")
ax.set_ylabel("")

salvar("05_principais_regras")

plt.figure(figsize=(10, 7))

sns.scatterplot(
    data=regras,
    x="support",
    y="confidence",
    hue="lift",
    size="lift",
    palette="viridis",
    sizes=(20, 180),
    alpha=0.75
)

plt.title("Distribuição das regras de associação")
plt.xlabel("Suporte")
plt.ylabel("Confiança")

salvar("06_dispersao_regras")

fig, ax = plt.subplots(figsize=(8, 6))

barras = ax.bar(
    comparacao["Algoritmo"],
    comparacao["Tempo_Medio"],
    yerr=comparacao["Desvio_Padrao"],
    capsize=7,
    color=["#168AAD", "#E09F3E"]
)

ax.bar_label(
    barras,
    fmt="%.4f s",
    padding=20
)

ax.set_ylim(
    0,
    (
        comparacao["Tempo_Medio"]
        + comparacao["Desvio_Padrao"]
    ).max() * 1.25
)

ax.set_title("Tempo médio de execução dos algoritmos")
ax.set_ylabel("Tempo em segundos")

salvar("07_comparacao_algoritmos")

plt.figure(figsize=(10, 6))

sns.lineplot(
    data=tempos,
    x="Execucao",
    y="Tempo",
    hue="Algoritmo",
    marker="o",
    linewidth=2.5
)

plt.title("Desempenho dos algoritmos em cinco execuções")
plt.xlabel("Execução")
plt.ylabel("Tempo em segundos")
plt.xticks(range(1, 6))

salvar("08_tempos_execucao")

print("\n===== GRAFICOS GERADOS =====")

for arquivo in sorted(pasta.iterdir()):
    print(arquivo.name)

print("\nTodos os graficos foram salvos com sucesso!")
