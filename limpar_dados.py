
import pandas as pd
from pathlib import Path

ativos = ["PETR4", "VALE3", "ITUB4"]

colunas = [
    "Date",
    "Adj Close",
    "Close",
    "High",
    "Low",
    "Open",
    "Volume"
]

for ativo in ativos:
    caminho = Path("dados") / f"{ativo}.csv"

    # Ignora as três linhas de cabeçalho do CSV original
    df = pd.read_csv(
        caminho,
        skiprows=3,
        header=None,
        names=colunas
    )

    # Converter data e valores numéricos
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

    for coluna in colunas[1:]:
        df[coluna] = pd.to_numeric(df[coluna], errors="coerce")

    # Remover registros sem data ou preço de fechamento
    df = df.dropna(subset=["Date", "Close"])

    # Ordenar cronologicamente
    df = df.sort_values("Date").reset_index(drop=True)

    # Salvar uma versão limpa
    destino = Path("dados") / f"{ativo}_limpo.csv"
    df.to_csv(destino, index=False)

    print(f"\n{ativo}")
    print("Registros válidos:", len(df))
    print("Data inicial:", df["Date"].min().date())
    print("Data final:", df["Date"].max().date())
    print("Valores ausentes:")
    print(df.isna().sum())
    print("Arquivo salvo:", destino)

print("\nVALIDAÇÃO CONCLUÍDA!")
