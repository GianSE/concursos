# 08 – Big Data: Hadoop, Spark, NoSQL e Data Lake (itens 109, 110, 119 e 120)

## O que estudar
- Ecossistema Hadoop: HDFS, YARN, MapReduce, Hive, HBase.
- Apache Spark: RDD/DataFrame, Spark SQL, MLlib, Streaming; Spark x MapReduce.
- NoSQL: tipos (chave-valor, documento, colunar, grafo) e escalabilidade horizontal.
- Data lake x data warehouse x banco relacional (schema-on-read x schema-on-write).

## Teoria

### Hadoop
Plataforma **open source** (Apache) para armazenamento e processamento distribuído de grandes volumes de dados em clusters de máquinas comuns (commodity hardware), com tolerância a falhas e escalabilidade horizontal.
- **HDFS**: sistema de arquivos distribuído (blocos replicados; NameNode e DataNodes).
- **YARN**: gerenciador de recursos/agendamento do cluster.
- **MapReduce**: modelo de processamento em lote (Map → Shuffle → Reduce).
- Ecossistema: Hive (SQL sobre HDFS), HBase (colunar NoSQL), Pig, Sqoop, Oozie, ZooKeeper.

### Spark
**Motor unificado de processamento distribuído** de dados em memória (muito mais rápido que MapReduce em cargas iterativas). Roda sobre Hadoop/YARN, Kubernetes ou standalone, lê HDFS, S3 etc. Não é sistema operacional.
- Módulos: **Spark SQL** (consultas SQL/DataFrames sobre dados estruturados e semiestruturados, como Parquet, JSON, CSV), **MLlib** (ML), **Structured Streaming**, **GraphX**.
- APIs: Scala, Java, Python (PySpark), R (SparkR), SQL.
```python
df = spark.read.json("clientes.json")
df.createOrReplaceTempView("clientes")
spark.sql("SELECT uf, COUNT(*) FROM clientes GROUP BY uf").show()
```
Spark SQL consulta dados por **tabelas/colunas/esquema**; não é "consultar arquivos pelo conteúdo" (busca textual seria Elasticsearch/Solr).

### NoSQL e escalabilidade
| Tipo | Exemplo | Uso |
|---|---|---|
| Chave-valor | Redis, DynamoDB | cache, sessões |
| Documento | MongoDB, CouchDB | dados semiestruturados (JSON) |
| Colunar (família de colunas) | Cassandra, HBase | grande volume e escrita intensa |
| Grafo | Neo4j | relacionamentos |

- **Relacional**: escala principalmente **verticalmente** (máquina mais potente e cara); esquema rígido; ACID; joins.
- **NoSQL**: foi projetado para escala **horizontal** (adicionar nós de hardware barato), esquema flexível, modelo BASE/consistência eventual, em geral. Esse é o argumento comum a favor do NoSQL para volumes massivos.
- Atenção: "NoSQL" costuma significar "Not only SQL"; nem todo NoSQL abre mão de ACID.

### Data lake
Repositório que armazena dados **brutos** em qualquer formato (estruturados, semiestruturados, não estruturados – logs, cliques, JSON, imagens), em geral em armazenamento barato (HDFS, S3). **Schema-on-read**: a estrutura é aplicada na leitura/análise. Já o data warehouse/relacional aplica **schema-on-write** (modela antes de gravar).

| | Data lake | Data warehouse |
|---|---|---|
| Dados | brutos, qualquer formato | tratados, estruturados |
| Esquema | on-read | on-write |
| Usuários | cientistas de dados, ML | analistas de BI |
| Custo de armazenamento | menor | maior |
| Risco | virar "data swamp" sem governança | rigidez |

## Itens da prova comentados

**Item 109** – Hadoop é plataforma open source que oferece solução confiável e escalável para armazenamento e análise de grande quantidade de dados.
Gabarito: **C**. Definição de manual (HDFS + processamento distribuído).

**Item 110** – Spark é uma arquitetura de sistema operacional para trabalhar com dados hierárquicos, usando o módulo Spark SQL, que permite consultar arquivos pelo seu conteúdo.
Gabarito: **E**. Spark é um motor/framework de processamento distribuído, não um sistema operacional. Spark SQL consulta dados estruturados/semiestruturados via SQL e DataFrames.

**Item 119** – Bancos relacionais permitem escalabilidade mais barata e menos trabalhosa que os não relacionais, pois não exigem máquinas extremamente poderosas e sua facilidade de manutenção possibilita menos profissionais.
Gabarito: **E**. Inverte a realidade: relacionais tendem a escalar verticalmente (máquinas poderosas e caras), enquanto NoSQL escala horizontalmente com hardware comum. Versão certa: "Os bancos não relacionais permitem escalabilidade mais barata...".

**Item 120** – E-commerce quer armazenar todos os dados de interação (visitas, cliques, compras, avaliações, comentários). Se decidir não estruturar e organizar antecipadamente, será melhor usar data lake do que banco relacional.
Gabarito: **C**. Dados variados, volumosos e sem estrutura prévia: caso típico de data lake (schema-on-read).

## Pegadinhas do Cebraspe neste tema
- Inverter vantagens (relacional x NoSQL em escalabilidade).
- Dar a uma tecnologia a natureza errada (Spark como "sistema operacional").
- Definições genéricas e elogiosas do Hadoop costumam estar certas.
- Mistura de conceitos: "consultar arquivos pelo conteúdo" soa a motor de busca.

## Para ir além
- Teorema CAP, ACID x BASE; sharding e replicação.
- Kafka, Flink, Airflow, Delta Lake/Iceberg, arquitetura lakehouse e medalhão (bronze/prata/ouro).
- Parquet/ORC/Avro; particionamento; Hive Metastore; Presto/Trino.
- RDD x DataFrame x Dataset, transformações lazy x ações, `cache`/`persist`.
- Os 5 Vs do Big Data (volume, velocidade, variedade, veracidade, valor).
