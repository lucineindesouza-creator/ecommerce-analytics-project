""" Serviço responsável por exportar dados para arquivos CSV"""

from  pathlib import Path # Manipulação de caminhos e arquivos
from dataclasses import asdict # Converte uma instância da `dataclass` (e quaisquer sub-objetos nela contidos) em um dicionário padrão
import pandas as pd

class ExportadorCSV:
    """ Exporta objetos para arquivos CSV """
    def __init__(self):

        self.diretorio_saida = Path("data/raw") # Forma de manipular caminhos em Python
        self.diretorio_saida.mkdir(parents=True, exist_ok=True) # Se a pasta não existir criará automaticamente

    def exportar_clientes(self, clientes,) -> None:
        """ Exportar os clientes para arquivo CSV """
        dados = [ asdict(cliente) for cliente in clientes ] # List comprehension para criar a lista de dicionários
        df = pd.DataFrame(dados) # Cria o dataframe
        caminho = self.diretorio_saida / "clientes.csv" # Definição do caminho
        df.to_csv(caminho, index=False, encoding="utf-8-sig") # Salva o df em cvs, evita a criação da coluna com índices, abre corretamente em todos editores de planilhas.
        print(f"Cientes exportados para: {caminho}")

    def exportar_produtos(self, produtos):
        """ Exportar os produtos para arquivo CSV """
        dados = [ asdict(produto) for produto in produtos ]
        df = pd.DataFrame(dados)
        caminho = self.diretorio_saida / "produtos.csv"
        df.to_csv(caminho, index=False, encoding="utf-8-sig")
        print(f"Produtos exportados para: {caminho}")

    def exportar_vendas(self, vendas):
        """ Exportar os vendas para arquivo CSV """
        dados = [ asdict(venda) for venda in vendas ]
        df = pd.DataFrame(dados)
        caminho = self.diretorio_saida / "vendas.csv"
        df.to_csv(caminho, index=False, encoding="utf-8-sig")
        print(f"Vendas exportados para: {caminho}")