# DATAPREV 2023 (Cebraspe) – Analista de TI, Perfil Desenvolvimento de Software (Prova 03)

## O que é esta prova

- **Cargo/perfil**: Analista de Tecnologia da Informação – Desenvolvimento de Software.
- **Itens**: 70 itens de **Conhecimentos Específicos**, numerados de **51 a 120**.
- **Formato Cebraspe (Certo/Errado)**: cada item é julgado como certo ou errado e **um item errado anula um item certo** (o erro desconta o ponto de um acerto). Por isso, **deixar em branco compensa** quando você não tem pelo menos cerca de 50% de confiança no item (o ponto de equilíbrio é acertar mais do que erra).
- **Atenção**: a parte básica (itens 1 a 50) **não está** nos arquivos usados para montar este material.
- Gabarito usado: oficial **definitivo**. Cinco itens foram **anulados (X)**: 59, 64, 85, 90 e 110.
- Contagem do gabarito: 32 Certos, 33 Errados e 5 Anulados (total 70).

## Tabela de temas

| Tema | Nº de itens | Itens | Arquivo de estudo |
|---|---|---|---|
| Desenvolvimento web e integração (JS, Web Services, UDDI, XSLT, CSS, HTTPS, PWA, intranet/extranet) | 8 | 51, 53, 55, 56, 58, 66, 67, 68 | [01_desenvolvimento_web_e_integracao.md](01_desenvolvimento_web_e_integracao.md) |
| Qualidade de código (Clean Code, SonarQube, análise estática e dinâmica) | 6 | 52, 54, 85, 86, 87, 88 | [02_qualidade_e_analise_de_codigo.md](02_qualidade_e_analise_de_codigo.md) |
| Métodos ágeis (Scrum 2020, Kanban, testes ágeis, DevOps) | 6 | 57, 59, 61, 62, 111, 112 | [03_metodos_ageis_scrum_kanban_devops.md](03_metodos_ageis_scrum_kanban_devops.md) |
| Engenharia de requisitos, pontos de função e reuso | 4 | 60, 63, 64, 65 | [04_engenharia_de_requisitos_pontos_de_funcao_reuso.md](04_engenharia_de_requisitos_pontos_de_funcao_reuso.md) |
| Blockchain, IA, arquitetura hexagonal, usabilidade e CMS | 5 | 69, 70, 71, 72, 73 | [05_blockchain_ia_hexagonal_cms_usabilidade.md](05_blockchain_ia_hexagonal_cms_usabilidade.md) |
| ISO/IEC 27002:2022 e POSIN | 8 | 74, 75, 76, 77, 78, 79, 92, 93 | [06_iso_27002_e_posin.md](06_iso_27002_e_posin.md) |
| Ciclo de vida seguro (SSDLC) e OWASP Top 10 | 8 | 80, 81, 82, 83, 84, 89, 90, 91 | [07_ciclo_de_vida_seguro_e_owasp.md](07_ciclo_de_vida_seguro_e_owasp.md) |
| Modelagem de dados, normalização e DDL/DCL | 8 | 95, 96, 97, 98, 99, 100, 101, 102 | [08_modelagem_e_normalizacao_de_dados.md](08_modelagem_e_normalizacao_de_dados.md) |
| SQL, MongoDB, BI e Big Data | 6 | 94, 103, 104, 105, 106, 107 | [09_sql_mongodb_bi_e_big_data.md](09_sql_mongodb_bi_e_big_data.md) |
| Gerenciamento de projetos e de riscos | 5 | 108, 109, 110, 113, 114 | [10_gerenciamento_de_projetos_e_riscos.md](10_gerenciamento_de_projetos_e_riscos.md) |
| ITIL 4, COBIT 2019 e BPMN | 6 | 115, 116, 117, 118, 119, 120 | [11_itil_cobit_e_bpmn.md](11_itil_cobit_e_bpmn.md) |
| **Total** | **70** | 51 a 120 | |

Segurança (arquivos 06 e 07) soma 16 itens; bancos de dados (08 e 09) soma 14 itens: são os maiores blocos.

## Ordem de estudo sugerida

1. **08 e 09 – Banco de dados e SQL** (14 itens, conteúdo fechado e fácil de dominar; base para BI/Big Data).
2. **06 – ISO 27002 e POSIN** (8 itens): a banca copia o texto da norma com uma palavra trocada; leia os controles.
3. **07 – SSDLC e OWASP** (8 itens): depende do vocabulário de segurança do arquivo 06 e da análise estática/dinâmica do 02.
4. **02 – Qualidade e análise de código** (6): rápido e dá base a 07.
5. **03 – Ágil, Scrum, Kanban, DevOps** (6): Guia do Scrum 2020 é curto; vale ler inteiro.
6. **01 – Web e integração** (8): vários itens são conceituais e fáceis.
7. **04 – Requisitos, pontos de função, reuso** (4) e **05 – Blockchain/IA/hexagonal/CMS** (5).
8. **10 – Projetos e riscos** (5) e **11 – ITIL, COBIT, BPMN** (6): memorização de definições e processos.

## Checklist de tópicos

