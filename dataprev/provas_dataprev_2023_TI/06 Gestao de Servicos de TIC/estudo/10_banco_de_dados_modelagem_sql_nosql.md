# 10 - Banco de dados: modelagem, normalização, SQL (DDL/DML), NoSQL e data lake

Itens desta prova: **98, 99, 100, 101, 102, 103, 104, 105, 106, 107** (10 itens).

## O que estudar
- Níveis de modelagem: conceitual, lógico, físico.
- Modelo relacional, chaves, integridade referencial.
- Normalização (1FN, 2FN, 3FN, BCNF).
- Modelagem dimensional: tabelas fato e dimensão, esquemas estrela e floco de neve.
- SQL: DDL, DML, DQL, DCL, TCL; tipos de JOIN.
- NoSQL (documento, chave-valor, coluna, grafo) x relacional; data lake x data warehouse.

## Teoria

### Níveis de modelagem
| Nível | Foco | Exemplo |
|---|---|---|
| **Conceitual** | **Visão do negócio sob a perspectiva dos dados**, independente de tecnologia; entidades e relacionamentos; fornece visão geral dos **requisitos de informação** | Diagrama Entidade-Relacionamento (DER) simples |
| Lógico | Estrutura em um modelo (relacional): tabelas, colunas, chaves | Tabelas e FKs sem detalhes do SGBD |
| Físico | Implementação no SGBD: tipos, índices, partições | Script DDL |

### Integridade referencial
Garante que uma **chave estrangeira (FK)** só aponte para uma chave primária existente na tabela referenciada. Evita registros órfãos e inconsistências. Benefícios: consistência e confiabilidade dos dados; também ajuda na compreensão e nas consultas (as ligações entre tabelas são confiáveis).

```sql
CREATE TABLE pedido (
  id INT PRIMARY KEY,
  cliente_id INT NOT NULL,
  FOREIGN KEY (cliente_id) REFERENCES cliente(id) ON DELETE RESTRICT
);
```

### Normalização
- **1FN**: valores atômicos (sem atributos multivalorados/grupos repetidos), linhas identificáveis.
- **2FN**: 1FN + nenhum atributo não-chave depende de **parte** da chave primária composta (sem dependência parcial).
- **3FN**: 2FN + nenhum atributo não-chave depende de outro atributo não-chave (sem dependência **transitiva**).
- As formas são **cumulativas**: estar na 3FN implica estar na 2FN e na 1FN.

### Modelagem dimensional (Data Warehouse/BI)
- **Fato**: eventos mensuráveis (vendas, valores, quantidades); geralmente **as maiores tabelas** (milhões/bilhões de linhas), com chaves para dimensões e métricas.
- **Dimensão**: contexto descritivo (tempo, produto, cliente, loja); geralmente **menores** que as tabelas fato.
- **Esquema estrela (star)**: fato no centro, dimensões desnormalizadas ao redor. **Floco de neve (snowflake)**: dimensões normalizadas em várias tabelas.
- Estrela e floco de neve são **modelos dimensionais** (de DW), e não "os principais modelos relacionais". O modelo relacional baseia-se em relações (tabelas), chaves e álgebra relacional.

### SQL por categoria
| Sigla | Significado | Comandos | Atua sobre |
|---|---|---|---|
| **DDL** | Data Definition Language | CREATE, ALTER, DROP, TRUNCATE | **Objetos** (tabelas, índices, views, procedures) |
| **DML** | Data Manipulation Language | INSERT, UPDATE, DELETE (e SELECT, para muitos autores) | **Dados** |
| DCL | Data Control | GRANT, REVOKE | Permissões |
| TCL | Transaction Control | COMMIT, ROLLBACK, SAVEPOINT | Transações |

SQL é **declarativa**: descreve **o que** se quer, não **como** obter.

### JOINs
- Padrão ANSI: `INNER JOIN`, `LEFT [OUTER] JOIN`, `RIGHT [OUTER] JOIN`, `FULL [OUTER] JOIN`, `CROSS JOIN` (produto cartesiano). Existe também `NATURAL JOIN` (e a auto-junção, que é um uso de qualquer join sobre a mesma tabela).
- Portanto, dizer que "somente" quatro tipos existem (omitindo o FULL OUTER JOIN) é falso.

```sql
SELECT c.nome, p.total
FROM cliente c
LEFT JOIN pedido p ON p.cliente_id = c.id;    -- todos os clientes, com ou sem pedido

SELECT * FROM a FULL OUTER JOIN b ON a.id = b.id; -- tudo de ambos os lados
```

### NoSQL x relacional e data lake
- **Relacional**: esquema rígido, ACID, joins, **escala verticalmente** (máquinas cada vez mais potentes e caras); escalar horizontalmente é possível, mas trabalhoso.
- **NoSQL**: esquemas flexíveis, modelos variados, projetado para **escalar horizontalmente** (adicionar nós de hardware comum), tipicamente com consistência eventual (teorema CAP, BASE). Em geral é **mais barato e menos trabalhoso escalar NoSQL** do que um relacional.
- **Data lake**: repositório que armazena **dados brutos**, estruturados, semiestruturados e não estruturados, sem exigir estrutura prévia (**schema-on-read**). **Data warehouse**: dados tratados e modelados (schema-on-write).

