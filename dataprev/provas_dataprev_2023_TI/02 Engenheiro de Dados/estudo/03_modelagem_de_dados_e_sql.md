# 03 – Modelagem de Dados, Avaliação de Modelos e SQL

Itens: 65, 66, 73, 74, 75, 81, 82, 83, 84, 85, 86, 87, 88 (13 itens)

## O que estudar

- Modelo conceitual, lógico e físico
- Diagrama ER: entidades, relacionamentos, cardinalidade (min,max), notações
- Normalização: 1FN, 2FN, 3FN (e BCNF)
- Integridade referencial, chaves primária e estrangeira
- Modelagem dimensional: fato, dimensão, estrela x floco de neve
- Avaliação de modelos de dados: formalidade, laudos, PDCA, métodos ágeis
- SQL: JOINs, DDL x DML (e DQL, DCL, TCL), linguagem declarativa

## Teoria

### 1. Níveis de modelagem

| Nível | Foco | Conteúdo | Quem usa |
|---|---|---|---|
| Conceitual | Negócio sob a perspectiva dos dados | Entidades, atributos principais, relacionamentos; independe de tecnologia | Analistas de negócio |
| Lógico | Estrutura para um paradigma (relacional) | Tabelas, colunas, chaves, normalização; independe de SGBD específico | Modelador/arquiteto |
| Físico | Implementação no SGBD | Tipos de dados, índices, partições, DDL | DBA/engenheiro |

Objetivo principal do **conceitual**: dar **visão geral dos requisitos de informação** do projeto e permitir comunicação com o negócio.

### 2. Diagrama ER e cardinalidade

Elementos: **entidade** (retângulo), **relacionamento** (losango), **atributos**, e **cardinalidade** em pares `(mínimo, máximo)`.

- mínimo 0 = participação opcional; mínimo 1 = obrigatória;
- máximo 1 = no máximo um; máximo n = muitos.

Atenção: existem **duas convenções** de leitura do par (min,max):

1. **"Olha aqui"** (participação, usada por Heuser e muitos livros brasileiros): o par ao lado de uma entidade diz **quantas vezes uma ocorrência dessa entidade participa** do relacionamento. Ex.: `PESSOA (1,1) --- possui --- (0,n) CARRO` lê-se: cada pessoa participa de exatamente 1 ocorrência... (e cada carro de 0 a n).
2. **"Olha do outro lado"** (estilo Chen/UML): o par ao lado da entidade B diz quantas B se associam a **uma** A.

Sempre identifique qual convenção a banca usa. Veja a análise dos itens 65 e 66 abaixo.

Diagrama da prova (descrição): `COMPANHIA (1,1) --possui-- (0,n) MERCADORIA (1,n) --contém-- (0,n) VENDA`.

### 3. Normalização

Objetivo: reduzir redundância e anomalias (inserção, atualização, exclusão).

- **1FN**: atributos atômicos (sem multivalorados/grupos repetidos); há chave primária.
- **2FN**: está na 1FN **e** não há dependência parcial (atributo não-chave dependendo de parte da chave composta).
- **3FN**: está na 2FN **e** não há dependência transitiva (não-chave dependendo de outro não-chave).
- **BCNF**: todo determinante é chave candidata.

As formas normais são **cumulativas**: 3FN implica 2FN e 1FN. (Obs.: "banco de dados na 3FN" na linguagem da prova = todas as tabelas estão na 3FN.)

```
Pedido(id_pedido, id_cliente, nome_cliente)      -- nome_cliente depende de id_cliente: transitiva
=> Pedido(id_pedido, id_cliente) + Cliente(id_cliente, nome_cliente)   -- 3FN
```

### 4. Integridade referencial

Garante que toda **chave estrangeira** aponte para uma chave existente na tabela referenciada (ou seja nula, se permitido). Evita registros órfãos. Ações: `ON DELETE/UPDATE CASCADE | SET NULL | RESTRICT | NO ACTION`. Benefícios: consistência, confiabilidade e, como o modelo fica explícito e as relações são válidas, **facilita as consultas** (JOINs corretos, otimizador usa as informações de relacionamento).

```sql
CREATE TABLE venda (
  id_venda INT PRIMARY KEY,
  id_cliente INT NOT NULL REFERENCES cliente(id_cliente) ON DELETE RESTRICT
);
```

### 5. Modelagem dimensional

Técnica (Kimball) para DW: organiza dados em **fatos** (medidas numéricas de eventos: valor, quantidade) e **dimensões** (contexto: tempo, produto, cliente, loja).

