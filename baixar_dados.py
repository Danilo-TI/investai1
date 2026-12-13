
import yfinance as yf
import pandas as pd
from pathlib import Path

# Ativos que serão analisados
ativos = ["PETR4.SA", "VALE3.SA", "ITUB4.SA"]

# Período da pesquisa
data_inicio = "2021-01-01"
data_fim = "2026-01-01"

# Pasta para salvar os arquivos
pasta = Path("dados")
pasta.mkdir(exist_ok=True)

for ativo in ativos:
    print(f"Baixando dados de {ativo}...")

    dados = yf.download(
        ativo,
        start=data_inicio,
        end=data_fim,
        interval="1d",
        auto_adjust=False,
        progress=False
    )

    if dados.empty:
        print(f"Nenhum dado encontrado para {ativo}")
        continue

    # Organizar o índice de datas
    dados.index.name = "Date"

    # Salvar arquivo CSV
    nome_arquivo = pasta / f"{ativo.replace('.SA', '')}.csv"
    dados.to_csv(nome_arquivo)

    print(f"Arquivo salvo: {nome_arquivo}")
    print(f"Registros encontrados: {len(dados)}")

print("Coleta finalizada!")
