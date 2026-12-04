# 01 – BI, Sistemas de Apoio à Decisão e Dashboards

Itens: 51, 52, 53, 56, 57, 58, 59, 60, 61, 62, 67, 68, 69, 70 (14 itens)

## O que estudar

- Definição de BI e o ciclo dados -> informação -> conhecimento -> decisão -> ação
- Fontes de BI: bancos transacionais, data warehouse, data marts, data mining
- Tipos de análise: descritiva, diagnóstica, preditiva, prescritiva
- Data warehouse (definição) e componentes de um sistema de BI
- Mineração de dados x mineração de processos (process mining)
- Sistemas de Apoio à Decisão (SAD / DSS): características, tipos, what-if
- Dashboards: definição, características, as três camadas (monitoramento, análise, gerenciamento)

## Teoria

### 1. O que é BI

Business Intelligence (inteligência de negócios) é o conjunto de processos, tecnologias e ferramentas que transformam **dados** em **informação**, depois em **conhecimento/decisão** e finalmente em **ação**. A base é o **dado**, não a opinião ou a experiência individual. O BI organiza e centraliza informação para que gestores decidam com evidência.

Cadeia clássica (cai muito):

```
Dados -> Informação -> Conhecimento/Decisão -> Ação
```

Fontes que alimentam o BI: bancos de dados operacionais (OLTP), data warehouse (DW), data marts (DM), arquivos, planilhas, web. Técnicas: relatórios, OLAP, dashboards, data mining, análises estatísticas.

### 2. Tipos de análise de dados

| Tipo | Pergunta que responde | Exemplo |
|---|---|---|
| Descritiva | O que aconteceu / o que está acontecendo? | Vendas por mês, KPI atual |
| Diagnóstica | Por que aconteceu? (causas) | Queda de vendas por região/produto, drill-down |
| Preditiva | O que vai acontecer? | Previsão de demanda, churn |
| Prescritiva | O que devo fazer? Qual a melhor ação? | Otimização, recomendação de preço |

Cuidado: "conhecer o que está acontecendo e entender tendências e causas" é **descritiva/diagnóstica**, nunca prescritiva. Prescritiva = recomenda decisão/ação (otimização, simulação para escolher alternativa).

### 3. Data warehouse

Definição usada pela banca: repositório de dados **históricos e correntes** de potencial interesse para gestores de **toda a organização** (Turban). Em Inmon: orientado a assunto, integrado, não volátil e variante no tempo. Mais em `02_dw_etl_elt_olap.md`.

### 4. Componentes de um sistema de BI (Turban)

Quatro componentes principais:

1. **Data warehouse** (e data marts) – fonte de dados;
2. **Business analytics** – ferramentas de análise e manipulação (OLAP, mineração, estatística);
3. **BPM – Business Performance Management** (gestão de desempenho: metas, KPIs, scorecards);
4. **Interface do usuário** (dashboards, portais).

Atenção à sigla: BPM em Turban = *performance* management. Em outros contextos, BPM = *process* management (gestão de processos de negócio, BPMN). O item 58 trocou isso (ver comentário).

### 5. Mineração de dados x mineração de processos

- **Data mining**: descobre padrões, correlações e fatos ocultos em grandes bases (classificação, associação, agrupamento/clustering, regressão).
- **Process mining**: extrai conhecimento de **logs de eventos** dos sistemas para **descobrir, monitorar e melhorar processos reais** (descoberta, conformidade/conformance, melhoria). Une mineração de dados e gestão de processos. Não é "o ramo que usa BI para prever tendências"; seu foco é o processo como ele realmente é executado (ex.: gargalos, desvios do fluxo desenhado).

### 6. Sistemas de Apoio à Decisão (SAD / DSS)

Sistema computacional interativo que ajuda decisores a usar dados e modelos para resolver problemas **semiestruturados e não estruturados**. Complementa (não substitui) o julgamento humano.

