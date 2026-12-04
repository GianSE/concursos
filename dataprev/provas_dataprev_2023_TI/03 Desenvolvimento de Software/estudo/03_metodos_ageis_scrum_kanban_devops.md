# 03 – Métodos ágeis, Scrum, Kanban, testes ágeis e DevOps

Itens: **57, 59, 61, 62, 111, 112** (6 itens). Item 59 foi **anulado**.

## O que estudar

- Manifesto Ágil e princípios.
- Guia do Scrum 2020: valores, teoria, Scrum Team (Product Owner, Scrum Master, Developers), eventos, artefatos e compromissos.
- Kanban: princípios, práticas, limite de WIP, métricas de fluxo.
- Testes ágeis: quadrantes, pirâmide, TDD/BDD, automação.
- DevOps: ciclo (planejar, codificar, construir, testar, liberar, implantar, operar, monitorar), CI/CD.

## Teoria

### Scrum (Guia do Scrum, 2020)
Framework **leve** para gerar valor com **soluções adaptativas para problemas complexos**. Baseado em **empirismo** (transparência, inspeção, adaptação) e *lean thinking* (reduzir desperdício, focar no essencial). Não é processo nem metodologia prescritiva.

**Scrum Team**: uma unidade coesa e pequena (em geral até 10 pessoas), **auto-gerenciável**, multifuncional, **sem subtimes nem hierarquias**. Três responsabilidades:

| Papel | Foco |
|---|---|
| **Product Owner** | Maximizar o valor do produto; gerenciar (**ordenar**) o Product Backlog; comunicar a Meta do Produto; é uma pessoa, não um comitê |
| **Scrum Master** | Responsável por estabelecer o Scrum conforme o Guia; **líder-servidor** que serve o time e a organização; remove impedimentos, treina; **não é chefe** do time nem aloca recursos |
| **Developers** | Criam qualquer aspecto de um Incremento utilizável a cada Sprint: planejam a Sprint Backlog, garantem a qualidade (Definição de Pronto), adaptam o plano diariamente |

**Eventos** (todos dentro da Sprint, que é o contêiner, até 1 mês): Sprint, Sprint Planning, Daily Scrum (15 min), Sprint Review, Sprint Retrospective.
**Artefatos e compromissos**: Product Backlog -> Meta do Produto; Sprint Backlog -> Meta da Sprint; Incremento -> Definição de Pronto.

Princípio "reduzir desperdício" ligado a não criar subtimes: o Scrum Team **inteiro** é responsável pela criação de valor; os Developers *dentro do time* podem dividir tarefas, mas o Scrum Team **não se subdivide** em subtimes.

Frase central do Guia: o PO ordena o trabalho para um problema complexo em um Product Backlog; o Scrum Team transforma uma seleção desse trabalho em um Incremento de valor durante uma Sprint; o Scrum Team **e seus stakeholders inspecionam os resultados** e ajustam para a próxima Sprint; repete-se.

### Kanban
Método de gestão de fluxo visual. Práticas: visualizar o trabalho (quadro, colunas), **limitar o trabalho em andamento (WIP)**, gerenciar o fluxo, tornar políticas explícitas, ciclos de feedback, melhoria colaborativa. O limite de WIP é a característica central: puxa o trabalho (*pull*) quando há capacidade, expõe gargalos e reduz multitarefa. Métricas: *lead time*, *cycle time*, *throughput*, WIP. Sem iterações fixas nem papéis prescritos (diferença para o Scrum).

### Testes ágeis
Testar é atividade **contínua** e de **toda a equipe**, não uma fase final. Elementos: TDD (teste antes do código), BDD (comportamento em linguagem natural: Given/When/Then), automação de regressão, integração contínua, **quadrantes de testes ágeis** (Marick/Crispin: apoiam o time x criticam o produto; voltados à tecnologia x ao negócio), pirâmide de testes (muitos unitários, menos integração, poucos de UI). Agilidade **não** significa ausência de processo: exige disciplina (critérios de aceite, definição de pronto, estratégia de testes, ambientes, automação), caso contrário a qualidade cai.