**Web e integração**
- [ ] Hoisting, `var`/`let`/`const`, `undefined`
- [ ] Web Services: SOAP x REST, WSDL, UDDI público/privado
- [ ] Intranet x extranet x Internet
- [ ] XSLT usa XPath
- [ ] CSS separa apresentação de conteúdo
- [ ] Handshake TLS/HTTPS
- [ ] PWA: service worker, manifesto, multi-navegador

**Qualidade de código**
- [ ] Clean Code: variáveis próximas ao uso
- [ ] SonarQube: complexidade ciclomática x cognitiva
- [ ] Análise estática x dinâmica (o que cada uma encontra)

**Ágil e DevOps**
- [ ] Guia do Scrum 2020: papéis, eventos, artefatos, sem subtimes
- [ ] Kanban: limite de WIP
- [ ] Testes ágeis e DevOps (ciclo e monitoramento)

**Requisitos, PF e reuso**
- [ ] Funcional x não funcional
- [ ] Técnicas de elicitação
- [ ] EE, SE, CE, ALI, AIE
- [ ] Reuso por componentes

**Blockchain, IA, arquitetura**
- [ ] Blockchain sem terceira parte confiável
- [ ] 4 tipos de IA (reativa, memória limitada, teoria da mente, autoconsciente)
- [ ] Hexagonal: portas e adaptadores, domínio isolado
- [ ] CMS acoplado x desacoplado x headless

**Segurança da informação**
- [ ] ISO 27002:2022 (estrutura e controles citados)
- [ ] POSIN: conteúdo e conformidade
- [ ] SSDLC: atividades por fase
- [ ] OWASP Top 10 2021: 10 categorias e prevenções
- [ ] Modelagem de ameaças (STRIDE)

**Banco de dados**
- [ ] MER: especialização, entidade associativa, cardinalidade
- [ ] 1FN, 2FN, 3FN
- [ ] DDL, DML, DQL, DCL, TCL
- [ ] View, produto cartesiano, UNION
- [ ] MongoDB: collection x documento
- [ ] DW, BI, Big Data

**Gestão e governança**
- [ ] PMBOK: processos de escopo, EAP, portfólio
- [ ] Ciclos de vida de projeto
- [ ] ISO 31000: análise de riscos e nível de risco
- [ ] ITIL 4: incidente x solicitação x problema; segurança da informação
- [ ] COBIT 2019: domínios e processos (APO02, DSS02 a DSS04)
- [ ] BPMN: gateways exclusivo, paralelo e inclusivo

## Fontes oficiais por tema

| Tema | Fontes |
|---|---|
| Web e integração | MDN Web Docs (JavaScript, HTTP, CSS, PWA); especificações do W3C (XSLT, XPath, XML, SOAP, WSDL); OASIS (UDDI); RFC 8446 (TLS 1.3); web.dev (PWA) |
| Qualidade de código | Livro *Clean Code* (Robert C. Martin); documentação oficial do SonarQube (Sonar); OWASP (conceitos de análise estática e dinâmica) |
| Ágil e DevOps | **Guia do Scrum 2020** (scrumguides.org); Manifesto Ágil; Kanban Guide (Scrum.org/Kanban University); documentação de DevOps de fornecedores (Atlassian, Microsoft) |
| Requisitos, PF, reuso | Sommerville, *Engenharia de Software*; Manual de Práticas de Contagem do IFPUG (CPM); roteiro de métricas do SISP (governo federal) |
| Blockchain, IA, hexagonal, CMS | Whitepaper do Bitcoin (Satoshi Nakamoto); Russell e Norvig, *Inteligência Artificial*; artigo "Hexagonal Architecture" de Alistair Cockburn; documentação de CMS (Drupal, WordPress) |
| ISO 27002 e POSIN | **ABNT NBR ISO/IEC 27002:2022**; ABNT NBR ISO/IEC 27001:2022; legislação e normas do GSI/PR sobre segurança da informação; **LGPD – Lei 13.709/2018** |
| SSDLC e OWASP | **OWASP Top 10 2021** (owasp.org/Top10); Microsoft Security Development Lifecycle; OWASP SAMM; NIST SP 800-218 (SSDF) |
| Banco de dados | Silberschatz/Korth/Sudarshan, *Sistema de Banco de Dados*; Elmasri e Navathe; documentação oficial do PostgreSQL e do MongoDB |
| Projetos e riscos | **Guia PMBOK** (6ª e 7ª ed.); **ABNT NBR ISO 31000:2018**; ABNT ISO/IEC 31010 |
| ITIL, COBIT, BPMN | **ITIL 4 Foundation** (AXELOS/PeopleCert); **COBIT 2019** (ISACA, Framework: Governance and Management Objectives); especificação **BPMN 2.0** (OMG) |

## Como usar os arquivos

Cada arquivo traz: O que estudar, Teoria, Itens da prova comentados (com gabarito oficial), Pegadinhas do Cebraspe e Para ir além. Quando um gabarito parece discutível, o arquivo mantém o oficial e marca **ponto de atenção** (itens 78 e 84, por exemplo). Nos itens anulados (59, 64, 85, 90, 110), os motivos oficiais não foram consultados; os arquivos apontam apenas hipóteses, sempre sinalizadas como tal.
