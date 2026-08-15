""" Serviço responsável por gerar os produtos """

import random
from datetime import date
from models.produto import Produto
from data.catalogo import CATALOGO

class GeradorProdutos:
    """Classe responsável por gerar os produtos """

    def gerar_produtos(self, quantidade: int = 20) -> list[Produto]:

        produtos: list[Produto] = []
        for id_produto in range(1, quantidade +1):
            categoria = random.choice(list(CATALOGO.keys()))
            marca = random.choice(list(CATALOGO[categoria].keys()))
            nome = random.choice(CATALOGO[categoria][marca])

            produto = Produto(
                id_produto = id_produto,
                nome=nome,
                categoria=categoria,
                marca=marca,
                preco=round(random.uniform(20, 8000), 2),
                estoque=random.randint(0, 200),
                ativo=True,
                data_cadastro=date.today()
            )

            produtos.append(produto)

        return produtos