# 08 – Modelagem de dados (MER), normalização e linguagens SQL (DDL/DML/DCL)

Itens: **95, 96, 97, 98, 99, 100, 101, 102** (8 itens).

## O que estudar

- MER/DER: entidade, atributo, relacionamento, cardinalidade, generalização/especialização, entidade associativa (agregação).
- Mapeamento conceitual -> lógico (como virar tabelas).
- Formas normais: 1FN, 2FN, 3FN (e FNBC).
- Subconjuntos da SQL: DDL, DML, DQL, DCL, TCL.

## Teoria

### MER
- **Entidade**: coisa do mundo real sobre a qual guardamos dados. **Atributo**: propriedade. **Relacionamento**: associação entre entidades.
- **Cardinalidade**: 1:1, 1:N, N:M. **N:M** vira uma tabela associativa com as duas chaves estrangeiras (e atributos do relacionamento).
- **Generalização/especialização**: entidade geral (PESSOA) com subtipos (PESSOA FÍSICA, PESSOA JURÍDICA). *Especialização* = partir do geral em tipos específicos (refinamento top-down); *generalização* = o inverso. Restrições: total/parcial, disjunta/sobreposta. No relacional: tabela única, uma tabela por subtipo ou tabelas por hierarquia.
- **Entidade associativa (agregação)**: usada quando um **relacionamento precisa se relacionar com outra entidade** (ou ter vida própria). Ela transforma um relacionamento em "entidade", permitindo relacionamento **entre entidade e relacionamento** (não "entre relacionamentos"). Exemplo: PROFESSOR ministra DISCIPLINA (relacionamento) e a *oferta* se associa a SALA/TURMA.

Exemplo de cardinalidade: **propriedade atual de um automóvel**: um automóvel tem **um** proprietário atual; uma pessoa pode ter **vários** automóveis -> **1:N** (PESSOA 1 --- N AUTOMÓVEL; a FK `id_proprietario` fica na tabela AUTOMÓVEL). Se fosse o **histórico** de propriedades, seria **N:M** (tabela associativa com data início/fim).

### Normalização
Processo de decompor tabelas para reduzir redundância e anomalias (inserção, atualização, exclusão).

| Forma | Condição |
|---|---|
| **1FN** | Atributos **atômicos** (sem multivalorados nem compostos), **sem grupos repetidos/tabelas aninhadas**; chave definida |
| **2FN** | Está na 1FN **e** nenhum atributo não-chave depende de **parte** da chave primária composta (**sem dependência parcial**) |
| **3FN** | Está na 2FN **e** nenhum atributo não-chave depende de outro não-chave (**sem dependência transitiva**) |
| FNBC (BCNF) | Todo determinante é chave candidata |

Mnemônico: "a chave, **toda** a chave (2FN) e nada mais que a chave (3FN)". Na 3FN, cada coluna depende **diretamente** da chave primária; dependências **transitivas são proibidas**.

```
Pedido(id_pedido, id_cliente, nome_cliente, cidade_cliente)
 id_pedido -> id_cliente -> nome_cliente     (transitiva)
=> separar Cliente(id_cliente, nome, cidade) e Pedido(id_pedido, id_cliente)
```

### Linguagens SQL
| Sigla | Nome | Comandos |
|---|---|---|
| **DDL** | Definição | `CREATE`, `ALTER`, `DROP`, `TRUNCATE` |
| **DML** | Manipulação | `INSERT`, `UPDATE`, `DELETE` (SELECT também é incluído por alguns autores, outros usam DQL) |
| **DQL** | Consulta | `SELECT` |
| **DCL** | Controle (permissões) | `GRANT`, `REVOKE` (`DENY` no SQL Server) |
| **TCL** | Transação | `COMMIT`, `ROLLBACK`, `SAVEPOINT` |

## Itens da prova comentados

**Item 95 – Gabarito: CERTO.**
"Transformar uma tabela de PESSOA em duas tabelas, de PESSOA FÍSICA e de PESSOA JURÍDICA, é um refinamento de especialização."
PESSOA é o supertipo; FÍSICA e JURÍDICA são subtipos especializados.

**Item 96 – Gabarito: ERRADO.**
"No MER, a entidade associativa é utilizada para representar um relacionamento entre relacionamentos."
Entidade associativa permite que um **relacionamento** participe de outro relacionamento **com uma entidade** (é um relacionamento tratado como entidade). Versão certa: "...para representar um relacionamento entre um relacionamento (agregado) e uma entidade."

**Item 97 – Gabarito: CERTO.**
"Para representar a propriedade atual de um automóvel, deve ser utilizada a cardinalidade 1:N entre as duas tabelas envolvidas."
Um dono atual por carro, vários carros por dono.

**Item 98 – Gabarito: CERTO.**
"A DCL (Data Control Language) é utilizada para controlar quem tem acesso aos objetos do banco de dados."
GRANT e REVOKE.

**Item 99 – Gabarito: ERRADO.**
"A DDL (Data Definition Language) é utilizada em bancos de dados para comandos de UPDATE nas tabelas."
`UPDATE` é DML. DDL define estruturas (CREATE, ALTER, DROP).

**Item 100 – Gabarito: CERTO.**
"Uma tabela está na primeira forma normal quando ela não contém tabelas aninhadas."
1FN elimina atributos multivalorados/compostos e grupos repetitivos (tabelas aninhadas).

**Item 101 – Gabarito: ERRADO.**
"As colunas de uma tabela na terceira forma normal devem depender da chave primária, de forma direta ou por meio de dependências transitivas ou indiretas."
3FN **proíbe** dependências transitivas; as colunas dependem **diretamente** da chave. Versão certa: "...devem depender da chave primária de forma direta, sem dependências transitivas."

**Item 102 – Gabarito: ERRADO.**
"Para estar na segunda forma normal, é suficiente que a tabela não contenha nenhuma dependência parcial."
Para a 2FN, a tabela precisa **também estar na 1FN**; ausência de dependência parcial sozinha não basta.

## Pegadinhas do Cebraspe neste tema

- "É **suficiente**" / "apenas": a 2FN e a 3FN são **cumulativas** (exigem a forma anterior).
- Permitir o que a forma normal proíbe (transitividade na 3FN).
- Classificar comando SQL na sublinguagem errada (UPDATE em DDL, GRANT em DML).
- Trocar "relacionamento entre entidades" por "entre relacionamentos".
- Cardinalidade atual x histórico.

## Para ir além

- Dependência funcional, fecho de atributos, chaves candidatas, 4FN e 5FN, desnormalização para BI.
- Notações: Chen, pé-de-galinha (IE), UML.
- Restrições de integridade: entidade, referencial, domínio; ações `ON DELETE CASCADE`.
- ACID, níveis de isolamento, locks, deadlock.
- Modelagem dimensional (estrela, floco de neve) para DW.