### DevOps
Cultura e práticas que integram desenvolvimento e operações para entregar software com rapidez e confiabilidade. Fases do ciclo ("infinito"): **Plan, Code, Build, Test, Release, Deploy, Operate, Monitor**. Na **operação/monitoramento**, as equipes usam telemetria, logs, alertas e observabilidade para **detectar e corrigir problemas antes de afetarem o cliente** e retroalimentar o planejamento. Pilares: CI/CD, infraestrutura como código, automação, feedback rápido, responsabilidade compartilhada. Ferramentas: Git, Jenkins, GitLab CI, Docker, Kubernetes, Terraform, Ansible, Prometheus, Grafana.

## Itens da prova comentados

**Item 57 – Gabarito: CERTO.**
"Com a adoção de DevOps, na fase de operação de um software, as equipes buscam identificar os problemas antes que afetem a experiência do cliente."
Operação e monitoramento contínuos permitem antecipar falhas e gerar feedback para o ciclo seguinte.

**Item 59 – Gabarito: ANULADO (X).**
"Apesar de primar pela agilidade, testes ágeis exigem processos bem definidos, sob pena de perda de qualidade do produto final."
O conteúdo é coerente com a literatura (agilidade não dispensa disciplina). Não tenho a justificativa oficial; é plausível que a banca tenha considerado a redação ambígua (tensão entre "agilidade" e "processos bem definidos", ou "exigem" ser dependente de abordagem/contexto). Não afirme motivo como fato.

**Item 61 – Gabarito: ERRADO.**
"Com a adoção de Scrum, o Scrum Master tem o papel de liderar o time de desenvolvimento e administrar os recursos do grupo."
O Scrum Master é líder-servidor responsável por estabelecer o Scrum e remover impedimentos; o time é **auto-gerenciável** e não há gerente de recursos. Versão certa: "...o Scrum Master serve ao time e à organização, ajudando a todos a entenderem e praticarem o Scrum."

**Item 62 – Gabarito: CERTO.**
"Na aplicação do Kanban, é necessário que se estabeleça limites de trabalhos em andamento."
Limites de WIP são prática central do Kanban.

**Item 111 – Gabarito: ERRADO.**
"Um dos princípios do Scrum é reduzir o desperdício, assim convém que, na sprint, o Scrum team se subdivida em subtimes, de modo a maximizar o paralelismo de execuções."
O Scrum Team é uma unidade única, **sem subtimes**; o foco é entregar um Incremento coeso com a Meta da Sprint. Reduzir desperdício é *lean thinking*, mas não implica subdividir o time.

**Item 112 – Gabarito: CERTO.**
"No Scrum, que é um framework que aborda soluções adaptativas para problemas complexos, o product owner ordena o trabalho para um problema complexo, enquanto o Scrum team e seus stakeholders inspecionam os resultados."
Reproduz a definição do Guia do Scrum 2020.

## Pegadinhas do Cebraspe neste tema

- Atribuir ao **Scrum Master** poder de chefia (liderar, administrar, alocar, cobrar). No Guia 2020 ele é líder-servidor.
- Usar nomenclatura antiga ("time de desenvolvimento", "Scrum Master gerencia"): o Guia 2020 diz **Developers** e Scrum Team único.
- "Subtimes", "hierarquia", "papel de gerente de projeto" no Scrum: sempre errado.
- Kanban: quem diz que "não há limites" ou que tem "sprints de duração fixa" erra.
- Item que mistura DevOps com "separar dev de ops".

## Para ir além

- Os 5 valores do Scrum (Coragem, Foco, Comprometimento, Respeito, Abertura) e os 3 pilares.
- Timeboxes dos eventos; quem pode cancelar uma Sprint (só o PO).
- XP (programação em pares, refatoração, integração contínua), Lean, SAFe, Scrum of Scrums.
- Estimativas ágeis: story points, planning poker, velocity, burndown/burnup.
- DORA metrics (frequência de deploy, lead time, MTTR, taxa de falha de mudança).
- CI x Continuous Delivery x Continuous Deployment; blue/green e canary.
