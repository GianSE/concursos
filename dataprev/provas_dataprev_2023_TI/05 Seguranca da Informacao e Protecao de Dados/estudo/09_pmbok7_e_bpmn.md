# 09 – PMBOK 7ª edição e BPMN

Itens desta prova: **103, 104, 111, 112** (4 itens). Os itens 111 e 112 dependem de figuras (diagramas BPMN).

## O que estudar
- PMBOK 7: 12 princípios, 8 domínios de desempenho, mudança de "processos" para "princípios e domínios", abordagem de entrega de valor.
- BPMN 2.0: eventos, atividades (tarefas), gateways (exclusivo, paralelo, inclusivo), fluxos de sequência.

## Teoria

### 1. PMBOK 7ª edição (2021)
O Guia PMBOK 7 abandona a estrutura de grupos de processos/áreas de conhecimento (6ª ed.) e adota:
- **Sistema de entrega de valor** (informação para criar valor);
- **12 princípios**;
- **8 domínios de desempenho**;
- Adaptação (tailoring), modelos, métodos e artefatos.

**12 princípios**: ser um administrador diligente, respeitoso e cuidadoso (stewardship); criar um ambiente colaborativo da equipe do projeto; envolver-se efetivamente com as partes interessadas; **enfocar no valor**; reconhecer, avaliar e responder às interações do sistema (pensamento sistêmico); demonstrar comportamentos de liderança; adaptar com base no contexto; incorporar qualidade nos processos e resultados; navegar na complexidade; otimizar respostas aos riscos (oportunidades e ameaças); abraçar a adaptabilidade e a resiliência; permitir a mudança para alcançar o estado futuro previsto.

**Princípio "enfoque no valor"**: valor é o **indicador de sucesso definitivo** do projeto; as equipes avaliam continuamente o alinhamento com os objetivos de negócio e podem **ajustar o foco das entregas para os resultados pretendidos** (valor/benefícios), apoiando a percepção de valor.

**8 domínios de desempenho** (áreas de foco que, em conjunto, entregam resultados): **Partes interessadas; Equipe; Abordagem de desenvolvimento e ciclo de vida; Planejamento; Trabalho do projeto; Entrega; Medição; Incerteza**.
- Os domínios são **interativos, interrelacionados e interdependentes**; **atuam simultaneamente** durante todo o projeto, **sem ordem de importância ou sequência** e não são "executados em sprints". Sprint é conceito do Scrum/ágil.

### 2. BPMN – notação de modelagem de processos
Elementos principais:
- **Eventos** (círculos): início (borda fina), intermediário (borda dupla), fim (borda grossa).
- **Atividades/tarefas** (retângulos arredondados), com ícone de tipo (usuário, serviço, script, manual...).
- **Fluxo de sequência** (setas), **fluxo de mensagem** (tracejado entre pools), raias/piscinas (**pools** e **lanes**).
- **Gateways** (losangos), que controlam divergência e convergência:

| Gateway | Símbolo interno | Comportamento |
|---|---|---|
| **Exclusivo (XOR)** | X (ou vazio) | **Apenas um** caminho é seguido (decisão) |
| **Paralelo (AND)** | **+** | **Todos** os caminhos saem **ao mesmo tempo** (concorrência); a junção espera todos |
| **Inclusivo (OR)** | **O** (círculo) | **Um ou mais** caminhos, conforme as condições verdadeiras; a junção espera os ativados |
| Baseado em evento | pentágono em círculo | Segue o primeiro evento que ocorrer |

Truque visual: **+ = todos**, **X = um só**, **O = um ou mais**.

## Itens da prova comentados

**Item 103 – Gabarito oficial: C**
> Um dos princípios estipulados pelo PMBOK 7.ª edição é o enfoque no valor, segundo o qual valor é o indicador de sucesso definitivo do projeto; nesse sentido, as equipes podem, para apoiar a percepção de valor dos projetos, alterar o foco das entregas para os resultados pretendidos.

Certo. Descreve o princípio "enfocar no valor" corretamente.

**Item 104 – Gabarito oficial: E**
> Os domínios de desempenhos são executados em sprints em sequência de importância.

Errado. Os domínios de desempenho operam **ao mesmo tempo**, de forma integrada, sem sequência nem ordem de importância; "sprint" não é conceito do PMBOK 7 para esses domínios.

**Item 111 – Gabarito oficial: C** (figura)
> De acordo com a notação BPMN apresentada na figura a seguir, a Tarefa 2 (#2) e a Tarefa 3 (#3) serão executadas concomitantemente.

Certo. A figura mostra Tarefa 1 -> gateway com **+** (paralelo) -> Tarefa 2 e Tarefa 3 em ramos distintos -> gateway **+** de junção -> Tarefa 4 -> fim. No gateway paralelo, os dois ramos são ativados juntos; a Tarefa 4 só começa quando ambos terminarem.

**Item 112 – Gabarito oficial: E** (figura)
> De acordo com a notação BPMN apresentada na figura a seguir, apenas uma das tarefas #1, #2 e #3 será executada, ou seja, no momento de decisão (#Decisão), um único caminho deverá ser seguido.

Errado. Pela figura, o gateway "#Decisão" (anexar negativa civil / negativa criminal / certidão negativa de débitos) tem **círculo interno**, isto é, é **inclusivo**, e a junção também. Assim, uma, duas ou as três tarefas podem ser executadas, conforme as condições ("documentos necessários"). Para execução de **somente um** caminho o gateway teria de ser exclusivo (X). Leitura da figura feita a partir da imagem da prova; o gabarito oficial E é consistente com ela.

## Pegadinhas do Cebraspe neste tema
- **Figura BPMN**: olhar o símbolo dentro do losango (+, X, O).
- Misturar vocabulário ágil (sprint) com PMBOK 7.
- Itens "verdadeiros" que descrevem princípios com palavras do próprio guia tendem a ser certos.
- Confundir a **6ª edição** (49 processos, 10 áreas, 5 grupos) com a **7ª** (12 princípios, 8 domínios).

## Para ir além
- PMBOK 7: modelos, métodos e artefatos; abordagens preditiva, adaptativa e híbrida; mapeamento com a 6ª edição.
- Scrum Guide 2020 (papéis, eventos, artefatos; sprint de até 1 mês), Kanban, SAFe (noções).
- BPMN: eventos de mensagem/temporizador/erro, subprocessos, pools e lanes, data objects, gateways baseado em evento e complexo; ferramentas: Bizagi, Camunda Modeler, bpmn.io.
- Gestão de processos de negócio (BPM, CBOK/ABPMP): ciclo de vida do processo, AS-IS e TO-BE.