Características típicas (Turban):
- trata **grande volume de dados** de **várias fontes**;
- orientação **textual e gráfica** (relatórios, gráficos);
- análise **what-if** (e se?), análise de sensibilidade, simulação, otimização;
- interatividade, flexibilidade, adaptabilidade;
- apoia todas as fases da decisão (inteligência, projeto, escolha, implementação).

Tipos (Power): orientados a dados, a modelos, a conhecimento, a documentos, a comunicação (grupo).

- **Orientado a modelos**: usa modelos (simulação, otimização, financeiros). A análise **what-if / simulação** é o que permite avaliar *as consequências de alterar uma decisão ou parâmetro*.
- **Previsão (forecasting)**: estima valores futuros a partir de histórico (ex.: série temporal).

### 7. Dashboards

Definição (Few, adotada por Turban/Eckerson): **exibição visual** das informações mais importantes para atingir objetivos, **consolidadas e organizadas numa única tela** para serem monitoradas rapidamente.

Características de um bom dashboard:
- visual (gráficos, indicadores, semáforos), com poucos textos;
- informação consolidada/resumida, em **uma única tela**;
- fácil de usar, **mínimo de codificação customizada** (implementação, uso e manutenção simples, geralmente por arrastar-e-soltar);
- interativo (filtros, drill-down) em ferramentas modernas.

**Três camadas de informação (Eckerson – "MAD")**:

| Camada | Foco | Dados | Usuário típico |
|---|---|---|---|
| Monitoramento | Acompanhar KPIs e alertas | Gráficos/indicadores, resumo | Executivos, gestores |
| Análise | Investigar causas (causa-raiz) | Dados **dimensionais resumidos** (drill-down, OLAP) | Analistas, gerentes |
| Gerenciamento | Agir sobre operação | Dados **detalhados/operacionais** | Equipe operacional |

Essas três camadas são a característica mais distintiva do dashboard.

## Itens da prova comentados

**Item 51 – Gabarito: ERRADO**
"Business intelligence se baseia na experiência prática de colaboradores e tomadores de decisão, consistindo em uma transformação organizada e centralizada de informações."
Comentário: o BI se baseia em **dados** (transformação de dados em informação/decisão), não na experiência prática das pessoas. A segunda parte soa correta, mas a primeira derruba o item. Versão certa: "BI se baseia em dados e consiste em uma transformação organizada e centralizada de dados em informações...".

**Item 52 – Gabarito: CERTO**
"Inteligência de negócios faz uso de fontes diversificadas, como bancos de dados tradicionais, data warehouse e data marts, bem como técnicas de data mining, buscando correlações e fatos ocultos."
Comentário: descrição correta e típica de BI: múltiplas fontes + mineração de dados para achar padrões/correlações.

**Item 53 – Gabarito: CERTO**
"O processo de BI tem base na transformação de dados em informações, depois em decisões e por fim em ações."
Comentário: é a cadeia dados -> informação -> decisão -> ação.

**Item 56 – Gabarito: ERRADO**
"A análise de dados prescritiva diz respeito a conhecer o que está acontecendo na organização e entender tendências e causas subjacentes de tais ocorrências."
Comentário: o texto descreve análise **descritiva/diagnóstica**. Prescritiva indica **o que fazer** (melhor ação). Versão certa: "A análise descritiva diz respeito a conhecer o que está acontecendo...".

**Item 57 – Gabarito: CERTO**
"Data warehouse é um repositório de dados históricos e correntes de potencial interesse para gestores de toda a organização."
Comentário: definição de Turban. Note "toda a organização" (diferente de data mart, que atende a um departamento/área).

**Item 58 – Gabarito: ANULADO (X)**
"Um sistema de BI apresenta quatro componentes principais: um DW (data warehouse), análise de negócios, BPM (business process management) e uma interface do usuário."
Comentário: os quatro componentes em Turban são DW, business analytics, **BPM = business performance management** e interface do usuário. O item escreveu "business process management", o que, em tese, o tornaria errado (troca do significado da sigla), mas a sigla BPM é ambígua na área, o que é um motivo plausível para a anulação. O motivo oficial não consta no material que tenho; trate como ponto de atenção e memorize: em BI, BPM = performance.

