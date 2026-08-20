""" Módulo responsável pelas estatisticas de negócio."""

from __future__ import annotations
import pandas as pd

def faturamento_total(df_vendas: pd.DataFrame) -> float:
    """ Calcula o total de faturamento de vendas da empresa.
    Parameters: df_vendas : pd.DataFrame - dataframe contendo as vendas.
    Returns: float - soma do valor total de faturamento de vendas. """
    return df_vendas["valor_total"].sum()

def quantidade_vendas(df_vendas: pd.DataFrame) -> int:
    """ Calcula a quantidade total de vendas de empresa."""
    return len(df_vendas)

def quantidade_produtos_vendidos(df_vendas: pd.DataFrame) -> int:
    """ Calcula a quantidade total de produtos vendidos."""
    return df_vendas["quantidade"].sum()

def ticket_medio(df_vendas: pd.DataFrame) -> float:
    """ Calcula o valor médio da vendas"""
    return df_vendas["valor_total"].mean()

def faturamento_por_produto(df_vendas: pd.DataFrame) -> pd.DataFrame:
    """ Calcula a faturamento total por produto."""
    resultado = (df_vendas.groupby("id_produto", as_index=False)["valor_total"].sum()
                 .sort_values("valor_total", ascending=False))
    return resultado

def quantidade_por_produto(df_vendas: pd.DataFrame) -> pd.DataFrame:
    """ Calcula a quantidade total de vendas por produto."""
    resultado = (df_vendas.groupby("id_produto", as_index=False)["quantidade"].sum()
                 .sort_values("quantidade", ascending=False))
    return resultado

def faturamento_por_cliente(df_vendas: pd.DataFrame) -> pd.DataFrame:
    """ Calcula a faturamento total gerado por cada cliente."""
    resultado = (df_vendas.groupby("id_cliente", as_index=False)["valor_total"].sum()
                 .sort_values("valor_total", ascending=False))
    return resultado

def faturamento_por_data(df_vendas: pd.DataFrame) -> pd.DataFrame:
    """ Calcula o faturamento total gerado por data."""
    resultado = (df_vendas.groupby("data_venda", as_index=False)["valor_total"].sum()
                 .sort_values("data_venda"))
    return resultado

def vendas_com_produtos(df_vendas: pd.DataFrame,
                        df_produtos: pd.DataFrame) -> pd.DataFrame:
    """ Relaciona as vendas com os dados dos produtos."""

    resultado = df_vendas.merge(df_produtos, on="id_produto", how="left")
    return resultado

def vendas_com_clientes(df_vendas: pd.DataFrame,
                        df_clientes: pd.DataFrame) -> pd.DataFrame:
    """ Relaciona as vendas com os dados dos clientes."""
    resultado = df_vendas.merge(df_clientes, on="id_cliente", how="left")
    return resultado

def criar_dataframe_analitico(df_vendas: pd.DataFrame,
                              df_produtos: pd.DataFrame,
                              df_clientes: pd.DataFrame) -> pd.DataFrame:
    """Cria um dataframe completo para a análise."""

    # Alterar o nome das colunas de nome e data_cadastro para melhorar a visualização das colunas produtos e clientes
    # para o Pandas não alterar os nomes ambíguos para X e Y.
    produtos = df_produtos.rename(columns={"nome": "nome_produto",
                                           "data_cadastro": "data_cadastro_produto"})
    clientes = df_clientes.rename(columns={"nome": "nome_cliente",
                                           "data_cadastro": "data_cadastro_cliente"})

    resultado = df_vendas.merge(produtos, on="id_produto", how="left")
    resultado = resultado.merge(clientes, on="id_cliente", how="left")
    return resultado

def faturamento_por_categoria(df_analitico: pd.DataFrame) -> pd.DataFrame:
    """ Calcula a faturamento total por categoria."""
    resultado = (df_analitico.groupby("categoria", as_index=False)["valor_total"].sum()
                 .sort_values("valor_total", ascending=False).reset_index(drop=True))
    return resultado

def faturamento_por_marca(df_analitico: pd.DataFrame) -> pd.DataFrame:
    """Calcula a faturamento total por marca."""
    resultado = (df_analitico.groupby("marca", as_index=False)["valor_total"].sum()
                 .sort_values("valor_total", ascending=False))
    return resultado

def faturamento_por_estado(df_analitico: pd.DataFrame) -> pd.DataFrame:
    """ Calcula a faturamento total por estado."""
    resultado = (df_analitico.groupby("estado", as_index=False)["valor_total"].sum()
                 .sort_values("valor_total", ascending=False))
    return resultado

def faturamento_por_mes(df_analitico: pd.DataFrame) -> pd.DataFrame:
    """ Calcula a faturamento total por mes."""
    resultado = (df_analitico.groupby(df_analitico["data_venda"].dt.to_period("M"))
                 ["valor_total"].sum().reset_index())
    resultado["data_venda"] = resultado["data_venda"].dt.to_timestamp()
    return resultado

def vendas_por_mes(df_analitico: pd.DataFrame) -> pd.DataFrame:
    """Calcula a quantidade de vendas realizadas por mes."""
    resultado = (df_analitico.groupby(df_analitico["data_venda"].dt.to_period("M"))
                 .size().reset_index(name="quantidade_vendas"))
    resultado["data_venda"] = resultado["data_venda"].dt.to_timestamp()
    return resultado

def faturamento_por_dia(df_analitico: pd.DataFrame) -> pd.DataFrame:
    """Calcula o faturamento total por dia."""
    resultado = (df_analitico.groupby("data_venda", as_index=False)["valor_total"].sum()
                 .sort_values("data_venda"))
    return resultado

def produtos_mais_vendidos(df_analitico: pd.DataFrame) -> pd.DataFrame:
    """Calcula a quantidade total de produtos mais vendidos."""

    resultado = (df_analitico.groupby("nome_produto", as_index=False)["quantidade"].sum()
                 .sort_values("quantidade", ascending=False).reset_index(drop=True))
    return resultado

