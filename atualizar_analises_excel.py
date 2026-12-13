import pandas as pd

arquivos = {
    "PETR4": "dados/PETR4_limpo.csv",
    "VALE3": "dados/VALE3_limpo.csv",
    "ITUB4": "dados/ITUB4_limpo.csv"
}

resultados_anuais = []
resultados_drawdown = []

for ativo, caminho in arquivos.items():

    df = pd.read_csv(caminho)

    df["Date"] = pd.to_datetime(df["Date"])
    df = df.sort_values("Date")

    df["Adj Close"] = pd.to_numeric(df["Adj Close"])
    df["Retorno"] = df["Adj Close"].pct_change()
    df["Ano"] = df["Date"].dt.year

    for ano, grupo in df.groupby("Ano"):

        precos = grupo["Adj Close"]
        retornos = grupo["Retorno"].dropna()

        # Retorno do primeiro ano disponível
        if ano == df["Ano"].min():
            retorno_anual = precos.iloc[-1] / precos.iloc[0] - 1

        # Retorno convencional dos anos seguintes
        else:
            fechamento_anterior = df.loc[
                df["Ano"] == ano - 1, "Adj Close"
            ].iloc[-1]

            retorno_anual = precos.iloc[-1] / fechamento_anterior - 1

        volatilidade = retornos.std() * (252 ** 0.5)
        dias_positivos = (retornos > 0).mean()

        resultados_anuais.append({
            "Ativo": ativo,
            "Ano": ano,
            "Retorno_Anual": retorno_anual,
            "Volatilidade_Anualizada": volatilidade,
            "Retorno_Medio_Diario": retornos.mean(),
            "Percentual_Dias_Positivos": dias_positivos,
            "Melhor_Retorno_Diario": retornos.max(),
            "Pior_Retorno_Diario": retornos.min()
        })

        # Drawdown calculado dentro de cada ano
        pico = precos.cummax()
        drawdown = (precos / pico) - 1

        resultados_drawdown.append({
            "Ativo": ativo,
            "Ano": ano,
            "Maior_Drawdown_Anual": drawdown.min()
        })

df_anuais = pd.DataFrame(resultados_anuais)
df_drawdown = pd.DataFrame(resultados_drawdown)

arquivo_excel = "InvestAI_Relatorio_Estatistico.xlsx"

with pd.ExcelWriter(
    arquivo_excel,
    engine="openpyxl",
    mode="a",
    if_sheet_exists="replace"
) as writer:

    df_anuais.to_excel(
        writer,
        sheet_name="Retornos_Anuais",
        index=False
    )

    df_drawdown.to_excel(
        writer,
        sheet_name="Drawdown",
        index=False
    )

print("\nAbas atualizadas com sucesso!")

print("\nRETORNOS ANUAIS:")
print(df_anuais.round(4).to_string(index=False))

print("\nDRAWDOWN:")
print(df_drawdown.round(4).to_string(index=False))

print("\nTotal de registros anuais:", len(df_anuais))
print("Total de registros de drawdown:", len(df_drawdown))
