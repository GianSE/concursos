# 05 – Banco de dados: recuperação após falha, backup remoto, SQL/Views, PostgreSQL, índices e NoSQL

Itens: 61, 62, 63, 64, 65, 66, 67, 68, 69, 70, 105 (11 itens)

Base bibliográfica dos itens 61-63 e 66-70: *Sistemas de Banco de Dados* (Silberschatz, Korth, Sudarshan), capítulos de recuperação e arquitetura.

## O que estudar
- Transações e propriedades ACID; falhas (transação, sistema, mídia)
- Recuperação baseada em log: registro de log, UNDO/REDO, write-ahead logging, checkpoints
- Modificação adiada x imediata
- Relação entre recuperação e controle de concorrência (rollback em cascata, protocolos estritos)
- Backup remoto / sites primário e secundário; hot-spare; replicação síncrona x assíncrona
- Views (visões) e atualização por meio de views
- Arquitetura do PostgreSQL: postmaster, backends, processos auxiliares
- Índices: B-tree x hash; consultas de intervalo
- Bancos não relacionais (NoSQL)

## Teoria

### Transações e recuperação
Uma transação é uma unidade lógica de trabalho com propriedades **ACID**: Atomicidade (tudo ou nada), Consistência, Isolamento, Durabilidade. O **gerenciador de recuperação** garante atomicidade e durabilidade após falhas.

### Recuperação baseada em log
O **log** (diário) é uma sequência de registros gravados em armazenamento estável. Registros típicos:
- `<Ti start>`
- `<Ti, Xj, V1, V2>`: transação **Ti** escreveu no item de dados **Xj**, valor antigo **V1** e novo **V2**. Aqui **Ti** é o identificador da transação e **Xj** o identificador do item de dados (exclusivo do item; identifica o local em disco).
- `<Ti commit>` / `<Ti abort>`

Regra do **WAL (write-ahead logging)**: o registro de log deve ir ao disco **antes** da modificação correspondente no banco.
Operações de recuperação:
- **UNDO(Ti)**: restaura os valores antigos (V1) dos itens que Ti modificou.
- **REDO(Ti)**: reaplica os valores novos (V2).
Na recuperação após queda: transações com `start` e `commit` no log -> REDO; com `start` mas sem `commit` -> UNDO. **Checkpoints** limitam o trecho do log a examinar.

### Modificação adiada x imediata
| | Adiada (deferred) | Imediata (immediate) |
|---|---|---|
| Quando grava no BD | Só depois que a transação é **parcialmente confirmada** (commit parcial) | Durante a execução, antes do commit |
| Log guarda | Só valores novos (REDO) | Antigo e novo (UNDO e REDO) |
| Recuperação | Só REDO | UNDO e REDO |
No esquema adiado, todas as modificações são registradas no log, mas as operações WRITE são **adiadas** até o commit parcial. Isso garante a atomicidade (se falhar antes, nada foi escrito no BD). O texto clássico apresenta esse esquema supondo transações executadas **em série**.

### Recuperação x controle de concorrência
Não são independentes. Se transações concorrentes escrevem no mesmo item, o UNDO de uma pode apagar a escrita de outra. Por isso, esquemas de recuperação exigem restrições do controle de concorrência: normalmente o item escrito por uma transação não pode ser escrito por outra até o commit da primeira (bloqueio exclusivo mantido até o fim: **2PL estrito**). Isso evita **rollbacks em cascata** e permite recuperar com segurança (escalonamentos recuperáveis).

### Backup remoto (site primário e site secundário)
Para alta disponibilidade, mantém-se um site remoto, geograficamente separado, que recebe os registros de log do primário (e/ou os dados replicados).
- Detecção de falha: via heartbeat com vários canais.
- **Tomada de comando (takeover)**: o site de backup realiza **recuperação** a partir da cópia (talvez desatualizada) dos dados do primário e dos registros de log recebidos; depois passa a processar como novo primário.
- **Transferência de volta**: quando o primário original se recupera, ele pode virar o novo site de backup remoto, desde que receba o **log de atualizações** feitas pelo site de backup enquanto ele estava fora; ou assumir novamente o papel de primário (executando recuperação, com redo do que o backup fez).
- **Tempo de recuperação**: reduz-se com **hot-spare**: o site remoto processa continuamente os registros de **redo** à medida que chegam, aplicando as atualizações localmente; assim o takeover é quase instantâneo.
- **Replicação síncrona** (commit só quando o secundário confirma): sem perda de dados, maior latência. **Assíncrona**: mais rápida, possível perda.
- Com backup remoto, mesmo que **todos os dados** do primário se percam (desastre), o site remoto tem uma cópia e o sistema se recupera; a disponibilidade é maior que num sistema de site único.

