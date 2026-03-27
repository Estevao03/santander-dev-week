 Desafio de ETL com Python

Este projeto faz parte do desafio Santander Dev Week 2023. O objetivo principal foi colocar em prática o fluxo **ETL (Extract, Transform, Load)** utilizando a linguagem Python e a biblioteca Pandas.

 O Projeto
O script processa uma lista de clientes de um banco fictício, analisa o limite de crédito de cada um e gera mensagens personalizadas de educação financeira de forma automatizada.

 Utilizadas
Python 3.12
Pandas: Para manipulação e transformação dos dados.
CSV: Como fonte de dados (Extração) e destino final (Carga).

Fluxo ETL
1.Extract (Extração):** Leitura do arquivo `dados.csv` contendo Nome, Conta e Limite.
2.Transform (Transformação):** Lógica em Python para segmentar os clientes por faixa de limite e criar mensagens personalizadas.
3. Load (Carga):** Exportação dos dados transformados para um novo arquivo `resultado_final.csv`.


Desenvolvido por Stevan como parte dos estudos em Ciência de Dados e Engenharia de Dados.