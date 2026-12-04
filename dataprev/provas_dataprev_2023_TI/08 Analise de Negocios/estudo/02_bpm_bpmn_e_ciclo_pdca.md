# 02 - Gestão por processos (BPM), BPMN, PDCA e análise de negócios

Itens da prova: **53, 54, 55, 56, 58, 59, 60 (anulado), 61, 62, 69** (10 itens).

## O que estudar
- BPM: conceito, ciclo de vida, níveis de modelagem (organização, processo, cenários/tarefas).
- BPMS (suítes BPM): componentes, SOA, tecnologias emergentes.
- BPMN 2.0: fluxo de sequência, fluxo condicional, eventos, gateways, atividades, pools/lanes, coreografia.
- PDCA e o plano de ação 5W1H (e 5W2H).
- Análise de negócios (BABOK): partes interessadas e matriz RACI.
- Métrica x medida x indicador x KPI.

## Teoria

### 1. BPM e ciclo de vida
**BPM (Business Process Management)** é a disciplina gerencial que usa métodos, técnicas e ferramentas para **desenhar, executar, controlar, medir e otimizar** processos de negócio de ponta a ponta. Um **processo** é um conjunto de atividades inter-relacionadas que transforma entradas em saídas com valor para o cliente.

Ciclo de vida BPM (varia por autor; o do CBOK/ABPMP é um bom guia): planejamento e estratégia -> análise -> desenho e modelagem -> implementação -> monitoramento e controle -> refinamento/transformação. É um **ciclo contínuo**.

### 2. Modelagem de processos e seus níveis
A modelagem é uma área central da gestão de processos. Costuma-se descrever **três níveis/perspectivas**:
| Nível | Perspectiva | Pergunta |
|---|---|---|
| **Organização (enterprise)** | Ampla: a organização como um todo e os processos que a compõem (macroprocessos, cadeia de valor, arquitetura de processos) | Quais processos existem e como se relacionam? |
| **Processo** | Um processo ponta a ponta, com atores, fluxo, regras | Como este processo funciona? |
| **Cenários e tarefas** | Detalhe do trabalho numa unidade: como é **disparado por eventos, cronograma (tempo) ou valores de dados**, e o passo a passo das tarefas | Como o trabalho é executado e o que o dispara? |

### 3. BPMS e SOA
**BPMS (Business Process Management Suite)** é o conjunto integrado de ferramentas para modelar, executar (engine), monitorar e otimizar processos. Normalmente inclui: modelador (BPMN), motor de workflow/orquestração, regras de negócio (BRMS), monitoramento (BAM/dashboards), simulação, integração, gestão de documentos/formulários e, nas suítes mais modernas, **RPA (automação robótica), IA/ML, process mining, analytics e até blockchain** para eficiência e eficácia.

**SOA (Service-Oriented Architecture)**: arquitetura em que as funcionalidades são expostas como **serviços** reutilizáveis, **fracamente acoplados** (loosely coupled), com contratos bem definidos (ex.: web services, REST). O processo de negócio é **orquestrado** chamando esses serviços. Vantagem: mudar o processo sem reescrever os sistemas. Os "módulos" na SOA são **serviços**, não "processos".

### 4. BPMN 2.0 (essencial)
Notação padrão (OMG) para modelar processos. Elementos básicos:
- **Atividades** (tarefa, subprocesso), **Eventos** (início, intermediário, fim; mensagem, tempo, erro...), **Gateways** (exclusivo, paralelo, inclusivo, baseado em evento).
- **Fluxo de sequência** (seta cheia): ordem de execução das atividades **dentro de um processo ou coreografia**; conecta dois **objetos de fluxo** (atividade, evento, gateway).
- **Fluxo de sequência condicional**: fluxo de sequência com uma **condição** (representada por mini-losango na origem); só segue se a condição for verdadeira.
- **Fluxo padrão (default)**: usado quando nenhuma condição é satisfeita.
- **Fluxo de mensagem** (tracejado): comunicação entre **pools/participantes** diferentes.
- **Associação** (pontilhado): liga artefatos (anotações, dados).
- **Pool/Lane**: participante / papel dentro do participante.
- **Coreografia**: descreve a troca de mensagens entre participantes, sem foco na orquestração interna.

Regra mnemônica: sequência = dentro do pool; mensagem = entre pools.