### Views
View é uma relação virtual definida por uma consulta (`CREATE VIEW`). Consultar é simples; **modificar** via view tem restrições: só views "simples" (uma tabela base, sem agregação/DISTINCT/GROUP BY/etc.) são em geral atualizáveis, e toda modificação deve ser **traduzida** para as relações reais do modelo lógico. Colunas calculadas e junções complicam ou impedem.
```sql
CREATE VIEW v_ativos AS
  SELECT id, nome FROM cliente WHERE ativo = true;
UPDATE v_ativos SET nome = 'X' WHERE id = 1;  -- vira UPDATE em cliente
```
Podem também usar `WITH CHECK OPTION` para impedir que o UPDATE/INSERT gere linha fora da view.

### Arquitetura do PostgreSQL
Modelo **processo-por-conexão**:
1. **Postmaster** (processo supervisor/principal, hoje chamado `postgres`): escuta conexões, autentica, e para cada conexão faz **fork** de um **processo servidor back-end**. Também gerencia processos auxiliares (checkpointer, background writer, WAL writer, autovacuum, stats).
2. O **back-end** atende o cliente: **analisa (parser), reescreve (rules), planeja/otimiza (planner) e executa** a consulta, usando **shared buffers** (memória compartilhada) e devolvendo o resultado **diretamente ao cliente**.
3. Dados e WAL ficam em disco.
O fluxo: cliente -> postmaster (conexão) -> back-end dedicado -> cliente.

### Índices: B-tree x hash
| | B-tree (árvore B/B+) | Hash |
|---|---|---|
| Igualdade (=) | Sim | Excelente |
| Intervalo (<, >, BETWEEN) | **Sim** (folhas ordenadas e encadeadas) | **Não** serve |
| Ordenação (ORDER BY) | Sim | Não |
| Estrutura | Árvore balanceada | Chave -> bucket via função de hash |
Em PostgreSQL, B-tree é o padrão. Outros: GiST, GIN, BRIN, SP-GiST.

### Bancos não relacionais (NoSQL)
Tipos: chave-valor (Redis), documento (MongoDB), coluna larga (Cassandra, HBase), grafo (Neo4j). Atrativos: escalabilidade horizontal, flexibilidade de esquema, grande volume/variedade de dados com bom desempenho. Contrapartida: consistência eventual (teorema CAP/BASE), menos suporte a joins e transações complexas (varia).

## Itens da prova comentados

**Item 61 – Gabarito: E**
"Na recuperação baseada em log, o identificador de item de dados é o identificador exclusivo da transação que realizou a operação WRITE."
Errado: no registro `<Ti, Xj, V1, V2>`, **Xj** é o identificador exclusivo do **item de dados**; o identificador da transação é **Ti**. O item troca um pelo outro.

**Item 62 – Gabarito: E**
"O esquema de recuperação do banco de dados independe do esquema de controle de concorrência, uma vez que, no restauro a partir dos esquemas baseados em log, o valor é recuperado a partir de informação de UNDO em um registro e no log."
Errado: recuperação **depende** do controle de concorrência (ex.: sem bloqueio exclusivo até o commit, o UNDO de uma transação desfaz escritas de outra; daí a necessidade de 2PL estrito, rollback em cascata etc.).

**Item 63 – Gabarito: C**
"Na técnica de modificação de banco de dados adiada, a atomicidade da transação é garantida registrando-se todas as modificações do banco de dados no log, mas adiando-se a execução de todas as operações WRITE de uma transação até que a transação seja parcialmente confirmada, para transações executadas em série."
Correto, praticamente literal do Silberschatz.

**Item 64 – Gabarito: E**
"Views não inserem restrições à realização de consultas, inserções, atualizações e exclusões em tempo de execução, sendo, portanto, desnecessário traduzi-las para uma modificação nas relações reais no modelo lógico do banco de dados."
Errado: consultas são livres, mas inserções/atualizações/exclusões via view têm restrições, e é **necessário** traduzi-las em modificações nas relações reais. O "portanto" também estabelece uma conclusão falsa.

**Item 65 – Gabarito: E**
**Figura do item 65 (conferida no PDF), descrita em texto:**
```
 PROCESSOS CLIENTE        PROCESSOS SERVIDORES            MEMORIA COMPARTILHADA      SISTEMA UNIX
 aplicacao cliente        processo daemon postmaster      buffers de disco           buffers de disco
   | (API da biblioteca)    |  "criar" (fork)              compartilhados  <------>   do kernel -> armazenamento
 biblioteca da interface    v                             tabelas compartilhadas       em disco
 cliente  --solicitacao e autenticacao inicial--> postmaster
 biblioteca da interface cliente <==consultas SQL e resultados==> servidor PostgreSQL (back end) <--ler/escrever--> memoria compartilhada
```
Leitura da figura: o cliente faz a solicitacao e a autenticacao inicial ao **postmaster**; este **cria** o servidor **back end**; depois as **consultas SQL e os resultados** trafegam **direto entre a biblioteca cliente e o back end**, que le/escreve nos buffers e tabelas compartilhados. Ou seja, o resultado volta ao cliente, e nao ao postmaster.

