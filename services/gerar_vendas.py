""" Serviço responsável por gerar as vendas """

import random
from datetime import date, timedelta
from models.venda import Venda
from models.produto import Produto
from models.cliente import Cliente


class GeradorVendas:
    """ Gera os vendas para o projeto."""

    def gerar_vendas(
            self,
            clientes: list[Cliente],
            produtos: list[Produto],
            quantidade: int = 500,
    ) -> list[Venda]:

        """ Gera uma lista de vendas fictícias vazia."""
        vendas: list[Venda] = []

        """ Estrutura do laço de vendas"""
        for id_venda in range(1, quantidade + 1): #para cada venda
            cliente = random.choice(clientes) # seleciona um cliente
            produto = random.choice(produtos) # seleciona um produto
            quantidade = random.randint(1, 5) # gera a quantidade
            valor_unitario = produto.preco # ler o preço do produto
            valor_total = round(quantidade * valor_unitario, 2) # calcula o valor total
            dias = random.randint(0, 180) # seleciona ao longo dos útlimos seis meses
            data_venda = date.today() - timedelta(days=dias) # gera a data da venda

            """ Cria o objeto de venda. """
            venda = Venda(
                id_venda=id_venda,
                id_cliente=cliente.id_cliente,
                id_produto=produto.id_produto,
                quantidade=quantidade,
                valor_unitario=valor_unitario,
                valor_total=valor_total,
                data_venda=data_venda,
            )
            """ Adiciona à lista de vendas. """
            vendas.append(venda)

        """ Retorna a lista de vendas. """
        return  vendas