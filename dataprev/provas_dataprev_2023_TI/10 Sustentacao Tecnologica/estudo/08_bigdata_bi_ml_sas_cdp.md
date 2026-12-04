# 08 – Big Data, BI, Machine Learning, mineração de dados, Hadoop/CDP e SAS Viya

Itens: 81, 82, 83, 84, 85, 86, 87, 90 (8 itens)

## O que estudar
- Aprendizado supervisionado x não supervisionado x por reforço
- Business Intelligence: ETL, limpeza de dados (data cleansing), data warehouse
- Big Data: 5 Vs, dados estruturados/semiestruturados/não estruturados
- Hadoop: HDFS, YARN, MapReduce, Hadoop Common; ecossistema
- Mineração de dados (KDD, CRISP-DM)
- SAS Viya: SAS Environment Manager, SAS Studio, SAS Manage Workflows
- Cloudera Data Platform (CDP) em nuvem pública: usuários, credenciais, CLI/API

## Teoria

### Machine learning
| Tipo | Dados de treino | Objetivo | Exemplos |
|---|---|---|---|
| **Supervisionado** | **Rotulados** (entrada + saída esperada) | Aprender a mapear entrada -> saída | Classificação (spam), regressão (preço), árvores de decisão, SVM, regressão logística, redes neurais |
| **Não supervisionado** | **Sem rótulos** | Descobrir padrões/estrutura | Clusterização (k-means), redução de dimensionalidade (PCA), regras de associação |
| Semi-supervisionado | Poucos rótulos + muitos sem rótulo | | |
| Por reforço | Recompensas do ambiente | Aprender política de ação | Jogos, robótica |
Identificar padrões **sem** dados rotulados é característica do aprendizado **não supervisionado**.

### Business Intelligence e limpeza de dados
BI transforma dados em informação para decisão: fontes -> **ETL/ELT** -> data warehouse/data mart -> OLAP/dashboards. **Limpeza de dados (data cleansing/cleaning)**: remover duplicatas, tratar nulos e outliers, padronizar formatos, corrigir inconsistências. É tarefa de suporte primordial para a qualidade dos dados no BI ("garbage in, garbage out").

### Big Data
Caracterizado pelos **Vs**: Volume, Velocidade, Variedade (+ Veracidade, Valor). Dados podem ser **estruturados** (tabelas), **semiestruturados** (JSON, XML) ou **não estruturados** (texto, imagem, vídeo); distribuídos em **múltiplos servidores** (clusters). Não exige dados estruturados.

### Hadoop
| Componente | Função |
|---|---|
| **HDFS** | Sistema de arquivos distribuído (NameNode/DataNode, replicação de blocos) |
| **YARN** | Gerenciamento de recursos e agendamento de jobs |
| **MapReduce** | Modelo/framework de **processamento paralelo** (fases map, shuffle/sort, reduce) |
| **Hadoop Common** | Bibliotecas e utilitários comuns (incluindo manipulação e serialização de arquivos, abstração de sistema de arquivos, RPC) usados pelos demais módulos |
Ecossistema: Hive, HBase, Spark, Pig, Sqoop, Kafka, Oozie, ZooKeeper, Ranger (Cloudera/CDP traz SDX, Ranger, Atlas).
Biblioteca/utilitários comuns são atributo do **Hadoop Common**, não do MapReduce.

### Mineração de dados
Processo de descoberta de padrões úteis em grandes volumes de dados, na interseção de **aprendizado de máquina, estatística e bancos de dados**. Etapas KDD: seleção, pré-processamento, transformação, mineração, interpretação/avaliação. Modelo de processo CRISP-DM (entendimento do negócio, dos dados, preparação, modelagem, avaliação, implantação). Tarefas: classificação, regressão, clusterização, associação, detecção de anomalias.

