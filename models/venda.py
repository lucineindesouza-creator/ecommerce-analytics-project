""" Módulo que define a classe Venda. Representa uma transação realizada
por um cliente. """

from dataclasses import dataclass
from datetime import date

@dataclass
class Venda:
    """ Representa uma venda do e-commerce. """

    id_venda: int
    id_cliente: int
    id_produto: int
    quantidade: int
    valor_unitario: float
    valor_total: float
    data_venda: date
