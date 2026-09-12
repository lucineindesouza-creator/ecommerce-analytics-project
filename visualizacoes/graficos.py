""" Funções responsáveis pela visualização dos dados."""

import matplotlib

matplotlib.use("TkAgg")

import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path



# Cria um gráfico de linha para visualizar a tendência temporal
def grafico_faturamento_mensal(df_faturamento_mes: pd.DataFrame) -> None:
    """Exibe a evolução do faturamento mensal."""
    plt.figure(figsize=(10, 5))
    plt.plot(df_faturamento_mes["data_venda"], df_faturamento_mes["valor_total"],marker="o")
    plt.title("Evolução do Faturamento Mensal")
    plt.xlabel("Mês")
    plt.ylabel("Faturamento (R$)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Cria um gráfico de barras para visualizar o total de vendas por categoria do produto
def grafico_faturamento_por_categoria(
    faturamento_categoria: pd.DataFrame) -> None:
    """Exibe o faturamento total por categoria."""

    plt.figure(figsize=(10, 6))
    plt.bar(
        faturamento_categoria["categoria"],
        faturamento_categoria["valor_total"])

    plt.title("Faturamento Por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Faturamento Total (R$)")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

# Cria um gráfico de barras para visualizar os produtos mais vendidos
def grafico_produtos_mais_vendidos(produtos_vendidos: pd.DataFrame) -> None:
    """Exibe e salva o gráfico dos produtos mais vendidos."""

    plt.figure(figsize=(10, 6))
    plt.bar(produtos_vendidos["nome_produto"], produtos_vendidos["quantidade"])
    plt.title("Produtos Mais Vendidos")
    plt.xlabel("Produto")
    plt.ylabel("Quantidade Vendida")
    plt.xticks(rotation=45)
    plt.tight_layout()

    caminho_projeto = Path(__file__).resolve().parent.parent
    caminho_imagem = caminho_projeto / "visualizacoes" / "Produtos_mais_vendidos.png"

    plt.savefig(caminho_imagem, dpi=300, bbox_inches="tight")
    plt.show()