
import pandas as pd
from pathlib import Path

arquivos = ["PETR4.csv", "VALE3.csv", "ITUB4.csv"]

for arquivo in arquivos:
    caminho = Path("dados") / arquivo

    df = pd.read_csv(caminho, header=[0, 1])

    print("\nAtivo:", arquivo)
    print("Quantidade de registros:", len(df))
    print("Primeiras linhas:")
    print(df.head(3))
    print("Últimas datas:")
    print(df.tail(3))
    print("Valores ausentes:")
    print(df.isna().sum())
