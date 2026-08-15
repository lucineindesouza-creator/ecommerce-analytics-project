""" Módulo que define a entidade Produto."""

from dataclasses import dataclass
from datetime import date

@dataclass
class Produto:
    """ Representa um produto disponível para venda."""

    id_produto: int
    nome: str
    categoria: str
    marca: str
    preco: float
    estoque: int
    ativo: bool
    data_cadastro: date