- **Tabela fato**: grão bem definido, chaves estrangeiras para as dimensões + métricas. Normalmente a **maior** tabela (milhões/bilhões de linhas).
- **Tabelas de dimensão**: descritivas, desnormalizadas, geralmente **bem menores** que a fato (mas há exceções, como dimensão de clientes enorme; por isso "sempre as maiores" é falso).
- **Esquema estrela**: fato central + dimensões desnormalizadas ligadas diretamente.
- **Floco de neve (snowflake)**: dimensões normalizadas em subtabelas (economiza espaço, mais JOINs).

Estrela e floco de neve são esquemas do **modelo dimensional** (para DW), implementados em bancos relacionais; não são "os principais modelos de dados relacionais". O modelo relacional é baseado em relações/tabelas, chaves e álgebra relacional.

### 6. Avaliação de modelos de dados

Avaliar o modelo (conceitual/lógico/físico) é verificar **qualidade** antes de implementar: aderência aos requisitos, completude, correção, consistência, normalização, padrões de nomenclatura, desempenho. Pontos que a banca cobra:

- É uma atividade **formal**, com registro: **laudos técnicos** que documentam observações, ressalvas e erros encontrados.
- **Não é dispensada** no desenvolvimento ágil: ágil entrega rápido e em incrementos, mas o modelo continua precisando ser verificado (refatoração incremental, revisões a cada iteração). Rapidez não elimina qualidade.
- **PDCA** (Plan, Do, Check, Act): ciclo de melhoria contínua. A qualidade é **planejada e controlada** (Plan e Check/Act), não "controlada em vez de planejada". Na prova a sigla apareceu grafada "PCDA" (erro de digitação do próprio item; o correto é PDCA).

### 7. SQL: JOINs

Tipos de JOIN no padrão ANSI SQL:

| JOIN | Resultado |
|---|---|
| INNER JOIN | Só linhas com correspondência nas duas tabelas |
| LEFT [OUTER] JOIN | Todas da esquerda + correspondentes da direita (nulos se não houver) |
| RIGHT [OUTER] JOIN | Inverso do LEFT |
| FULL [OUTER] JOIN | Todas de ambas, com nulos onde não casa |
| CROSS JOIN | Produto cartesiano |
| NATURAL JOIN | Junta pelas colunas de mesmo nome (equijoin implícito) |
| Self join | Tabela com ela mesma (técnica, não tipo) |

```sql
SELECT c.nome, v.valor
FROM cliente c
LEFT JOIN venda v ON v.id_cliente = c.id_cliente;  -- clientes sem venda aparecem com valor NULL
```

Portanto, afirmar que "somente quatro tipos" existem é errado: falta, no mínimo, o **FULL OUTER JOIN**.

### 8. Sublinguagens SQL

| Sigla | Nome | Comandos | Atua sobre |
|---|---|---|---|
| DDL | Data Definition Language | CREATE, ALTER, DROP, TRUNCATE (conforme SGBD), CREATE PROCEDURE/VIEW/INDEX | **Objetos** (estrutura) |
| DML | Data Manipulation Language | INSERT, UPDATE, DELETE, MERGE (SELECT em alguns livros) | **Dados** |
| DQL | Data Query Language | SELECT | Dados (consulta) |
| DCL | Data Control Language | GRANT, REVOKE | Permissões |
| TCL | Transaction Control | COMMIT, ROLLBACK, SAVEPOINT | Transações |

SQL é **declarativa**: você descreve **o que** quer (resultado), não **como** obtê-lo (o otimizador decide o plano de execução). A DDL descreve a estrutura desejada (CREATE TABLE ...) e também cria objetos programáveis como procedures.

## Itens da prova comentados

**Item 65 – Gabarito: ERRADO**
"Várias vendas contêm 1 mercadoria."
(Diagrama: COMPANHIA (1,1) possui (0,n) MERCADORIA (1,n) contém (0,n) VENDA.)
Comentário: ponto de atenção, pois o diagrama usa o par de cardinalidades em posições que admitem duas leituras. A linha de raciocínio mais provável da banca: o par (1,n) junto de MERCADORIA no relacionamento "contém" indica que uma venda contém de **1 a n mercadorias**, isto é, **várias** mercadorias, e não apenas uma; e o (0,n) junto de VENDA indica que uma mercadoria pode estar em 0 a n vendas. O item afirma "1 mercadoria" por venda, o que contraria o (1,n). Mantenha o gabarito oficial (E) e treine ler o par junto à entidade como a quantidade daquele lado associada a uma ocorrência do outro lado.

**Item 66 – Gabarito: ERRADO**
"1 companhia possui muitas mercadorias."
Comentário: ponto de atenção. Pelo diagrama, a cardinalidade junto de COMPANHIA é (1,1) e a de MERCADORIA é (0,n). Na leitura da banca, o par (1,1) restringe a companhia a uma única associação em "possui", logo o enunciado "muitas" é inadequado, e o item é errado. Na outra convenção (a que lê o (0,n) como quantas mercadorias uma companhia possui) o item seria certo; por isso, os dois itens 65 e 66 só se explicam juntos pela leitura "par junto da entidade descreve a participação/associação daquela entidade". Gabarito oficial mantido (E).
Dica prática: em prova, se a figura tiver (1,1) em um lado e a afirmação disser "muitas" para esse mesmo lado, marque errado; se tiver dúvida de convenção, considere deixar em branco.

