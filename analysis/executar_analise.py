""" Script de execução da análise exploratória do projeto"""

from visualizacoes.graficos import (grafico_faturamento_mensal, grafico_faturamento_por_categoria, grafico_produtos_mais_vendidos)
from analysis.carregar_dados import CarregadorDados
from analysis.analise_exploratoria import AnaliseExploratoria
from analysis.estatisticas_negocio import (faturamento_total, quantidade_vendas, quantidade_produtos_vendidos, ticket_medio,
                                           faturamento_por_produto, quantidade_por_produto, faturamento_por_cliente, faturamento_por_data,
                                           criar_dataframe_analitico, faturamento_por_categoria, faturamento_por_marca, faturamento_por_estado,
                                           faturamento_por_mes, vendas_por_mes, faturamento_por_dia, produtos_mais_vendidos)


# Constante para ativar(True) ou desativar(False) a impressão da análise exploratória no terminal.
MODO_DEBUG = False

def main() -> None:
    """ Carrega os dados e executa a análise exploratória em sequência."""

    carregador = CarregadorDados()
    dados = carregador.carregar_todos()

    df_clientes = dados["clientes"]
    df_produtos = dados["produtos"]
    df_vendas = dados["vendas"]

    df_analitico = criar_dataframe_analitico(df_vendas, df_produtos, df_clientes)

    print("\n" + "=" * 70)
    print("DATAFRAME ANALÍTICO")
    print("=" * 70)
    print(df_analitico.head())

    print("\nCOLUNAS DO DATAFRAME ANALÍTICO")
    print(df_analitico.columns.tolist())

    print("\n" + "=" * 70)
    print("COLUNAS DO DATAFRAME VENDAS")
    print(df_vendas.columns.tolist())

    print("\n" + "=" * 70)
    print("COLUNAS DO DATAFRAME PRODUTOS")
    print(df_produtos.columns.tolist())
    print("\n" + "=" * 70)
    print("COLUNAS DO DATAFRAME CLIENTES")
    print(df_clientes.columns.tolist())


    """ ESTATÍSTICAS DO NEGÓCIO """

    print("\n" + "=" * 70)
    print("ESTATÍSTICAS DO NEGÓCIO")
    print("=" * 70)

    faturamento = faturamento_total(df_vendas)
    total_vendas = quantidade_vendas(df_vendas)
    produtos_vendidos = quantidade_produtos_vendidos(df_vendas)
    media_vendas = ticket_medio(df_vendas)

    print(f"Faturamento total: R$ {faturamento:,.2f}")
    print(f"Quantidade de vendas: {total_vendas}")
    print(f"Produtos vendidos: {produtos_vendidos}")
    print(f"Media de vendas: R$ {media_vendas:,.2f}")

    print("\n" + "=" * 70)
    print("FATURAMENTO POR PRODUTO")
    print("=" * 70)

    df_faturamento_produto = faturamento_por_produto(df_vendas)
    print(df_faturamento_produto)

    print("\n" + "=" * 70)
    print("QUANTIDADE VENDIDA POR PRODUTO")
    print("=" * 70)

    df_quantidade_produto = quantidade_por_produto(df_vendas)
    print(df_quantidade_produto)

    print("\n" + "=" * 70)
    print("FATURAMENTO POR CLIENTE")
    print("=" * 70)

    df_faturamento_cliente = faturamento_por_cliente(df_vendas)
    print(df_faturamento_cliente)

    print("\n" + "=" * 70)
    print("FATURAMENTO POR DATA")
    print("=" * 70)

    df_faturamento_data = faturamento_por_data(df_vendas)
    print(df_faturamento_data)

    print("\n" + "=" * 70)
    print("FATURAMENTO POR CATEGORIA")
    print("=" * 70)
    print(faturamento_por_categoria(df_analitico))

    grafico_faturamento_por_categoria(df_analitico)

    print("\n" + "=" * 70)
    print("FATURAMENTO POR MARCA")
    print("=" * 70)
    df_marca = faturamento_por_marca(df_analitico)
    print(df_marca)

    print("\n" + "=" * 70)
    print("FATURAMENTO POR ESTADO")
    print("=" * 70)
    df_estado = faturamento_por_estado(df_analitico)
    print(df_estado)

    print("\n" + "=" * 70)
    print("QUANTIDADE DE VENDAS POR MÊS")
    print("=" * 70)
    df_vendas_mes = vendas_por_mes(df_analitico)
    print(df_vendas_mes)

    print("\n" + "=" * 70)
    print("FATURAMENTO POR DIA")
    print("=" * 70)
    df_faturamento_dia = faturamento_por_dia(df_analitico)
    print(df_faturamento_dia)

    print("\n" + "=" * 70)
    print("FATURAMENTO POR MÊS")
    print("=" * 70)
    df_faturamento_mes = faturamento_por_mes(df_analitico)
    print(df_faturamento_mes)

    grafico_faturamento_mensal(df_faturamento_mes)

    produtos_vendidos = produtos_mais_vendidos(df_analitico)
    print("\n" + "=" * 70)
    print("PRODUTOS MAIS VENDIDOS")
    print("=" * 70)
    print(produtos_vendidos)

    grafico_produtos_mais_vendidos(produtos_vendidos)




    """ ANÁLISE EXPLORATÓRIA """

    if MODO_DEBUG:

        analise = AnaliseExploratoria()

        analise.analisar_dataframe(df_clientes, "Clientes")
        analise.analisar_dataframe(df_produtos, "Produtos")
        analise.analisar_dataframe(df_vendas, "Vendas")



if __name__ == "__main__":
    main()