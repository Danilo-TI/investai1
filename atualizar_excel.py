import pandas as pd
from openpyxl import load_workbook

arquivo = "InvestAI_Relatorio_Estatistico.xlsx"

dados_auditoria = [
    {
        "Ativo": "PETR4",
        "Data": "22/02/2021",
        "Retorno_Diario": -0.207098,
        "Evento": "Mudanca no comando da Petrobras",
        "Interpretacao": "Reacao do mercado ao aumento do risco politico"
    },
    {
        "Ativo": "ITUB4",
        "Data": "04/10/2021",
        "Retorno_Diario": -0.179643,
        "Evento": "Separacao da participacao na XP",
        "Interpretacao": "Ajuste de cotacao relacionado a operacao societaria"
    },
    {
        "Ativo": "VALE3",
        "Data": "03/11/2021",
        "Retorno_Diario": -0.075913,
        "Evento": "Queda do minerio de ferro",
        "Interpretacao": "Pressao sobre as acoes do setor de mineracao"
    }
]

df = pd.DataFrame(dados_auditoria)

with pd.ExcelWriter(
    arquivo,
    engine="openpyxl",
    mode="a",
    if_sheet_exists="replace"
) as writer:

    df.to_excel(
        writer,
        sheet_name="Auditoria",
        index=False
    )

print("Planilha Auditoria adicionada ao Excel!")