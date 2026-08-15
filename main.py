"""
Projeto: Ecommerce Analytics Project
Autor: Lucinei Neris de Souza
Versão: 1.0.0
Descrição: Projeto de análise de dados de e-commerce desenvolvido em Python, com geração de dados fictícios, armazenamento em CSV, tratamento e integração de dados com Pandas,
análise exploratória, estatísticas de negócio, análise temporal e visualizações com Matplotlib.
Arquivo principal da Aplicação.
"""

from analysis.estatisticas_negocio import faturamento_total
from services.exportador_csv import ExportadorCSV
from models.produto import Produto
from services.gerar_produtos import GeradorProdutos
from services.gerar_clientes import GeradorClientes
from models.cliente import Cliente
from services.gerar_vendas import GeradorVendas
from models.venda import Venda

""" Constantes de configuração"""
QUANTIDADE_CLIENTES = 10
QUANTIDADE_PRODUTOS = 20
QUANTIDADE_VENDAS = 20
EXIBIR_DADOS = True
EXPORTADOR_CSV = True

def listar_clientes(clientes: list[Cliente]) -> None:
    """ Exibe todos os clientes cadastrados"""

    print("\nCLIENTES CADASTRADOS")
    print("=" * 60)

    for cliente in clientes:
        print(f"ID: {cliente.id_cliente}")
        print(f"Nome: {cliente.nome}")
        print(f"Cidade: {cliente.cidade}")
        print(f"Estado: {cliente.estado}")
        print("-" * 60)

def listar_produtos(produtos: list[Produto]) -> None:
    """ Exibe todos os produtos cadastrados"""
    print("\nPRODUTOS CADASTRADOS")
    print("=" * 60)
    for produto in produtos:
        print(f"ID: {produto.id_produto}")
        print(f"Nome: {produto.nome}")
        print(f"Marca: {produto.marca}")
        print((f"Categoria: {produto.categoria}"))
        print("-" * 60)

def listar_vendas(vendas: list[Venda]) -> None:
    """ Exibe todos os vendas cadastradas"""
    print("\nVENDAS CADASTRADAS")
    print("=" * 60)

    for venda in vendas:
        print(f"ID Venda: {venda.id_venda}")
        print(f"Cliente: {venda.id_cliente}")
        print(f"Produto: {venda.id_produto}")
        print(f"Quantidade: {venda.quantidade}")
        print(f"Valor Unitario: R$ {venda.valor_unitario:.2f}")
        print(f"Valor Total: R$ {venda.valor_total:.2f}")
        print(f"Data: {venda.data_venda}")
        print("-" * 60)


def main():
    """ Função principal do programa. """


    gerador_clientes = GeradorClientes() #Instância do gerador de clientes
    lista_clientes = gerador_clientes.gerar_clientes(QUANTIDADE_CLIENTES) # Gera a lista de clientes
    #listar_clientes(lista_clientes) #Exibir os dados

    gerador_produtos = GeradorProdutos() #Instância do gerador de produtos
    lista_produtos = gerador_produtos.gerar_produtos(QUANTIDADE_PRODUTOS) # Gera a lista de produtos
    #listar_produtos(lista_produtos) #Exibir os dados

    gerador_vendas = GeradorVendas() #Instância do gerador de vendas
    # Gerador de vendas com os três argumentos (clientes, produtos e quantidades).
    lista_vendas = gerador_vendas.gerar_vendas( lista_clientes, lista_produtos,
                                                QUANTIDADE_VENDAS) # Gera a lista de vendas
    #listar_vendas(lista_vendas) #Exibir os dados

    """ Criando uma condição para quando quiser apenas gerar uma base de dados para
    exportação, alterando a constante: (EXIBIR_DADOS = False), para ligar ou desligar 
    a saída no terminal"""
    if EXIBIR_DADOS:
        listar_clientes(lista_clientes)
        listar_produtos(lista_produtos)
        listar_vendas(lista_vendas)

    if EXPORTADOR_CSV:
        exportador = ExportadorCSV() # Chama o serviço da classe para exportar e criar os dados csv
        exportador.exportar_clientes(lista_clientes)
        exportador.exportar_produtos(lista_produtos)
        exportador.exportar_vendas(lista_vendas)

if __name__ == "__main__":
    main()
