# 06 – Gestão de Riscos, ITIL 4 e COBIT 2019

Itens: 93, 94, 95, 96, 97, 98 (6 itens)

## O que estudar

- Gestão de riscos (ABNT NBR ISO 31000): processo, análise, avaliação, nível de risco
- ITIL 4: sistema de valor de serviço, práticas (incidente, requisição de serviço, problema, segurança da informação)
- COBIT 2019: governança x gestão, domínios EDM, APO, BAI, DSS, MEA e seus processos

## Teoria

### 1. Gestão de riscos (ISO 31000)

Risco = efeito da incerteza nos objetivos. Processo: comunicação e consulta; escopo, contexto e critérios; **avaliação de riscos** (identificação, **análise**, avaliação); **tratamento**; monitoramento e análise crítica; registro e relato.

Vocabulário essencial (ISO 31000 / ISO Guia 73):

| Termo | Definição |
|---|---|
| Fonte de risco | Elemento que, sozinho ou combinado, tem potencial para dar origem ao risco |
| Evento | Ocorrência ou mudança em um conjunto específico de circunstâncias |
| Consequência | Resultado de um evento que afeta objetivos (pode ser positiva ou negativa) |
| Probabilidade (likelihood) | Chance de algo acontecer |
| **Análise de riscos** | Compreender a natureza do risco e suas características, **incluindo, se apropriado, o nível de risco**. Envolve considerar **causas e fontes**, probabilidade de eventos, probabilidade de que provoquem consequências e **gravidade** dessas consequências, controles existentes e sua eficácia |
| **Nível de risco** | **Magnitude** de um risco, expressa em termos da **combinação das consequências e de suas probabilidades** |
| Avaliação de riscos | Comparar os resultados da análise com os critérios para decidir se o risco é aceitável |
| Tratamento | Modificar o risco: evitar, reduzir, compartilhar/transferir, aceitar, ou aproveitar (oportunidades) |

Fórmula usual: **Nível de risco = probabilidade x impacto (consequência)**. Repare: o nível combina **consequências e probabilidades**, não "consequências e impacto" (consequência e impacto são quase sinônimos; falta a probabilidade).

### 2. ITIL 4

Estrutura: **Sistema de Valor de Serviço (SVS)** com princípios orientadores, governança, cadeia de valor de serviço, **práticas** e melhoria contínua. 34 práticas (gerais, de serviço e técnicas).

Práticas que a banca costuma confundir:

| Prática | Propósito (resumo) |
|---|---|
| **Gerenciamento de incidentes** | Minimizar o impacto negativo de incidentes **restaurando a operação normal do serviço o mais rápido possível** |
| **Gerenciamento de requisição de serviço** (service request management) | Dar suporte à qualidade acordada de um serviço tratando **todas as requisições de usuários predefinidas, iniciadas pelo usuário** (ações de serviço acordadas como parte normal da entrega) |
| **Gerenciamento de problemas** | Reduzir a probabilidade e o impacto de incidentes, identificando causas reais e potenciais e gerenciando soluções de contorno e erros conhecidos |
| **Gerenciamento de segurança da informação** | **Proteger as informações necessárias** para a organização conduzir seus negócios (confidencialidade, integridade, disponibilidade, autenticidade, não repúdio) |
| Gerenciamento de mudanças (habilitação de mudanças) | Maximizar o número de mudanças bem-sucedidas, controlando riscos |

Incidente = interrupção não planejada ou redução de qualidade. Requisição = pedido de algo previsto no catálogo (ex.: criar acesso, instalar software padrão); **não** é falha.

### 3. COBIT 2019

Framework de **governança e gestão de TI corporativa** (ISACA). Distingue **governança** (EDM) de **gestão** (APO, BAI, DSS, MEA).

