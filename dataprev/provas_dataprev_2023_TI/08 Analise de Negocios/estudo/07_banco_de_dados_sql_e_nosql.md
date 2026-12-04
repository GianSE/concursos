# 07 - Banco de dados: SQL, modelagem, NoSQL, ACID e BASE

Itens da prova: **102, 103, 104, 105, 106, 107** (6 itens).

## O que estudar
- Subconjuntos da SQL: DDL, DML, DQL, DCL, TCL.
- Funções agregadas, GROUP BY e HAVING.
- Modelagem: conceitual (MER), lógico, físico.
- NoSQL: tipos (documento, chave-valor, colunar, grafos), MongoDB.
- Propriedades ACID x BASE; teorema CAP.

## Teoria

### 1. Subconjuntos da SQL
| Sigla | Nome | Comandos |
|---|---|---|
| **DDL** | Definição de dados | `CREATE`, `ALTER`, `DROP`, (`TRUNCATE`, `RENAME`) |
| **DML** | Manipulação de dados | `INSERT`, `UPDATE`, `DELETE` (e `MERGE`); muitos autores incluem `SELECT` (outros chamam de **DQL**) |
| **DCL** | Controle de dados | `GRANT`, `REVOKE` (`DENY` no SQL Server) |
| **TCL/DTL** | Transações | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

### 2. Agregação
Funções agregadas: `COUNT`, `SUM`, `AVG`, `MIN`, `MAX`. **Sem GROUP BY**, a agregação cobre **a tabela inteira (ou o conjunto filtrado pelo WHERE)** e devolve uma linha.
```sql
-- média geral, sem GROUP BY: totalmente válido
SELECT AVG(salario) FROM funcionario;

-- média por departamento: aqui sim GROUP BY
SELECT depto, AVG(salario) AS media
FROM funcionario
GROUP BY depto
HAVING AVG(salario) > 5000;
```
Regra: GROUP BY é exigido quando se seleciona, junto com o agregado, **colunas não agregadas**. `WHERE` filtra linhas antes de agrupar; `HAVING` filtra grupos.

### 3. Níveis de modelagem
| Modelo | Nível | Conteúdo | Dependência de SGBD |
|---|---|---|---|
| **MER / DER** (entidade-relacionamento) | **Conceitual** | Entidades, atributos, relacionamentos, cardinalidades | Independente |
| **Modelo relacional** | **Lógico** | Tabelas, chaves primárias/estrangeiras, normalização | Independe de produto, depende do paradigma |
| **Modelo físico** | **Físico** | Tipos de dados, índices, particionamento, tablespaces | **Depende** do SGBD |

O MER **não** representa a estrutura física.

### 4. NoSQL
Famílias: **documento** (MongoDB, CouchDB), **chave-valor** (Redis, DynamoDB), **colunar/família de colunas** (Cassandra, HBase), **grafos** (Neo4j). Motivações: escala horizontal, esquema flexível, grandes volumes.

**MongoDB**: armazena **documentos BSON/JSON** em **coleções**. Operações CRUD: `insertOne/insertMany`, `find`, `updateOne/updateMany`, `deleteOne/deleteMany`, `aggregate` (pipeline). Essas operações de inserir/atualizar/remover/consultar são **manipulação de dados (DML)** no sentido conceitual, mesmo sem usar SQL.
```javascript
db.clientes.insertOne({ nome: "Ana", cidade: "Brasília" })
db.clientes.find({ cidade: "Brasília" })
db.clientes.updateOne({ nome: "Ana" }, { $set: { cidade: "Recife" } })
db.clientes.deleteOne({ nome: "Ana" })
```

### 5. ACID x BASE
**ACID** (transações em SGBD relacionais): **A**tomicidade (tudo ou nada), **C**onsistência (estado válido para estado válido), **I**solamento (transações concorrentes não se interferem), **D**urabilidade (confirmado persiste).

**BASE** (comum em NoSQL distribuídos): **B**asically **A**vailable (basicamente disponível), **S**oft state (estado "flexível", pode mudar sem entrada), **E**ventual consistency (consistência eventual). BASE **flexibiliza** (relaxa) o ACID privilegiando disponibilidade e escalabilidade.

**Teorema CAP**: em partição de rede, escolhe-se entre Consistência e Disponibilidade (C, A, P: só se garantem 2 de 3).

**Atomicidade não é exclusiva de relacionais**: o MongoDB garante atomicidade de operações em **um único documento** e, desde a versão 4.0, oferece **transações multidocumento** com propriedades ACID; outros NoSQL (ex.: Neo4j) também são ACID.

## Itens da prova comentados

### Item 102 - Gabarito: **CERTO**
> Na linguagem SQL, os comandos CREATE, ALTER e DROP são comandos de definição de dados.

São os comandos básicos de **DDL**.

### Item 103 - Gabarito: **ERRADO**
> O modelo entidade relacionamento (MER) representa a estrutura física de um banco de dados relacional.

O MER é **conceitual**; a estrutura física é o modelo físico. Versão certa: "O MER representa, em nível conceitual, entidades e relacionamentos do domínio."

### Item 104 - Gabarito: **ERRADO**
> Na linguagem SQL, a função agregada para cálculo de média de um único atributo deve ser combinada com a cláusula GROUP BY.

`SELECT AVG(coluna) FROM tabela` é válido **sem** GROUP BY. GROUP BY só é necessário ao combinar com colunas não agregadas.

### Item 105 - Gabarito: **CERTO**
> O banco de dados não relacional MongoDB utiliza comandos DML para manipular os documentos armazenados.

Inserir, atualizar, excluir e consultar documentos são operações DML (conceitualmente), mesmo em sintaxe própria do MongoDB.

### Item 106 - Gabarito: **CERTO**
> As propriedades BASE de bancos de dados não relacionais flexibilizam as propriedades ACID dos bancos de dados relacionais.

BASE relaxa a consistência imediata em troca de disponibilidade/escala.

### Item 107 - Gabarito: **ERRADO**
> A atomicidade é uma característica exclusiva de bancos de dados relacionais.

"Exclusiva" torna o item falso: há NoSQL com atomicidade (por documento no MongoDB, transações ACID multi-documento, Neo4j etc.).

## Pegadinhas do Cebraspe neste tema
- **"Deve", "exclusiva", "sempre"** em itens técnicos (AVG sem GROUP BY; atomicidade exclusiva).
- Confundir **MER (conceitual)** com modelo físico.
- Classificação dos comandos: `SELECT` ora é DML, ora DQL; `TRUNCATE` é DDL; `GRANT/REVOKE` é DCL; `COMMIT/ROLLBACK` é TCL.
- NoSQL "não tem transação/ACID/linguagem de manipulação": falso hoje.

## Para ir além
- Normalização (1FN, 2FN, 3FN, BCNF), dependências funcionais, chaves candidatas.
- Joins (INNER, LEFT, RIGHT, FULL, CROSS), subconsultas, `GROUP BY` com `HAVING`, `DISTINCT`, `UNION`.
- Índices (B-tree, hash), views, stored procedures, triggers.
- Níveis de isolamento (read uncommitted, read committed, repeatable read, serializable) e anomalias (dirty read, non-repeatable read, phantom).
- Teorema CAP e PACELC; sharding x replicação.
- Cardinalidades (1:1, 1:N, N:N), entidades fracas, generalização/especialização.
