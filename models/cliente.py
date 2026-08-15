"""
Modulo que define a entidade Cliente.
Autor: Lucinei Neris de Souza
Projeto: Ecommerce Analytics Project
"""

from dataclasses import dataclass
from datetime import date
@dataclass
class Cliente:
    """ Representa um cliente cadastrado no e-commerce."""

    id_cliente: int
    nome: str
    idade: int
    sexo: str
    email: str
    telefone: str
    cidade: str
    estado: str
    data_cadastro: date