### 5. PDCA e plano de ação 5W1H
**PDCA** (Deming/Shewhart): **P**lan (planejar), **D**o (executar), **C**heck (verificar), **A**ct (agir corretivamente/padronizar).

PDCA de melhorias (visão usual):
- **P**: identificar o problema, coletar dados/indicadores, observar, analisar causas, definir metas e **elaborar o plano de ação**.
- **D**: **treinar**, executar o plano de ação, coletar dados.
- **C**: comparar resultado com meta.
- **A**: padronizar se deu certo; se não, atuar corretivamente e recomeçar.

**5W1H**: What (o quê), Why (por quê), Where (onde), When (quando), Who (quem), How (como). Variante **5W2H** acrescenta **How much** (quanto custa). Cada **contramedida** do plano de ação recebe o seu 5W1H.

Atenção: o plano de ação (com o 5W1H de cada contramedida) é elaborado na etapa **Planejar (P)**; na etapa **Executar (D)** executa-se o plano, com treinamento e coleta de dados.

### 6. Análise de negócios e partes interessadas (BABOK)
No BABOK v3 a **análise das partes interessadas** identifica quem é afetado e o grau de influência/interesse/atitude. Técnicas relacionadas: **matriz RACI**, mapa de partes interessadas, onion diagram, matriz poder x interesse.

**RACI**: **R**esponsible (responsável - executa), **A**ccountable (aprovador - responde pelo resultado, um por atividade), **C**onsulted (consultado - dupla via), **I**nformed (informado - via única).

### 7. Medição: medida, métrica, indicador
| Termo | Ideia |
|---|---|
| **Medida (medição)** | Valor obtido ao medir algo (ex.: 37 chamados) |
| **Métrica** | Padrão/definição de **como** medir (fórmula, unidade, fonte) |
| **Indicador** | **Representação simples ou intuitiva** de uma medição (ou combinação de medidas), pensada para **facilitar a interpretação contra uma referência ou meta** |
| **KPI** | Indicador-chave de desempenho, ligado a objetivo estratégico |

## Itens da prova comentados

### Item 53 - Gabarito: **ERRADO**
> Na etapa de execução do ciclo PDCA, deve ser estabelecido plano de ação no qual, para cada contramedida constante do plano de ação, deverá ser definido o 5W1H — what (o que será feito?), when (quando será feito?), who (quem fará?), where (onde será feito?), why (por que será feito?) e how (como será feito?).

Os seis elementos do 5W1H estão certos; o erro está na **etapa**. O plano de ação (com o 5W1H de cada contramedida) é definido na etapa de **planejamento (P)**, não na execução (D), que apenas o executa. Versão certa: "Na etapa de planejamento do ciclo PDCA, deve ser estabelecido plano de ação no qual, para cada contramedida, deverá ser definido o 5W1H."

### Item 54 - Gabarito: **CERTO**
> As partes interessadas afetadas na avaliação das necessidades podem ser classificadas com base em uma matriz de responsabilidade como o modelo RACI (responsável, aprovador, consultado, informado).

RACI é matriz de responsabilidades; "aprovador" traduz *Accountable*. No BABOK, a análise de partes interessadas pode usar RACI.

### Item 55 - Gabarito: **CERTO**
> A modelagem de processos de negócios, além de ser uma área central na gestão de processos de negócios, é segmentada em uma perspectiva ampla, que considera a organização como um todo e os processos que a compõem.

Corresponde ao **nível de organização (enterprise)** dentre os níveis de modelagem.

### Item 56 - Gabarito: **ERRADO**
> O ciclo de vida da modelagem de processos de negócios é um modelo composto por cinco fases principais: compreensão de estratégias e metas; alinhamento a estratégias e metas; desenvolvimento de iniciativas; implementação da mudança; e medição do processo.

Gabarito oficial: ERRADO. Não consegui confirmar a lista exata de fases da fonte da banca; o provável é que fases/nomes tenham sido trocados ou o número de fases alterado em relação ao modelo de referência (as fases do ciclo de vida de modelagem costumam envolver entender o processo atual, analisar, desenhar o futuro, implementar e monitorar, conforme o autor). **Ponto de atenção**: item de memorização de fonte específica; na dúvida, deixe em branco.

