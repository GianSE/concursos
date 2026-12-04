# DATAPREV 2023 – Analista de TI, Perfil Inteligência da Informação (Prova 01)

## O que é esta prova
- Banca: Cebraspe. Edital DATAPREV 2023. Cargo: Analista de Tecnologia da Informação – Perfil: **Inteligência da Informação**.
- Este material cobre só os **Conhecimentos Específicos: itens 51 a 120 (70 itens)**. A **parte básica (itens 1 a 50) não está nos arquivos usados** e não foi tratada aqui.
- Formato Certo/Errado: cada item é julgado como C ou E. No padrão Cebraspe, **um item errado anula um item certo** (o saldo é certos − errados). Por isso, quando você realmente não sabe, **deixar em branco às vezes compensa**. Confira sempre as regras do edital da sua prova.
- Gabarito usado: oficial definitivo. Itens **76 e 81 foram anulados (X)**.
- Perfil da prova: bem técnico em **ciência de dados**: matemática/estatística (20 itens), Python/R (23), machine learning (15), big data/NoSQL (4) e modelagem/SQL (8).

## Mapa dos temas

| Tema | Nº de itens | Quais itens | Arquivo |
|---|---|---|---|
| Cálculo e álgebra linear | 10 | 51–60 | [01_calculo_e_algebra_linear.md](01_calculo_e_algebra_linear.md) |
| Probabilidade e inferência estatística | 10 | 61–70 | [02_probabilidade_e_inferencia.md](02_probabilidade_e_inferencia.md) |
| Python: NumPy e Pandas | 8 | 71–75, 91, 92, 93 | [03_python_numpy_e_pandas.md](03_python_numpy_e_pandas.md) |
| Aprendizado não supervisionado | 6 | 76–81 | [04_aprendizado_nao_supervisionado.md](04_aprendizado_nao_supervisionado.md) |
| Aprendizado de máquina e redes neurais | 9 | 82–90 | [05_aprendizado_de_maquina_e_redes_neurais.md](05_aprendizado_de_maquina_e_redes_neurais.md) |
| Python: SciPy, Matplotlib, Seaborn, Streamlit, TensorFlow | 6 | 94–99 | [06_python_visualizacao_scipy_streamlit_tensorflow.md](06_python_visualizacao_scipy_streamlit_tensorflow.md) |
| Linguagem R (básico, dplyr, Leaflet, R Markdown) | 9 | 100–108 | [07_linguagem_r.md](07_linguagem_r.md) |
| Big data: Hadoop, Spark, NoSQL e data lake | 4 | 109, 110, 119, 120 | [08_big_data_hadoop_spark_nosql_e_data_lake.md](08_big_data_hadoop_spark_nosql_e_data_lake.md) |
| Modelagem de dados e SQL (DDL/DML/JOIN) | 8 | 111–118 | [09_modelagem_de_dados_e_sql.md](09_modelagem_de_dados_e_sql.md) |
| **Total** | **70** | 51–120 | |

Gabarito oficial, resumo (C/E/X): 51 E, 52 E, 53 C, 54 C, 55 E, 56 C, 57 E, 58 E, 59 C, 60 C, 61 E, 62 E, 63 C, 64 C, 65 C, 66 C, 67 E, 68 E, 69 C, 70 E, 71 E, 72 C, 73 C, 74 E, 75 C, 76 X, 77 C, 78 E, 79 C, 80 E, 81 X, 82 E, 83 E, 84 C, 85 E, 86 C, 87 E, 88 C, 89 C, 90 E, 91 E, 92 C, 93 E, 94 E, 95 C, 96 E, 97 C, 98 C, 99 C, 100 E, 101 E, 102 C, 103 E, 104 C, 105 E, 106 E, 107 E, 108 C, 109 C, 110 E, 111 C, 112 E, 113 C, 114 E, 115 C, 116 C, 117 E, 118 E, 119 E, 120 C.

## Ordem de estudo sugerida
1. **Probabilidade e inferência (02)**: 10 itens e base de ML; os cálculos são curtos e rendem pontos seguros.
2. **Cálculo e álgebra linear (01)**: 10 itens; base de PCA, gradiente e redes neurais.
3. **Python NumPy/Pandas (03)**: base de todo o código Python; itens de "saída de código" são fáceis de acertar com treino.
4. **Aprendizado de máquina e redes neurais (05)** e depois **não supervisionado (04)**: 15 itens, conceitos que se repetem.
5. **Linguagem R (07)**: 9 itens com sintaxe e contas simples; compare com Python.
6. **Python: SciPy/Matplotlib/Seaborn/Streamlit/TensorFlow (06)**: 6 itens, leitura de documentação.
7. **Modelagem e SQL (09)**: 8 itens, conceitos de banco (rápido de revisar).
8. **Big data/NoSQL/data lake (08)**: 4 itens, teoria curta.

