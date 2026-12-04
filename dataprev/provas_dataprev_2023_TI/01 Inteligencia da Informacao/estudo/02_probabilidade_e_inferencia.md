# 02 – Probabilidade e Inferência Estatística (itens 61 a 70)

## O que estudar
- Distribuição conjunta, marginais e condicional discretas.
- Esperança, variância e covariância (discretas).
- Distribuição exponencial: função de sobrevivência, falta de memória, média e variância.
- Variável contínua: P(V = x) = 0.
- Bernoulli: variância, estimador de máxima verossimilhança (EMV).
- Teste de hipótese e intervalo de confiança: relação confiança x amplitude.

## Teoria

### 1. Distribuição conjunta discreta
Tabela de P(X = x, Y = y). Linhas e colunas, cuidado com qual variável está onde.
- Marginal de X: some a coluna (sobre y). Marginal de Y: some a linha.
- Condicional: P(Y=y | X=x) = P(X=x, Y=y) / P(X=x).
- Esperança: E[X] = Σ x·P(X=x). Variância: Var(X) = E[X²] − (E[X])².
- Covariância: Cov(X,Y) = E[XY] − E[X]E[Y]. Independência implica Cov = 0; o inverso **não** vale.

Tabela da prova (colunas X = 0,1,2; linhas Y = 0,1,2):

| | X=0 | X=1 | X=2 | P(Y=y) |
|---|---|---|---|---|
| Y=0 | 0,0 | 0,0 | 0,1 | 0,1 |
| Y=1 | 0,1 | 0,5 | 0,1 | 0,7 |
| Y=2 | 0,1 | 0,0 | 0,1 | 0,2 |
| P(X=x) | 0,2 | 0,5 | 0,3 | 1,0 |

Cálculos:
- E[X] = 0·0,2 + 1·0,5 + 2·0,3 = 1,1. E[Y] = 0·0,1 + 1·0,7 + 2·0,2 = 1,1.
- E[X²] = 0,5 + 4·0,3 = 1,7 → Var(X) = 1,7 − 1,21 = 0,49.
- E[Y²] = 0,7 + 4·0,2 = 1,5 → Var(Y) = 1,5 − 1,21 = 0,29.
- E[XY] = (1·1)(0,5) + (2·1)(0,1) + (1·2)(0,0) + (2·2)(0,1) = 0,5 + 0,2 + 0 + 0,4 = 1,1 → Cov = 1,1 − 1,21 = **−0,11**.
- P(Y=1 | X=0) = 0,1/0,2 = 1/2.

### 2. Exponencial (parâmetro 1)
P(V > v) = e^(−v) para v ≥ 0 (função de sobrevivência); F(v) = 1 − e^(−v); densidade f(v) = e^(−v).
- Para exponencial de taxa λ: E = 1/λ, Var = 1/λ². Com λ = 1: E = Var = 1.
- **Falta de memória**: P(V > s + t | V > s) = P(V > t). Portanto P(V > 4 | V > 2) = e^(−2).
- Contínua: P(V = x) = 0 para qualquer ponto; só intervalos têm probabilidade positiva. Note que exp(0) = 1 seria a densidade em 0 (f(0) = 1), que **não é** probabilidade.
- Condicionamento "óbvio": P(V > 1 | V > 2) = P(V>1 e V>2)/P(V>2) = P(V>2)/P(V>2) = 1 (quem passou de 2 já passou de 1).

### 3. Bernoulli e máxima verossimilhança
P(X = x) = π^x (1−π)^(1−x), x ∈ {0,1}. E[X] = π, Var(X) = π(1−π).
- Amostra x₁…xₙ: L(π) = π^(Σx) (1−π)^(n−Σx). Log-verossimilhança: ℓ = Σx·ln π + (n−Σx)·ln(1−π). Derivando e igualando a 0: **π̂ = Σx/n = x̄** (proporção amostral).
- Amostra 0,0,0,1: π̂ = 1/4 = 0,25.
- Sob H₀: π = 0,5 → Var = 0,5·0,5 = **0,25** (variância populacional, não da média amostral; esta seria 0,25/n).

