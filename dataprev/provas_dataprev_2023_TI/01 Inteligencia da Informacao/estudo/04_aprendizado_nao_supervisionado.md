# 04 – Aprendizado Não Supervisionado (itens 76 a 81)

## O que estudar
- Supervisionado x não supervisionado x por reforço.
- Redução de dimensionalidade: seleção de atributos x extração de atributos.
- PCA (componentes principais).
- Regras de associação (Apriori; suporte, confiança, lift).
- Agrupamento: k-means, k-medoids, hierárquico, DBSCAN.

## Teoria

### Visão geral
| Tipo | Dados | Objetivo | Exemplos |
|---|---|---|---|
| Supervisionado | com rótulo/alvo | prever alvo | classificação, regressão |
| Não supervisionado | sem rótulo | achar estrutura/padrões | clustering, associação, redução de dimensionalidade |
| Por reforço | interação com ambiente | maximizar recompensa acumulada | jogos, robótica |

### Redução de dimensionalidade
Diminui o número de atributos (colunas) que descrevem cada objeto. Combate a "maldição da dimensionalidade", reduz custo e ruído, facilita visualização.
- **Seleção de atributos (feature selection)**: escolhe um **subconjunto** dos atributos originais, descartando os irrelevantes ou redundantes (filtros por correlação, ganho de informação; wrappers; embedded como LASSO). Os atributos mantidos continuam sendo os originais.
- **Extração de atributos (feature extraction)**: **cria novos** atributos a partir dos originais (PCA, LDA, t-SNE, autoencoders, SVD). Há perda de informação (em geral, controlada); não se "preserva a integridade" dos dados originais.

### PCA
- Transformação linear ortogonal que projeta os dados em novos eixos (componentes principais) **não correlacionados** entre si, ordenados pela variância explicada.
- Calculado por autovetores/autovalores da matriz de covariância (ou SVD dos dados centralizados). Exige padronizar/centralizar.
- Sai: mesmo número de objetos, atributos novos, linearmente descorrelacionados; mantém-se os k primeiros para reduzir dimensão.
- É não supervisionado (não usa rótulo).

### Regras de associação
Descobrem **co-ocorrências** frequentes ("quem compra A também compra B"). Ex.: `{pão, manteiga} → {leite}`.
- Suporte(A→B) = P(A∪B). Confiança = P(B|A) = sup(A∪B)/sup(A). Lift = confiança / sup(B) (>1: associação positiva).
- Algoritmos: Apriori, FP-Growth, Eclat. Típico de análise de cesta de compras.

### k-means
1. Escolhe k e inicializa k centroides (aleatoriamente ou k-means++).
2. **Atribui** cada ponto ao centroide mais próximo (distância euclidiana).
3. **Recalcula** cada centroide como a **média** dos pontos do grupo.
4. Repete 2–3 até convergir (**refinamento iterativo**).
- O centroide é um ponto "virtual" (média) e geralmente **não** coincide com um objeto real.
- Se o centro tem de ser um **objeto real** (medóide): **k-medoids / PAM** – mais robusto a outliers.
- Sensível à inicialização e a outliers; supõe grupos esféricos de tamanho similar; k precisa ser definido (método do cotovelo, silhouette).

| Característica | k-means | k-medoids | DBSCAN | Hierárquico |
|---|---|---|---|---|
| Representante | média (centroide) | objeto real | densidade | dendrograma |
| Precisa de k | sim | sim | não | corte do dendrograma |
| Outliers | sensível | mais robusto | identifica como ruído | sensível (depende) |

## Itens da prova comentados

**Item 76** – A redução de dimensionalidade reduz a quantidade de atributos que descrevem um objeto, mantendo a integridade dos dados originais.
Gabarito oficial: **X (anulado)**. Motivo provável (não oficial): a redução de dimensionalidade normalmente envolve alguma perda de informação, então "mantendo a integridade dos dados originais" é discutível; dependendo da técnica (seleção mantém os atributos originais; extração os transforma) o enunciado pode ser lido de modos opostos. Estude o conceito: reduz atributos, geralmente com perda controlada.

**Item 77** – A regra de associação busca relações de co-ocorrência entre objetos de uma base.
Gabarito: **C**. É exatamente a ideia (cesta de compras).

**Item 78** – A compressão de atributos é técnica de redução de dimensionalidade na qual atributos irrelevantes ou redundantes são identificados e desconsiderados.
Gabarito: **E**. O que se descreve (descartar irrelevantes/redundantes) é **seleção de atributos**, não "compressão". Na versão certa: "A seleção de atributos é uma técnica de redução de dimensionalidade na qual atributos irrelevantes ou redundantes são identificados e desconsiderados." Ponto de atenção: a terminologia "compressão de atributos" não é padrão; a banca a tratou como técnica diferente (que transforma/combina atributos).

**Item 79** – O PCA converte objetos com atributos possivelmente correlacionados em objetos com atributos linearmente descorrelacionados.
Gabarito: **C**. Definição clássica (transformação ortogonal).

**Item 80** – O k-means seleciona objetos reais da base como centroide do grupo.
Gabarito: **E**. O centroide é a média dos pontos; objetos reais como centro é o k-medoids.

**Item 81** – O k-means agrupa dados e opera por "refinamento interativo".
Gabarito oficial: **X (anulado)**. Motivo provável (não oficial): o texto grafa "interativo" em vez de "iterativo", erro de redação que muda o sentido do termo técnico. O algoritmo em si é iterativo.

## Pegadinhas do Cebraspe neste tema
- Trocar técnica por outra: seleção x extração; k-means x k-medoids; classificação x agrupamento.
- "Mantendo a integridade/sem perda": cuidado com garantias absolutas.
- Termos técnicos com letras trocadas (iterativo/interativo) podem levar à anulação, mas não conte com isso.
- PCA = descorrelação (ortogonalidade), não independência estatística plena.

## Para ir além
- DBSCAN, clustering hierárquico (aglomerativo, ligações simples/completa/média), GMM/EM.
- Métricas de cluster: silhouette, índice de Davies-Bouldin, inércia (WCSS).
- t-SNE, UMAP, autoencoders, SVD e LSA.
- Detecção de anomalias (Isolation Forest, One-Class SVM).
- Scikit-learn: `KMeans`, `PCA`, `DBSCAN`; biblioteca `mlxtend` para Apriori.