"O processo servidor de back-end é responsável por executar as consultas submetidas pelo cliente, realizando as etapas necessárias de execução de consulta e retornando ao processo postmaster, onde as consultas são analisadas, otimizadas e acumuladas em buffers de consultas e distribuídas ao cliente."
Errado: o back-end executa a consulta (parte certa), mas analisa, otimiza e devolve o resultado **ao cliente**; o postmaster não analisa/otimiza nem armazena consultas, ele apenas aceita conexões e cria os back-ends. Versão certa: "...realizando as etapas de análise, otimização e execução e retornando o resultado ao cliente." (A figura confirma: o postmaster só recebe a solicitação inicial e cria o back-end; o item inverte os papéis.)

**Figura dos itens 66 a 69 (conferida no PDF), descrita em texto:**
```
 [ primario ] ----\                       /---- [ backup ]
   |   |           ( rede ) <-------------        |    |
 disco  disco(registros de log)                 disco  disco
```
Dois sites, "primario" e "backup" (remoto), ligados por uma **rede**; cada um com seus discos; o primario mantem os **registros de log**, que sao enviados pela rede ao backup. A figura nao traz mais detalhes: as afirmacoes dos itens 66 a 69 dependem do texto-base (Silberschatz).

**Item 66 – Gabarito: C**
"Caso o site primário falhe, o site de backup remoto assumirá o processamento, porém este realizará primeiramente a recuperação, usando a cópia (talvez desatualizada) dos dados do site primário e os registros de log recebidos do site."
Correto.

**Item 67 – Gabarito: C**
"Quando o site primário original se recupera, ele pode passar a realizar o papel de site backup remoto, bastando que ele tenha recebido um log de atualizações executadas pelo site de backup enquanto o antigo site primário estava inoperante."
Correto.

**Item 68 – Gabarito: C**
"Uma configuração de reserva a quente (hot-spare) pode tornar quase instantânea a tomada de comando pelo site de backup remoto, uma vez que ele processa continuamente os registros de log de redo quando eles chegam, aplicando as atualizações localmente."
Correto.

**Item 69 – Gabarito: E**
"A disponibilidade de um sistema aumenta mais com um backup remoto do que com um sistema de único site, apesar da impossibilidade de o sistema se recuperar autonomamente quando todos os dados no site primário forem perdidos. Nesse caso, a solução é acionar o backup físico, quando existente, com possível perda de dados."
Errado: a primeira parte está certa, mas a ressalva é falsa. Justamente porque os dados e logs são replicados no site remoto, o sistema **consegue** se recuperar (o site remoto assume) mesmo se todos os dados do primário forem perdidos; a recuperação a partir de backup físico é o que seria necessário em sistema de site único. Ponto de atenção: pode haver perda dos últimos commits se a replicação for assíncrona, mas o sistema recupera de forma autônoma.

**Item 70 – Gabarito: C**
"A escolha do tipo de índice é um aspecto importante para o desempenho do sistema de banco de dados: se as consultas de intervalo forem comuns, os índices de árvore B, os quais possuem uma forma de árvore balanceada, serão preferíveis aos índices de hash, os quais organizam as chaves de busca, com seus ponteiros associados em uma estrutura de arquivos hash."
Correto.

**Item 105 – Gabarito: C**
"Os bancos de dados não relacionais possuem como principal atrativo a capacidade de manipulação de grandes quantidades e diversidades de dados, bem como de modelos, sem perdas consideráveis no desempenho da aplicação."
Correto.

## Pegadinhas do Cebraspe neste tema
- Trocar identificadores (Ti x Xj) e papéis (postmaster x back-end; cliente x servidor).
- "Independe" / "desnecessário" / "não inserem restrições": negações absolutas sobre algo que tem dependências.
- Item longo com duas orações: a primeira certa e a segunda falsa (item 69).
- Fraseado literal de livro-texto (Silberschatz) quase sempre certo (63, 66, 67, 68, 70).

## Para ir além
- SQL: JOINs, GROUP BY/HAVING, subconsultas, window functions, CTE, índices, EXPLAIN/EXPLAIN ANALYZE.
- Protocolos ARIES (recuperação com LSN, redo/undo, CLR), checkpoints fuzzy, paginação sombra.
- Controle de concorrência: 2PL, timestamps, MVCC (PostgreSQL usa MVCC), níveis de isolamento.
- PostgreSQL: VACUUM/autovacuum, WAL, replicação (streaming, lógica), pg_dump/pg_basebackup, PITR, pg_hba.conf, postgresql.conf.
- Normalização (1FN-3FN, BCNF), álgebra relacional, modelagem ER.
- Teorema CAP, BASE, tipos de NoSQL, sharding.