### SAS Viya
- **SAS Environment Manager**: aplicação web de **administração** do ambiente; oferece dashboards com visão geral rápida da **integridade e status** do ambiente (serviços, servidores, usuários, jobs, contas, regras de autorização).
- **SAS Manage Workflows**: aplicação web para **criar e gerenciar fluxos de trabalho** (workflows) de processos de negócio; não é o painel de saúde do ambiente.
- **SAS Studio**: interface web para programar em SAS (e também Python em versões novas) e usar tarefas; oferece **snippets** (trechos de código prontos). Você pode copiar um snippet pronto, personalizar e salvar em **My Snippets** para uso futuro.
- SAS Visual Analytics, Visual Statistics, Model Studio etc.

### Cloudera Data Platform (CDP) em nuvem pública
Para usar CDP por **CLI** (`cdp`) ou **API**, a conta de usuário (humano ou de máquina/"machine user") precisa de **credenciais de acesso à API**: um par **chave de acesso (access key ID) e chave privada**, gerado no Management Console, usado para assinar requisições. Também há perfis na configuração da CLI (`~/.cdp/credentials`). Autenticação de usuário humano no console costuma ser via SSO/provedor de identidade (SAML).

## Itens da prova comentados

**Item 81 – Gabarito: E**
"Os métodos de aprendizado supervisionado são capazes de identificar padrões em um conjunto de dados sem a necessidade de receberem dados de treinamento rotulados."
Errado: supervisionado **exige** dados rotulados. Sem rótulos = não supervisionado.

**Item 82 – Gabarito: C**
"A limpeza de dados é uma tarefa de suporte primordial em termos de manutenção dos dados usados como parte do processo de business intelligence."
Correto.

**Item 83 – Gabarito: E**
"O Hadoop MapReduce possui diversas bibliotecas para manipulação e serialização de arquivos e pode ser utilizado para disponibilizar integrações de interface para outros sistemas."
Errado: a descrição (bibliotecas e utilitários comuns, serialização, integração) refere-se ao **Hadoop Common**. O MapReduce é o módulo de processamento paralelo de dados.

**Item 84 – Gabarito: C**
"Big Data se refere a grandes e complexos conjuntos de dados, que podem estar alocados em múltiplos servidores, e não necessariamente esses dados precisam estar estruturados."
Correto.

**Item 85 – Gabarito: C**
"A mineração de dados é um processo cujos alicerces são aprendizado de máquina, análises estatísticas e volumes de dados."
Correto.

**Item 86 – Gabarito: E**
"SAS Manage Workflows é uma aplicação web para gerenciar um ambiente SAS Viya que fornece uma visão geral rápida da integridade e do status do seu ambiente."
Errado: quem faz isso é o **SAS Environment Manager** (a aplicação web de administração do ambiente). Manage Workflows serve para gerenciar fluxos de trabalho.

**Item 87 – Gabarito: C**
"Uma conta de usuário do CDP (um usuário ou um usuário da máquina) deve ter credenciais de acesso à API (Application Programming Interface) para acessar os serviços do CDP por meio da CLI ou da API do CDP."
Correto.

**Item 90 – Gabarito: C**
"O SAS Studio fornece trechos de código predefinidos (SAS Snippets) para serem utilizados, a partir desses trechos é possível criar uma cópia, personalizar o código e salvar para uso futuro na pasta Meus Snippets."
Correto.

## Pegadinhas do Cebraspe neste tema
- Trocar módulos do Hadoop (Common x MapReduce x HDFS x YARN).
- Trocar aplicações do SAS Viya (Environment Manager x Manage Workflows).
- Supervisionado x não supervisionado: sempre cheque "rotulados".
- "Não necessariamente estruturados" é afirmação correta sobre Big Data.

## Para ir além
- Algoritmos: k-means, árvores, random forest, SVM, naive Bayes, redes neurais; métricas (acurácia, precisão, recall, F1, matriz de confusão); overfitting, validação cruzada.
- Data warehouse: modelo estrela e floco de neve, dimensão x fato, OLAP (roll-up, drill-down, slice, dice), SCD.
- Spark (RDD, DataFrame), Hive, HBase, Kafka; arquitetura lambda/kappa; data lake x data warehouse.
- SAS: linguagem SAS (DATA step, PROC), CAS (Cloud Analytic Services), SAS Viya Administration.
- CDP: Public Cloud (Environments, Data Hub, Data Warehouse, Machine Learning), SDX, Ranger, Atlas.
