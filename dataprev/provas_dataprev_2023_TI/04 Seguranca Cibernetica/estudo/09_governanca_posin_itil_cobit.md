# 09 – Governança e gestão: POSIN, ITIL 4 e COBIT 2019

Itens da prova: 109, 110, 115, 116, 117, 118 (6 itens).

## O que estudar

- Política de Segurança da Informação (POSIN/PSI): conteúdo, aprovação, conformidade.
- ITIL 4: sistema de valor de serviço, práticas (incidente, requisição de serviço, problema, segurança da informação).
- COBIT 2019: objetivos de governança e gestão, domínios EDM, APO, BAI, DSS, MEA.

## Teoria

### POSIN (Política de Segurança da Informação)

- Documento de **alto nível**, aprovado e apoiado pela **alta administração**, que declara a direção e o compromisso com a segurança da informação. Outros documentos (normas, procedimentos, padrões) detalham.
- Conteúdo típico (ISO/IEC 27001/27002 e normas do setor público federal):
  - objetivos e escopo, princípios e diretrizes;
  - **conformidade** com legislação, normas pertinentes, requisitos regulamentares e contratuais e **boas práticas**;
  - **competências e responsabilidades** (papéis: alta direção, gestor de segurança, comitê, proprietários de ativos, usuários, ETIR/CSIRT);
  - consequências de violação; revisão periódica; divulgação a todos.
- A definição das responsabilidades **consta da política**, ainda que a **aprovação** seja da alta administração. Aprovar não é o mesmo que ser o único com responsabilidades: todos os usuários têm deveres.

### ITIL 4

- Visão geral: **Sistema de Valor de Serviço (SVS)**, quatro dimensões, 34 práticas (gerais, de serviço e técnicas), cadeia de valor de serviço.

| Prática | Objetivo | Observação |
|---|---|---|
| **Gerenciamento de incidente** | Minimizar o impacto negativo de incidentes, **restaurando a operação normal do serviço o mais rápido possível** | Incidente = interrupção não planejada ou redução de qualidade |
| **Gerenciamento de requisição de serviço (service request management)** | Tratar **solicitações de usuário** que iniciam uma **ação de serviço acordada**, parte regular da entrega | Requisição = **não é incidente**; é demanda prevista/padronizada (ex.: reset de senha, novo acesso) |
| Gerenciamento de problema | Reduzir probabilidade e impacto de incidentes, identificando causas-raiz e erros conhecidos | |
| **Gerenciamento de segurança da informação** | **Proteger as informações necessárias para a organização conduzir seu negócio** (confidencialidade, integridade, disponibilidade, autenticidade, não repúdio), incluindo entender e gerir riscos | Política é um **insumo/atividade**, não o objetivo principal |

### COBIT 2019

Estrutura de **40 objetivos de governança e gestão**, em cinco domínios:

| Domínio | Sigla | Exemplos de objetivos |
|---|---|---|
| Avaliar, Dirigir e Monitorar | EDM | Governança assegurada, benefícios, riscos, recursos |
| **Alinhar, Planejar e Organizar** | **APO** | APO01 Gerenciamento da estrutura de gestão de TI, **APO02 Estratégia gerenciada**, APO12 Risco gerenciado, APO13 Segurança gerenciada |
| Construir, Adquirir e Implementar | BAI | BAI01 Programas, BAI06 Mudanças, BAI10 Configuração |
| **Entrega, Serviço e Suporte** | **DSS** | **DSS01** Operações, **DSS02** Requisições e incidentes de serviço, **DSS03** Problemas, **DSS04** Continuidade, DSS05 Serviços de segurança, DSS06 Controles de processos de negócio |
| Monitorar, Avaliar e Analisar | MEA | MEA01 Desempenho e conformidade, MEA02 Sistema de controle interno, MEA03 Conformidade externa |

- EDM é **governança**; APO, BAI, DSS, MEA são **gestão**.
- APO02 (Managed Strategy): visão holística do ambiente atual e futuro, e iniciativas para chegar lá; garante que **cada iniciativa esteja claramente conectada a uma estratégia abrangente**, habilitando a **transformação digital**.

## Itens da prova comentados

### Item 109 — Gabarito: C
**Enunciado:** Uma POSIN deve estar em conformidade com a legislação vigente, com as normas pertinentes, com os requisitos regulamentares e contratuais e com as melhores práticas de segurança da informação.

**Comentário:** Correto. Conformidade legal/regulatória/contratual e com boas práticas é requisito de qualquer política de segurança.

### Item 110 — Gabarito: E
**Enunciado:** Competências e responsabilidades, apesar de serem importantes, não devem constar da POSIN, pois sua definição é restrita à alta administração da organização.

**Comentário:** Errado. Competências e responsabilidades **devem** constar da política. Versão certa: "Competências e responsabilidades devem constar da POSIN, pois são fundamentais para sua aplicação."

### Item 115 — Gabarito: E
**Enunciado:** A solicitação de um usuário que inicia uma ação de serviço acordada como parte regular da entrega de serviço deve ser gerenciada pela prática de gerenciamento de incidente, de modo que se restaure a operação normal do serviço o mais rápido possível.

**Comentário:** Errado. Isso é **requisição de serviço**, tratada pela prática de gerenciamento de requisição de serviço. Restaurar a operação normal o mais rápido possível é o objetivo do gerenciamento de **incidente**. O item mistura as duas.

### Item 116 — Gabarito: E
**Enunciado:** A prática de gerenciamento de segurança da informação tem como objetivo principal a elaboração e manutenção da política de segurança da informação da organização.

**Comentário:** Errado. O objetivo é **proteger a informação** necessária ao negócio. Elaborar a política é uma atividade de apoio. Versão certa: "...tem como objetivo proteger as informações de que a organização precisa para conduzir seu negócio."

### Item 117 — Gabarito: C
**Enunciado:** No domínio entrega, serviço e suporte (DSS), há processos relacionados ao gerenciamento de solicitações e de incidentes de serviço, assim como ao gerenciamento de problemas e de continuidade.

**Comentário:** Correto: DSS02 (requisições e incidentes), DSS03 (problemas), DSS04 (continuidade).

### Item 118 — Gabarito: C
**Enunciado:** O processo estratégia gerenciada do domínio alinhar, planejar e organizar (APO) visa garantir que cada iniciativa da organização esteja claramente conectada a uma estratégia abrangente, de modo que haja transformação digital na organização.

**Comentário:** Correto. É o propósito do APO02 (Estratégia Gerenciada).

## Pegadinhas do Cebraspe neste tema

- Trocar práticas ITIL com propósitos parecidos: incidente x requisição x problema.
- "Objetivo principal" atribuído a uma atividade-meio (política, documentação).
- Trocar domínio do COBIT (DSS x APO x BAI x MEA) para um processo.
- "Restrito à alta administração": a alta direção aprova e apoia, mas a política atribui responsabilidades a todos.

## Para ir além

- Fatores de projeto e fluxos de desempenho do COBIT 2019; níveis de capacidade (0 a 5).
- ITIL 4: princípios orientadores, cadeia de valor, gerenciamento de mudança (habilitação de mudança), gerenciamento de nível de serviço, central de serviços.
- Decreto 9.637/2018 (Política Nacional de Segurança da Informação) e normas do GSI/PR (Instruções Normativas) sobre POSIN na administração federal.
- ISO/IEC 27001 (SGSI): cláusula de política e liderança; ISO/IEC 27002:2022 (controles).
- Diferenças entre política, norma, procedimento e diretriz.
