
import pandas as pd
import numpy as np
from pathlib import Path

ativos = ["PETR4", "VALE3", "ITUB4"]

resumo = []
retornos = {}

for ativo in ativos:

    arquivo = Path("dados") / f"{ativo}_limpo.csv"

    df = pd.read_csv(arquivo, parse_dates=["Date"])
    df = df.sort_values("Date")

    # Calcular retorno diário usando fechamento ajustado
    df["Retorno_Diario"] = df["Adj Close"].pct_change()

    # Calcular amplitude intradiária
    df["Amplitude_Diaria"] = (
        (df["High"] - df["Low"]) / df["Open"]
    )

    # Guardar retornos para análise de correlação
    retornos[ativo] = df.set_index("Date")["Retorno_Diario"]

    r = df["Retorno_Diario"].dropna()

    # Estatísticas
    resumo.append({
        "Ativo": ativo,
        "Observacoes": len(df),
        "Preco_Medio": df["Adj Close"].mean(),
        "Preco_Mediano": df["Adj Close"].median(),
        "Desvio_Padrao_Preco": df["Adj Close"].std(),
        "Variancia_Retornos": r.var(),
        "Desvio_Padrao_Retornos": r.std(),
        "Retorno_Acumulado": (
            df["Adj Close"].iloc[-1] /
            df["Adj Close"].iloc[0] - 1
        ),
        "Volatilidade_Anualizada": r.std() * np.sqrt(252),
        "Retorno_Medio_Diario": r.mean(),
        "Retorno_Maximo_Diario": r.max(),
        "Retorno_Minimo_Diario": r.min(),
        "Percentual_Dias_Positivos": (r > 0).mean(),
        "Amplitude_Media_Diaria": df["Amplitude_Diaria"].mean()
    })

    # Salvar dados com os indicadores calculados
    df.to_csv(
        Path("dados") / f"{ativo}_com_indicadores.csv",
        index=False
    )

# Criar tabela de estatísticas
tabela_resumo = pd.DataFrame(resumo)

# Calcular correlação entre os retornos
tabela_retornos = pd.DataFrame(retornos)
matriz_correlacao = tabela_retornos.corr()

# Exportar para Excel
with pd.ExcelWriter(
    "InvestAI_Relatorio_Estatistico.xlsx",
    engine="openpyxl"
) as writer:

    tabela_resumo.to_excel(
        writer, sheet_name="Estatisticas", index=False
    )

    matriz_correlacao.to_excel(
        writer, sheet_name="Correlacao"
    )

    tabela_retornos.to_excel(
        writer, sheet_name="Retornos_Diarios"
    )

print("\nANALISE ESTATISTICA CONCLUIDA!")
print("\nESTATISTICAS:")
print(tabela_resumo.to_string(index=False))

print("\nMATRIZ DE CORRELACAO:")
print(matriz_correlacao)

print("\nArquivo gerado: InvestAI_Relatorio_Estatistico.xlsx")
