import pandas as pd
from pathlib import Path


def carregar_dados():
    caminho = Path(__file__).parent / "data_processed" / "sales_clean.csv"

    df = pd.read_csv(
        caminho,
        sep=";",
        decimal=",",
        parse_dates=["data"]
    )

    return df


def pedidos_concluidos(df):
    return df[df["status"] == "concluido"]


def receita_total(df):
    return float(pedidos_concluidos(df)["receita"].sum())


def total_pedidos(df):
    return int(pedidos_concluidos(df)["pedido_id"].nunique())


def ticket_medio(df):
    pedidos = total_pedidos(df)

    return receita_total(df) / pedidos if pedidos else 0


def clientes_unicos(df):
    return int(pedidos_concluidos(df)["cliente_id"].nunique())


def taxa_cancelamento(df):
    total = df["pedido_id"].nunique()

    cancelados = df[df["status"] == "cancelado"]["pedido_id"].nunique()

    return float(cancelados / total * 100) if total else 0


def receita_mensal(df):
    vendas = pedidos_concluidos(df).copy()

    vendas["mes"] = vendas["data"].dt.to_period("M").dt.to_timestamp()

    return vendas.groupby("mes", as_index=False)["receita"].sum()


def receita_media_cliente(df):
    clientes = clientes_unicos(df)

    return receita_total(df) / clientes if clientes else 0

def pedidos_cancelados(df):
    return int(
        df[df["status"] == "cancelado"]["pedido_id"].nunique()
    )

def total_pedidos_geral(df):
    return int(
        df["pedido_id"].nunique()
    )

if __name__ == "__main__":
    df = carregar_dados()

    print(f"Receita total: R$ {receita_total(df):.2f}")
    print(f"Pedidos concluídos: {total_pedidos(df)}")
    print(f"Ticket médio: R$ {ticket_medio(df):.2f}")
    print(f"Clientes únicos: {clientes_unicos(df)}")
    print(f"Taxa de cancelamento: {taxa_cancelamento(df):.2f}%")
    print(f"Receita média por cliente: R$ {receita_media_cliente(df):.2f}")

    print("\nReceita mensal:")
    print(receita_mensal(df))