""" Funções responsáveis pela visualização dos dados."""

import matplotlib

matplotlib.use("TkAgg")

import matplotlib.pyplot as plt
import pandas as pd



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