### Item 58 - Gabarito: **CERTO**
> O nível de cenários e tarefas da modelagem de processos de negócios se refere à maneira como o trabalho realizado em uma unidade de negócios é impulsionado por eventos, pelo cronograma ou pelos valores de dados.

Definição do nível "cenários e tarefas": o trabalho é disparado por **eventos**, **tempo (cronograma)** ou **valores de dados**.

### Item 59 - Gabarito: **ERRADO**
> Métrica é a representação simples ou intuitiva de uma medição com a finalidade de facilitar sua interpretação contra uma referência ou meta.

Essa é a definição de **indicador**, não de métrica. Versão certa: "Indicador é a representação simples ou intuitiva de uma medição com a finalidade de facilitar sua interpretação contra uma referência ou meta." (Métrica = definição de como medir.)

### Item 60 - Gabarito: **ANULADO (X)**
> Um fluxo de sequência é usado para indicar a ordem em que as atividades serão executadas em um processo ou em uma coreografia, e uma sequência condicional consiste de dois elementos de fluxo conectados por dois elementos conectores.

Motivo provável (sem confirmação do edital de retificação): a segunda parte é imprecisa, pois um fluxo condicional liga **dois elementos de fluxo por um** fluxo de sequência com condição, ou há inconsistência entre as traduções/fontes. Não cabe afirmar o motivo exato. Estude a definição correta: fluxo de sequência = ordem das atividades no processo/coreografia; condicional = fluxo com condição associada.

### Item 61 - Gabarito: **ERRADO**
> A arquitetura SOA (service-oriented architecture) do BPMS (business process management suite) cria uma abordagem altamente acoplada para a mudança de processos de negócios, em que os módulos são denominados processos.

SOA é **fracamente acoplada** (baixo acoplamento) e os módulos são **serviços**. Versão certa: "A arquitetura SOA do BPMS cria uma abordagem fracamente acoplada para a mudança de processos de negócios, em que os módulos são denominados serviços."

### Item 62 - Gabarito: **CERTO**
> As suítes BPM (business process management) contemplam um conjunto de ferramentas integradas, incluídas tecnologias mais recentes, como automação robótica, inteligência artificial, aprendizagem de máquina e blockchain, com o objetivo de melhorar a eficiência e a eficácia dos processos de negócios.

Descrição geral e correta de BPMS modernos (suítes integradas, com RPA, IA, ML etc.).

### Item 69 - Gabarito: **ERRADO**
> Na etapa de planejamento do ciclo PDCA de melhorias, coletam-se indicadores, realizam-se treinamentos e elabora-se o plano de ação para melhoria.

"Realizar treinamentos" pertence à etapa **Executar (D)**, não ao planejamento. Versão certa: "No planejamento, coletam-se indicadores, analisam-se causas e elabora-se o plano de ação; os treinamentos ocorrem na execução."

Observação: o 69 também erra a etapa em parte do enunciado (treinamentos pertencem à execução), mas o plano de ação, ali, está corretamente no planejamento. Regra prática: causas, metas e plano de ação = P; treinamento e execução do plano = D.

## Pegadinhas do Cebraspe neste tema
- Troca de definições vizinhas: **métrica x indicador x KPI**; **fluxo de sequência x fluxo de mensagem**.
- **Acoplamento**: SOA = *fraco* acoplamento. "Altamente acoplada" é erro clássico.
- Etapas do PDCA misturadas (treinar no P, planejar no D).
- Número de elementos (listas de fases/etapas): conte e compare.
- Em BPMN, "elementos de fluxo" x "elementos conectores": itens anulados costumam surgir de redação ambígua.

## Para ir além
- BPMN: tipos de eventos (borda, intermediário de captura/lançamento), gateways (XOR, AND, OR, baseado em evento), subprocessos, transações, compensação.
- CBOK/ABPMP: ciclo BPM, arquitetura de processos, cadeia de valor, process mining.
- Lean e Six Sigma (DMAIC), SIPOC, mapeamento AS-IS e TO-BE.
- BABOK v3: áreas de conhecimento, técnicas (entrevista, workshop, BPMN, user stories, matriz de rastreabilidade).
- 5W2H, ciclo SDCA, PDCA x DMAIC, melhoria x manutenção.
- Maturidade de processos (BPM maturity, CMMI).