| Domínio | Sigla | Exemplos de processos |
|---|---|---|
| Avaliar, Dirigir e Monitorar | EDM | Garantir governança definida e mantida; entrega de benefícios; otimização de riscos e de recursos |
| Alinhar, Planejar e Organizar | APO | APO01 Gerenciar framework de gestão de TI; **APO02 Gerenciar estratégia**; APO12 Gerenciar riscos; APO13 Gerenciar segurança |
| Construir, Adquirir e Implementar | BAI | BAI01 Programas; BAI06 Mudanças de TI; BAI10 Configuração |
| **Entregar, Servir e Suportar** | **DSS** | DSS01 Operações; **DSS02 Solicitações e incidentes de serviço**; **DSS03 Problemas**; **DSS04 Continuidade**; DSS05 Serviços de segurança; DSS06 Controles de processos de negócio |
| Monitorar, Avaliar e Analisar | MEA | MEA01 Desempenho e conformidade; MEA02 Sistema de controle interno; MEA03 Conformidade externa; MEA04 Garantia |

Processo **APO02 – Estratégia gerenciada**: propósito de apoiar a **estratégia de transformação digital** e entregar o valor desejado por meio de um roteiro (roadmap) de mudanças incrementais; usa abordagem holística, garantindo que **cada iniciativa esteja claramente conectada a uma estratégia abrangente**, habilitando a mudança em todas as perspectivas da organização.

## Itens da prova comentados

**Item 93 – Gabarito: CERTO**
"A análise de riscos inclui a consideração das causas e fontes de risco, a probabilidade de ocorrer um evento específico, a probabilidade de que este evento provoque consequências e a gravidade dessas eventuais consequências."
Comentário: é praticamente a definição de análise de riscos da ISO 31000.

**Item 94 – Gabarito: ERRADO**
"Na gestão de riscos, o nível de risco refere-se à significância de um risco, demonstrada pela combinação das consequências e de seu impacto."
Comentário: o nível de risco é a magnitude do risco, expressa pela combinação das **consequências e de suas probabilidades**. O item trocou "probabilidade" por "impacto".

**Item 95 – Gabarito: ERRADO**
"A solicitação de um usuário que inicia uma ação de serviço acordada como parte regular da entrega de serviço deve ser gerenciada pela prática de gerenciamento de incidente, de modo que se restaure a operação normal do serviço o mais rápido possível."
Comentário: solicitação iniciada pelo usuário e prevista na entrega de serviço é **requisição de serviço** (service request management). Restaurar o serviço o mais rápido possível é objetivo do gerenciamento de **incidentes**. O item misturou as duas.

**Item 96 – Gabarito: ERRADO**
"A prática de gerenciamento de segurança da informação tem como objetivo principal a elaboração e manutenção da política de segurança da informação da organização."
Comentário: o propósito é **proteger a informação** necessária ao negócio; a política é uma das atividades/entradas, não o objetivo principal.

**Item 97 – Gabarito: CERTO**
"No domínio entrega, serviço e suporte (DSS), há processos relacionados ao gerenciamento de solicitações e de incidentes de serviço, assim como ao gerenciamento de problemas e de continuidade."
Comentário: DSS02, DSS03 e DSS04.

**Item 98 – Gabarito: CERTO**
"O processo estratégia gerenciada do domínio alinhar, planejar e organizar (APO) visa garantir que cada iniciativa da organização esteja claramente conectada a uma estratégia abrangente, de modo que haja transformação digital na organização."
Comentário: coerente com o propósito do APO02.

## Pegadinhas do Cebraspe neste tema

- Trocar elementos de definição (probabilidade por impacto).
- Embaralhar práticas ITIL: incidente x requisição x problema x mudança.
- Atribuir a uma prática o objetivo de "produzir documento" (política) em vez do propósito real.
- COBIT: associar processo ao domínio errado (APO x BAI x DSS) ou confundir governança (EDM) com gestão.

## Para ir além

- ISO 31000: princípios, estrutura, estratégias de tratamento; matriz de risco; risco inerente x residual; apetite e tolerância a risco.
- ISO/IEC 27005 (riscos de segurança); ISO 27001 (SGSI).
- ITIL 4: 4 dimensões, 7 princípios orientadores, cadeia de valor (planejar, melhorar, engajar, projetar e fazer a transição, obter/construir, entregar e suportar), prática de mudanças, central de serviços, níveis de serviço.
- COBIT 2019: 6 princípios de sistema de governança, 40 objetivos de governança e gestão, fatores de design, níveis de capacidade 0-5, objetivos de alinhamento e corporativos.
