# 03 - Gestão de serviços e governança: ISO/IEC 20000, ITIL 4 e COBIT 2019

Itens desta prova: **54, 55, 56, 92, 93, 94, 95** (7 itens). Este é o tema central do seu perfil (Gestão de Serviços de TIC).

## O que estudar
- ABNT NBR ISO/IEC 20000-1: requisitos do Sistema de Gestão de Serviços (SGS): portfólio de serviços, capacidade, problema, incidente, mudança, continuidade etc.
- ITIL 4: Sistema de Valor de Serviço (SVS), cadeia de valor, 34 práticas, diferença entre solicitação de serviço, incidente e problema.
- COBIT 2019: sistema de governança, objetivos de governança e gestão (EDM, APO, BAI, DSS, MEA).

## Teoria

### ISO/IEC 20000
Norma certificável para o **Sistema de Gestão de Serviços**. Conceitos que a banca cobra:
- **Gerenciamento de capacidade**: garante que haja capacidade suficiente para atender à demanda atual e **futura**. Inclui capacidade de recursos humanos, técnicos, informacionais e financeiros. Fundamenta-se em plano de capacidade, monitoramento e previsão (demanda).
- **Portfólio de serviços**: a organização deve manter o portfólio incluindo os serviços **propostos/em desenvolvimento, em operação e a serem removidos** (retirados). Já o **catálogo de serviços** é a parte do portfólio visível aos clientes (serviços em produção ou prontos para uso).
- **Gerenciamento de problema**: identifica e analisa problemas, registra, classifica e prioriza, realiza **análise de causa raiz**, trata erros conhecidos e **previne incidentes futuros**. Resolve a causa; o incidente restaura o serviço.

### ITIL 4 em poucas linhas
- **SVS** (Service Value System): princípios orientadores, governança, cadeia de valor de serviço (planejar, melhorar, engajar, desenhar e fazer a transição, obter/construir, entregar e suportar), práticas e melhoria contínua.
- Quatro dimensões: organizações e pessoas, informação e tecnologia, parceiros e fornecedores, fluxos de valor e processos.

| Prática | Objetivo resumido | Exemplo |
|---|---|---|
| Gerenciamento de incidente | Minimizar o impacto negativo de incidentes, **restaurando a operação normal do serviço o mais rápido possível** | Servidor de e-mail fora do ar |
| Gerenciamento de solicitação de serviço | Tratar solicitações dos usuários que fazem parte **da entrega normal e acordada** do serviço | Pedir um novo acesso, instalar software padrão |
| Gerenciamento de problema | Reduzir probabilidade e impacto de incidentes, identificando causas reais e potenciais | Investigar por que o e-mail cai toda segunda |
| Gerenciamento de segurança da informação | **Proteger a informação necessária** para a organização realizar seu negócio (confidencialidade, integridade, disponibilidade) | Controles, gestão de acessos, resposta a incidentes de segurança |

A **política de segurança** é um insumo/produto da prática, mas não o objetivo principal.

Atenção a duas armadilhas clássicas: incidente x solicitação de serviço (solicitação **não** é falha; é demanda prevista no catálogo) e incidente x problema.

### COBIT 2019
Framework de **governança e gestão** de informação e tecnologia. Divide-se em:
- **Governança**: domínio **EDM** (Avaliar, Dirigir e Monitorar).
- **Gestão**: **APO** (Alinhar, Planejar e Organizar), **BAI** (Construir, Adquirir e Implementar), **DSS** (Entregar, Servir e Suportar), **MEA** (Monitorar, Avaliar e Analisar).

Processos conhecidos, com os nomes em português do COBIT:
- APO01 Gerenciamento da estrutura de gestão de I&T; APO02 **Estratégia gerenciada**; APO12 Risco gerenciado; APO13 Segurança gerenciada.
- BAI06 Mudanças gerenciadas; BAI10 Configuração gerenciada.
- **DSS01** Operações gerenciadas; **DSS02** Solicitações e incidentes de serviço gerenciados; **DSS03** Problemas gerenciados; **DSS04** Continuidade gerenciada; DSS05 Serviços de segurança gerenciados.
- MEA01 Desempenho e conformidade monitorados.

