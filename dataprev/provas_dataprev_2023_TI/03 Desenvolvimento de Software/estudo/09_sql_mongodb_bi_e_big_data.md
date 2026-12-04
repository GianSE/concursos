# 09 – SQL (view, produto cartesiano, UNION), MongoDB, BI e Big Data

Itens: **94, 103, 104, 105, 106, 107** (6 itens).

## O que estudar

- SQL: VIEW (e view materializada), junções, produto cartesiano, operadores de conjunto (`UNION`, `UNION ALL`, `INTERSECT`, `EXCEPT`).
- NoSQL: tipos, MongoDB (documento, collection, BSON).
- DW, ETL, OLAP e BI.
- Big Data: 5 Vs, Hadoop, Spark, NoSQL, data lake.

## Teoria

### VIEW
Objeto do banco que guarda **uma consulta** (SELECT) e se comporta como tabela virtual. A view comum **não armazena linhas**: ao ser consultada, executa a query sobre as tabelas-base. Usos: simplificar consultas, ocultar colunas (segurança), abstrair o esquema. **View materializada** é diferente: armazena o resultado fisicamente e precisa ser atualizada (`REFRESH`).

```sql
CREATE VIEW v_clientes_sp AS
SELECT id, nome FROM cliente WHERE uf = 'SP';
```

### Produto cartesiano
Sem condição de junção, o `SELECT` com mais de uma tabela devolve todas as combinações: m x n linhas.
```sql
SELECT * FROM A, B;            -- produto cartesiano
SELECT * FROM A CROSS JOIN B;  -- idem, explícito
SELECT * FROM A JOIN B ON A.id = B.a_id;  -- junção
```
Cuidado: `WHERE` é o filtro tradicional que transforma o produto em junção; em sintaxe `JOIN ... ON` a condição está no `ON`.

### UNION
Combina o resultado de dois `SELECT`s, **empilhando linhas**. Regras: **mesmo número de colunas**, em ordem correspondente e **tipos compatíveis** (conversíveis). Nomes das colunas vêm do primeiro SELECT. `UNION` elimina duplicatas; `UNION ALL` mantém (mais rápido). Não exige tamanhos idênticos, mas exige tipos compatíveis; colunas de tipos incompatíveis geram erro.

### MongoDB
Banco **NoSQL orientado a documentos** (JSON/BSON, esquema flexível).

| Relacional | MongoDB |
|---|---|
| Banco de dados | Database |
| **Tabela** | **Collection** |
| **Linha/tupla/registro** | **Documento** |
| Coluna | Campo |
| JOIN | `$lookup` ou documentos embutidos |

```js
db.clientes.insertOne({ nome: "Ana", telefones: ["61-9...", "11-9..."] })
db.clientes.find({ nome: "Ana" })
```
Collection = **conjunto de documentos**, equivalente a tabela, não a registro.

### DW e BI
- **Data Warehouse**: repositório integrado, orientado a assunto, histórico e não volátil, voltado a análise. Alimentado por **ETL** (extrair, transformar, carregar). Modelagem dimensional (fato e dimensões).
- **BI (Business Intelligence)**: processos, ferramentas e técnicas para transformar dados (do DW, data marts) em **informação para apoiar decisões**: dashboards, relatórios, OLAP (*drill-down*, *roll-up*, *slice*, *dice*), mineração.

### Big Data
Volumes, velocidade e variedade que excedem a capacidade de SGBDs relacionais tradicionais. 3Vs (Volume, Velocidade, Variedade), estendidos a 5Vs (Veracidade, Valor). Ferramentas **distintas**: **Hadoop** (HDFS, MapReduce, YARN), **Spark**, Hive, HBase, **Kafka**, bancos NoSQL (MongoDB, Cassandra, Redis, Neo4j), data lake. Podem coexistir com relacionais (SQL sobre Big Data: Hive, Spark SQL), mas **não são as mesmas ferramentas**.

## Itens da prova comentados

**Item 94 – Gabarito: ERRADO.**
"Uma collection no MongoDB é equivalente a uma tupla ou registro nos bancos de dados relacionais."
Collection ~ **tabela**; o **documento** ~ registro. Versão certa: "Um documento no MongoDB é equivalente a uma tupla/registro."

**Item 103 – Gabarito: CERTO.**
"Uma VIEW é um objeto do banco de dados, mas não possui nenhuma linha em sua estrutura, pois faz referência a linhas e colunas de outras tabelas."
Tabela virtual sem armazenamento próprio (no caso da view comum).

**Item 104 – Gabarito: CERTO.**
"Ao executar um comando de SELECT em mais de uma tabela sem a cláusula WHERE, o resultado será o produto cartesiano das tabelas acessadas."
Sem condição de junção, todas as combinações são retornadas.

**Item 105 – Gabarito: ERRADO.**
"O comando UNION é utilizado para combinar as linhas de duas tabelas, mesmo que as colunas dessas tabelas sejam de tipos e tamanhos diferentes."
A primeira parte está correta, mas o UNION exige mesmo número de colunas e **tipos compatíveis**; colunas de tipos diferentes (incompatíveis) geram erro. Versão certa: "...desde que tenham o mesmo número de colunas e tipos de dados compatíveis."

**Item 106 – Gabarito: CERTO.**
"Um dos objetivos da BI (Business Intelligence) é fornecer informações coletadas em DW (Data Warehouses) para tomada de decisões."
Descrição clássica de BI sobre DW.

**Item 107 – Gabarito: ERRADO.**
"As ferramentas utilizadas para manipular dados em Big Data são as mesmas utilizadas em bancos de dados relacionais."
Big Data usa ferramentas próprias (Hadoop, Spark, NoSQL, Kafka); SGBDs relacionais tradicionais não escalam bem para esse cenário.

## Pegadinhas do Cebraspe neste tema

- Equivalências do MongoDB: **collection = tabela; documento = registro**.
- View "armazena dados" (para a comum, não armazena; para a materializada, armazena).
- UNION "sem restrições" de colunas.
- "As mesmas ferramentas": Big Data x relacional.
- Item "SELECT sem WHERE": produto cartesiano é o resultado (com mais de uma tabela); com uma tabela só, devolve todas as linhas.

## Para ir além

- Tipos de JOIN (INNER, LEFT, RIGHT, FULL), subconsultas, `GROUP BY`/`HAVING`, funções de janela, CTE.
- Índices (B-tree, hash), plano de execução, transações, ACID x BASE, teorema CAP.
- Tipos de NoSQL: chave-valor, documento, coluna larga, grafo.
- ETL x ELT, OLTP x OLAP, data mart, data lake e lakehouse, esquemas estrela/floco de neve.
- Mineração de dados (CRISP-DM), governança e qualidade de dados (DAMA-DMBOK).
