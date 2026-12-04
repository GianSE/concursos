# 05 – Aprendizado de Máquina e Redes Neurais (itens 82 a 90)

## O que estudar
- Classificação x regressão; SVM; agrupamento; aprendizado por reforço.
- Perceptron, MLP, redes feedforward x recorrentes, redes completamente conectadas.
- Aprendizado de pesos, backpropagation, descida do gradiente.
- CNNs e visão computacional.

## Teoria

### Classificação x regressão
| | Classificação | Regressão |
|---|---|---|
| Saída | categoria/classe (discreta) | valor numérico contínuo |
| Exemplo | spam/não spam | prever preço de imóvel |
| Algoritmos | árvores, k-NN, SVM, regressão logística, redes | regressão linear, SVR, árvores/redes de regressão |
| Métricas | acurácia, precisão, recall, F1, AUC | MSE, RMSE, MAE, R² |

Nome enganoso: **regressão logística** é classificação.

### SVM (Support Vector Machines)
Encontra o hiperplano de **margem máxima** entre classes; os vetores de suporte são os pontos mais próximos da fronteira. Com **kernels** (linear, polinomial, RBF) trata dados não linearmente separáveis. Serve para **classificação (SVC)** e **regressão (SVR)**, e até detecção de anomalias (One-Class).

### Aprendizado por reforço
Um **agente** interage com um **ambiente**, executa ações, recebe **recompensas/penalidades** e aprende uma política que maximiza a recompensa acumulada. Não há rótulos prontos nem "prever atributo alvo" como objetivo central (Q-learning, policy gradient, etc.).

### Redes neurais artificiais
- Neurônio: soma ponderada das entradas + viés, passada por função de ativação (sigmoide, tanh, ReLU, softmax).
- **MLP (Perceptron multicamadas)**: camada de entrada, ≥1 camada oculta, camada de saída; conexões **feedforward** (sinal vai só adiante). Treinada por backpropagation.
- **Completamente conectada (densa/fully connected)**: cada neurônio de uma camada liga-se a todos da seguinte. Isso descreve a **densidade** das conexões, não o sentido do fluxo. Uma rede pode ser totalmente conectada e ainda ter realimentação (redes recorrentes, Hopfield, Elman/Jordan).
- **Recorrentes (RNN, LSTM, GRU)**: saídas/estados alimentam a si próprias ou camadas anteriores; boas para sequências.
- **CNN**: camadas convolucionais + pooling; exploram estrutura espacial; padrão de fato em **visão computacional** (classificação de imagens, detecção de objetos).

### Aprendizado e backpropagation
- Pesos sinápticos são ajustados a partir dos dados (e continuam adaptáveis, p.ex. retreino/aprendizado online/fine-tuning), minimizando uma função de perda.
- **Backpropagation**: passa direta (forward) calcula saída e erro; passa reversa propaga o erro da saída para as camadas anteriores usando a regra da cadeia e calcula gradientes; o otimizador (SGD, Adam) atualiza os pesos para reduzir o erro (ex.: erro quadrático médio).

## Itens da prova comentados

**Item 82** – As técnicas de regressão utilizam um conjunto finito de hipóteses para, a partir dos atributos previsores, determinar a categoria de um objeto.
Gabarito: **E**. Determinar categoria é **classificação**. Regressão prevê valor numérico contínuo. Versão certa: "As técnicas de classificação ... determinam a categoria".

**Item 83** – Os SVM realizam apenas tarefas de regressão.
Gabarito: **E**. SVM faz principalmente classificação (e também regressão, SVR). "Apenas" e "regressão" tornam errado.

**Item 84** – Agrupamento é aprendizado não supervisionado em que o algoritmo identifica padrões sem feedback prévio.
Gabarito: **C**.

**Item 85** – O aprendizado por reforço tem por objetivo prever o resultado de um atributo alvo exclusivamente por meio de reforço no treinamento.
Gabarito: **E**. No reforço, o agente aprende por recompensas na interação com o ambiente para maximizar ganho acumulado (tomada de decisão sequencial), e não "prever atributo alvo"; o "exclusivamente" também pesa. Prever atributo alvo é supervisionado.

**Item 86** – As conexões entre camadas de uma MLP são de natureza feedforward.
Gabarito: **C**.

**Item 87** – Nas redes completamente conectadas, todos os neurônios de uma camada estão conectados aos da seguinte; no entanto, não é possível que saídas das camadas posteriores alimentem camadas anteriores.
Gabarito: **E**. A primeira parte é a definição, mas a segunda generaliza demais: totalmente conectada não impede realimentação (redes recorrentes). A restrição ao fluxo adiante vale para redes feedforward, não para todas as completamente conectadas. Ponto de atenção: em MLP densa comum a afirmação seria verdadeira; a banca puniu a generalização.

**Item 88** – Redes neurais têm capacidade de adaptar seus pesos sinápticos considerando mudanças de padrão dos dados de entrada.
Gabarito: **C**. Adaptabilidade (aprendizado) é característica central das redes.

**Item 89** – Backpropagation propaga o erro da camada de saída para as camadas intermediárias para que modifiquem seus pesos e minimizem o erro médio.
Gabarito: **C**.

**Item 90** – Apesar de as CNN serem redes profundas com várias camadas ocultas, elas são dispensadas nos algoritmos de reconhecimento de imagens.
Gabarito: **E**. Ao contrário: CNNs são a arquitetura de referência para reconhecimento de imagens.

## Pegadinhas do Cebraspe neste tema
- Classificação x regressão invertidas.
- Palavras absolutas: "apenas", "exclusivamente", "nunca/não é possível", "dispensadas".
- Misturar características: "completamente conectada" x "feedforward" x "recorrente".
- Reforço descrito como supervisionado.
- Itens com definição certa e "complemento" errado no final.

## Para ir além
- Overfitting/underfitting, validação cruzada, regularização (L1/L2, dropout), viés-variância.
- Árvores, Random Forest, gradient boosting (XGBoost), k-NN, Naive Bayes, regressão logística.
- Matriz de confusão, precisão/recall/F1, curva ROC/AUC, desbalanceamento de classes.
- Funções de ativação, vanishing gradient, LSTM/GRU, Transformers, autoencoders, GANs.
- Normalização/padronização, pipelines em scikit-learn.
