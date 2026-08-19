# Ecommerce Analytics Project

Projeto desenvolvido em Python para geração de dados fictícios de um e-commerce e realização de análises utilizando técnicas de Ciência de Dados.

## Objetivos

- Gerar dados fictícios realistas
- Simular um ambiente de e-commerce
- Aplicar Programação Orientada a Objetos
- Desenvolver análises com Pandas
- Criar visualizações de dados
- Construir um dashboard interativo

## Tecnologias

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Faker

## Estrutura do Projeto

## 📁 Estrutura do Projeto

```text
ecommerce-analytics-project/
│
├── analysis/                    # Análises e processamento dos dados
│   ├── analise_exploratoria.py # Análise exploratória dos DataFrames
│   ├── carregar_dados.py       # Carregamento dos arquivos CSV
│   ├── estatisticas_negocio.py # Métricas e estatísticas de negócio
│   └── executar_analise.py     # Execução das análises
│
├── data/                        # Dados utilizados no projeto
│   ├── catalogo.py             # Catálogo de produtos
│   └── raw/                    # Dados brutos em formato CSV
│       ├── clientes.csv
│       ├── produtos.csv
│       └── vendas.csv
│
├── models/                      # Modelos e estruturas de dados
│   ├── cliente.py
│   ├── produto.py
│   └── venda.py
│
├── services/                    # Serviços de geração e exportação
│   ├── exportador_csv.py
│   ├── gerar_clientes.py
│   ├── gerar_produtos.py
│   └── gerar_vendas.py
│
├── visualizacoes/               # Visualização dos resultados
│   ├── __init__.py
│   ├── graficos.py
│   └── Evolucao_do_faturamento_mensal.png
|   └── Faturamento_por_categoria.png
│
├── .gitignore                   # Arquivos ignorados pelo Git
├── main.py                      # Ponto de entrada da aplicação
└── README.md                    # Documentação do projeto
