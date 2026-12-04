# 02 - SQL, administração de BD, MySQL, BI, Big Data e replicação

Itens da prova: **54, 55, 59, 60, 61, 62, 63, 64, 65** (9 itens).

## O que estudar
- Subconjuntos da SQL: DDL, DML, DQL, DCL, TCL.
- VIEW (e view materializada), produto cartesiano, JOIN, UNION/UNION ALL.
- MySQL: engines (MyISAM x InnoDB), bloqueios, prioridade de comandos.
- BI, Data Warehouse, ETL, OLAP; Big Data (Hadoop, Spark, NoSQL).
- Replicação, réplicas de leitura, escalabilidade.

## Teoria

### 1. Subconjuntos da SQL
| Sigla | Nome | Comandos típicos | Função |
|---|---|---|---|
| DDL | Data Definition Language | CREATE, ALTER, DROP, TRUNCATE | Definir/alterar estrutura (esquema) |
| DML | Data Manipulation Language | INSERT, UPDATE, DELETE (e SELECT em muitos textos) | Manipular dados |
| DQL | Data Query Language | SELECT | Consultar |
| DCL | Data Control Language | GRANT, REVOKE | Controlar acesso/permissões |
| TCL | Transaction Control Language | COMMIT, ROLLBACK, SAVEPOINT | Controlar transações |

```sql
GRANT SELECT, INSERT ON vendas.* TO 'ana'@'%';
REVOKE INSERT ON vendas.* FROM 'ana'@'%';
```

### 2. VIEW
Consulta armazenada com nome. **Não armazena dados** (a view comum é "tabela virtual"): ao ser consultada, executa o SELECT sobre as tabelas base. Serve para simplificar consultas, restringir colunas/linhas e dar segurança. Exceção importante: **view materializada** guarda o resultado fisicamente (Oracle, PostgreSQL).

### 3. Várias tabelas no FROM
```sql
SELECT * FROM cliente, pedido;           -- sem WHERE: produto cartesiano (m x n linhas)
SELECT * FROM cliente c, pedido p WHERE c.id = p.id_cliente;  -- junção
```

### 4. UNION
Combina resultados de dois SELECTs, eliminando duplicatas (`UNION ALL` mantém). Exige **mesmo número de colunas** e **tipos compatíveis** em cada posição; nomes das colunas vêm do primeiro SELECT.

### 5. MySQL: concorrência
Com engine **MyISAM** há bloqueio em nível de tabela e, por padrão, **comandos de atualização têm prioridade sobre os de seleção** (o manual descreve que a escrita tem prioridade maior que a leitura; existem opções como `LOW_PRIORITY`, `HIGH_PRIORITY`, `max_write_lock_count`). **InnoDB** usa bloqueio em nível de linha e MVCC.

### 6. BI, DW e Big Data
- **DW (Data Warehouse)**: repositório integrado, histórico, orientado a assunto e não volátil, alimentado por **ETL** (extração, transformação, carga).
- **BI**: processos e ferramentas (dashboards, OLAP, mineração) que transformam dados do DW em informação para decisão.
- **Big Data**: os "Vs" (volume, velocidade, variedade, veracidade, valor). Ferramentas próprias: Hadoop/HDFS, MapReduce, Spark, Kafka, NoSQL (MongoDB, Cassandra, HBase). Não são as mesmas dos SGBDs relacionais, embora haja SQL-on-Hadoop (Hive, Presto).

### 7. Replicação e performance em larga escala
- **Replicação primário-réplica (master-slave)**: escritas no primário, leituras em réplicas -> **read scaling**, alívio do servidor principal, também ajuda em backup e disponibilidade.
- Outras técnicas: índices, particionamento, sharding, cache, tuning de consultas (EXPLAIN).
- Cuidado: replicação assíncrona pode ter *lag* (réplica levemente defasada).

## Itens da prova comentados

**54 - Gabarito: CERTO (C)**
> A DCL (Data Control Language) é utilizada para controlar quem tem acesso aos objetos do banco de dados.

GRANT/REVOKE definem permissões. Correto.

**55 - Gabarito: ERRADO (E)**
> A DDL (Data Definition Language) é utilizada em bancos de dados para comandos de UPDATE nas tabelas.

UPDATE é DML. DDL define estrutura (CREATE/ALTER/DROP).

**59 - Gabarito: CERTO (C)**
> Uma VIEW é um objeto do banco de dados, mas não possui nenhuma linha em sua estrutura, pois faz referência a linhas e colunas de outras tabelas.

View é objeto do BD, sem dados próprios (tabela virtual). Ponto de atenção: view materializada armazena linhas, mas o item trata da view no sentido clássico.

**60 - Gabarito: CERTO (C)**
> Ao executar um comando de SELECT em mais de uma tabela sem a cláusula WHERE, o resultado será o produto cartesiano das tabelas acessadas.

Sem condição de junção, cada linha de uma tabela combina com todas da outra (m x n).

**61 - Gabarito: ERRADO (E)**
> O comando UNION é utilizado para combinar as linhas de duas tabelas, mesmo que as colunas dessas tabelas sejam de tipos e tamanhos diferentes.

UNION exige mesmo número de colunas e tipos compatíveis (tamanhos diferentes costumam ser convertidos, mas tipos incompatíveis geram erro/conversão problemática). A parte "mesmo que... tipos diferentes" torna o item errado.

**62 - Gabarito: ERRADO (E)**
> Os comandos de atualização e de seleção têm a mesma prioridade no acesso às tabelas; por isso, são processados por ordem de chegada.

No MySQL (bloqueio de tabela), atualização tem prioridade maior que seleção; não é FIFO puro.

**63 - Gabarito: CERTO (C)**
> Um dos objetivos da BI (Business Intelligence) é fornecer informações coletadas em DW (Data Warehouses) para tomada de decisões.

Definição direta de BI sobre DW.

**64 - Gabarito: ERRADO (E)**
> As ferramentas utilizadas para manipular dados em Big Data são as mesmas utilizadas em bancos de dados relacionais.

Big Data usa Hadoop, Spark, NoSQL etc.; os dados são volumosos e variados (não estruturados), exigindo ferramentas distintas.

**65 - Gabarito: CERTO (C)**
> Alguns bancos de dados possuem opção de replicação de tabelas, com o objetivo de desafogar o servidor principal, direcionando as consultas mais pesadas para as réplicas.

Padrão de réplicas de leitura (read replicas).

## Pegadinhas do Cebraspe neste tema
- Colocar UPDATE/INSERT em DDL; SELECT às vezes é DQL, às vezes DML - leia o contexto.
- "Mesmo que" + algo que a regra proíbe (UNION com tipos diferentes).
- Afirmações absolutas: "mesmas ferramentas", "mesma prioridade".
- View x view materializada.

## Para ir além
- JOINs (INNER, LEFT, RIGHT, FULL), GROUP BY/HAVING, subconsultas, índices B-tree, EXPLAIN.
- Transações, ACID, níveis de isolamento; CAP e BASE.
- Modelagem dimensional (fato/dimensão), OLAP (roll-up, drill-down, slice, dice), Data Lake x DW, ELT.
- Sharding, particionamento, replicação síncrona x assíncrona.
