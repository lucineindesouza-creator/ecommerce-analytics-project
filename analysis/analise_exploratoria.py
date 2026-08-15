""" Análise exploratoria dos dados."""

from __future__ import annotations
import pandas as pd

class AnaliseExploratoria:
    """ Classe responsável pela análise exploratoria dos dataframes."""

# Staticamethod para chamar a classe sem instanciar.
    @staticmethod
    def resumir_dataframe(df: pd.DataFrame, nome: str) -> None:
        """ Exibiir um resumo geral do DataFrame."""

        print(("\n" + "=" * 60))
        print(f"DATAFRAME: {nome.upper()}")
        print(("=" * 60))
        print(f"Quantidade de linhas: {df.shape[0]}")
        print(f"Quantidade de colunas: {df.shape[1]}")
        print("\nColunas:")
        print(df.columns.tolist())
        print("\nTipos de dados:")
        print(df.dtypes)
        print("\nPrimeiras linhas:")
        print(df.head())

    @staticmethod
    def verificar_nulos(df: pd.DataFrame, nome: str) -> pd.Series:
        """ Mostra a quantidade de valores nulos por coluna."""

        print(("\n" + "=" * 60))
        print(f"Valores nulos - {nome.upper()}")
        print(("=" * 60))

        nulos = df.isnull().sum()
        print(nulos)
        return nulos

    @staticmethod
    def verificar_duplicados(df: pd.DataFrame, nome: str) -> int:
        """ Mostra a quantidade de linhas duplicadas."""

        print(("\n" + "=" * 60))
        print(f"DUPLICADOS - {nome.upper()}")
        print(("=" * 60))

        duplicados = df.duplicated().sum()
        print(f"Quantidade de registros duplicados: {duplicados}")
        return int(duplicados)

    @staticmethod
    def estatisticas_numericas(df: pd.DataFrame, nome: str) -> pd.DataFrame:
        """ Exibe as estatisticas descritivas das colunas numéricas."""

        print(("\n" + "=" * 60))
        print(f"ESTATÍSTICAS DESCRITIVAS - {nome.upper()}")
        print(("=" * 60))

        estatisticas = df.describe()
        print(estatisticas)
        return estatisticas

    @staticmethod
    def analisar_dataframe(df: pd.DataFrame, nome: str) -> None:
        """ Executa uma análise exploratoria básica no dataframe."""

        AnaliseExploratoria.resumir_dataframe(df, nome)
        AnaliseExploratoria.verificar_nulos(df, nome)
        AnaliseExploratoria.verificar_duplicados(df, nome)
        AnaliseExploratoria.estatisticas_numericas(df, nome)