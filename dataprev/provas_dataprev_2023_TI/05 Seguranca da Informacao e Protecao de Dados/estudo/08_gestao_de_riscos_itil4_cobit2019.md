# 08 – Gestão de Riscos, ITIL 4 e COBIT 2019

Itens desta prova: **105, 106, 107, 108, 109, 110** (6 itens).

## O que estudar
- Gestão de riscos (ABNT NBR ISO 31000:2018 e ISO/IEC 27005): processo, análise x avaliação x tratamento, nível de risco.
- ITIL 4: sistema de valor de serviço, práticas (incident management, service request management, problem management, information security management).
- COBIT 2019: domínios EDM, APO, BAI, DSS, MEA e seus processos.

## Teoria

### 1. Gestão de riscos (ISO 31000)
Processo: **Comunicação e consulta** e **Monitoramento e análise crítica** (contínuos) + **Escopo, contexto e critérios -> Avaliação de riscos (identificação, análise, avaliação) -> Tratamento de riscos -> Registro e relato**.

- **Identificação**: encontrar, reconhecer e descrever riscos (fontes, eventos, causas, consequências).
- **Análise**: compreender a natureza do risco e determinar o **nível de risco**. Inclui considerar: **causas e fontes de risco**, **probabilidade** de eventos, **probabilidade de que o evento provoque consequências**, **gravidade (magnitude) das consequências**, complexidade, vulnerabilidades, eficácia dos controles existentes.
- **Avaliação**: comparar o nível de risco com os critérios para decidir se é aceitável ou precisa de tratamento.
- **Tratamento**: opções (evitar, mitigar/reduzir, transferir/compartilhar, aceitar; também remover a fonte, alterar probabilidade ou consequências).

**Nível de risco** = magnitude de um risco expressa pela **combinação das consequências e de sua probabilidade** (não de "consequências e impacto", pois consequência já é o impacto).

Fórmula didática: `Risco = Probabilidade x Impacto` (ou, com mais fatores, Ameaça x Vulnerabilidade x Impacto).

Matriz de riscos 3x3 (exemplo):
| | Impacto baixo | Impacto médio | Impacto alto |
|---|---|---|---|
| Probabilidade alta | Médio | Alto | Crítico |
| Probabilidade média | Baixo | Médio | Alto |
| Probabilidade baixa | Baixo | Baixo | Médio |

### 2. ITIL 4 – práticas relevantes
ITIL 4 organiza o trabalho em torno do **Sistema de Valor de Serviço (SVS)**: princípios orientadores, governança, cadeia de valor de serviço, práticas e melhoria contínua. Práticas dividem-se em gerais, de serviço e técnicas.

| Prática | Objetivo principal | Exemplo |
|---|---|---|
| **Gerenciamento de incidente** | **Minimizar o impacto de incidentes** restaurando a operação normal do serviço o mais rápido possível | Servidor de e-mail fora do ar |
| **Gerenciamento de solicitação de serviço** | Dar suporte à qualidade acordada de um serviço tratando **solicitações iniciadas pelo usuário** (parte regular da entrega do serviço) | Pedir acesso a sistema, instalar software, redefinir senha (se tratada como request) |
| **Gerenciamento de problema** | Reduzir a probabilidade e o impacto de incidentes, identificando **causas raiz** e erros conhecidos | Incidentes recorrentes de lentidão |
| **Gerenciamento de segurança da informação** | **Proteger a informação necessária** para a organização realizar seus negócios | Controles, gestão de riscos de SI, conformidade |
| Gerenciamento de mudanças (habilitação de mudança) | Maximizar mudanças bem-sucedidas, avaliando riscos e autorizando | RFC |

Incidente = interrupção não planejada ou redução de qualidade. Solicitação = pedido de algo previsto, de baixo risco e frequente, geralmente com modelo/fluxo padrão.

### 3. COBIT 2019
Framework de **governança e gestão** de TI corporativa. Separação: **Governança** (EDM) e **Gestão** (APO, BAI, DSS, MEA).