## Checklist de tópicos
- [ ] Integral por partes e função gama; derivadas de x·e^(-x)
- [ ] Mínimo de soma de quadrados = média; produto escalar x vetorial
- [ ] Inversa, autovalores e transposta de matriz 2x2
- [ ] Marginais, condicional, esperança, variância e covariância em tabela conjunta
- [ ] Exponencial: falta de memória, média e variância; P(V = x) = 0 em contínua
- [ ] Bernoulli: EMV e variância; confiança x amplitude do IC
- [ ] NumPy: `*` x `dot`, broadcasting, `poly1d`, array estruturado e shape
- [ ] Pandas: Series, DataFrame, `describe` x `head/tail`; conferir count/mean
- [ ] Seleção x extração de atributos; PCA; regras de associação
- [ ] k-means x k-medoids; refinamento iterativo
- [ ] Classificação x regressão; SVM; aprendizado por reforço
- [ ] MLP, feedforward x recorrente, backpropagation, CNN
- [ ] SciPy (`constants`, `optimize.root`), Matplotlib `pyplot`, Seaborn `histplot`
- [ ] Streamlit e TensorFlow (pipelines/TFX)
- [ ] R: `#` para comentário, `matrix`, `det`, `dim`, `*` x `%*%`
- [ ] dplyr `select` por posição; `data.frame` e `dim`
- [ ] Leaflet (mapas) e R Markdown
- [ ] Hadoop (HDFS/MapReduce/YARN) x Spark (SQL, MLlib)
- [ ] NoSQL x relacional (escala horizontal x vertical); data lake x data warehouse
- [ ] Níveis conceitual/lógico/físico; integridade referencial; formas normais
- [ ] Modelagem dimensional (fato x dimensão; estrela x floco de neve)
- [ ] DDL x DML x DQL x DCL x TCL; todos os tipos de JOIN

## Fontes oficiais e de referência
Cite-se apenas materiais reais. Procure-os pelo nome nos sites oficiais.
- **Cálculo/Álgebra linear**: James Stewart, *Cálculo*; Boldrini et al., *Álgebra Linear*.
- **Probabilidade/Estatística**: Morettin e Bussab, *Estatística Básica*; Sheldon Ross, *A First Course in Probability*.
- **NumPy e Pandas**: documentação oficial em numpy.org e pandas.pydata.org (User Guide, "Broadcasting", "Structured arrays", `DataFrame.describe`).
- **Aprendizado de máquina**: documentação do scikit-learn (scikit-learn.org, User Guide: clustering, decomposition/PCA, SVM); Han, Kamber e Pei, *Data Mining: Concepts and Techniques*; Goodfellow, Bengio e Courville, *Deep Learning*; Sutton e Barto, *Reinforcement Learning: An Introduction*.
- **SciPy, Matplotlib, Seaborn**: docs.scipy.org, matplotlib.org (tutorial do pyplot), seaborn.pydata.org (API: `histplot`).
- **Streamlit e TensorFlow**: docs.streamlit.io; tensorflow.org (guias do Keras, `tf.data` e TFX).
- **Linguagem R**: *An Introduction to R* (CRAN, r-project.org); dplyr em dplyr.tidyverse.org; Leaflet para R em rstudio.github.io/leaflet; *R Markdown: The Definitive Guide* (Xie, Allaire e Grolemund).
- **Hadoop e Spark**: hadoop.apache.org e spark.apache.org (Spark SQL, DataFrames e Datasets Guide); Tom White, *Hadoop: The Definitive Guide*.
- **Modelagem, SQL, NoSQL**: Elmasri e Navathe, *Sistemas de Banco de Dados*; Silberschatz, Korth e Sudarshan, *Sistema de Banco de Dados*; Kimball e Ross, *The Data Warehouse Toolkit*; Machado, *Projeto de Banco de Dados*.
- **Provas**: portal do Cebraspe (cebraspe.org.br), edital e gabaritos do concurso DATAPREV 2023.

## Como usar cada arquivo
Cada arquivo traz: o que estudar, teoria, itens da prova comentados (com gabarito oficial), pegadinhas e tópicos vizinhos. Onde o gabarito é discutível, aparece como **ponto de atenção**: mantenha o oficial, mas entenda o raciocínio da banca (principalmente itens 85, 87, 99, 105, 112 e 116).
