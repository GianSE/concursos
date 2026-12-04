# 04 – Gestão de riscos e continuidade de negócios (ISO 27005, ISO 31000, ISO 22301)

Itens da prova: 70, 72, 73, 74, 75, 113, 114 (7 itens).

## O que estudar

- Terminologia de risco: ameaça, vulnerabilidade, evento, consequência, probabilidade, nível de risco.
- Processo de gestão de riscos: estabelecer contexto, identificar, analisar, avaliar, tratar, monitorar/analisar criticamente, comunicar.
- ABNT NBR ISO/IEC 27005: o que ela é (diretrizes) e o que ela não é (metodologia específica).
- ABNT NBR ISO 22301: SGCN, análise de impacto nos negócios (BIA), estratégia de continuidade, avaliação de desempenho.
- Tratamento de riscos: mitigar, evitar, transferir, aceitar.

## Teoria

### Terminologia (ISO 31000 / ISO Guia 73)

- **Risco**: efeito da incerteza nos objetivos.
- **Fonte de risco**: elemento com potencial para dar origem ao risco.
- **Evento**: ocorrência ou mudança em um conjunto particular de circunstâncias.
- **Consequência**: resultado de um evento que afeta os objetivos (pode ser em cascata).
- **Probabilidade (likelihood)**: chance de algo acontecer.
- **Nível de risco**: **magnitude** de um risco, expressa pela **combinação de consequências e sua probabilidade**. Não é "consequências e impacto" (consequência e impacto são quase sinônimos, a combinação correta inclui a probabilidade).
- **Análise de riscos**: compreender a natureza do risco e determinar o nível de risco. Inclui considerar causas e fontes, probabilidade do evento, probabilidade de o evento causar consequências e a gravidade das consequências.
- **Avaliação de riscos**: comparar o resultado da análise com critérios para decidir se o risco é aceitável.

### Processo (ISO 31000 / 27005)

```
Comunicação e consulta  <-->  Monitoramento e análise crítica
   |
Estabelecimento do contexto
   |
Processo de avaliação de riscos:
   identificação -> análise -> avaliação
   |
Tratamento do risco: modificar (mitigar), reter (aceitar), evitar, compartilhar (transferir)
```

- O gerenciamento de riscos é um **processo contínuo e iterativo**, aplicado a todas as fases de operação/ciclo de vida.
- Tratamento: mitigar (controles), evitar (eliminar a atividade), transferir (seguro, terceirização), aceitar (decisão consciente, dentro do apetite de risco). Sobra o **risco residual**.

### ABNT NBR ISO/IEC 27005

- Fornece **diretrizes** para o processo de gestão de riscos de segurança da informação, apoiando os requisitos da ISO 27001.
- **Não especifica nem recomenda um método único.** A organização define a abordagem (qualitativa, quantitativa, mista) conforme seu contexto. Por isso "provê metodologia específica" está errado.
- Abordagens: baseada em **eventos/cenários** e baseada em **ativos** (na versão 2022 aparecem as duas).

### ABNT NBR ISO 22301 (continuidade de negócios)

- Requisitos de um **SGCN** (sistema de gestão de continuidade de negócios), usando PDCA.
- **Análise de impacto nos negócios (BIA)**: identifica atividades críticas, impactos da interrupção ao longo do tempo, define **RTO** (tempo objetivo de recuperação), **MTPD/MAO** (tempo máximo tolerável de interrupção) e **RPO** (ponto objetivo de recuperação).
- **Avaliação de riscos**: identifica ameaças às atividades priorizadas.
- **Estratégia de continuidade** (definição e seleção) baseada nos resultados da **BIA e da avaliação de riscos**. Depois vêm os planos (resposta a incidentes, continuidade, recuperação).
- **Tratamento de riscos**: tomar medidas proativas que reduzam a **probabilidade** de interrupção e/ou reduzam o **período** de interrupção e/ou limitem o impacto.
- **Avaliação de desempenho** (monitoramento, medição, análise, auditoria interna, análise crítica pela direção). O **desempenho deficitário** inclui **não conformidades, quase acidentes (near misses) e alarmes falsos**: esses eventos **devem** ser considerados.

Distinções:

