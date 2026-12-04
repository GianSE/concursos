# 10 - Business Intelligence, Data Warehouse, Big Data e aprendizado de máquina

Itens da prova: **96, 97, 98, 99, 100, 101, 118, 119, 120** (9 itens).

## O que estudar
- BI: objetivo, arquitetura; OLTP x OLAP.
- Data warehouse (características de Inmon), data mart, modelo dimensional (estrela/floco de neve), ETL/ELT.
- Cubo OLAP e operações (drill-down, roll-up, slice, dice, pivot).
- Tipos de análise: descritiva, diagnóstica, preditiva, prescritiva.
- Dashboards.
- Big Data (5 Vs), cluster/processamento distribuído (Hadoop, Spark).
- Estatística descritiva: box plot, quartis, outliers.
- Aprendizado supervisionado x não supervisionado x por reforço.

## Teoria

### 1. BI e OLTP x OLAP
**BI (Business Intelligence)**: processos, tecnologias e ferramentas que transformam dados em informação e conhecimento para **apoiar decisões**. Os sistemas de BI trabalham sobre dados **históricos e consolidados** (data warehouse).

| | OLTP | OLAP |
|---|---|---|
| Foco | **Transações online** do dia a dia (operações) | **Análise** e apoio à decisão |
| Dados | Atuais, detalhados, normalizados | Históricos, consolidados, desnormalizados (dimensional) |
| Consultas | Curtas, muitas, leitura/escrita | Complexas, agregações, leitura |
| Exemplo | Registrar uma venda | Vendas por região e trimestre |

BI **não otimiza** o processamento de transações online (OLTP); ao contrário, **separa** a carga analítica do ambiente transacional para não prejudicá-lo.

### 2. Data warehouse (DW)
Definição de Inmon: coleção de dados **orientada a assunto, integrada, não volátil e variante no tempo**, para apoiar decisões.
- **Orientado a assunto**: organizado por temas (vendas, clientes).
- **Integrado**: dados de várias fontes padronizados.
- **Não volátil**: dados carregados **não são alterados/excluídos** no uso normal; só se acrescenta.
- **Variante no tempo (histórico)**: guarda **séries históricas** (por isso o DW **não contém apenas dados atualizados**; o histórico é essencial para tendências e comparações).

**Data mart**: subconjunto departamental do DW. **Modelo dimensional** (Kimball): tabela **fato** (medidas) cercada de **dimensões** (tempo, produto, cliente): esquema **estrela** (dimensões desnormalizadas) ou **floco de neve** (normalizadas).

### 3. ETL
**Extract - Transform - Load**: extrai dados de **múltiplas fontes e formatos** (bancos relacionais, planilhas, arquivos CSV/XML/JSON, APIs, logs), **transforma** (limpeza, padronização, conversão, deduplicação, agregação, regras de negócio) e **carrega** no DW. **ELT** inverte a ordem (carrega e transforma no destino; comum em nuvem/data lakes). Staging area = área temporária.

### 4. OLAP e cubos
**OLAP**: análise multidimensional e interativa. **Cubo**: estrutura de dados **multidimensional** (ex.: tempo x produto x região, com medida vendas) que permite analisar a **mesma informação sob múltiplos enfoques/dimensões**.
Operações: **drill-down** (detalhar), **roll-up/drill-up** (consolidar), **slice** (fatia uma dimensão), **dice** (subcubo com várias dimensões filtradas), **pivot/rotação**. Variantes: ROLAP (relacional), MOLAP (multidimensional), HOLAP (híbrido).

### 5. Tipos de análise de dados
| Tipo | Pergunta | Exemplo |
|---|---|---|
| **Descritiva** | O que aconteceu? | Relatório de vendas do mês |
| **Diagnóstica** | Por que aconteceu? | Análise de causa da queda |
| **Preditiva** | O que provavelmente vai acontecer? | Previsão de demanda, risco de churn |
| **Prescritiva** | **O que fazer?** Recomenda **ações** para otimizar decisões futuras | Otimização de rotas, preço recomendado |

### 6. Dashboards
Painéis visuais que **consolidam informações e indicadores-chave (KPIs)** para monitoramento. Também são úteis para **análise e gerenciamento** dos indicadores: permitem filtros, drill-down, comparação com metas e alertas, apoiando a tomada de decisão. Dizer que "não são úteis para análise" é falso.

### 7. Big Data e processamento distribuído
**5 Vs**: Volume, Velocidade, Variedade, Veracidade, Valor. Como um único servidor não dá conta, usa-se **arquitetura paralela e distribuída (cluster)**: dados e computação divididos entre nós (ex.: **Hadoop** com HDFS + MapReduce/YARN; **Spark** em memória). Cluster é o meio para analisar grandes bases, processar cálculos pesados e oferecer serviços especializados em diversos cenários. Escala **horizontal** (mais nós).

### 8. Box plot (diagrama de caixa)
Resume a distribuição com **cinco números**: **mínimo, Q1 (1º quartil), mediana (Q2), Q3, máximo**. A caixa vai de Q1 a Q3 (**IQR = Q3 - Q1**); a linha interna é a mediana; os "bigodes" vão até valores dentro de ~1,5 x IQR; pontos além são **outliers**. Mostra simetria/assimetria e dispersão; útil para comparar grupos e detectar valores atípicos na análise de dados.

