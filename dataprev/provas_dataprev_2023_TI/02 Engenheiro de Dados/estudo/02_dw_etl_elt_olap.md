# 02 – Data Warehouse, ETL/ELT, OLTP x OLAP

Itens: 63, 64, 76, 77, 78 (5 itens)

## O que estudar

- OLTP x OLAP: finalidade, fonte, modelo, volume, consultas
- Data warehouse e data mart: diferenças, arquitetura
- ETL: extração, transformação (limpeza, agregação, padronização), carga
- ELT: carga primeiro, transformação dentro do destino
- ETL x ELT: custo de manutenção, armazenamento, latência, flexibilidade
- Staging area, carga full x incremental (CDC)

## Teoria

### 1. OLTP x OLAP

| Característica | OLTP | OLAP |
|---|---|---|
| Objetivo | Operar o negócio (transações) | Analisar o negócio (decisão) |
| Fonte | Bancos transacionais | Data warehouse / data mart |
| Operações | INSERT/UPDATE/DELETE curtos, muitos usuários | Consultas complexas de leitura, agregações |
| Dados | Correntes, detalhados | Históricos, integrados, consolidados |
| Modelo | Normalizado (3FN) | Dimensional (estrela/floco de neve) |
| Exemplo | Registrar uma venda no caixa | Total de vendas por região e trimestre |

OLAP = Online Analytical Processing. Operações: roll-up, drill-down, slice, dice, pivot. Variantes de armazenamento: ROLAP (relacional), MOLAP (cubo multidimensional), HOLAP (híbrido).

### 2. Data warehouse e data mart

- **Data warehouse (DW)**: repositório corporativo, integrado, orientado a assunto, histórico e não volátil (Inmon).
- **Data mart (DM)**: subconjunto do DW (ou base independente) voltado a uma área (vendas, RH).
- Abordagens: Inmon (top-down, DW corporativo normalizado e depois marts) x Kimball (bottom-up, marts dimensionais integrados por dimensões conformes).

### 3. ETL

Fluxo: **Extract -> Transform -> Load**.

1. **Extração**: coleta de dados relevantes das fontes (transacionais, arquivos, APIs).
2. **Transformação**: ocorre numa área intermediária (staging) ou servidor de ETL; inclui **limpeza** (nulos, duplicados, erros), **padronização** (formatos, códigos, unidades), **integração** de fontes, **agregação**, derivação de campos, aplicação de regras de negócio. Objetivo: armazenar em formato **consistente e universal**.
3. **Carga**: grava no DW/DM (full, incremental, CDC).

### 4. ELT

**Extract -> Load -> Transform**: os dados brutos são carregados primeiro no destino (data lake, DW em nuvem como BigQuery, Snowflake, Redshift) e a transformação roda **dentro do destino**, normalmente em SQL (ex.: dbt).

```sql
-- Transformação em ELT: roda no próprio DW, sobre dados já carregados (raw)
CREATE TABLE dw.vendas_dia AS
SELECT data_venda, id_produto, SUM(valor) AS total
FROM raw.vendas
GROUP BY data_venda, id_produto;
```

### 5. ETL x ELT

| Aspecto | ETL | ELT |
|---|---|---|
| Onde transforma | Servidor/ferramenta intermediária | No destino (DW/lake) |
| Dados armazenados no destino | Somente tratados/agregados | Brutos + tratados |
| **Armazenamento** | **Menor** (só o que passou na transformação) | **Maior** (guarda o bruto) |
| **Manutenção** | Mais pontos de falha (servidor, pipelines, código fora do DW) -> custo maior | Menos componentes, SQL no destino -> custo de manutenção em geral menor |
| Flexibilidade | Menor: mudar regra pode exigir reextrair | Maior: bruto disponível para reprocessar |
| Latência de carga | Maior (transforma antes) | Menor (carrega logo) |
| Privacidade/conformidade | Mais fácil mascarar antes de carregar | Dado sensível entra bruto, exige controles |
| Típico | DW on-premises, volumes moderados | Nuvem, big data, data lake |

Regra de bolso: ELT troca **espaço de armazenamento** (mais barato hoje) por **simplicidade e flexibilidade**.

## Itens da prova comentados

**Item 63 – Gabarito: CERTO**
"Processos OLTP utilizam bancos de dados transacionais como fonte de dados, enquanto OLAP utilizam Data Warehouse ou Data Mart."
Comentário: exatamente a distinção operacional x analítico.

**Item 64 – Gabarito: CERTO**
"Extração, tratamento e carga (ETL) é o processo que coleta dados relevantes dos bancos de dados transacionais, transforma-os em um padrão e os carrega no data warehouse ou no data mart."
Comentário: definição correta de ETL (o "tratamento" equivale à transformação).

**Item 76 – Gabarito: CERTO**
"No processo de transformação, os dados de cada fonte serão transformados, limpos e agregados, de acordo com os requisitos, para garantir que sejam armazenados em um formato consistente e universal."
Comentário: descreve a etapa de transformação (limpeza, agregação, padronização).

**Item 77 – Gabarito: CERTO**
"Em geral, para uma mesma base de dados, o custo de manutenção de um ELT é mais baixo que o de um ETL."
Comentário: no ELT há menos componentes intermediários e a transformação é feita no próprio destino (geralmente com SQL e poder de processamento escalável), reduzindo manutenção. O "em geral" protege o item.

**Item 78 – Gabarito: CERTO**
"Para uma mesma base de dados, um ETL demanda menos espaço de armazenamento do que um ELT."
Comentário: o ETL grava só dados já transformados; o ELT guarda também os dados brutos no destino, ocupando mais espaço.

## Pegadinhas do Cebraspe neste tema

- Inverter ETL e ELT (quem armazena bruto, quem tem menor custo de manutenção).
- Confundir fonte do OLTP (transacional) com a do OLAP (DW/DM).
- "Sempre" ou "somente": nesta prova os itens de ETL/ELT usaram "em geral", mas fique atento a absolutos.
- Trocar "transformação" por "carga" ao descrever a limpeza.

## Para ir além

- SCD (Slowly Changing Dimensions) tipos 1, 2 e 3; chaves substitutas (surrogate keys).
- CDC (Change Data Capture), cargas incrementais, idempotência, reprocessamento.
- Orquestração (Airflow), dbt, Spark, streaming (Kafka) e arquiteturas Lambda/Kappa.
- Arquitetura medalhão (bronze/prata/ouro) e lakehouse.
- Qualidade de dados (completude, unicidade, validade) e metadados/linhagem.
- Data vault como alternativa de modelagem de DW.
