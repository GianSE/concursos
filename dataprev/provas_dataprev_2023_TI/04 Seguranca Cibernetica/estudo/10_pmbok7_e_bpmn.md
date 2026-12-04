# 10 – Gerenciamento de projetos (PMBOK 7) e BPMN

Itens da prova: 111, 112, 119, 120 (4 itens).

## O que estudar

- PMBOK 7ª edição: 12 princípios e 8 domínios de desempenho; mudança de "processos" para "princípios".
- BPMN 2.0: eventos, tarefas, fluxos e, principalmente, **gateways** (exclusivo, paralelo, inclusivo).

## Teoria

### PMBOK 7ª edição

Substitui a lógica de grupos de processos/áreas de conhecimento (6ª ed.) por **princípios** e **domínios de desempenho**, agnósticos de abordagem (preditiva, ágil, híbrida).

**12 princípios:**

1. Ser um administrador diligente, respeitoso e cuidadoso (stewardship)
2. Criar um ambiente colaborativo de equipe de projeto
3. Envolver-se efetivamente com as partes interessadas
4. **Enfocar no valor**
5. Reconhecer, avaliar e responder às interações do sistema
6. Demonstrar comportamentos de liderança
7. Adaptar com base no contexto (tailoring)
8. Incluir qualidade nos processos e resultados
9. Navegar na complexidade
10. Otimizar as respostas aos riscos
11. Abraçar a adaptabilidade e a resiliência
12. Permitir a mudança para alcançar o estado futuro previsto

**Enfoque no valor:** o valor é o **indicador de sucesso definitivo** do projeto. As equipes avaliam continuamente o alinhamento com os objetivos de negócio e podem **mudar o foco das entregas para os resultados pretendidos** (benefícios), apoiando a percepção de valor pelas partes interessadas.

**8 domínios de desempenho:** partes interessadas, equipe, abordagem de desenvolvimento e ciclo de vida, planejamento, trabalho do projeto, entrega, mensuração, incerteza.

- Os domínios são **áreas de atividades inter-relacionadas que operam de forma integrada e simultânea (sobrepostas)** durante todo o projeto. **Não são fases, não são sequenciais, não seguem ordem de importância e não são "executados em sprints"**. Sprints são uma construção de abordagens ágeis (Scrum), um tema distinto.

### BPMN: gateways (losangos)

| Gateway | Símbolo | Divergência (split) | Convergência (merge) |
|---|---|---|---|
| **Exclusivo (XOR)** | losango vazio ou com X | **Um único** caminho é seguido | Espera o fluxo do caminho que foi escolhido |
| **Paralelo (AND)** | losango com **+** | **Todos** os caminhos saem **simultaneamente** | **Sincroniza**: espera **todos** os fluxos chegarem |
| **Inclusivo (OR)** | losango com **círculo (O)** | **Um ou mais** caminhos, conforme as condições | Espera todos os caminhos que foram ativados |
| Baseado em evento | losango com pentágono/evento | O primeiro evento que ocorrer define o caminho | |
| Complexo | losango com asterisco | Regras complexas | |

Leitura de diagramas: círculo fino = evento de início; círculo grosso = evento de fim; retângulo arredondado = tarefa; setas = fluxo de sequência.

## Itens da prova comentados

### Item 111 — Gabarito: C
**Enunciado:** Um dos princípios estipulados pelo PMBOK 7.ª edição é o enfoque no valor, segundo o qual valor é o indicador de sucesso definitivo do projeto; nesse sentido, as equipes podem, para apoiar a percepção de valor dos projetos, alterar o foco das entregas para os resultados pretendidos.

**Comentário:** Correto, resume o princípio "Enfocar no valor" do PMBOK 7.

### Item 112 — Gabarito: E
**Enunciado:** Os domínios de desempenhos são executados em sprints em sequência de importância.

**Comentário:** Errado. Os domínios de desempenho são **simultâneos, interativos e sobrepostos**, sem ordem de importância e sem relação com sprints. Versão certa: "Os domínios de desempenho são executados de forma simultânea e integrada ao longo do projeto."

### Item 119 — Gabarito: C
**Enunciado:** De acordo com a notação BPMN apresentada na figura a seguir, a Tarefa 2 (#2) e a Tarefa 3 (#3) serão executadas concomitantemente.

**Comentário:** Correto. A figura mostra: início, Tarefa 1, gateway **paralelo (+)**, ramos com Tarefa 2 e Tarefa 3, gateway paralelo (+) de convergência, Tarefa 4 e fim. O gateway paralelo ativa **todos** os ramos ao mesmo tempo, então #2 e #3 executam concomitantemente, e o segundo "+" aguarda ambas antes da Tarefa 4.

### Item 120 — Gabarito: E
**Enunciado:** De acordo com a notação BPMN apresentada na figura a seguir, apenas uma das tarefas #1, #2 e #3 será executada, ou seja, no momento de decisão (#Decisão), um único caminho deverá ser seguido.

**Comentário:** Errado. A figura mostra a tarefa "Identificar documentação necessária", um gateway rotulado #Decisão com um **círculo (O) dentro do losango, isto é, gateway inclusivo**, e três ramos condicionados: "Negativa civil" (#1 Anexar negativa civil), "Negativa criminal" (#2 Anexar negativa criminal) e "Certidão negativa de débitos" (#3 Anexar negativa de débitos), seguidos de um gateway inclusivo de convergência e da tarefa "Analisar validade dos documentos". No gateway inclusivo, **um ou mais** caminhos podem ser seguidos (todos os que tiverem condição verdadeira). Se fosse exclusivo (X), seria um único caminho. Versão certa: "...uma ou mais das tarefas #1, #2 e #3 poderão ser executadas."
Observação: a leitura do símbolo depende da figura; conferi a imagem do PDF (página 3) e o losango tem círculo interno, o que é compatível com o gabarito E.

## Pegadinhas do Cebraspe neste tema

- Confundir gateway inclusivo (círculo) com exclusivo (X) e paralelo (+): olhe o símbolo dentro do losango.
- Trazer para o PMBOK 7 vocabulário da 6ª ed. (grupos de processos) ou do Scrum (sprints).
- Afirmar sequência/ordem entre os domínios de desempenho.

## Para ir além

- Eventos intermediários e de borda, subprocessos, pools e lanes, fluxo de mensagem x fluxo de sequência, artefatos de dados.
- Ciclo de vida de BPM (modelar, simular, executar, monitorar, otimizar); BPM CBOK.
- PMBOK 7: modelos, métodos e artefatos; tailoring; abordagens preditiva, adaptativa e híbrida.
- Guia do Scrum 2020 (papéis, eventos, artefatos) para contrastar com os domínios do PMBOK.
