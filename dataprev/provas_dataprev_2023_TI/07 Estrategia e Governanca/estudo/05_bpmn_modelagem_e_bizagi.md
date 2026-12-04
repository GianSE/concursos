# 05 – Modelagem de processos, BPMN e Bizagi (itens 77, 82, 84, 85, 86, 89)

Itens: 77, 82, 84, 85, 86, 89 (6 itens).

## O que estudar

- BPMN 2.0 (OMG): finalidade, categorias de elementos.
- Objetos de fluxo: eventos, atividades (tarefas e subprocessos), gateways.
- Objetos de conexão: fluxo de sequência, fluxo de mensagem, associação.
- Raias (swimlanes): piscinas (pools) e raias (lanes).
- Artefatos: objetos de dados, grupos, anotações.
- Tipos de tarefa (usuário, serviço, script, regra de negócio, manual, envio, recebimento).
- Erros comuns de modelagem.
- BPMS e ferramentas (Bizagi, Bonita, Camunda etc.).

## Teoria

### 1. O que é BPMN

**Business Process Model and Notation**: notação **gráfica padronizada** (mantida pela OMG; ISO/IEC 19510) para modelar processos de negócio, legível por analistas de negócio e por TI. Não é metodologia, nem linguagem de programação (embora tenha semântica executável, mapeável a BPEL/engines).

### 2. Elementos principais

| Categoria | Elementos | Forma |
|---|---|---|
| **Objetos de fluxo** | Eventos (início, intermediário, fim) | Círculos |
| | Atividades (tarefa, subprocesso) | Retângulos de cantos arredondados |
| | **Gateways** (decisões e sincronizações: exclusivo XOR, paralelo AND, inclusivo OR, baseado em evento...) | **Losango** |
| **Objetos de conexão** | Fluxo de sequência | **Linha contínua com seta** |
| | Fluxo de mensagem | Linha tracejada com círculo na origem e seta aberta, entre pools |
| | Associação | Linha pontilhada |
| **Raias** | Pool (participante), Lane (papel/área dentro da pool) | Retângulos |
| **Artefatos** | Objeto de dados, grupo, anotação | Documento, colchete etc. |

Atenção: **gateway não é linha com seta**; é o losango que controla a divergência/convergência do fluxo. As "linhas com setas que fazem interconexões" são os **fluxos de sequência** (objetos de conexão).

### 3. Atividades: tarefa e subprocesso

- **Tarefa (task)**: atividade atômica, não decomposta no modelo atual (unidade de trabalho).
- **Subprocesso**: atividade composta, que contém outro fluxo (pode ser expandido/colapsado, sinal "+").
- Portanto, atividades em BPMN classificam-se em **tarefas e subprocessos** (e atividades de chamada, call activity, que reutilizam processos).
- Tipos de tarefa: usuário (user), serviço (service), script, **regra de negócio (business rule)**, manual, envio, recebimento.

Na linguagem de hierarquia de processos, "tarefa" é uma decomposição da atividade em passos, itens ou ações em fluxo.

### 4. Boas práticas e erros comuns de modelagem

Erros frequentes (sem ser lista exaustiva):
- **Regras de negócio escritas no gateway** (o gateway deve ter apenas a **pergunta** de decisão, e os fluxos de saída rotulados com as respostas; a regra detalhada deve estar em uma tarefa de regra de negócio, documentação ou DMN).
- **Objetos de dados colocados em raias separadas** (objetos de dados são artefatos associados às atividades, não "pertencem" a uma raia própria).
- Modelo sem evento de início/fim, fluxo sem saída, "spaghetti" (excesso de cruzamentos).
- Nomes ruins (atividade deve ser verbo no infinitivo + objeto; evento no particípio; gateway como pergunta).
- Misturar níveis de detalhe no mesmo diagrama.
- Usar fluxo de sequência entre pools (deveria ser fluxo de mensagem).

### 5. BPMS e Bizagi

**BPMS (Business Process Management Suite/System)**: plataforma para modelar, automatizar (executar), monitorar e otimizar processos. **Bizagi** é uma suíte de BPM com o **Bizagi Modeler** (modelagem BPMN, gratuito) e o **Bizagi Studio/Engine** (automação do processo, formulários, regras, integração). Em Bizagi, pode-se usar a simbologia de **tarefa de regra de negócio** (business rule task) para representar que há uma regra implementada/automatizada em um motor de regras.

## Itens da prova comentados

### Item 77 – Gabarito oficial: CERTO (C)
> Regra de negócio representada no gateway e objetos de dados inseridos em raias separadas são erros comuns em modelagem de processos.

Ambos são erros típicos listados em boas práticas: a regra não deve ser descrita no gateway e objetos de dados não vão em raias separadas.

### Item 82 – Gabarito oficial: CERTO (C)
> Tarefa é uma decomposição de atividades representada em forma de passos, itens ou em ações em fluxo.

Alinha-se à hierarquia (atividade decomposta em tarefas). Correto.

### Item 84 – Gabarito oficial: CERTO (C)
> BPMN é uma notação gráfica para modelagem de processo de negócio.

Definição básica. Correto.

### Item 85 – Gabarito oficial: ERRADO (E)
> Um dos principais elementos gráficos em BPMN é o gateway, linhas com setas que fazem interconexões necessárias para representar um processo de negócio.

Gateway é um **losango** (decisão/sincronização). As linhas com setas são **fluxos** (de sequência ou de mensagem). Versão certa: "...o fluxo de sequência, linhas com setas que fazem interconexões..."

### Item 86 – Gabarito oficial: CERTO (C)
> Atividades, em BPMN, podem ser classificadas como tarefas e subprocessos.

Correto.

### Item 89 – Gabarito oficial: CERTO (C)
> Bizagi é uma ferramenta de BPMS, possuindo característica de simbologia de tarefa de regra de negócio implementada.

Bizagi é suíte BPMS e suporta tipos de tarefa como regra de negócio. Correto.

## Pegadinhas do Cebraspe neste tema

- Trocar o nome do elemento pela descrição de outro (gateway x fluxo de sequência; evento x atividade).
- Itens com "erros comuns de modelagem" costumam ser certos quando listam práticas realmente desaconselhadas.
- Descrições genéricas ("BPMN é notação gráfica...") são seguras.
- Cuidado com forma geométrica: círculo = evento, retângulo arredondado = atividade, losango = gateway.

## Para ir além

- Eventos de mensagem, temporizador, erro, sinal; eventos de borda; eventos de início/fim múltiplos.
- Tipos de gateway (exclusivo, paralelo, inclusivo, complexo, baseado em evento) e seus comportamentos.
- Coreografia e colaboração entre pools; subprocesso de evento; transação.
- DMN (tabelas de decisão) para regras de negócio.
- Níveis de modelagem (descritivo, analítico, executável) e conformidade com BPMN 2.0.
- Outras notações: fluxograma, EPC, UML atividade, IDEF0, SIPOC.