### 9. Aprendizado de máquina
| Tipo | Dados de treino | Tarefas | Exemplos |
|---|---|---|---|
| **Supervisionado** | **Rotulados** (classificados manualmente) | **Classificação**, regressão | Spam x não spam; prever preço |
| **Não supervisionado** | **Sem rótulos** | **Agrupamento (clustering)**, associação, redução de dimensionalidade | K-means, regras de associação, PCA |
| **Por reforço** | Sem rótulos; **recompensas** de um ambiente | Decisão sequencial | Jogos, robótica |
| **Semissupervisionado** | Poucos rótulos + muitos sem rótulo | | |

## Itens da prova comentados

### Item 96 - Gabarito: **ERRADO**
> Uma das vantagens de sistemas de BI (business intelligence) é a otimização no processamento de transações online.

Processamento de transações online é **OLTP**; BI atua na **análise** (OLAP). Versão certa: "Uma das vantagens de sistemas de BI é apoiar a análise de dados e a tomada de decisão."

### Item 97 - Gabarito: **CERTO**
> Em OLAP, um cubo é uma estrutura de dados multidimensionais que permite a análise de dados a partir de múltiplos enfoques.

Definição correta de cubo OLAP.

### Item 98 - Gabarito: **CERTO**
> O objetivo das análises prescritivas é identificar ações recomendadas para otimização de decisões futuras.

Definição de análise prescritiva.

### Item 99 - Gabarito: **ERRADO**
> Data warehouse é um repositório de dados para análises e, portanto, deve conter apenas dados atualizados a fim de não enviesar a análise.

DW é **histórico, não volátil e variante no tempo**: guarda também dados antigos (com a data) para análise de tendências. Versão certa: "...e, portanto, mantém dados históricos integrados e não voláteis."

### Item 100 - Gabarito: **ERRADO**
> Dashboards são painéis informativos os quais apresentam, de forma visual, informações consolidadas que permitem o monitoramento de indicadores-chave; no entanto, os dashboards não são ferramentas úteis para análise ou gerenciamento desses indicadores.

A primeira parte está certa; o "no entanto" torna falso: dashboards são úteis também para **análise e gerenciamento** de indicadores.

### Item 101 - Gabarito: **CERTO**
> O ETL é um dos processos para alimentar um data warehouse e pode consumir dados de distintas fontes e diferentes formatos.

ETL integra fontes heterogêneas.

### Item 118 - Gabarito: **CERTO**
> Nas aplicações Big Data, a arquitetura paralela e distribuída (Cluster) é o meio para a criação de soluções capazes de analisar grandes bases de dados, processar seus pesados cálculos e disponibilizar serviços especializados para os mais diversos cenários.

Descreve corretamente o papel de clusters/processamento distribuído em Big Data.

### Item 119 - Gabarito: **CERTO**
> Um gráfico muito útil para a etapa de análise de dados é o box plot, que ajuda a identificar a distribuição real ou padrão dos valores dos dados, permite visualizar mediana, quartis, valores mínimos e máximos, além de identificar possíveis outliers.

Todos os elementos citados são do box plot.

### Item 120 - Gabarito: **ERRADO**
> Um sistema de aprendizado não supervisionado, dotado de um conjunto de dados de treinamento que foram classificados manualmente, tenta aprender, a partir desses dados de treinamento, uma forma de classificá-los, bem como de classificar novos dados, ainda não observados.

Dados rotulados manualmente e classificação = aprendizado **supervisionado**. No não supervisionado, os dados **não têm rótulos** e o sistema busca padrões/agrupamentos por conta própria.

## Pegadinhas do Cebraspe neste tema
- **Trocar o tipo de aprendizado** (supervisionado x não supervisionado): o critério é a presença de rótulos.
- **OLTP x OLAP**: BI não melhora transações.
- **DW com "apenas dados atualizados"**: DW é histórico.
- Duas metades com "no entanto/portanto/por isso": uma verdadeira + outra falsa.
- Análise descritiva x diagnóstica x preditiva x prescritiva: decore a pergunta de cada uma.

## Para ir além
- Modelagem dimensional: tabela fato (aditiva, semi-aditiva), dimensões lentamente mutáveis (SCD tipos 1, 2, 3), granularidade.
- Data lake x data warehouse x lakehouse; ELT; streaming (Kafka).
- Hadoop (HDFS, MapReduce, YARN, Hive), Spark, NoSQL e CAP.
- Métricas de classificação: acurácia, precisão, recall, F1, matriz de confusão; overfitting; validação cruzada.
- Estatística: média, mediana, moda, variância, desvio padrão, correlação, distribuição normal.
- Visualização: escolha de gráficos (barras, linhas, dispersão, histograma), Power BI/Tableau, boas práticas de design.
- Mineração de dados: CRISP-DM, regras de associação, árvores de decisão.
- LGPD aplicada a dados e BI (Lei 13.709/2018): anonimização, minimização.
