# 09 – Modelagem de Dados e Linguagens SQL/DDL/DML (itens 111 a 118)

## O que estudar
- Níveis de modelagem: conceitual, lógica, física.
- Modelo relacional, chaves, integridade referencial.
- Normalização (1FN, 2FN, 3FN, FNBC).
- Modelagem dimensional: fato, dimensão, estrela, floco de neve.
- Sublinguagens SQL: DDL, DML, DQL, DCL, TCL.
- Tipos de JOIN.

## Teoria

### Níveis de modelagem
| Nível | Foco | Exemplo |
|---|---|---|
| Conceitual | negócio/requisitos de informação, independente de tecnologia | MER (entidades e relacionamentos) |
| Lógico | estrutura relacional (tabelas, chaves, normalização), independente de SGBD específico | tabelas e FK |
| Físico | implementação no SGBD (tipos, índices, partições) | scripts DDL |

O modelo conceitual dá a **visão geral dos requisitos de informação** e é comunicado ao negócio.

### Modelo relacional e integridade referencial
Dados em tabelas (relações) com PK (chave primária) e FK (chave estrangeira). **Integridade referencial**: todo valor de FK deve existir como PK na tabela referenciada (ou ser nulo); evita registros órfãos; regras `ON DELETE/UPDATE CASCADE | SET NULL | RESTRICT`. Garante consistência e confiança nos dados e **facilita consultas** (joins corretos, sem "órfãos" para tratar).
```sql
CREATE TABLE pedido (
  id INT PRIMARY KEY,
  cliente_id INT NOT NULL,
  FOREIGN KEY (cliente_id) REFERENCES cliente(id) ON DELETE RESTRICT
);
```

### Normalização
- **1FN**: valores atômicos, sem grupos repetidos.
- **2FN**: está na 1FN e não há dependência **parcial** de atributo não-chave em parte da chave composta.
- **3FN**: está na 2FN e não há dependência **transitiva** (não-chave depende de não-chave).
- As formas são **cumulativas**: 3FN ⊃ 2FN ⊃ 1FN. FNBC é uma 3FN mais estrita.
- Desnormalizar (BI/DW) troca redundância por desempenho de leitura.

### Modelagem dimensional (DW/BI – Kimball)
- **Tabela fato**: medidas numéricas de eventos (vendas, quantidade, valor) + chaves das dimensões. Em geral **a maior** em número de linhas (milhões/bilhões).
- **Tabelas dimensão**: contexto descritivo (cliente, produto, tempo, loja). Costumam ter **menos linhas** e muitas colunas descritivas.
- **Esquema estrela**: fato central ligada a dimensões desnormalizadas.
- **Esquema floco de neve (snowflake)**: dimensões normalizadas em subtabelas (economiza espaço, mais joins).
- Estrela e floco de neve são esquemas do **modelo dimensional** (para DW), e não os "principais modelos relacionais". O modelo relacional é o das tabelas/chaves de sistemas transacionais (OLTP).

### Sublinguagens SQL
| Sigla | Nome | Comandos | Atua sobre |
|---|---|---|---|
| DDL | Data Definition | CREATE, ALTER, DROP, TRUNCATE | **objetos/estrutura** (tabelas, índices, views, procedures) |
| DML | Data Manipulation | INSERT, UPDATE, DELETE, MERGE (e SELECT, para muitos autores) | **dados** |
| DQL | Data Query | SELECT | consulta |
| DCL | Data Control | GRANT, REVOKE | permissões |
| TCL | Transaction Control | COMMIT, ROLLBACK, SAVEPOINT | transações |

SQL é **declarativa**: você descreve *o que* quer; o otimizador decide *como* executar.

### JOINs
```sql
SELECT * FROM a INNER JOIN b ON a.id = b.a_id;        -- só correspondências
SELECT * FROM a LEFT  JOIN b ON a.id = b.a_id;        -- todos de A
SELECT * FROM a RIGHT JOIN b ON a.id = b.a_id;        -- todos de B
SELECT * FROM a FULL OUTER JOIN b ON a.id = b.a_id;   -- todos de ambos
SELECT * FROM a CROSS JOIN b;                          -- produto cartesiano
```
O padrão ANSI inclui ainda NATURAL JOIN e junções com `USING`; self join é um uso, não um tipo à parte. Logo, **não** são "apenas quatro".

## Itens da prova comentados

**Item 111** – A modelagem conceitual representa o negócio sob a perspectiva dos dados e seu principal objetivo é dar visão geral dos requisitos de informação do projeto.
Gabarito: **C**.

**Item 112** – O modelo em estrela e o modelo em floco de neve são os principais modelos de dados relacionais.
Gabarito: **E**. São esquemas da **modelagem dimensional** (data warehouse). O "modelo relacional" é outro (tabelas, chaves, normalização). Ponto de atenção: em prática DW dimensional é implementado em SGBDs relacionais (ROLAP), mas o item atribui a eles o título de "principais modelos relacionais", e a banca considerou errado.

**Item 113** – A integridade referencial é parte essencial de qualquer BD relacional e, entre outros benefícios, facilita as consultas.
Gabarito: **C**.

**Item 114** – A modelagem dimensional organiza dados em dimensões, e as tabelas de dimensões são sempre as maiores do modelo.
Gabarito: **E**. A tabela **fato** costuma ser a maior; "sempre" também é absoluto.

**Item 115** – Um banco na 3FN está obrigatoriamente na 2FN e na 1FN.
Gabarito: **C**. As formas normais são cumulativas.

**Item 116** – Na DDL, linguagem declarativa, descreve-se o que se deseja fazer, não como, como comandos para definir tabelas e procedures, exemplificado por `CREATE TABLE <tablename> (col1 int, col2 int, col3 int)`.
Gabarito: **C**. `CREATE` é DDL; define objetos (tabelas, procedures). Ponto de atenção: alguns autores restringem DDL a objetos de dados (tabelas, índices, views) e tratam procedures separadamente, mas CREATE PROCEDURE é DDL no padrão.

**Item 117** – A DML interage com os objetos do banco de dados, em vez de interagir com os dados.
Gabarito: **E**. Inverso: **DDL** interage com objetos; **DML** manipula os dados.

**Item 118** – Somente são possíveis quatro tipos de JOIN pelo padrão ANSI: INNER, LEFT, RIGHT e CROSS.
Gabarito: **E**. Faltam, ao menos, FULL OUTER JOIN (e NATURAL JOIN).

## Pegadinhas do Cebraspe neste tema
- DDL x DML trocadas (objetos x dados).
- "Somente", "sempre", "apenas" (JOINs, tabelas dimensão).
- Atribuir estrela/floco de neve ao modelo relacional transacional.
- Formas normais cumulativas (itens que invertem: "2FN implica 3FN" seria errado).
- Conceitual x lógico x físico: o conceitual não depende de SGBD.

## Para ir além
- FNBC, 4FN; dependências funcionais, parciais, transitivas.
- Dimensões lentamente mutáveis (SCD tipos 1, 2, 3), tabela fato factless, dimensão degenerada, granularidade.
- OLTP x OLAP; ETL x ELT; operações OLAP (drill-down, roll-up, slice, dice).
- SQL: GROUP BY/HAVING, subconsultas, CTE, funções janela, índices, views, transações e ACID.
- MER/DER: cardinalidade, entidade fraca, generalização/especialização, notações (Chen, pé de galinha).
