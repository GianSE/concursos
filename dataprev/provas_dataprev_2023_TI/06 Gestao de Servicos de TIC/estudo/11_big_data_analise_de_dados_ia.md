# 11 - Big Data, análise de dados e aprendizado de máquina

Itens desta prova: **108, 109, 110** (3 itens).

## O que estudar
- Big Data: os Vs (volume, velocidade, variedade, veracidade, valor), arquitetura distribuída (Hadoop, Spark).
- Estatística descritiva: mediana, quartis, outliers, box plot.
- Aprendizado de máquina: supervisionado, não supervisionado, por reforço.

## Teoria

### Big Data e arquitetura distribuída
Volumes e velocidades que superam a capacidade de uma única máquina exigem **processamento paralelo e distribuído** em **clusters**: o dado é particionado entre nós, e o processamento ocorre onde o dado está. Exemplos: Hadoop (HDFS + MapReduce), Apache Spark, bancos NoSQL distribuídos. Escalabilidade horizontal e tolerância a falhas por replicação.

### Box plot (diagrama de caixa)
Resume a distribuição de uma variável numérica:
- **Mediana** (linha dentro da caixa), **Q1** e **Q3** (bordas da caixa), **IQR = Q3 - Q1**.
- **Bigodes** vão até o mínimo/máximo "não atípicos" (comumente até 1,5 x IQR além dos quartis).
- Pontos fora dos bigodes: **outliers**.

```
Limite inferior = Q1 - 1,5 x IQR
Limite superior = Q3 + 1,5 x IQR
```

### Aprendizado de máquina
| Tipo | Dados de treino | Objetivo | Exemplos |
|---|---|---|---|
| **Supervisionado** | **Rotulados** (classificados manualmente) | Aprender a prever o rótulo (classificação) ou valor (regressão) para novos dados | Spam x não spam, previsão de preço |
| **Não supervisionado** | **Sem rótulos** | Descobrir estrutura (agrupamentos, associações, redução de dimensionalidade) | K-means, PCA, regras de associação |
| Por reforço | Interação com ambiente e recompensas | Aprender política de ação | Jogos, robótica |

## Itens da prova comentados

**Item 108 - Gabarito: CERTO (C)**
Enunciado: Nas aplicações Big Data, a arquitetura paralela e distribuída (Cluster) é o meio para a criação de soluções capazes de analisar grandes bases de dados, processar seus pesados cálculos e disponibilizar serviços especializados para os mais diversos cenários.
Comentário: C. Descreve o papel de clusters em Big Data.

**Item 109 - Gabarito: CERTO (C)**
Enunciado: Um gráfico muito útil para a etapa de análise de dados é o box plot, que ajuda a identificar a distribuição real ou padrão dos valores dos dados, permite visualizar mediana, quartis, valores mínimos e máximos, além de identificar possíveis outliers.
Comentário: C. É exatamente a função do box plot.

**Item 110 - Gabarito: ERRADO (E)**
Enunciado: Um sistema de aprendizado não supervisionado, dotado de um conjunto de dados de treinamento que foram classificados manualmente, tenta aprender, a partir desses dados de treinamento, uma forma de classificá-los, bem como de classificar novos dados, ainda não observados.
Comentário: dados classificados manualmente (rotulados) caracterizam o aprendizado **supervisionado**. Versão certa: "Um sistema de aprendizado **supervisionado**, dotado de...".

## Pegadinhas do Cebraspe neste tema
- Trocar supervisionado por não supervisionado, mantendo o resto da definição correta.
- Descrições de ferramentas (box plot, histograma, dispersão) quase sempre certas quando fiéis ao uso real.

## Para ir além
- Métricas de classificação: acurácia, precisão, recall, F1, matriz de confusão; overfitting e underfitting; validação cruzada.
- Algoritmos: regressão linear/logística, árvores de decisão, random forest, k-NN, redes neurais.
- Histograma, dispersão, correlação; média x mediana x moda; desvio-padrão.
- Ecossistema Big Data: Hadoop, Spark, Kafka, data lake, lakehouse; processamento batch x streaming.
- IA generativa e ética/viés em IA; LGPD e dados usados para treinamento.
