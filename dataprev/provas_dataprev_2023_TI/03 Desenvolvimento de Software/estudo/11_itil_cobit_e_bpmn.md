# 11 – ITIL 4, COBIT 2019 e BPMN

Itens: **115, 116, 117, 118, 119, 120** (6 itens). Itens 119 e 120 dependem de figura (lida no PDF).

## O que estudar

- ITIL 4: sistema de valor de serviço (SVS), 4 dimensões, 34 práticas; práticas de gerenciamento de incidente, requisição de serviço, problema, segurança da informação.
- COBIT 2019: governança x gestão, domínios EDM/APO/BAI/DSS/MEA e seus processos.
- BPMN: eventos, atividades, gateways (exclusivo, paralelo, inclusivo, baseado em evento), fluxos.

## Teoria

### ITIL 4: práticas relevantes
| Prática | Propósito (resumo) |
|---|---|
| **Gerenciamento de incidente** | Minimizar o impacto de incidentes **restaurando a operação normal do serviço o mais rápido possível** |
| **Gerenciamento de solicitação de serviço (service request management)** | Atender a **solicitações de usuários** que são **parte acordada e regular da entrega de serviço** (ex.: pedir acesso, novo equipamento, reset de senha padronizado); em geral são pré-definidas, de baixo risco e com fluxo padrão |
| **Gerenciamento de problema** | Reduzir a probabilidade e o impacto de incidentes identificando **causas-raiz** e erros conhecidos |
| **Gerenciamento de segurança da informação** | **Proteger a informação necessária para a organização conduzir seus negócios** (confidencialidade, integridade, disponibilidade, autenticidade, não repúdio). Inclui entender e gerenciar riscos; a política é um insumo/produto, mas o foco é a proteção |
| Habilitação de mudanças | Maximizar mudanças bem-sucedidas, avaliando riscos e autorizando |
| Central de serviço | Ponto único de contato |

Incidente = interrupção não planejada ou redução de qualidade. Solicitação = pedido de algo previsto; **não é falha**.

### COBIT 2019
Framework de **governança e gestão de TI corporativa** da ISACA. **Governança** (EDM: Avaliar, Dirigir e Monitorar) x **Gestão** (APO, BAI, DSS, MEA).

| Domínio | Sigla | Exemplos de processos |
|---|---|---|
| Avaliar, Dirigir e Monitorar | EDM | EDM01 Governança assegurada, EDM03 Risco otimizado, EDM05 Engajamento das partes interessadas |
| **Alinhar, Planejar e Organizar** | **APO** | APO01 Framework de gestão, **APO02 Estratégia gerenciada**, APO03 Arquitetura corporativa, APO04 Inovação, APO05 Portfólio, APO06 Orçamento e custos, APO07 RH, APO08 Relacionamentos, APO09 Acordos de serviço, APO10 Fornecedores, APO11 Qualidade, APO12 Risco, APO13 Segurança, APO14 Dados |
| Construir, Adquirir e Implementar | BAI | BAI01 Programas, BAI02 Requisitos, BAI03 Soluções, BAI06 Mudanças de TI, BAI09 Ativos, BAI10 Configuração |
| **Entregar, Serviço e Suporte** | **DSS** | DSS01 Operações, **DSS02 Requisições e incidentes de serviço**, **DSS03 Problemas**, **DSS04 Continuidade**, DSS05 Serviços de segurança, DSS06 Controles de processos de negócio |
| Monitorar, Avaliar e Analisar | MEA | MEA01 Desempenho e conformidade, MEA02 Sistema de controle interno, MEA03 Conformidade com requisitos externos, MEA04 Asseguração |

Propósito de **APO02 (Estratégia gerenciada)**: apoiar a estratégia de transformação digital da organização e entregar o valor desejado por meio de um roteiro de mudanças; garantir que **cada iniciativa esteja claramente conectada a uma estratégia abrangente**, de modo que haja transformação digital.

### BPMN
Notação gráfica padrão (OMG) para modelar processos.
- **Eventos** (círculos): início (borda fina), intermediário (borda dupla), fim (borda grossa).
- **Atividades** (retângulos arredondados): tarefas, subprocessos; ícones (usuário, serviço...).
- **Gateways** (losangos): controlam divergência/convergência do fluxo.

