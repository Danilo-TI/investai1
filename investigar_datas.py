
import pandas as pd
from pathlib import Path

eventos = {
    "PETR4": ["2021-02-22"],
    "ITUB4": ["2021-10-04"],
    "VALE3": ["2021-11-03"]
}

for ativo, datas in eventos.items():

    arquivo = Path("dados") / f"{ativo}_limpo.csv"

    df = pd.read_csv(arquivo, parse_dates=["Date"])
    df = df.sort_values("Date").reset_index(drop=True)

    print("\n" + "=" * 65)
    print(f"INVESTIGACAO: {ativo}")
    print("=" * 65)

    for data in datas:

        data = pd.to_datetime(data)

        indice = df.index[df["Date"] == data]

        if len(indice) == 0:
            print(f"Data nao encontrada: {data.date()}")
            continue

        i = indice[0]

        inicio = max(0, i - 3)
        fim = min(len(df), i + 4)

        colunas = [
            "Date",
            "Open",
            "High",
            "Low",
            "Close",
            "Adj Close",
            "Volume"
        ]

        print(f"\nData investigada: {data.date()}")
        print(df.iloc[inicio:fim][colunas].to_string(index=False))