**Item 59 – Gabarito: ERRADO**
"A mineração de processos é um ramo da mineração de dados que utiliza inteligência de negócios para prever tendências, ajudando tomadores de decisão a estudarem o impacto de suas decisões no futuro da organização."
Comentário: a descrição corresponde a análise preditiva/simulação. **Process mining** analisa logs de eventos para descobrir, verificar conformidade e melhorar processos reais. Versão certa: "A mineração de processos usa logs de eventos para descobrir, monitorar e melhorar processos".

**Item 60 – Gabarito: ERRADO**
"Soluções de sistemas de suporte à decisão baseados em modelos de previsão auxiliam a determinar as consequências ao se alterar alguma decisão."
Comentário: ponto de atenção. A linha provável da banca: quem avalia consequências de alterar uma decisão/parâmetro é o SAD baseado em modelos de **simulação / what-if** (ou de otimização), não de **previsão**; previsão apenas projeta valores futuros. O texto original provavelmente falava em "modelos de simulação" e foi trocado. Versão certa: "Soluções de SAD baseados em modelos de simulação auxiliam a determinar as consequências ao se alterar alguma decisão".

**Item 61 – Gabarito: ERRADO**
"Um sistema de apoio à decisão tem como características a manipulação de limitado volume de dados, o processamento de dados de fontes diferentes e orientação textual e gráfica."
Comentário: o SAD manipula **grande volume** de dados, não "limitado". As outras características estão corretas.

**Item 62 – Gabarito: CERTO**
"Sistemas de apoio à decisão complementam os recursos intelectuais dos indivíduos com as capacidades do computador para melhorar a qualidade das decisões."
Comentário: definição clássica (Keen/Scott Morton/Turban): o SAD apoia, não substitui, o decisor.

**Item 67 – Gabarito: ERRADO**
"Os dashboards oferecem exibições textuais de informações ad hoc e exibidas em múltiplas mensagens."
Comentário: dashboards oferecem exibições **visuais** de informações **consolidadas**, em **uma única tela**. "Textuais", "ad hoc" e "múltiplas mensagens" estão errados.

**Item 68 – Gabarito: ERRADO**
"Um dashboard bem projetado possui como característica a exigência de numerosa codificação customizada para ser implementado, utilizado e mantido."
Comentário: o bom dashboard exige **mínima** codificação customizada. Inverteu a característica.

**Item 69 – Gabarito: CERTO**
"A característica mais distintiva de um dashboard são suas três camadas de informação: monitoramento, análise e gerenciamento."
Comentário: modelo de Eckerson/Turban.

**Item 70 – Gabarito: CERTO**
"A camada de informação 'análise' de um dashboard faz uso de dados dimensionais resumidos para analisar a causa-raiz dos problemas."
Comentário: camada de análise = dados dimensionais resumidos, drill-down, causa-raiz. Gerenciamento é que usa dados detalhados.

## Pegadinhas do Cebraspe neste tema

- Trocar o **tipo de análise** (descritiva x diagnóstica x preditiva x prescritiva) mantendo a definição de outro.
- Trocar qualificadores: "limitado" por "grande volume", "mínima" por "numerosa", "visual" por "textual".
- Siglas ambíguas (BPM = performance ou process).
- Atribuir a uma técnica (process mining) a definição de outra (análise preditiva).
- Frases "bonitas" com um erro no meio (item 51).
- Texto de Turban/Eckerson é quase literal: decore as definições do livro.

## Para ir além

- KPI, balanced scorecard, mapas estratégicos.
- OLAP: drill-down, roll-up, slice, dice, pivot.
- Self-service BI, ferramentas (Power BI, Tableau, Qlik, Metabase, Superset).
- Boas práticas de visualização (escolha de gráfico, razão dados-tinta, cores).
- Machine learning supervisionado x não supervisionado; tipos de tarefas de data mining; CRISP-DM.
- Os três níveis de decisão (estratégico, tático, operacional) e estruturação de problemas.
