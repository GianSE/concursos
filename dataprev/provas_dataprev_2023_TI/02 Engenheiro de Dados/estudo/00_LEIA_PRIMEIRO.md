# DATAPREV 2023 – Analista de TI, Perfil Engenheiro de Dados (Prova 02) – Material de estudo

## O que é a prova

- Concurso DATAPREV 2023, banca **Cebraspe**, cargo Analista de Tecnologia da Informação, **Perfil: Engenheiro de Dados**.
- Este material cobre os **Conhecimentos Específicos: itens 51 a 120 (70 itens)**.
- **A parte básica (itens 1 a 50) não está nos arquivos usados**, portanto não é coberta aqui.
- Formato **Certo/Errado**: cada item errado **anula um item certo** (regra usual do Cebraspe). Por isso, quando você não tem noção alguma do assunto, **deixar em branco às vezes compensa**; quando você consegue eliminar a ideia errada com segurança, vale marcar.
- Gabarito usado: definitivo oficial. Itens **anulados**: 58 e 120.
- Total do gabarito: 70 itens, com 2 anulados (58 e 120).

## Mapa dos temas

| Tema | Nº de itens | Itens | Arquivo |
|---|---|---|---|
| BI, sistemas de apoio à decisão e dashboards | 14 | 51, 52, 53, 56, 57, 58, 59, 60, 61, 62, 67, 68, 69, 70 | [01_bi_sad_e_dashboards.md](01_bi_sad_e_dashboards.md) |
| Data warehouse, ETL/ELT, OLTP x OLAP | 5 | 63, 64, 76, 77, 78 | [02_dw_etl_elt_olap.md](02_dw_etl_elt_olap.md) |
| Modelagem de dados, avaliação de modelos e SQL | 13 | 65, 66, 73, 74, 75, 81, 82, 83, 84, 85, 86, 87, 88 | [03_modelagem_de_dados_e_sql.md](03_modelagem_de_dados_e_sql.md) |
| Dados estruturados/não estruturados, NoSQL e data lake | 4 | 71, 72, 89, 90 | [04_dados_estruturados_nosql_data_lake.md](04_dados_estruturados_nosql_data_lake.md) |
| Pontos de função, Scrum, PMBOK 7 e BPMN | 8 | 54, 55, 79, 80, 91, 92, 99, 100 | [05_gestao_de_projetos_pontos_de_funcao_scrum_pmbok_bpmn.md](05_gestao_de_projetos_pontos_de_funcao_scrum_pmbok_bpmn.md) |
| Gestão de riscos, ITIL 4 e COBIT 2019 | 6 | 93, 94, 95, 96, 97, 98 | [06_riscos_itil_cobit.md](06_riscos_itil_cobit.md) |
| Computação em nuvem e IaC | 8 | 101 a 108 | [07_nuvem_e_iac.md](07_nuvem_e_iac.md) |
| POSIN e ISO/IEC 27002:2022 | 5 | 109 a 113 | [08_posin_e_iso_27002.md](08_posin_e_iso_27002.md) |
| Desenvolvimento seguro, análise dinâmica e OWASP Top 10 | 7 | 114 a 120 | [09_desenvolvimento_seguro_e_owasp.md](09_desenvolvimento_seguro_e_owasp.md) |
| **Total** | **70** | 51 a 120 | |

## Ordem de estudo sugerida

Critério: peso na prova e base que um tema dá ao outro.

1. **BI, SAD e dashboards (14 itens)** – maior peso e vocabulário base para DW e dados. Texto quase literal de Turban/Eckerson: vale decorar definições.
2. **Modelagem de dados e SQL (13 itens)** – base técnica do perfil; normalização, dimensional, DDL/DML, JOINs.
3. **DW, ETL/ELT, OLTP x OLAP (5 itens)** – depende do que você viu em modelagem dimensional; poucos itens, mas centrais para o cargo.
4. **Dados estruturados, NoSQL e data lake (4 itens)** – complementa os dois anteriores.
5. **Nuvem e IaC (8 itens)** – conceitos simples; pontuação rápida.
6. **Gestão de projetos: pontos de função, Scrum, PMBOK 7, BPMN (8 itens)** – leitura do Guia do Scrum e do resumo do PMBOK 7 dá muita pontuação.
7. **Riscos, ITIL 4, COBIT 2019 (6 itens)** – decoreba de definições e domínios.
8. **POSIN e ISO 27002:2022 (5 itens)** e 9. **Desenvolvimento seguro e OWASP (7 itens)** – estude juntos (12 itens de segurança); comece pela lista do OWASP Top 10 e pelas fases do SDL.

## Checklist de tópicos

