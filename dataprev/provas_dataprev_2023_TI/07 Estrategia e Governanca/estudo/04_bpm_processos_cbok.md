# 04 – BPM: tipologia, hierarquia, análise, desenho e escritório de processos (itens 76, 78, 79, 80, 81, 83, 87, 88, 90)

Itens: 76, 78, 79, 80, 81, 83, 87, 88, 90 (9 itens). A notação BPMN e o Bizagi estão no arquivo 05.

## O que estudar

- Conceito de processo de negócio e de BPM (gerenciamento de processos de negócio); ciclo de vida BPM.
- Tipologia de processos no BPM CBOK: **primários (de ponta a ponta/valor)**, **de suporte**, **de gerenciamento**.
- Hierarquia: macroprocesso, processo, subprocesso, atividade, tarefa.
- AS-IS x TO-BE.
- Áreas de conhecimento do CBOK v4: gerenciamento de processos de negócio, modelagem, análise, desenho, gerenciamento do desempenho, transformação, organização do gerenciamento, gerenciamento corporativo de processos, tecnologias.
- Escritório de processos (BPM Office / centro de excelência).
- Melhoria de processos: medir antes e depois com indicadores.

## Teoria

### 1. Tipos de processo (CBOK)

| Tipo | Papel | Características | Exemplos |
|---|---|---|---|
| **Primário** (de negócio, ponta a ponta, finalístico) | Entrega valor **diretamente ao cliente**; cobre as atividades essenciais da organização | Atravessa várias áreas funcionais; **começa no cliente (pedido/necessidade) e termina no cliente (entrega/satisfação)** | Atender pedido, conceder benefício, desenvolver produto |
| **De suporte** | **Apoia** os processos primários (e outros) provendo infraestrutura e recursos; **não gera valor direto ao cliente** | Foco em eficiência interna | TI, RH, compras, contabilidade, manutenção |
| **De gerenciamento** | **Monitora, mede, controla e dirige** atividades de negócio (primárias e de suporte) | **Não agregam valor direto ao cliente**, existem para garantir metas financeiras, regulatórias e operacionais; em geral sem contato direto do cliente | Planejamento estratégico, gestão de desempenho, gestão orçamentária |

A principal característica do processo de suporte **não** é gerar valor diretamente ao cliente: essa é a marca do processo primário.

### 2. Hierarquia do processo

```
Cadeia de valor / Macroprocesso
   └─ Processo
        └─ Subprocesso
             └─ Atividade
                  └─ Tarefa
```

- **Macroprocesso**: visão ampla, de alto nível, agrupa processos relacionados; representado de forma resumida (não detalha fluxos, pois seu foco é visão geral e interligação macro com a cadeia de valor).
- **Atividade**: conjunto de tarefas; **tarefa**: menor unidade de trabalho, passos ou ações em fluxo.
- Quanto mais descemos, mais detalhe (nível de modelagem operacional).

### 3. AS-IS e TO-BE

| | AS-IS | TO-BE |
|---|---|---|
| Significado | Como é (estado **atual**) | Como será (estado **futuro** desejado) |
| Uso | Entendimento, diagnóstico, base da análise | Redesenho, alternativas, mudança de paradigma |

### 4. Análise de processos x desenho x transformação (CBOK v4)

| Área | Pergunta | Conteúdo típico |
|---|---|---|
| **Modelagem** | Como representar? | Notações, perspectivas, qualidade do modelo, erros comuns de modelagem |
| **Análise** | Qual a situação atual e onde estão os problemas? | **Levantar entendimento atual**: dificuldades, problemas, gaps, gargalos, rupturas; entender causas; avaliar desempenho atual; identificar oportunidades |
| **Desenho** | Como deve ser o processo? | Papéis no desenho, **princípios de um bom projeto**, considerações sobre **conformidade**, **alinhamento estratégico**, geração de alternativas |
| **Gerenciamento do desempenho** | Quão bem funciona? | Indicadores, medição |
| **Transformação** | Como implementar a mudança? | Gerenciamento de mudanças, melhoria, redesenho e reengenharia, implantação, sustentação |

### 5. Escritório de processos

Estrutura organizacional (BPM Office/CoE) que atua como **centro de governança de processos**: mantém **repositórios de processos atualizados**, define **padrões** (metodologia, notação, ferramentas, modelos), apoia projetos, capacita, mede resultados e garante alinhamento com a estratégia. Em algumas organizações também é responsável por tecnologias e por defender a gestão por processos.

### 6. Melhoria de processos

