# DATAPREV 2023 - Analista de TI, Perfil Arquitetura e Engenharia Tecnológica (Prova 09)

## O que é a prova
- Banca **Cebraspe**, concurso DATAPREV 2023, cargo Analista de Tecnologia da Informação, **Perfil: Arquitetura e Engenharia Tecnológica**.
- Este material cobre só os **Conhecimentos Específicos: itens 51 a 120 (70 itens)**. A parte básica (itens 1 a 50) **não** está nos arquivos usados e não é tratada aqui.
- Formato **Certo/Errado**: cada item errado **anula um item certo**. Por isso, quando você não tem pelo menos uma inclinação razoável, deixar em branco pode compensar. Nesta prova há **3 itens anulados** (83, 91, 93).
- Gabarito usado: oficial definitivo (C = certo, E = errado, X = anulado).

## Mapa dos temas
| Tema | Nº de itens | Itens | Arquivo |
|---|---|---|---|
| Modelagem (MER) e normalização | 6 | 51, 52, 53, 56, 57, 58 | [01](01_banco_de_dados_modelagem_e_normalizacao.md) |
| SQL, DCL/DDL, MySQL, BI, Big Data, replicação | 9 | 54, 55, 59, 60, 61, 62, 63, 64, 65 | [02](02_sql_administracao_de_bd_bi_e_big_data.md) |
| Integração: web services, REST, SOAP, OAuth | 5 | 66, 67, 68, 69, 70 | [03](03_integracao_web_services_e_apis.md) |
| DevSecOps e GitLab | 6 | 71, 72, 81, 82, 83, 84 | [04](04_devsecops_e_gitlab.md) |
| Eng. de software: configuração, requisitos, OO, usabilidade | 8 | 73, 74, 75, 76, 77, 78, 79, 80 | [05](05_engenharia_de_software_config_requisitos_oo_usabilidade.md) |
| Spring Boot, GraalVM e Kafka | 6 | 85, 86, 87, 88, 89, 90 | [06](06_spring_boot_graalvm_e_kafka.md) |
| Redes: OSI, 802.3, 802.11g, VLAN, UDP | 10 | 91 a 100 | [07](07_redes_osi_ethernet_wifi_vlan_udp.md) |
| Nuvem, IaC e VMware | 10 | 101 a 110 | [08](08_computacao_em_nuvem_iac_e_vmware.md) |
| Segurança: POSIN, TLS/SSH, AES, ICP-Brasil | 10 | 111 a 120 | [09](09_seguranca_da_informacao.md) |

## Ordem de estudo sugerida
1. **Segurança (09)**, 10 itens e base para API, nuvem e DevSecOps (TLS, OAuth, certificados).
2. **Redes (07)**, 10 itens, base de TLS, UDP/TCP, VLAN, nuvem.
3. **Nuvem, IaC e VMware (08)**, 10 itens, muito literal e memorizável.
4. **Bancos de dados: 01 e 02** (15 itens juntos), conteúdo de base que costuma render muitos pontos.
5. **Eng. de software (05)**, 8 itens, cobrados quase "palavra de Sommerville".
6. **Integração/APIs (03)** e **DevSecOps/GitLab (04)**, apoiam-se em segurança e nuvem.
7. **Spring Boot e Kafka (06)**, tema mais específico; foque nas definições-chave.

## Checklist de tópicos
- [ ] MER: entidade associativa, cardinalidades, generalização/especialização
- [ ] 1FN, 2FN, 3FN, dependência parcial e transitiva
- [ ] DDL x DML x DQL x DCL x TCL
- [ ] VIEW, produto cartesiano, JOIN, UNION (regras)
- [ ] MySQL: engines e prioridade de comandos
- [ ] BI, DW, ETL; Big Data e ferramentas; replicação/réplicas de leitura
- [ ] Integração nativa x personalizada; REST x SOAP; OAuth 2.0
- [ ] DevSecOps (shift left, automação, supply chain)
- [ ] GitLab: runner, pipeline, job, MR, artefatos, logs
- [ ] Gerência de configuração (workbenches integradas x abertas, releases)
- [ ] Requisitos (usuário x sistema; funcional x não funcional; linguagem natural estruturada; casos de uso)
- [ ] Modelos OO estáticos x dinâmicos; atributos de usabilidade
- [ ] Spring Boot (`spring init`, Java), GraalVM native image
- [ ] Kafka: tópico, partição, offset, consumer, imutabilidade de eventos
- [ ] OSI (camadas, transporte), 802.3/CSMA-CD, 802.11b/g, 802.1Q e inter-VLAN, UDP x TCP
- [ ] IaaS/PaaS/SaaS, elasticidade x escalabilidade, pública x privada, região/AZ
- [ ] IaC; VMware vCenter, vSphere Client, vRealize Orchestrator
- [ ] POSIN; TLS x SSL; SSH; privilégio mínimo e controle de acesso; AES; ICP-Brasil

## Fontes oficiais por tema (reais, procure o título)
- **Banco de dados/normalização/SQL**: Silberschatz, *Sistema de Banco de Dados*; Elmasri e Navathe, *Sistemas de Banco de Dados*; Heuser, *Projeto de Banco de Dados*; manual de referência do MySQL (dev.mysql.com); documentação do PostgreSQL.
- **BI/Big Data**: Kimball, *The Data Warehouse Toolkit*; documentação do Apache Hadoop e Apache Spark.
- **Integração/APIs**: RFC 6749 (OAuth 2.0); RFC 9110 (HTTP); especificação SOAP 1.2 e WSDL do W3C; Fielding (tese sobre REST); especificação OpenAPI.
- **DevSecOps/GitLab**: documentação oficial do GitLab (docs.gitlab.com, seções CI/CD, Merge requests, Artifacts); OWASP DevSecOps Guideline.
- **Eng. de software**: Sommerville, *Engenharia de Software* (gerência de configuração, requisitos, projeto OO, interface); Guia do Scrum 2020 (complementar).
- **Spring/Kafka/GraalVM**: documentação oficial do Spring Boot (spring.io), do Apache Kafka (kafka.apache.org), da Confluent (docs.confluent.io) e da GraalVM (graalvm.org).
- **Redes**: Tanenbaum, *Redes de Computadores*; Kurose e Ross; padrões IEEE 802.3, 802.11 e 802.1Q; RFC 768 (UDP).
- **Nuvem/IaC/VMware**: NIST SP 800-145; documentação oficial de AWS, Azure ou Google Cloud; documentação do Terraform; documentação VMware vSphere e vRealize/Aria Orchestrator.
- **Segurança**: ABNT NBR ISO/IEC 27001 e 27002:2022; OWASP Top 10 2021; NIST FIPS 197 (AES); RFC 8446 (TLS 1.3); RFC 4251-4254 (SSH); documentos da ICP-Brasil/ITI (gov.br/iti); MP 2.200-2/2001; LGPD (Lei 13.709/2018).
