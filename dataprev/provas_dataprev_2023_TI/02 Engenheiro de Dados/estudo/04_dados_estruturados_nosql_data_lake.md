# 04 – Dados Estruturados e Não Estruturados, NoSQL e Data Lake

Itens: 71, 72, 89, 90 (4 itens)

## O que estudar

- Dados estruturados x semiestruturados x não estruturados (e formatos)
- Bancos relacionais x NoSQL (tipos, escalabilidade, CAP, BASE)
- Data lake x data warehouse x banco relacional
- Schema-on-write x schema-on-read
- Escalabilidade vertical x horizontal

## Teoria

### 1. Classificação dos dados

| Tipo | Característica | Formatos/exemplos |
|---|---|---|
| **Estruturado** | Esquema rígido, linhas e colunas, definido antes | Tabelas de SGBD relacional, planilhas, **CSV** |
| **Semiestruturado** | Sem esquema rígido, mas com marcadores/tags/chaves que organizam (autodescritivo) | **XML, JSON**, YAML, logs com padrão, e-mails (cabeçalhos) |
| **Não estruturado** | Sem modelo predefinido | **PDF, DOCX**, imagens, áudio, vídeo, texto livre |

Notas:
- **CSV** é tabular -> estruturado. **XML e JSON** são semiestruturados (hierárquicos, esquema flexível).
- Documentos de texto (pdf, docx) são, em geral, **não estruturados**.
- Quando a organização tem **mistura** (muito dado estruturado + muito documento), não existe uma classificação "média" que vire semiestruturada: cada conjunto mantém a sua classe; a organização possui dados estruturados e não estruturados. Semiestruturado é uma categoria própria de formato, não o "meio-termo" estatístico.

### 2. Bancos relacionais x NoSQL

| Aspecto | Relacional (SQL) | NoSQL |
|---|---|---|
| Esquema | Rígido, definido antes (schema-on-write) | Flexível/dinâmico |
| Transações | ACID forte | Frequentemente BASE / consistência eventual (varia) |
| Escala | Principalmente **vertical** (máquina mais potente, cara) | Principalmente **horizontal** (mais nós comuns, "commodity") |
| Consulta | SQL, JOINs | APIs/linguagens próprias, poucos JOINs |
| Uso típico | Dados transacionais estruturados | Grandes volumes, variedade, alta disponibilidade |

Famílias NoSQL: **chave-valor** (Redis, DynamoDB), **documento** (MongoDB), **colunar/família de colunas** (Cassandra, HBase), **grafo** (Neo4j).

Escalabilidade:
- **Vertical (scale-up)**: aumentar CPU/RAM/disco do mesmo servidor; tem teto e custo crescente.
- **Horizontal (scale-out)**: adicionar nós; mais barata e distribuída; NoSQL foi projetado para isso (sharding/replicação nativos). Bancos relacionais podem escalar horizontalmente, mas com mais complexidade (particionamento, réplicas de leitura).

Também: NoSQL costuma exigir mais mão de obra especializada específica de cada produto, e o relacional é mais maduro, mas isso não faz a escalabilidade do relacional ser "mais barata e menos trabalhosa".

### 3. Data lake

Repositório que armazena dados em **formato bruto (nativo)**, de qualquer tipo (estruturados, semiestruturados, não estruturados), em larga escala e baixo custo (ex.: S3, ADLS, HDFS). Usa **schema-on-read**: a estrutura é aplicada **na leitura/consulta**, não na gravação.

| | Data lake | Data warehouse | Banco relacional |
|---|---|---|---|
| Dados | Brutos, qualquer formato | Tratados, estruturados | Estruturados |
| Esquema | Schema-on-read | Schema-on-write | Schema-on-write |
| Usuários | Cientistas/engenheiros de dados | Analistas de negócio | Aplicações |
| Custo/escala | Baixo custo, grande escala | Mais caro | Escala vertical |

Cenário de comércio eletrônico: cliques, visitas, avaliações e comentários (volume alto, formatos variados, sem estrutura prévia) -> **data lake** (ou NoSQL) é mais adequado que relacional. Se for preciso estrutura e consistência transacional (ex.: pedidos), o relacional continua sendo a escolha.

Risco: sem governança, o lake vira "data swamp" (pântano de dados).

## Itens da prova comentados

**Item 71 – Gabarito: ERRADO**
"Arquivos .xml, .csv e .json são exemplos de dados estruturados."
Comentário: .xml e .json são **semiestruturados**; só o .csv é estruturado. Versão certa: "Arquivos .xml e .json são exemplos de dados semiestruturados".

**Item 72 – Gabarito: ERRADO**
"Se, em certa organização, grande parte dos dados for constituída de dados estruturados, mas também houver muitos dados de arquivos .pdf e .docx, então os dados, em geral, serão classificados como semiestruturados."
Comentário: .pdf e .docx são dados **não estruturados**; a mistura de estruturados e não estruturados não produz "semiestruturados". Semiestruturado é uma categoria específica (XML, JSON etc.). Versão certa: "...a organização tem dados estruturados e não estruturados".

**Item 89 – Gabarito: CERTO**
"Considere-se que uma empresa de comércio eletrônico deseje armazenar todos os dados relacionados às interações dos clientes em seu site — registros de visitas, cliques, compras, avaliações, comentários, entre outros. Nessa situação, se a empresa decidir não estruturar e organizar esses dados antecipadamente, será melhor armazenar esses dados em uma solução data lake do que em um banco relacional."
Comentário: o gatilho é "não estruturar antecipadamente" + dados variados e volumosos = data lake (schema-on-read).

**Item 90 – Gabarito: ERRADO**
"Os bancos relacionais permitem uma escalabilidade mais barata e menos trabalhosa que os bancos não relacionais, pois não exigem máquinas extremamente poderosas e sua facilidade de manutenção possibilita um número menor de profissionais necessários."
Comentário: invertido. Relacionais escalam principalmente na vertical (máquinas poderosas e caras); NoSQL escala na horizontal com hardware comum, de forma mais barata.

## Pegadinhas do Cebraspe neste tema

- XML/JSON como estruturados (são semiestruturados); CSV como semiestruturado (é estruturado).
- Frases de "média": mistura de tipos não gera nova classificação.
- Inverter vantagens de relacional x NoSQL (escalabilidade).
- Cenário com palavra-chave "sem estruturar antecipadamente" -> data lake / schema-on-read.

## Para ir além

- Teorema CAP, ACID x BASE, consistência eventual.
- Formatos colunares: Parquet, ORC, Avro; formatos de tabela: Delta Lake, Iceberg, Hudi.
- Lakehouse, data mesh, catálogo e governança de dados.
- Sharding, replicação, particionamento.
- Modelagem em MongoDB (embedding x referencing), índices em NoSQL.
