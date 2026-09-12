# Ecommerce Analytics Project

Projeto desenvolvido em Python para simular um ambiente de e-commerce, gerar dados fictícios e aplicar técnicas de Ciência de Dados para transformar dados brutos de vendas em informações úteis para análise e tomada de decisão.

O projeto percorre um fluxo completo de análise de dados:

**Geração de dados → Armazenamento → Tratamento → Integração → Análise → Estatísticas → Visualização → Insights de negócio**

---

## 🎯 Objetivos

O projeto foi desenvolvido para responder a quatro perguntas fundamentais de negócio:

* **O que vender?** Identificar os produtos de maior sucesso.
* **Onde focar?** Identificar as categorias com maior faturamento.
* **Quando agir?** Analisar a evolução das vendas ao longo do tempo.
* **Para onde expandir?** Utilizar os dados geográficos disponíveis para futuras análises de mercado.

Além disso, o projeto tem como objetivos técnicos:

* Gerar dados fictícios para simular um e-commerce;
* Aplicar conceitos de Programação Orientada a Objetos;
* Manipular e analisar dados utilizando Pandas;
* Calcular indicadores e estatísticas de negócio;
* Integrar dados de clientes, produtos e vendas;
* Criar visualizações utilizando Matplotlib;
* Organizar o projeto de forma modular.

---

## 🛠️ Tecnologias

* Python 3
* Pandas
* Matplotlib
* Faker

---

## 📊 Análises Realizadas

### 1. Produtos mais vendidos

Identificação dos produtos com maior quantidade vendida, permitindo analisar quais itens apresentam maior demanda.

**Aplicação no negócio:**

* Apoio ao planejamento de estoque;
* Priorização de produtos;
* Planejamento de compras;
* Identificação de produtos de maior demanda.

### 2. Faturamento por categoria

Agrupamento das vendas por categoria para identificar quais segmentos apresentam maior contribuição para o faturamento.

**Aplicação no negócio:**

* Direcionamento de campanhas de marketing;
* Priorização de categorias;
* Planejamento comercial;
* Identificação de oportunidades de crescimento.

### 3. Evolução do faturamento mensal

Análise temporal das vendas para observar a evolução do faturamento ao longo dos meses.

**Aplicação no negócio:**

* Planejamento financeiro;
* Planejamento de estoque;
* Identificação de períodos de maior ou menor desempenho;
* Apoio ao planejamento de campanhas promocionais.

---

## 📈 Visualizações

### Evolução do Faturamento Mensal

![Evolução do Faturamento](visualizacoes/Evolucao_do_faturamento_mensal.png)

### Faturamento por Categoria

![Faturamento por Categoria](visualizacoes/Faturamento_por_categoria.png)

### Produtos Mais Vendidos

![Produtos Mais Vendidos](visualizacoes/Produtos_mais_vendidos.png)

---

## 📌 Indicadores de Negócio

O projeto também contempla o cálculo de indicadores relacionados ao desempenho das vendas, incluindo:

* Faturamento total;
* Quantidade de vendas;
* Quantidade de produtos vendidos;
* Ticket médio;
* Faturamento por categoria;
* Produtos mais vendidos;
* Evolução do faturamento mensal.

---

## 🔎 Insights de Negócio

As análises desenvolvidas demonstram como os dados podem apoiar diferentes decisões empresariais.

### Otimização de estoque

A identificação dos produtos mais vendidos permite direcionar a reposição e o planejamento de compras para os itens de maior demanda.

### Marketing direcionado

A análise do faturamento por categoria permite identificar os segmentos com maior importância financeira e apoiar estratégias de marketing mais direcionadas.

### Planejamento estratégico

A evolução mensal do faturamento permite acompanhar o comportamento das vendas e identificar períodos que merecem maior atenção.

### Decisões baseadas em dados

O projeto demonstra a transformação de dados brutos em indicadores, visualizações e informações que podem apoiar decisões de negócio.

---

## 🧩 Metodologia

O projeto foi desenvolvido de forma modular, separando as principais responsabilidades da aplicação.

Os dados de clientes, produtos e vendas são gerados de forma fictícia e armazenados em arquivos CSV.

Posteriormente, os dados são carregados e integrados para formar um **DataFrame analítico**, permitindo realizar análises combinadas entre clientes, produtos e vendas.

A análise utiliza conceitos de:

* Manipulação de DataFrames;
* Agrupamento de dados;
* Estatística descritiva;
* Análise temporal;
* Integração de dados;
* Visualização de dados.

---

## 📁 Estrutura do Projeto

```text
ecommerce-analytics-project/
│
├── analysis/                         # Análises e processamento dos dados
│   ├── analise_exploratoria.py      # Análise exploratória dos DataFrames
│   ├── carregar_dados.py            # Carregamento dos arquivos CSV
│   ├── estatisticas_negocio.py      # Métricas e estatísticas de negócio
│   └── executar_analise.py          # Execução das análises
│
├── data/                             # Dados utilizados no projeto
│   ├── catalogo.py                  # Catálogo de produtos
│   └── raw/                         # Dados brutos em formato CSV
│       ├── clientes.csv
│       ├── produtos.csv
│       └── vendas.csv
│
├── models/                           # Modelos e estruturas de dados
│   ├── cliente.py
│   ├── produto.py
│   └── venda.py
│
├── services/                         # Serviços de geração e exportação
│   ├── exportador_csv.py
│   ├── gerar_clientes.py
│   ├── gerar_produtos.py
│   └── gerar_vendas.py
│
├── visualizacoes/                    # Visualizações dos resultados
│   ├── __init__.py
│   ├── graficos.py
│   ├── Evolucao_do_faturamento_mensal.png
│   ├── Faturamento_por_categoria.png
│   └── Produtos_mais_vendidos.png
│
├── .gitignore                        # Arquivos ignorados pelo Git
├── main.py                           # Ponto de entrada da aplicação
└── README.md                         # Documentação do projeto
```

---

## 🚀 Resultados

Ao final do projeto, foi construído um fluxo de análise capaz de transformar dados fictícios de vendas em informações para apoiar decisões relacionadas a:

* Produtos;
* Categorias;
* Faturamento;
* Estoque;
* Marketing;
* Planejamento comercial.

O projeto demonstra, na prática, a utilização de Python e Pandas para análise de dados e Matplotlib para comunicação visual dos resultados.

---

## ⚠️ Limitações

Os dados utilizados neste projeto são **fictícios**, criados exclusivamente para fins educacionais e de demonstração.

A análise geográfica está preparada na base de dados por meio das informações de cidade e estado dos clientes, porém uma análise específica de faturamento ou vendas por região não foi implementada nesta versão.

---

## 🔮 Possíveis Evoluções

O projeto poderá ser ampliado futuramente com:

* Análise de faturamento por estado;
* Ranking de cidades;
* Análise de participação percentual das categorias;
* Indicadores de margem e lucro;
* Dashboard interativo;
* Utilização de bases de dados maiores e mais próximas de cenários reais;
* Automação de relatórios.

Essas funcionalidades podem fazer parte de uma futura versão do projeto.

---

## 📚 Objetivo Educacional

Este projeto faz parte do processo de aprendizagem e desenvolvimento de competências em **Ciência de Dados, Python, análise de dados e visualização de informações**.

Mais do que construir uma aplicação, o objetivo foi compreender o processo de transformar dados em informações úteis para responder a perguntas de negócio.

**Dados → Análise → Insight → Decisão**
