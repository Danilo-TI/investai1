
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

# Configurações
ativos = ["PETR4", "VALE3", "ITUB4"]
pasta_dados = Path("dados")
pasta_graficos = Path("graficos")

pasta_graficos.mkdir(exist_ok=True)

# Carregar os dados
dados = {}

for ativo in ativos:
    df = pd.read_csv(
        pasta_dados / f"{ativo}_com_indicadores.csv",
        parse_dates=["Date"]
    )

    df = df.sort_values("Date")
    dados[ativo] = df

# Estilo visual
sns.set_theme(style="whitegrid")

# ------------------------------------------------
# GRÁFICO 1 - EVOLUÇÃO DOS PREÇOS
# ------------------------------------------------

plt.figure(figsize=(12, 6))

for ativo, df in dados.items():
    plt.plot(
        df["Date"],
        df["Adj Close"],
        label=ativo
    )

plt.title("Evolução dos Preços Ajustados (2021-2025)")
plt.xlabel("Data")
plt.ylabel("Preço ajustado (R$)")
plt.legend()
plt.tight_layout()

plt.savefig(pasta_graficos / "01_evolucao_precos.png", dpi=300)
plt.show()

# ------------------------------------------------
# GRÁFICO 2 - RETORNO ACUMULADO BASE 100
# ------------------------------------------------

plt.figure(figsize=(12, 6))

for ativo, df in dados.items():
    base = df["Adj Close"].iloc[0]
    indice = (df["Adj Close"] / base) * 100

    plt.plot(
        df["Date"],
        indice,
        label=ativo
    )

plt.title("Desempenho Acumulado das Ações (Base 100)")
plt.xlabel("Data")
plt.ylabel("Índice (início = 100)")
plt.legend()
plt.tight_layout()

plt.savefig(pasta_graficos / "02_retorno_acumulado.png", dpi=300)
plt.show()

# ------------------------------------------------
# GRÁFICO 3 - DISTRIBUIÇÃO DOS RETORNOS
# ------------------------------------------------

plt.figure(figsize=(12, 6))

for ativo, df in dados.items():
    sns.histplot(
        df["Retorno_Diario"].dropna() * 100,
        label=ativo,
        kde=True,
        stat="density",
        element="step",
        fill=False
    )

plt.title("Distribuição dos Retornos Diários")
plt.xlabel("Retorno diário (%)")
plt.ylabel("Densidade")
plt.legend()
plt.tight_layout()

plt.savefig(pasta_graficos / "03_distribuicao_retornos.png", dpi=300)
plt.show()

# ------------------------------------------------
# GRÁFICO 4 - MATRIZ DE CORRELAÇÃO
# ------------------------------------------------

retornos = pd.DataFrame({
    ativo: df.set_index("Date")["Retorno_Diario"]
    for ativo, df in dados.items()
})

matriz = retornos.corr()

plt.figure(figsize=(8, 6))

sns.heatmap(
    matriz,
    annot=True,
    cmap="coolwarm",
    fmt=".3f",
    vmin=-1,
    vmax=1
)

plt.title("Correlação entre os Retornos das Ações")
plt.tight_layout()

plt.savefig(pasta_graficos / "04_matriz_correlacao.png", dpi=300)
plt.show()

print("\nTODOS OS GRAFICOS FORAM GERADOS!")
print("Arquivos salvos na pasta:", pasta_graficos)