| Sigla | Significa | Pergunta que responde |
|---|---|---|
| BIA | Business Impact Analysis | O que é crítico e qual o impacto de parar? |
| RTO | Recovery Time Objective | Em quanto tempo preciso voltar? |
| RPO | Recovery Point Objective | Quantos dados posso perder (tempo)? |
| MTPD | Maximum Tolerable Period of Disruption | Até quando a organização sobrevive parada? |

## Itens da prova comentados

### Item 70 — Gabarito: C
**Enunciado:** Gerenciamento de riscos é um processo contínuo que se aplica a todas as fases operacionais em que consequências de um risco específico são aceitas.

**Comentário:** Correto segundo o gabarito. A ideia central é a de que o gerenciamento de riscos é **contínuo** e permeia todas as fases de operação. A redação é pouco usual (parece vinda de texto de norma/guia de continuidade) e o trecho sobre "consequências aceitas" não torna o item falso para a banca.
**Ponto de atenção:** não vale a pena brigar com a redação; guarde "processo contínuo/iterativo, aplicado em todas as fases".

### Item 72 — Gabarito: E
**Enunciado:** A ABNT NBR ISO/IEC 27005 provê metodologia específica para o gerenciamento de riscos em segurança da informação.

**Comentário:** Errado. Ela fornece **diretrizes** e não define uma metodologia específica. Versão certa: "A ABNT NBR ISO/IEC 27005 provê diretrizes para o gerenciamento de riscos em segurança da informação, sem prescrever metodologia específica."

### Item 73 — Gabarito: C
**Enunciado:** A definição e a seleção da estratégia de continuidade de negócios devem basear-se nos resultados da análise de impacto nos negócios e no processo de avaliação de riscos.

**Comentário:** Correto. BIA e avaliação de riscos são as entradas da estratégia de continuidade.

### Item 74 — Gabarito: E
**Enunciado:** Na avaliação de desempenho, em desempenho deficitário, não devem ser incluídos não conformidades, quase acidentes e alarmes falsos.

**Comentário:** Errado. O desempenho deficitário **inclui** não conformidades, quase acidentes e alarmes falsos. Versão certa: "...devem ser incluídos...".

### Item 75 — Gabarito: C
**Enunciado:** Diante de riscos identificados que necessitam de tratamento, a organização deve tomar medidas proativas que reduzam a probabilidade de interrupção dos serviços ou diminuam o tempo de interrupção.

**Comentário:** Correto, é a lógica do tratamento de riscos na continuidade (reduzir probabilidade e/ou duração).

### Item 113 — Gabarito: C
**Enunciado:** A análise de riscos inclui a consideração das causas e fontes de risco, a probabilidade de ocorrer um evento específico, a probabilidade de que este evento provoque consequências e a gravidade dessas eventuais consequências.

**Comentário:** Correto. É a descrição da análise de riscos na ISO 31000 (notas da definição).

### Item 114 — Gabarito: E
**Enunciado:** Na gestão de riscos, o nível de risco refere-se à significância de um risco, demonstrada pela combinação das consequências e de seu impacto.

**Comentário:** Errado. Nível de risco = combinação de **consequências e sua probabilidade**. Versão certa: "...pela combinação das consequências e de sua probabilidade."

## Pegadinhas do Cebraspe neste tema

- Trocar "diretrizes" por "metodologia específica" (27005).
- Trocar "probabilidade" por "impacto" na definição de nível de risco.
- Negar ("não devem") algo que a norma manda incluir.
- Embaralhar entradas da estratégia de continuidade (BIA + riscos).
- Misturar termos: análise x avaliação de riscos; incidente x desastre.

## Para ir além

- Matriz de probabilidade x impacto, ALE/SLE/ARO (análise quantitativa).
- Diferença entre ISO 27001 (requisitos do SGSI), 27002 (controles), 27005 (riscos), 27701 (privacidade), 31000 (gestão de riscos geral).
- Plano de continuidade (PCN), plano de recuperação de desastres (DRP), sites quentes, mornos e frios.
- Apetite, tolerância e capacidade de risco; risco residual x risco inerente.
- Frameworks: NIST SP 800-30 (avaliação de riscos), COSO ERM, FAIR.
