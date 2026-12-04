# 05 – Pontos de Função, Scrum, PMBOK 7 e BPMN

Itens: 54, 55, 79, 80, 91, 92, 99, 100 (8 itens)

## O que estudar

- Análise de pontos de função (IFPUG/NESMA): tipos de contagem, funções de dados e transação
- Scrum (Guia 2020): papéis, eventos, artefatos, responsabilidades
- PMBOK 7ª edição: princípios, domínios de desempenho
- BPMN: eventos, tarefas, gateways (exclusivo, paralelo, inclusivo)

## Teoria

### 1. Pontos de função (APF)

Técnica de **medição de tamanho funcional** de software, do ponto de vista do **usuário**, **independente de tecnologia e linguagem**. Padrão: IFPUG (no Brasil, também NESMA/SISP).

Tipos de contagem (IFPUG):

| Tipo | Mede |
|---|---|
| **Projeto de desenvolvimento** | Funcionalidade entregue aos usuários **na primeira instalação**, quando o projeto está pronto |
| **Projeto de melhoria (manutenção evolutiva)** | Funcionalidades adicionadas, alteradas, excluídas + conversão |
| **Aplicação** | Funcionalidade que a **aplicação já instalada** oferece aos usuários (baseline/linha de base); atualiza-se após melhorias |

Componentes: funções de dados (**ALI** – arquivo lógico interno; **AIE** – arquivo de interface externa) e funções transacionais (**EE** – entrada externa; **SE** – saída externa; **CE** – consulta externa). Complexidade: baixa/média/alta, resultando em pontos de função não ajustados; fator de ajuste (VAF) opcional/descontinuado em algumas variantes.

Usos: estimar esforço/custo/prazo, medir produtividade, contratos de fábrica de software.

### 2. Scrum (Guia do Scrum 2020)

Framework leve para gerar valor por soluções adaptativas em problemas complexos. Pilares: **transparência, inspeção, adaptação**. Valores: coragem, foco, comprometimento, respeito, abertura.

**Scrum Team** (um time, sem hierarquia interna): 1 Product Owner, 1 Scrum Master, Developers. É **autogerenciável**: decide internamente **quem faz o quê, quando e como**.

| Papel | Responsabilidade (accountability) |
|---|---|
| Product Owner | Maximizar o valor do produto; **gerenciar o Product Backlog**: desenvolver e comunicar explicitamente o Product Goal, **criar e comunicar claramente os itens do backlog**, ordená-los, garantir transparência. Pode delegar tarefas, mas segue **responsável** |
| Scrum Master | Efetividade do Scrum no time e na organização; remove impedimentos, facilita |
| Developers | Criar qualquer aspecto de um Incremento utilizável a cada Sprint; Sprint Backlog; qualidade (Definition of Done); adaptar o plano diário |

Eventos: **Sprint** (contêiner dos demais, até 1 mês), **Sprint Planning** (inicia a Sprint e define o trabalho a ser realizado: por que, o que, como), **Daily Scrum** (15 min), **Sprint Review**, **Sprint Retrospective**.

Artefatos e compromissos: Product Backlog -> **Product Goal**; Sprint Backlog -> **Sprint Goal**; Incremento -> **Definition of Done**.

### 3. PMBOK 7ª edição

Mudou do modelo de processos/áreas de conhecimento (6ª ed.) para **princípios** e **domínios de desempenho**, com foco em resultados e entrega de valor.

**12 princípios**: administração (stewardship), equipe, partes interessadas, **valor**, pensamento sistêmico, liderança, adaptação (tailoring), qualidade, complexidade, risco, adaptabilidade e resiliência, mudança.

Princípio **Foco no valor**: valor é o **indicador de sucesso definitivo** do projeto; as equipes avaliam continuamente o alinhamento com os objetivos de negócio e podem **mudar o foco das entregas para os resultados pretendidos** (outcomes).

**8 domínios de desempenho**: Partes interessadas, Equipe, Abordagem de desenvolvimento e ciclo de vida, Planejamento, Trabalho do projeto, Entrega, Medição, Incerteza. São **áreas de atividade inter-relacionadas e sobrepostas, trabalhadas de forma simultânea durante todo o projeto**, e não são fases sequenciais nem estão ligadas a sprints ou ordem de importância.

### 4. BPMN (notação de modelagem de processos)

Elementos: eventos (círculos: início, intermediário, fim), atividades/tarefas (retângulos arredondados), **gateways** (losangos), fluxos de sequência, raias.

| Gateway | Símbolo | Semântica (divisão) |
|---|---|---|
| **Exclusivo (XOR)** | losango com X (ou vazio) | **Apenas um** caminho é seguido (decisão) |
| **Paralelo (AND)** | losango com **+** | **Todos** os caminhos são ativados **ao mesmo tempo**; o gateway de junção espera todos |
| **Inclusivo (OR)** | losango com **círculo** | **Um ou mais** caminhos (conforme condições) |
| Baseado em eventos | losango com pentágono/círculo duplo | O primeiro evento que ocorrer decide |