**Item 73 – Gabarito: ERRADO**
"No desenvolvimento ágil, a etapa de avaliação de modelos se torna dispensável, pois o desenvolvimento de software é feito de forma mais rápida."
Comentário: agilidade não elimina verificação de qualidade; a avaliação do modelo continua necessária, em ciclos curtos.

**Item 74 – Gabarito: ERRADO**
"A aplicação do ciclo PCDA nos processos de construção e avaliação de modelos de dados implica que a qualidade será controlada, em vez de planejada."
Comentário: o PDCA inclui o **planejamento** (Plan); a qualidade é planejada **e** controlada. "Em vez de" cria falsa exclusão.

**Item 75 – Gabarito: CERTO**
"A avaliação de modelos de dados deve ser uma atividade formal que compreenda a elaboração de laudos técnicos que registrem observações, ressalvas e eventuais erros encontrados durante a verificação da modelagem."
Comentário: avaliação formal, com registro documental (laudo técnico).

**Item 81 – Gabarito: CERTO**
"A modelagem conceitual representa o negócio sob a perspectiva dos dados, e, em projetos de TI, o principal objetivo de um modelo de dados conceitual é fornecer uma visão geral dos requisitos de informação envolvidos no projeto."
Comentário: definição de modelo conceitual.

**Item 82 – Gabarito: ERRADO**
"O modelo em estrela e o modelo em floco de neve são os principais modelos de dados relacionais."
Comentário: estrela e floco de neve são esquemas da **modelagem dimensional** para data warehouse. Versão certa: "...são os principais esquemas (modelos) de dados dimensionais".

**Item 83 – Gabarito: CERTO**
"Um banco de dados que se encontra na terceira forma normal obrigatoriamente está também na segunda e na primeira formas normais."
Comentário: formas normais são cumulativas.

**Item 84 – Gabarito: CERTO**
"A integridade referencial é uma parte essencial de qualquer banco de dados relacional, que, entre outros benefícios, facilita as consultas."
Comentário: mantém consistência entre tabelas relacionadas; item aceito como certo pela banca (benefícios incluem facilitar consultas).

**Item 85 – Gabarito: ERRADO**
"A modelagem dimensional é uma técnica de modelagem de banco de dados que usa um modelo de dados baseado em dimensões para organizar os dados, e as tabelas de dimensões são sempre as maiores tabelas do modelo dimensional."
Comentário: as maiores tabelas são, em regra, as **fato**. "Sempre" é absoluto e incorreto.

**Item 86 – Gabarito: ERRADO**
"Somente são possíveis os seguintes quatro tipos de JOIN em SQL, segundo o padrão ANSI: INNER JOIN, LEFT JOIN, RIGHT JOIN e CROSS JOIN."
Comentário: existe também **FULL (OUTER) JOIN** (e NATURAL JOIN). "Somente" torna o item errado.

**Item 87 – Gabarito: CERTO**
"Na DDL, que é uma linguagem declarativa, é descrito o que se deseja fazer, em vez de como fazê-lo, como comandos para definir tabelas e procedures, tal qual exemplificado a seguir. `CREATE TABLE <tablename> (col1 int, col2 int, col3 int)`"
Comentário: a DDL define objetos (tabelas, procedures, views) de forma declarativa.

**Item 88 – Gabarito: ERRADO**
"A DML é uma linguagem que interage com os objetos do banco de dados, em vez de interagir com os dados."
Comentário: invertido. **DDL** interage com objetos; **DML** interage com os **dados**.

## Pegadinhas do Cebraspe neste tema

- Palavras absolutas: "somente", "sempre", "obrigatoriamente", "apenas" (itens 85 e 86).
- Inversões DDL x DML (objetos x dados).
- Confundir esquema dimensional (DW) com modelo relacional.
- "Em vez de" / "dispensável": criar exclusão entre práticas que são complementares.
- Cardinalidade em figura: ler a figura com a convenção da banca; itens ER costumam vir em pares.

## Para ir além

- Todas as formas normais até 5FN/BCNF; desnormalização consciente.
- Tipos de relacionamento (1:1, 1:N, N:N) e tabelas associativas; generalização/especialização.
- Notação pé-de-galinha (crow's foot), UML, IDEF1X.
- Dimensões: conformes, degeneradas, role-playing, junk; fato transacional, snapshot, acumulativa.
- Janelas (window functions), CTE, subconsultas, GROUP BY/HAVING, índices, planos de execução.
- Transações e propriedades ACID, níveis de isolamento.
