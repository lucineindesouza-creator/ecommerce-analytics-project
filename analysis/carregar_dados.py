"""Responsável por carregar os arquivos CSV do projeto."""

from pathlib import Path

import pandas as pd


class CarregadorDados:
    """Carrega os arquivos CSV do projeto."""

    def __init__(self) -> None:
        self.raiz_projeto = Path(__file__).resolve().parents[1]
        self.pasta = self.raiz_projeto / "data" / "raw"

    def carregar_clientes(self) -> pd.DataFrame:
        caminho = self.pasta / "clientes.csv"
        return pd.read_csv(caminho, parse_dates=["data_cadastro"])

    def carregar_todos(self) -> dict[str, pd.DataFrame]:
        return {
            "clientes": self.carregar_clientes(),
            "produtos": self.carregar_produtos(),
            "vendas": self.carregar_vendas(),
        }

    def carregar_produtos(self) -> pd.DataFrame:
        caminho = self.pasta / "produtos.csv"
        return pd.read_csv(caminho, parse_dates=["data_cadastro"])

    def carregar_vendas(self) -> pd.DataFrame:
        caminho = self.pasta / "vendas.csv"
        return pd.read_csv(caminho, parse_dates=["data_venda"])

if __name__ == "__main__":
    carregador = CarregadorDados()

# Verificar se os caminhos estão corretos
    print("CWD:", Path.cwd())
    print("RAIZ:", carregador.raiz_projeto)
    print("PASTA:", carregador.pasta)