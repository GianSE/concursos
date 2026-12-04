# 04 - Gestão de riscos, PMBOK 7, Kanban e BPMN

Itens desta prova: **57, 88, 89, 90, 91, 96, 97** (7 itens).

## O que estudar
- Gestão de riscos (ABNT NBR ISO 31000 e vocabulário da ISO 31073): processo, análise, avaliação, tratamento, nível de risco.
- PMBOK 7ª edição: 12 princípios, 8 domínios de desempenho, abordagem baseada em princípios (e não em processos).
- Kanban: quadro visual, WIP, fluxo.
- BPMN 2.0: eventos, tarefas, fluxos, gateways (exclusivo, paralelo, inclusivo).

## Teoria

### Gestão de riscos (ISO 31000)
Processo: comunicação e consulta; **escopo, contexto e critérios**; **avaliação de riscos** (identificação, **análise**, avaliação); **tratamento**; monitoramento e análise crítica; registro e relato.

- **Análise de riscos**: compreender a natureza do risco e suas características. Considera **causas e fontes de risco**, **probabilidade** de eventos, **consequências** e sua **gravidade**, controles existentes e sua eficácia.
- **Nível de risco**: magnitude de um risco, expressa pela **combinação de consequências e probabilidade (likelihood)**. Fórmula didática: `Nível = Probabilidade x Consequência (impacto)`.
- Avaliação: compara o nível com os critérios para decidir se é aceitável.
- Tratamento (opções): evitar, assumir/aceitar ou aumentar, remover a fonte, alterar a probabilidade, alterar as consequências, compartilhar (transferir), reter.

Cuidado com as palavras: "consequência" e "impacto" são praticamente sinônimas; por isso, "combinação das consequências **e de seu impacto**" repete o mesmo fator e omite a probabilidade.

### PMBOK 7ª edição
Mudança em relação à 6ª: sai o foco em 5 grupos de processos e 10 áreas de conhecimento, entra o **modelo baseado em princípios** e em **domínios de desempenho**.

**12 princípios**: ser um administrador diligente e respeitoso; criar um ambiente colaborativo da equipe; engajar-se com as partes interessadas; **enfocar no valor**; reconhecer, avaliar e responder às interações do sistema; demonstrar comportamentos de liderança; adaptar com base no contexto; incorporar qualidade nos processos e resultados; navegar na complexidade; otimizar as respostas aos riscos; adotar adaptabilidade e resiliência; permitir a mudança para alcançar o estado futuro previsto.

- **Enfoque no valor**: valor é o **indicador de sucesso definitivo** do projeto; as equipes avaliam continuamente o alinhamento ao valor e podem **ajustar o foco das entregas para os resultados pretendidos (benefícios)**.

**8 domínios de desempenho**: partes interessadas; equipe; abordagem de desenvolvimento e ciclo de vida; planejamento; trabalho do projeto; entrega; medição; incerteza.
- São **grupos de atividades relacionadas, críticos para a entrega eficaz de resultados**. Operam de forma **interativa, sobreposta e simultânea** ao longo do projeto. Não têm ordem de importância e não são executados em sprints (sprint é conceito do Scrum).

### Kanban
Método de gestão de fluxo de trabalho baseado em **controle visual**: quadro com colunas (A fazer, Em andamento, Concluído), cartões representando itens de trabalho e **limite de trabalho em progresso (WIP)**. Objetivos: visualizar o trabalho, limitar WIP, gerenciar o fluxo, melhoria contínua. Não prescreve papéis nem iterações fixas (diferença para o Scrum).

### BPMN 2.0 - gateways
| Símbolo | Gateway | Comportamento |
|---|---|---|
| Losango com **X** (ou vazio) | Exclusivo (XOR) | Apenas **um** caminho é seguido (dentro de condições mutuamente exclusivas) |
| Losango com **+** | Paralelo (AND) | **Todos** os caminhos saem ao mesmo tempo; na junção, espera todos |
| Losango com **círculo (O)** | Inclusivo (OR) | **Um ou mais** caminhos conforme as condições |
| Losango com pentágono | Baseado em evento | Segue o caminho do primeiro evento ocorrido |

Eventos: início (círculo fino), intermediário (círculo duplo), fim (círculo grosso). Tarefas: retângulos arredondados (com ícones de usuário, serviço, manual etc.).

## Itens da prova comentados