| Domínio | Nome | Foco | Processos exemplo |
|---|---|---|---|
| **EDM** | Avaliar, dirigir e monitorar | Governança | EDM01 Estrutura de governança, EDM03 Risco otimizado |
| **APO** | Alinhar, planejar e organizar | Estratégia, arquitetura, orçamento, riscos, segurança | APO01 Gestão da estrutura, **APO02 Estratégia gerenciada**, APO12 Risco gerenciado, APO13 Segurança gerenciada |
| **BAI** | Construir, adquirir e implementar | Projetos, mudança, ativos | BAI01 Programas, BAI06 Mudanças |
| **DSS** | **Entrega, serviço e suporte** | Operação | **DSS01 Operações, DSS02 Solicitações de serviço e incidentes, DSS03 Problemas, DSS04 Continuidade**, DSS05 Serviços de segurança, DSS06 Controles de processos de negócio |
| **MEA** | Monitorar, avaliar e analisar | Desempenho e conformidade | MEA01 Desempenho e conformidade, MEA02 Sistema de controle interno, MEA03 Conformidade externa |

Outras ideias: 6 princípios de sistema de governança, 40 objetivos de governança e gestão, fatores de design, níveis de capacidade (0 a 5) do modelo CMMI.

**APO02 – Estratégia gerenciada**: tem o propósito de apoiar a **estratégia de transformação digital** da organização, entregando valor por meio de um roteiro de mudanças incrementais; garante que cada iniciativa esteja **claramente conectada a uma estratégia abrangente**.

## Itens da prova comentados

**Item 105 – Gabarito oficial: C**
> A análise de riscos inclui a consideração das causas e fontes de risco, a probabilidade de ocorrer um evento específico, a probabilidade de que este evento provoque consequências e a gravidade dessas eventuais consequências.

Certo. É a lista de fatores de análise de riscos conforme a norma de gestão de riscos.

**Item 106 – Gabarito oficial: E**
> Na gestão de riscos, o nível de risco refere-se à significância de um risco, demonstrada pela combinação das consequências e de seu impacto.

Errado. O nível de risco é a combinação das **consequências e da probabilidade**. Trocaram "probabilidade" por "impacto".

**Item 107 – Gabarito oficial: E**
> A solicitação de um usuário que inicia uma ação de serviço acordada como parte regular da entrega de serviço deve ser gerenciada pela prática de gerenciamento de incidente, de modo que se restaure a operação normal do serviço o mais rápido possível.

Errado. Isso é **gerenciamento de solicitação de serviço**. A parte "restaurar a operação normal o mais rápido possível" é o objetivo do gerenciamento de incidente; o item mistura as duas práticas.

**Item 108 – Gabarito oficial: E**
> A prática de gerenciamento de segurança da informação tem como objetivo principal a elaboração e manutenção da política de segurança da informação da organização.

Errado. O propósito da prática é **proteger as informações de que a organização precisa para conduzir seus negócios** (confidencialidade, integridade, disponibilidade e demais atributos). Política é um dos produtos/atividades, não o objetivo principal.

**Item 109 – Gabarito oficial: C**
> No domínio entrega, serviço e suporte (DSS), há processos relacionados ao gerenciamento de solicitações e de incidentes de serviço, assim como ao gerenciamento de problemas e de continuidade.

Certo. DSS02 (solicitações e incidentes), DSS03 (problemas), DSS04 (continuidade).

**Item 110 – Gabarito oficial: C**
> O processo estratégia gerenciada do domínio alinhar, planejar e organizar (APO) visa garantir que cada iniciativa da organização esteja claramente conectada a uma estratégia abrangente, de modo que haja transformação digital na organização.

Certo. É o propósito do APO02 – Estratégia gerenciada.

## Pegadinhas do Cebraspe neste tema
- **Troca de um termo** em definição de norma (probabilidade x impacto).
- **Misturar objetivos de práticas ITIL** (incidente x solicitação x problema).
- "Objetivo **principal**" reduzido a um artefato (política) quando o objetivo é proteger a informação.
- COBIT: associar o processo ao domínio errado (APO x BAI x DSS) ou trocar o nome do domínio.

## Para ir além
- ISO 31000:2018 (princípios, estrutura, processo); ISO/IEC 27005:2022; terminologia ISO 31073.
- Análise qualitativa x quantitativa (SLE, ARO, ALE = SLE x ARO); apetite e tolerância ao risco; risco residual.
- ITIL 4: 4 dimensões, 7 princípios orientadores, 6 atividades da cadeia de valor (planejar, melhorar, engajar, projetar e fazer a transição, obter/construir, entregar e suportar), service desk, SLA, monitoramento.
- COBIT 2019: objetivos de governança e gestão (EDM01-05, APO01-14, BAI01-11, DSS01-06, MEA01-04), princípios, componentes, CMMI.
- ABNT NBR ISO/IEC 27001:2022 e 27002:2022 (controles de segurança).