| Gateway | Símbolo interno | Comportamento |
|---|---|---|
| **Exclusivo (XOR)** | vazio ou "X" | **Apenas um** caminho é seguido (condição) |
| **Paralelo (AND)** | **"+"** | **Todos** os caminhos ao mesmo tempo (concorrentes); a junção espera todos |
| **Inclusivo (OR)** | **círculo "O"** | **Um ou mais** caminhos, conforme as condições verdadeiras; a junção espera os ativados |
| Baseado em evento | pentágono em círculo duplo | O primeiro evento que ocorrer decide |
| Complexo | asterisco | Regras customizadas |

## Itens da prova comentados

**Item 115 – Gabarito: ERRADO.**
"A solicitação de um usuário que inicia uma ação de serviço acordada como parte regular da entrega de serviço deve ser gerenciada pela prática de gerenciamento de incidente, de modo que se restaure a operação normal do serviço o mais rápido possível."
Essa solicitação é tratada pela prática de **gerenciamento de solicitação de serviço**. A "restauração da operação normal o mais rápido possível" é o propósito do **gerenciamento de incidente**.

**Item 116 – Gabarito: ERRADO.**
"A prática de gerenciamento de segurança da informação tem como objetivo principal a elaboração e manutenção da política de segurança da informação da organização."
O propósito é **proteger a informação necessária** para a organização operar, gerenciando riscos de segurança; a política é apenas um dos meios. Versão certa: "...tem como propósito proteger as informações de que a organização precisa para conduzir seus negócios."

**Item 117 – Gabarito: CERTO.**
"No domínio entrega, serviço e suporte (DSS), há processos relacionados ao gerenciamento de solicitações e de incidentes de serviço, assim como ao gerenciamento de problemas e de continuidade."
DSS02, DSS03 e DSS04, respectivamente.

**Item 118 – Gabarito: CERTO.**
"O processo estratégia gerenciada do domínio alinhar, planejar e organizar (APO) visa garantir que cada iniciativa da organização esteja claramente conectada a uma estratégia abrangente, de modo que haja transformação digital na organização."
Descrição do propósito do processo APO02.

**Item 119 – Gabarito: CERTO.**
"De acordo com a notação BPMN apresentada na figura a seguir, a Tarefa 2 (#2) e a Tarefa 3 (#3) serão executadas concomitantemente."
Figura: Início -> Tarefa 1 -> gateway com "+" (**paralelo**, divergência) -> ramos Tarefa 2 e Tarefa 3 -> gateway paralelo de convergência -> Tarefa 4 -> Fim. O gateway paralelo dispara **todos** os ramos simultaneamente; a junção aguarda ambos.

**Item 120 – Gabarito: ERRADO.**
"De acordo com a notação BPMN apresentada na figura a seguir, apenas uma das tarefas #1, #2 e #3 será executada, ou seja, no momento de decisão (#Decisão), um único caminho deverá ser seguido."
Figura: o gateway "#Decisão" (e o de junção) é um losango com **círculo interno** (gateway **inclusivo**), com ramos "Negativa civil", "Negativa criminal" e "Certidão negativa de débitos" levando a tarefas #1, #2 e #3. No gateway inclusivo **um ou mais** caminhos podem ser seguidos (todos os que tiverem condição verdadeira, e as três certidões podem ser necessárias). A afirmação de que só um será seguido valeria para o gateway **exclusivo**. (Leitura feita da figura do PDF; o círculo é pequeno, mas consistente com o gabarito oficial.)

## Pegadinhas do Cebraspe neste tema

- Trocar **solicitação de serviço** por **incidente** (ITIL): solicitação não é falha.
- Trocar **propósito** (proteger a informação) por **um produto/artefato** (a política).
- COBIT: associar o processo ao **domínio certo**; decorar quais processos pertencem ao DSS e APO.
- BPMN: identificar o símbolo dentro do losango (X = exclusivo, + = paralelo, O = inclusivo). "Concomitante" -> paralelo; "apenas um" -> exclusivo; "um ou mais" -> inclusivo.

## Para ir além

- ITIL 4: 7 princípios orientadores, 4 dimensões, cadeia de valor (planejar, melhorar, engajar, projetar e fazer a transição, obter/construir, entregar e suportar), 3 tipos de mudança, SLA, gestão de nível de serviço, gerenciamento de configuração.
- COBIT 2019: 6 princípios do sistema de governança, 3 princípios do framework, fatores de design, objetivos de governança e gestão, modelo de capacidade (níveis 0 a 5), cascata de objetivos.
- BPMN 2.0: raias e piscinas (pool/lane), fluxo de mensagem, eventos de borda (timer, erro, mensagem), subprocessos, artefatos (anotação, objeto de dados).
- Gestão por processos (BPM, ciclo BPM CBOK), Lean Six Sigma, mapeamento AS-IS/TO-BE.