## Itens da prova comentados

**Item 98 - Gabarito: CERTO (C)**
Enunciado: A modelagem conceitual representa o negócio sob a perspectiva dos dados, e, em projetos de TI, o principal objetivo de um modelo de dados conceitual é fornecer uma visão geral dos requisitos de informação envolvidos no projeto.
Comentário: C. Descrição correta do modelo conceitual.

**Item 99 - Gabarito: ERRADO (E)**
Enunciado: O modelo em estrela e o modelo em floco de neve são os principais modelos de dados relacionais.
Comentário: esses são os principais modelos de dados **dimensionais** (para data warehouse). O item trocou "dimensionais" por "relacionais". Ponto de atenção: ambos são implementados em SGBDs relacionais, mas a banca considera que não são "os principais modelos relacionais".

**Item 100 - Gabarito: CERTO (C)**
Enunciado: A integridade referencial é uma parte essencial de qualquer banco de dados relacional, que, entre outros benefícios, facilita as consultas.
Comentário: C. A integridade referencial garante relacionamentos consistentes, o que torna as consultas (joins) confiáveis.

**Item 101 - Gabarito: ERRADO (E)**
Enunciado: A modelagem dimensional é uma técnica de modelagem de banco de dados que usa um modelo de dados baseado em dimensões para organizar os dados, e as tabelas de dimensões são sempre as maiores tabelas do modelo dimensional.
Comentário: as maiores tabelas são normalmente as **fato**, não as dimensões. O "sempre" também é problemático.

**Item 102 - Gabarito: CERTO (C)**
Enunciado: Um banco de dados que se encontra na terceira forma normal obrigatoriamente está também na segunda e na primeira formas normais.
Comentário: C. As formas normais são cumulativas.

**Item 103 - Gabarito: CERTO (C)**
Enunciado: Na DDL, que é uma linguagem declarativa, é descrito o que se deseja fazer, em vez de como fazê-lo, como comandos para definir tabelas e procedures, tal qual exemplificado a seguir. `CREATE TABLE <tablename> (col1 int, col2 int, col3 int)`
Comentário: C. O exemplo é DDL (definição de objeto) e a natureza declarativa do SQL está correta.

**Item 104 - Gabarito: ERRADO (E)**
Enunciado: A DML é uma linguagem que interage com os objetos do banco de dados, em vez de interagir com os dados.
Comentário: invertido. A DML interage com os **dados**; a DDL com os **objetos**.

**Item 105 - Gabarito: ERRADO (E)**
Enunciado: Somente são possíveis os seguintes quatro tipos de JOIN em SQL, segundo o padrão ANSI: INNER JOIN, LEFT JOIN, RIGHT JOIN e CROSS JOIN.
Comentário: falta ao menos o **FULL (OUTER) JOIN**. O "somente" é a pegadinha.

**Item 106 - Gabarito: CERTO (C)**
Enunciado: Considere-se que uma empresa de comércio eletrônico deseje armazenar todos os dados relacionados às interações dos clientes em seu site — registros de visitas, cliques, compras, avaliações, comentários, entre outros. Nessa situação, se a empresa decidir não estruturar e organizar esses dados antecipadamente, será melhor armazenar esses dados em uma solução data lake do que em um banco relacional.
Comentário: C. Dados variados, volumosos e sem estruturação prévia: perfil de data lake (schema-on-read).

**Item 107 - Gabarito: ERRADO (E)**
Enunciado: Os bancos relacionais permitem uma escalabilidade mais barata e menos trabalhosa que os bancos não relacionais, pois não exigem máquinas extremamente poderosas e sua facilidade de manutenção possibilita um número menor de profissionais necessários.
Comentário: a comparação está invertida. NoSQL escala horizontalmente com hardware comum; o relacional tende a exigir máquinas mais poderosas (escala vertical).

## Pegadinhas do Cebraspe neste tema
- **Troca de pares**: DDL x DML (objetos x dados); fato x dimensão (maiores tabelas); dimensional x relacional.
- **"Somente", "sempre", "qualquer"**: JOINs, tamanho de tabelas.
- Inversão de vantagens: relacional x NoSQL em escalabilidade; data lake x data warehouse.
- Cuidado: "qualquer banco relacional" (item 100) foi dado como certo porque a integridade referencial é conceito central do modelo.

## Para ir além
- Dependências funcionais, BCNF, 4FN; desnormalização consciente.
- ACID x BASE, teorema CAP, transações e níveis de isolamento, locks, deadlocks.
- Índices (B-tree, hash), planos de execução, views materializadas, stored procedures, triggers.
- SQL: GROUP BY/HAVING, subconsultas, CTEs, funções de janela, UNION/INTERSECT/EXCEPT.
- NoSQL: MongoDB, Redis, Cassandra, Neo4j; ETL x ELT; lakehouse; SCD (dimensões que mudam lentamente).