## Itens da prova comentados

**Item 54 – Gabarito: ERRADO**
"Contagem de aplicação é o tipo de contagem de pontos de função em que é medida a funcionalidade fornecida aos usuários finais quando o projeto estiver pronto, no momento de sua instalação."
Comentário: a descrição é da contagem de **projeto de desenvolvimento**. A contagem de **aplicação** mede a funcionalidade de uma aplicação **já instalada/em produção**.

**Item 55 – Gabarito: CERTO**
"A metodologia de ponto de função tem como foco principal a visão do usuário, a medida independe da tecnologia utilizada e(ou) da linguagem de programação em que a funcionalidade foi implementada."
Comentário: característica central da APF.

**Item 79 – Gabarito: ERRADO**
"Uma vez que o Scrum team é autogerenciável, com capacidade de decidir internamente como será executada a solução, cabe a ele criar e comunicar claramente os itens do product backlog."
Comentário: segundo o Guia do Scrum 2020, criar e comunicar claramente os itens do Product Backlog é responsabilidade do **Product Owner** (que pode delegar, mas permanece responsável). O time decide o **como** executar, não a gestão do backlog como um todo. Ponto de atenção: o Guia diz que o PO "pode delegar", então é a atribuição de **accountability** ao PO que a banca cobra.

**Item 80 – Gabarito: CERTO**
"A sprint planning inicia a sprint ao definir o trabalho a ser realizado na sprint."
Comentário: quase literal do Guia do Scrum 2020.

**Item 91 – Gabarito: CERTO**
"Um dos princípios estipulados pelo PMBOK 7.ª edição é o enfoque no valor, segundo o qual valor é o indicador de sucesso definitivo do projeto; nesse sentido, as equipes podem, para apoiar a percepção de valor dos projetos, alterar o foco das entregas para os resultados pretendidos."
Comentário: coerente com o princípio de foco em valor.

**Item 92 – Gabarito: ERRADO**
"Os domínios de desempenhos são executados em sprints em sequência de importância."
Comentário: os domínios de desempenho operam **simultaneamente**, de forma integrada e sobreposta, durante todo o ciclo de vida; não são sequenciais nem presos a sprints.

**Item 99 – Gabarito: CERTO**
"De acordo com a notação BPMN apresentada na figura a seguir, a Tarefa 2 (#2) e a Tarefa 3 (#3) serão executadas concomitantemente."
Comentário: na figura, após a Tarefa 1 há um gateway com **+** (paralelo) que divide em Tarefa 2 e Tarefa 3, juntando em outro gateway **+** antes da Tarefa 4. Gateway paralelo = execução simultânea.

**Item 100 – Gabarito: ERRADO**
"De acordo com a notação BPMN apresentada na figura a seguir, apenas uma das tarefas #1, #2 e #3 será executada, ou seja, no momento de decisão (#Decisão), um único caminho deverá ser seguido."
Comentário: o gateway de decisão da figura (documentos necessários: negativa cível, negativa criminal, certidão negativa de débitos) parece ter notação de gateway **inclusivo** (losango com círculo; confirme na figura do PDF, página 2), que permite seguir **um ou mais** caminhos conforme as condições, e não somente um. Observação: li a figura no PDF em baixa resolução; a conclusão é consistente com o gabarito oficial (E). Se fosse exclusivo (X), o item seria certo.

## Pegadinhas do Cebraspe neste tema

- Trocar os tipos de contagem de PF (desenvolvimento x aplicação).
- Atribuir ao time o que é do Product Owner (backlog) ou o contrário.
- Texto "quase literal" do Guia do Scrum: leia o guia inteiro (é curto).
- Domínios de desempenho do PMBOK 7 tratados como fases/sequência (PMBOK 7 não tem fases fixas).
- Ler o símbolo do gateway na figura BPMN (+ = paralelo; X = exclusivo; O = inclusivo).

## Para ir além

- PMBOK 7: os 8 domínios em detalhe, modelos/métodos/artefatos, adaptação (tailoring); diferenças para a 6ª ed. (49 processos, 10 áreas, 5 grupos).
- Guia do Scrum 2020: Definition of Done, Product Goal, tamanho dos eventos, escalabilidade (Nexus, LeSS).
- Kanban, XP, SAFe; métricas ágeis (velocity, burndown).
- APF: componentes (ALI, AIE, EE, SE, CE) e cálculo de complexidade; contagem estimativa NESMA; Roteiro SISP.
- BPMN: eventos de mensagem/temporizador, subprocessos, pools e lanes, fluxo de mensagem.
