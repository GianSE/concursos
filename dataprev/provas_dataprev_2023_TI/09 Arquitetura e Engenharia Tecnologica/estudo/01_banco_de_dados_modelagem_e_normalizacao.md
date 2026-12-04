# 01 - Banco de dados: modelagem (MER) e normalização

Itens da prova: **51, 52, 53, 56, 57, 58** (6 itens).

## O que estudar
- MER: entidade, atributo, relacionamento, cardinalidade (1:1, 1:N, N:N), entidade fraca, entidade associativa (agregação).
- Generalização/especialização (supertipo e subtipo), refinamento.
- Passagem do modelo conceitual para o lógico (tabelas, chaves).
- Dependência funcional, parcial e transitiva.
- 1FN, 2FN, 3FN (e noção de BCNF, 4FN).

## Teoria

### 1. MER (Modelo Entidade-Relacionamento)
- **Entidade**: coisa do mundo real sobre a qual guardamos dados (PESSOA, AUTOMÓVEL).
- **Relacionamento**: associação entre entidades (PESSOA *possui* AUTOMÓVEL).
- **Cardinalidade**: quantas ocorrências de uma entidade se associam a quantas da outra.

| Cardinalidade | Exemplo | Implementação relacional |
|---|---|---|
| 1:1 | Pessoa - CPF (dados) | FK em uma das tabelas (UNIQUE) |
| 1:N | Cliente - Pedidos | FK no lado "N" |
| N:N | Aluno - Disciplina | Tabela associativa com as duas chaves (mais atributos do relacionamento) |

**Entidade associativa**: quando um relacionamento (em geral N:N) tem atributos próprios ou precisa se relacionar com outras entidades, ele é "promovido" a entidade. Ex.: MATRÍCULA (Aluno x Disciplina) com nota e semestre; MATRÍCULA ainda pode se relacionar com PROFESSOR. Ou seja: a entidade associativa **representa um relacionamento entre entidades tratado como se fosse uma entidade**, que pode participar de outros relacionamentos. (Em notações como a de Heuser, isso é a "agregação".)

### 2. Generalização e especialização
- **Generalização**: de baixo para cima; características comuns de várias entidades sobem para um **supertipo** (PESSOA FÍSICA e PESSOA JURÍDICA -> PESSOA).
- **Especialização**: de cima para baixo; uma entidade é refinada em **subtipos** com atributos próprios (PESSOA -> PF com CPF/data de nascimento; PJ com CNPJ/razão social).
- Restrições: total/parcial e disjunta/sobreposta.
- Na implementação, há três estratégias: uma tabela única (com coluna tipo), uma tabela por subtipo, ou supertipo + subtipos ligados por chave.

### 3. Normalização
Objetivo: reduzir redundância e anomalias de inserção, atualização e exclusão.

| Forma normal | Exigência |
|---|---|
| **1FN** | Atributos atômicos: sem atributos multivalorados nem grupos repetidos (tabelas aninhadas). |
| **2FN** | Estar na 1FN **e** não ter **dependência parcial** (atributo não-chave dependendo de só parte de uma chave composta). |
| **3FN** | Estar na 2FN **e** não ter **dependência transitiva** (atributo não-chave dependendo de outro atributo não-chave). |
| BCNF | Todo determinante é chave candidata. |

Frase de memória: "cada atributo depende da chave (1FN/2FN), de **toda** a chave (2FN) e **nada além** da chave (3FN)".

Exemplo de dependência transitiva: `Funcionario(id, nome, cod_depto, nome_depto)`. `id -> cod_depto -> nome_depto`. Solução: separar `Departamento(cod_depto, nome_depto)`.

Exemplo de dependência parcial: `ItemPedido(id_pedido, id_produto, qtd, nome_produto)` com chave (id_pedido, id_produto): `nome_produto` depende só de `id_produto`.

## Itens da prova comentados

**51 - Gabarito: ERRADO (E)**
> No MER, a entidade associativa é utilizada para representar um relacionamento entre relacionamentos.

A entidade associativa nasce de um relacionamento **entre entidades** que é tratado como entidade (para ter atributos ou se ligar a outras entidades). Não é definida como "relacionamento entre relacionamentos". Versão certa: "a entidade associativa é utilizada para representar um relacionamento entre entidades como se fosse uma entidade, permitindo que ele se associe a outras entidades".
Ponto de atenção: alguns autores falam em "relacionamento de relacionamentos" na agregação; a banca manteve a definição estrita.

**52 - Gabarito: CERTO (C)**
> Transformar uma tabela de PESSOA em duas tabelas, de PESSOA FÍSICA e de PESSOA JURÍDICA, é um refinamento de especialização.

Dividir um tipo genérico em subtipos com características próprias é exatamente a especialização (refinamento top-down).

**53 - Gabarito: CERTO (C)**
> Para representar a propriedade atual de um automóvel, deve ser utilizada a cardinalidade 1:N entre as duas tabelas envolvidas.

No instante atual, um automóvel tem **um** proprietário e uma pessoa pode ter **vários** automóveis: 1:N (pessoa 1, automóvel N; a FK fica em automóvel). Se fosse guardar o **histórico** de propriedades, seria N:N com tabela associativa (com datas).

**56 - Gabarito: CERTO (C)**
> Uma tabela está na primeira forma normal quando ela não contém tabelas aninhadas.

Definição clássica da 1FN: sem atributos multivalorados nem relações aninhadas (valores atômicos).

**57 - Gabarito: ERRADO (E)**
> As colunas de uma tabela na terceira forma normal devem depender da chave primária, de forma direta ou por meio de dependências transitivas ou indiretas.

Na 3FN a dependência deve ser **direta**; dependências transitivas são justamente o que a 3FN elimina. Versão certa: "devem depender da chave primária de forma direta, sem dependências transitivas".

**58 - Gabarito: ERRADO (E)**
> Para estar na segunda forma normal, é suficiente que a tabela não contenha nenhuma dependência parcial.

A 2FN exige estar na **1FN** *e* não ter dependência parcial. "Suficiente" omite o pré-requisito da 1FN.

## Pegadinhas do Cebraspe neste tema
- Trocar "direta" por "direta ou transitiva" (3FN).
- Omitir pré-requisito ("suficiente", "apenas") em 2FN/3FN.
- Confundir entidade associativa com entidade fraca ou com relacionamento "de relacionamentos".
- Cardinalidade: ler se o enunciado fala de estado **atual** ou de **histórico**.

## Para ir além
- Entidade fraca e identificador composto; auto-relacionamento.
- BCNF, 4FN (dependência multivalorada), 5FN; desnormalização consciente (DW, performance).
- Modelagem dimensional (estrela, floco de neve) - ver arquivo 02.
- Notação de Peter Chen x pé-de-galinha (crow's foot) x UML.