Perceba a semelhança com ITIL: incidentes, solicitações, problemas e continuidade ficam todos no **DSS**.

## Itens da prova comentados

**Item 54 - Gabarito: CERTO (C)**
Enunciado: O gerenciamento de capacidade deve incluir tanto a capacidade atual quanto a prevista, com base na demanda por serviços.
Comentário: C. A norma exige planejar capacidade considerando demanda atual e futura.

**Item 55 - Gabarito: ERRADO (E)**
Enunciado: Na gestão de serviços, a organização deve manter portfólio de serviços incluindo os detalhes dos serviços propostos e em operação; porém, por questão de assertividade, esse portfólio não deve incluir os serviços a serem removidos nem os em desenvolvimento.
Comentário: o portfólio cobre todo o ciclo de vida: em desenvolvimento/propostos, em operação e a serem removidos. A "assertividade" é justificativa inventada. Versão certa: "...portfólio deve incluir também os serviços a serem removidos e os em desenvolvimento".

**Item 56 - Gabarito: ERRADO (E)**
Enunciado: O gerenciamento de problema deve registrar, classificar e priorizar os problemas, prescindindo-se a análise da causa raiz e a prevenção de ocorrência de incidentes.
Comentário: causa raiz e prevenção são o coração do gerenciamento de problemas. Versão certa: "...incluindo a análise da causa raiz e a prevenção de ocorrência de incidentes".

**Item 92 - Gabarito: ERRADO (E)**
Enunciado: A solicitação de um usuário que inicia uma ação de serviço acordada como parte regular da entrega de serviço deve ser gerenciada pela prática de gerenciamento de incidente, de modo que se restaure a operação normal do serviço o mais rápido possível.
Comentário: a definição apresentada é de solicitação de serviço, tratada pela prática **gerenciamento de solicitação de serviço**. A parte final ("restaurar a operação normal") é objetivo do gerenciamento de incidente.

**Item 93 - Gabarito: ERRADO (E)**
Enunciado: A prática de gerenciamento de segurança da informação tem como objetivo principal a elaboração e manutenção da política de segurança da informação da organização.
Comentário: o objetivo é proteger a informação necessária à organização para conduzir seu negócio. A política é um meio, não o objetivo principal.

**Item 94 - Gabarito: CERTO (C)**
Enunciado: No domínio entrega, serviço e suporte (DSS), há processos relacionados ao gerenciamento de solicitações e de incidentes de serviço, assim como ao gerenciamento de problemas e de continuidade.
Comentário: C. DSS02, DSS03 e DSS04, respectivamente.

**Item 95 - Gabarito: CERTO (C)**
Enunciado: O processo estratégia gerenciada do domínio alinhar, planejar e organizar (APO) visa garantir que cada iniciativa da organização esteja claramente conectada a uma estratégia abrangente, de modo que haja transformação digital na organização.
Comentário: C. É o APO02 (Estratégia gerenciada), que liga iniciativas à estratégia e apoia a transformação digital.

## Pegadinhas do Cebraspe neste tema
- **Trocar a definição de uma prática por outra** (itens 92 e 93): ler o objetivo e descobrir a qual prática ele pertence.
- **"Prescindindo", "não deve", "somente"**: cortes que removem elementos essenciais (itens 55 e 56).
- Confundir domínios do COBIT (DSS x BAI x MEA) e níveis (governança x gestão).
- Confundir ITIL 3 (ciclo de vida, "processos") com ITIL 4 ("práticas", SVS).

## Para ir além
- ITIL 4: gerenciamento de mudança (habilitação de mudança), gerenciamento de nível de serviço, central de serviços, gerenciamento de configuração de ativos de serviço, melhoria contínua, SLA/OLA/UC.
- ITIL 4: princípios orientadores (comece onde você está, foco no valor, progrida iterativamente etc.), classificação das práticas (gerais, de serviço, técnicas).
- COBIT 2019: componentes do sistema de governança, fatores de design, objetivos de gestão, níveis de capacidade dos processos.
- ISO/IEC 20000-1: gestão de mudança, gestão de liberação e implantação, gestão da continuidade e disponibilidade de serviço, gestão de relacionamento com fornecedores, orçamento e contabilização.
- ISO/IEC 27001/27002:2022 e a relação com a prática de segurança do ITIL.