### 4. Intervalo de confiança e teste
- IC (aproximação normal) para π: π̂ ± z·√(π̂(1−π̂)/n). z(95%) ≈ 1,96; z(99%) ≈ 2,576.
- Quanto **maior a confiança**, **maior** o z e **maior** a amplitude. Logo o IC de 99% é mais largo que o de 95% (com mesma amostra). Para estreitar mantendo a confiança: aumentar n.
- Teste bicaudal H₀: π = 0,5 vs H₁: π ≠ 0,5: rejeita-se H₀ se a estatística está nas duas caudas. Com n = 4 a aproximação normal é ruim (na prática, usa-se teste exato binomial).

| Se aumenta... | Amplitude do IC |
|---|---|
| nível de confiança | aumenta |
| tamanho da amostra n | diminui |
| variabilidade (σ) | aumenta |

## Itens da prova comentados

**Item 61** – P(Y=1 | X=0) = 1/7.
Gabarito: **E**. P(X=0) = 0,0 + 0,1 + 0,1 = 0,2; P(Y=1, X=0) = 0,1; razão = 1/2. Versão certa: "= 1/2".

**Item 62** – A covariância entre X e Y é positiva.
Gabarito: **E**. Cov = 1,1 − 1,1·1,1 = −0,11 < 0.

**Item 63** – A variância de X é maior do que a de Y.
Gabarito: **C**. Var(X) = 0,49 > Var(Y) = 0,29.

**Item 64** – X e Y possuem a mesma esperança.
Gabarito: **C**. Ambas 1,1.

**Item 65** – P(V > 1 | V > 2) = 1.
Gabarito: **C**. O evento {V>2} está contido em {V>1}; probabilidade condicional 1.

**Item 66** – Esperança e variância de V são iguais a 1.
Gabarito: **C**. V ~ Exponencial(1): E = 1, Var = 1. (Integral de P(V>v) de 0 a ∞ dá a esperança = 1.)

**Item 67** – P(V = 0) = exp(0).
Gabarito: **E**. Variável contínua: P(V = 0) = 0. exp(0) = 1 seria P(V > 0), não P(V = 0).

**Item 68** – A estimativa de máxima verossimilhança de π é 0,75.
Gabarito: **E**. π̂ = 1/4 = 0,25 (um "1" em quatro observações). 0,75 seria a proporção de zeros (1 − π̂).

**Item 69** – Sob H₀, a variância populacional é 0,25.
Gabarito: **C**. π(1−π) = 0,25.

**Item 70** – Mantidos os dados, o IC simétrico de 95% tem amplitude superior à do IC de 99%.
Gabarito: **E**. É o contrário: 99% é mais amplo. Versão certa: "...amplitude inferior àquela do IC de 99%".

## Pegadinhas do Cebraspe neste tema
- Trocar linhas/colunas da tabela conjunta (a prova põe X nas colunas, Y nas linhas).
- Confundir P(Y=1|X=0) com P(X=0|Y=1) ou esquecer de dividir pela marginal.
- "P(V = valor)" em variável contínua é sempre 0.
- Trocar π̂ por 1 − π̂.
- Variância populacional x variância da média amostral x variância amostral (n−1).
- Confiança maior = intervalo maior (não menor). Item tenta inverter.

## Para ir além
- Binomial, Poisson, Normal e TCL; distribuição t de Student e qui-quadrado.
- Erro tipo I/II, p-valor, poder do teste, teste exato binomial.
- Viés, consistência e eficiência de estimadores; EMV de média/variância de normal.
- Correlação de Pearson (Cov/(σXσY)); independência x correlação.
- Lei da probabilidade total e Teorema de Bayes.
- Informação de Fisher e Cramér-Rao (nível avançado).
