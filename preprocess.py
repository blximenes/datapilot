import pandas as pd
from pathlib import Path

df = pd.read_csv("data/sales.csv", skipinitialspace=True)

# Remover espaços dos nomes das colunas
df.columns = df.columns.str.strip()

# Remover espaços dos campos de texto
colunas_texto = [
    "pedido_id", "produto", "categoria",
    "cliente_id", "cidade", "canal", "status"
]

for coluna in colunas_texto:
    df[coluna] = df[coluna].str.strip()

# Converter datas
df["data"] = pd.to_datetime(
    df["data"],
    format="%Y-%m-%d",
    errors="coerce"
)

# Padronizar o status
df["status"] = df["status"].str.lower()

# Remover registros duplicados
df = df.drop_duplicates()

# Converter valores numéricos
df["quantidade"] = pd.to_numeric(df["quantidade"])
df["preco_unitario"] = pd.to_numeric(df["preco_unitario"])

# Calcular o valor de cada pedido
df["receita"] = (
    df["quantidade"] * df["preco_unitario"]
).round(2)

# Criar pasta de saída
Path("data_processed").mkdir(exist_ok=True)

# Salvar dados tratados
df.to_csv(
    "data_processed/sales_clean.csv",
    sep=";",
    decimal=",",
    index=False
)

# Validar o resultado
print(df.head())
print("\nTotal de registros:", len(df))
print("\nDatas inválidas:", df["data"].isna().sum())
print("\nDistribuição dos status:")
print(df["status"].value_counts())

print("\nArquivo tratado salvo com sucesso!")