**Item 57 - Gabarito: CERTO (C)**
Enunciado: Em linhas gerais, o Kanban permite gerenciar os passos no desenvolvimento de um produto por meio do método de controle visual, em que é possível visualizar o trabalho em progresso.
Comentário: C. Definição básica do Kanban: quadro visual e visualização do WIP.

**Item 88 - Gabarito: CERTO (C)**
Enunciado: Um dos princípios estipulados pelo PMBOK 7.ª edição é o enfoque no valor, segundo o qual valor é o indicador de sucesso definitivo do projeto; nesse sentido, as equipes podem, para apoiar a percepção de valor dos projetos, alterar o foco das entregas para os resultados pretendidos.
Comentário: C. Reflete o princípio "enfocar no valor": o sucesso é medido por valor e benefícios, e não só por entrega de escopo.

**Item 89 - Gabarito: ERRADO (E)**
Enunciado: Os domínios de desempenhos são executados em sprints em sequência de importância.
Comentário: domínios de desempenho são atividades inter-relacionadas que ocorrem de modo simultâneo e sobreposto, sem sprints (conceito ágil/Scrum) nem ordem de importância. Versão certa: "Os domínios de desempenho operam de forma interativa, sobreposta e simultânea ao longo do projeto".

**Item 90 - Gabarito: CERTO (C)**
Enunciado: A análise de riscos inclui a consideração das causas e fontes de risco, a probabilidade de ocorrer um evento específico, a probabilidade de que este evento provoque consequências e a gravidade dessas eventuais consequências.
Comentário: C. Cobre o conteúdo da análise de riscos da ISO 31000.

**Item 91 - Gabarito: ERRADO (E)**
Enunciado: Na gestão de riscos, o nível de risco refere-se à significância de um risco, demonstrada pela combinação das consequências e de seu impacto.
Comentário: o nível de risco combina **consequências e probabilidade**. "Impacto" é sinônimo de consequência e a probabilidade foi omitida. Versão certa: "...combinação das consequências e de sua probabilidade".

**Item 96 - Gabarito: CERTO (C)**
Enunciado: De acordo com a notação BPMN apresentada na figura a seguir, a Tarefa 2 (#2) e a Tarefa 3 (#3) serão executadas concomitantemente.
Figura: Tarefa 1 -> gateway com "+" (paralelo) -> ramos com Tarefa 2 e Tarefa 3 -> gateway com "+" (junção) -> Tarefa 4 -> fim.
Comentário: C. Gateway paralelo abre os dois ramos ao mesmo tempo e o gateway de junção aguarda ambos.

**Item 97 - Gabarito: ERRADO (E)**
Enunciado: De acordo com a notação BPMN apresentada na figura a seguir, apenas uma das tarefas #1, #2 e #3 será executada, ou seja, no momento de decisão (#Decisão), um único caminho deverá ser seguido.
Figura: tarefa "Identificar documentação necessária" -> gateway (#Decisão) com três saídas (negativa cível, negativa criminal, certidão negativa de débitos) -> tarefas #1, #2 e #3 -> gateway de junção -> "Analisar validade dos documentos".
Comentário: gabarito oficial E. As três certidões são documentos independentes que, em regra, precisam ser anexados todos; o gateway não seria exclusivo. A figura aparenta usar um gateway inclusivo/paralelo (o símbolo interno é pequeno na imagem do PDF e não consegui confirmá-lo com certeza), em que mais de um caminho pode ser seguido. Ponto de atenção: em prova, olhe sempre o símbolo dentro do losango (X = só um caminho; + ou O = vários).

## Pegadinhas do Cebraspe neste tema
- Misturar vocabulário de métodos: "sprint" no PMBOK (item 89), "processos" no PMBOK 7.
- Trocar "probabilidade" por "impacto" na definição de nível de risco (item 91).
- Figuras BPMN: a resposta está no símbolo do gateway, não no texto.
- Afirmações "absolutas" sobre princípios do PMBOK (ordem, sequência).

## Para ir além
- ISO 31000: princípios, estrutura, apetite e tolerância a risco, matriz probabilidade x impacto, risco residual, registro de riscos; ISO/IEC 27005 (riscos de segurança da informação).
- PMBOK 7: 12 princípios completos, modelos, métodos e artefatos, tailoring (adaptação).
- Scrum (Guia do Scrum 2020): papéis, eventos, artefatos; comparação Scrum x Kanban; métricas de fluxo (lead time, cycle time, throughput).
- BPMN: pools e lanes, eventos de mensagem e timer, subprocessos, fluxo de mensagem x fluxo de sequência.