- [ ] Cadeia dados -> informação -> decisão -> ação; fontes do BI
- [ ] Análise descritiva, diagnóstica, preditiva e prescritiva
- [ ] Data warehouse x data mart; componentes de um sistema de BI (BPM = performance)
- [ ] Mineração de dados x mineração de processos
- [ ] Características de SAD (volume, fontes, what-if/simulação)
- [ ] Dashboard: visual, tela única, mínimo de código, três camadas (monitoramento, análise, gerenciamento)
- [ ] OLTP x OLAP; ETL x ELT (armazenamento, manutenção)
- [ ] Modelo conceitual/lógico/físico; ER e cardinalidade (min,max)
- [ ] 1FN, 2FN, 3FN; integridade referencial
- [ ] Modelagem dimensional: fato, dimensão, estrela, floco de neve
- [ ] Avaliação de modelos: formal, laudo técnico, PDCA, ágil
- [ ] Tipos de JOIN (incluindo FULL OUTER); DDL x DML x DQL x DCL x TCL
- [ ] Estruturado x semiestruturado (XML, JSON) x não estruturado (PDF, DOCX)
- [ ] NoSQL e escalabilidade horizontal; data lake e schema-on-read
- [ ] Pontos de função: tipos de contagem; independência de tecnologia
- [ ] Scrum 2020: papéis, eventos, artefatos; accountability do PO sobre o backlog
- [ ] PMBOK 7: princípios e domínios de desempenho (simultâneos)
- [ ] BPMN: gateways paralelo, exclusivo, inclusivo
- [ ] Gestão de riscos: análise, nível de risco (consequência x probabilidade)
- [ ] ITIL 4: incidente x requisição x problema; segurança da informação
- [ ] COBIT 2019: domínios EDM/APO/BAI/DSS/MEA e processos DSS02-DSS04, APO02
- [ ] Nuvem: IaaS/PaaS/SaaS, pública x privada, elasticidade x escalabilidade, região e AZ
- [ ] IaC: conceito, versionamento, benefícios
- [ ] POSIN: conformidade, responsabilidades e competências
- [ ] ISO 27002:2022: perímetro físico, acesso privilegiado, criptografia
- [ ] SDL: fases e atividades; modelagem de ameaças
- [ ] Análise estática x dinâmica
- [ ] OWASP Top 10 2021 (A01 a A10) e prevenção de SQL injection

## Fontes oficiais por tema

| Tema | Fontes |
|---|---|
| BI, SAD, dashboards | Turban et al., *Business Intelligence e Análise de Dados para Gestão do Negócio* (Bookman); Turban e Sharda, *Decision Support and Business Intelligence Systems*; Eckerson, *Performance Dashboards*; Stephen Few, *Information Dashboard Design* |
| DW, ETL/ELT, modelagem dimensional | Kimball e Ross, *The Data Warehouse Toolkit*; Inmon, *Building the Data Warehouse*; documentação oficial dbt, Apache Airflow |
| Modelagem de dados e SQL | Heuser, *Projeto de Banco de Dados*; Elmasri e Navathe, *Sistemas de Banco de Dados*; Date, *Introdução a Sistemas de Bancos de Dados*; documentação do PostgreSQL |
| NoSQL, data lake | Documentação oficial MongoDB, Apache Cassandra, AWS (S3, Lake Formation), Azure Data Lake |
| Pontos de função | IFPUG, *Function Point Counting Practices Manual* (CPM); NESMA; Roteiro de Métricas de Software do SISP |
| Scrum | Guia do Scrum 2020 (Schwaber e Sutherland), scrumguides.org |
| PMBOK | Guia PMBOK, 7ª edição (PMI) |
| BPMN | OMG, BPMN 2.0 (ISO/IEC 19510); BPM CBOK (ABPMP) |
| Gestão de riscos | ABNT NBR ISO 31000:2018; ABNT ISO Guia 73 |
| ITIL | ITIL 4 Foundation (Axelos/PeopleCert) |
| COBIT | COBIT 2019 Framework: Governance and Management Objectives (ISACA) |
| Nuvem e IaC | NIST SP 800-145 (definição de cloud computing); documentação oficial AWS, Azure, Google Cloud; documentação oficial Terraform (HashiCorp) |
| POSIN e ISO 27002 | ABNT NBR ISO/IEC 27002:2022; ABNT NBR ISO/IEC 27001:2022; Política Nacional de Segurança da Informação (PNSI) e atos normativos do GSI/PR; LGPD – Lei 13.709/2018 |
| Desenvolvimento seguro | Microsoft Security Development Lifecycle (SDL); NIST SP 800-218 (SSDF); OWASP |
| OWASP | OWASP Top 10 2021 (owasp.org/Top10) |

## Observações sobre itens duvidosos

- **58 e 120**: anulados (sem motivo oficial no material).
- **65 e 66** (diagrama ER): leitura da cardinalidade ambígua; veja explicação no arquivo 03.
- **60, 79, 100, 106, 113, 117**: "ponto de atenção" no arquivo do tema.
- **100**: o símbolo do gateway foi lido em figura de baixa resolução.