Melhoria só é demonstrável se houver **linha de base** (situação anterior) e **indicadores** que comparem o antes e o depois (tempo de ciclo, custo, retrabalho, satisfação...). Abordagens: melhoria contínua (kaizen, PDCA), Lean, Seis Sigma, redesenho, reengenharia (mudança radical).

## Itens da prova comentados

### Item 76 – Gabarito oficial: ERRADO (E)
> Processos de suporte são organizados para prover apoio a processos primários com a principal característica de gerar valor diretamente ao cliente.

Processos de suporte apoiam os primários, mas **não** geram valor diretamente ao cliente; quem faz isso é o processo primário. Versão certa: "...sem gerar valor diretamente ao cliente."

### Item 78 – Gabarito oficial: CERTO (C)
> Levantar o entendimento atual das dificuldades e dos problemas, gaps, gargalos e rupturas é objetivo da análise de processo.

Descrição típica da análise de processos (entender o estado atual). Correto.

### Item 79 – Gabarito oficial: ERRADO (E)
> Transformação do processo explora vários aspectos, tais como papéis, princípios de um bom projeto, considerações sobre a conformidade e alinhamento estratégico.

Os aspectos listados (papéis, princípios de bom projeto, conformidade, alinhamento estratégico) pertencem ao **desenho de processos**; a transformação trata de gerenciamento da mudança, implantação e sustentação. Ponto de atenção: o gabarito não pode ser derivado só do enunciado; a leitura provável é a troca "desenho" por "transformação". Mantenha o oficial.

### Item 80 – Gabarito oficial: CERTO (C)
> Os processos primários representam as atividades essenciais que uma organização desempenha, nascendo no cliente e terminando no cliente.

Definição de processo primário/de ponta a ponta. Correto.

### Item 81 – Gabarito oficial: ERRADO (E)
> A representação de macroprocessos deve seguir os preceitos da representação de processos, atividades e suas interligações estratégicas.

Gabarito E. Leitura provável: o macroprocesso é representado em **visão de alto nível**, sem seguir o mesmo detalhamento de processos e atividades (e as "interligações" a que se refere são de nível macro/cadeia de valor, não "estratégicas" no sentido do item); o item mistura níveis da hierarquia. Ponto de atenção: o enunciado é vago; não há como demonstrar o erro só pela redação, então decore a ideia de que cada nível hierárquico tem sua própria representação e que macroprocessos são mais agregados.

### Item 83 – Gabarito oficial: ERRADO (E)
> Processos AS-IS representam o estado futuro de processos de negócio, visando produzir alternativas para o estado atual e mudança de paradigmas.

AS-IS é o estado **atual**; o futuro é TO-BE. Versão certa: "Processos TO-BE representam o estado futuro..."

### Item 87 – Gabarito oficial: CERTO (C)
> Escritórios de processos atuam como um centro de governança, mantendo repositórios de processos atualizados e padrões definidos.

Correto (função de governança de processos).

### Item 88 – Gabarito oficial: CERTO (C)
> A melhoria de processos evidencia o antes e o depois por meio de indicadores que mostrem resultados melhores que o cenário anterior às ações implementadas.

Correto: melhoria é comprovada por indicadores comparativos.

### Item 90 – Gabarito oficial: ERRADO (E)
> Os processos de gerenciamento têm como característica o contato direto do cliente com o processo, sempre perpassando por vários departamentos.

Processos de gerenciamento **não** têm contato direto com o cliente (isso é do primário) e "sempre" é absoluto. Eles monitoram, medem e controlam os demais processos.

## Pegadinhas do Cebraspe neste tema

- Trocar os tipos: suporte x primário x gerenciamento (76, 90).
- AS-IS x TO-BE (83): é a pegadinha mais clássica.
- Trocar área de conhecimento: análise x desenho x transformação x modelagem (78, 79).
- "Sempre", "somente": cuidado com generalizações em características de tipos de processo (90).
- Itens sobre "escritório de processos" e "melhoria com indicadores" tendem a ser certos (descrições genéricas e positivas).

## Para ir além

- Ciclo de vida BPM; maturidade de processos (CMMI, OPM3, modelo de maturidade em processos de negócio).
- Cadeia de valor de Porter e arquitetura de processos; mapeamento SIPOC.
- Reengenharia x melhoria contínua; Lean (7 desperdícios), Seis Sigma.
- Papéis: dono do processo, gerente de processo, analista de processos.
- Indicadores de processo (tempo de ciclo, taxa de retrabalho, custo por transação, SLA).
- Tecnologias: BPMS, RPA, process mining, repositórios de processos.
