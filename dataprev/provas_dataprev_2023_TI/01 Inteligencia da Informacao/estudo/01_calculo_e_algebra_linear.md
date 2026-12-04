# 01 – Cálculo e Álgebra Linear (itens 51 a 60)

## O que estudar
- Integral imprópria e integração por partes; função gama.
- Derivadas de primeira e segunda ordem; regra do produto e da cadeia.
- Composição de funções (g(ln x)).
- Limites no infinito (exponencial "vence" polinômio).
- Mínimos de funções quadráticas (soma de quadrados) e média aritmética.
- Produto escalar (interno) x produto vetorial.
- Matriz inversa 2x2, autovalores/autovetores, transposta e matriz simétrica.

## Teoria

### 1. A função g(x) = x·e^(-x)
- Derivada (regra do produto): g'(x) = e^(-x) − x·e^(-x) = (1 − x)·e^(-x).
- Segunda derivada: g''(x) = −e^(-x) − (1 − x)e^(-x) = (x − 2)·e^(-x).
  - Como e^(-x) > 0 sempre, o sinal de g'' é o sinal de (x − 2): negativa para x < 2, **positiva** para x > 2. Ponto de inflexão em x = 2.
- g(0) = 0; g'(0) = 1.
- Máximo em x = 1 (g' = 0), valor 1/e.
- Limite: lim x→+∞ x·e^(-x) = lim x/e^x = 0 (L'Hôpital: 1/e^x → 0). Regra de bolso: a exponencial cresce mais rápido que qualquer polinômio.
- Integral imprópria: ∫₀^∞ x e^(-x) dx. Por partes (u = x, dv = e^(-x)dx):
  `∫ x e^(-x) dx = −x e^(-x) − e^(-x)`; avaliando de 0 a ∞: (0) − (−1) = **1**.
  É Γ(2) = 1! = 1. Em geral ∫₀^∞ x^(n) e^(-x) dx = n!. Também é a esperança de uma exponencial(1).

### 2. Composição
g(ln x) = (ln x)·e^(-ln x) = (ln x)·(1/x) = **ln x / x**. Lembre: e^(ln x) = x e e^(-ln x) = 1/x (para x > 0).

### 3. Soma de quadrados S(x) = Σ (aᵢ − x)²
- S'(x) = −2 Σ(aᵢ − x) = 0 → Σaᵢ = n·x → x = média aritmética b.
- S''(x) = 2n > 0 → função convexa (parábola voltada para cima), logo o ponto crítico é **mínimo global**.
- É a base do método dos mínimos quadrados e do fato de a média minimizar o erro quadrático (a mediana minimiza o erro absoluto).
- Forma vetorial: com a = (a₁…aₙ)ᵀ e uₓ = x·(1…1)ᵀ, S(x) = (a − uₓ)ᵀ(a − uₓ) = ‖a − uₓ‖². Isso é um **produto escalar (interno)** do vetor diferença com ele mesmo, e resulta em um número.

| Produto | Entrada | Resultado | Onde existe |
|---|---|---|---|
| Escalar (interno, "dot") | dois vetores de mesma dimensão | número | qualquer dimensão n |
| Vetorial (cruzado, "cross") | dois vetores | **vetor** perpendicular aos dois | só em ℝ³ (e ℝ⁷) |

### 4. Matrizes 2x2
Para A = [[a, b],[c, d]]:
- det(A) = ad − bc; A⁻¹ = (1/det)·[[d, −b],[−c, a]] (se det ≠ 0).
- Autovalores: raízes de det(A − λI) = 0.
- Transposta Aᵀ troca linhas por colunas; A é **simétrica** se Aᵀ = A.

Para A = [[0,2],[2,0]]:
- det = 0·0 − 2·2 = −4; A⁻¹ = (1/−4)·[[0,−2],[−2,0]] = [[0, 0,5],[0,5, 0]] (anti-diagonal, não diagonal!).
- Autovalores: det([[−λ,2],[2,−λ]]) = λ² − 4 = 0 → λ = ±2. (Confira: traço = 0 = soma dos autovalores; det = −4 = produto.)
- Simétrica: Aᵀ = A.
- Conferência da inversa: A·A⁻¹ deve dar I. Com A⁻¹ correta: [[0,2],[2,0]]·[[0,0,5],[0,5,0]] = [[1,0],[0,1]].

## Itens da prova comentados

**Item 51** – ∫₀^{+∞} g(x) dx > 2.
Gabarito: **E**. A integral vale 1 (por partes, ou Γ(2) = 1). 1 > 2 é falso. Versão certa: "∫ g(x)dx = 1" ou "< 2".

**Item 52** – Para x > 0, g(ln x) = ln x − x.
Gabarito: **E**. g(ln x) = ln x · e^(−ln x) = ln x / x. Versão certa: "g(ln x) = (ln x)/x".

**Item 53** – lim x→+∞ g(x) = 0.
Gabarito: **C**. x·e^(−x) = x/e^x → 0 (a exponencial domina).

**Item 54** – dg/dx em x=0 é g(0) + 1.
Gabarito: **C**. g'(0) = (1−0)e^0 = 1 e g(0) = 0, então g(0)+1 = 1. Igualdade verdadeira.

**Item 55** – Para todo x ∈ ℝ, d²g/dx² < 0.
Gabarito: **E**. g''(x) = (x−2)e^(−x), positiva para x > 2 (e nula em x=2). Versão certa: "g'' < 0 para x < 2".

**Item 56** – O valor mínimo global de S(x) é S(b), com b = (1/n)Σaᵢ.
Gabarito: **C**. Derivada nula na média e S'' = 2n > 0.

**Item 57** – S(x) pode ser escrita como produto vetorial (a − uₓ) × (a − uₓ).
Gabarito: **E**. É produto escalar (interno), (a − uₓ)ᵀ(a − uₓ). Produto vetorial de um vetor com ele mesmo é o vetor nulo (e nem existe para n genérico). Versão certa: "produto escalar".

**Item 58** – A⁻¹ = [[0,5, 0],[0, 0,5]] é a inversa de A = [[0,2],[2,0]].
Gabarito: **E**. A·(diag(0,5)) = [[0,1],[1,0]] ≠ I. A inversa correta é [[0, 0,5],[0,5, 0]].

**Item 59** – Autovalores de A são −2 e +2.
Gabarito: **C**. λ² − 4 = 0.

**Item 60** – Aᵀ = A.
Gabarito: **C**. A é simétrica.

## Pegadinhas do Cebraspe neste tema
- Trocar uma função/valor por outro "parecido" (ln x − x no lugar de ln x / x).
- Trocar **escalar por vetorial** (e vice-versa) – termo técnico errado torna o item errado.
- Inversa "quase certa": diagonal x anti-diagonal. Sempre confira A·A⁻¹ = I.
- "Para todo x" / "sempre": uma única região contraria o item.
- Itens de cálculo costumam ser curtos: faça a conta, não confie na intuição.

## Para ir além
- Integrais por substituição; integral gaussiana; função gama e beta.
- Série de Taylor, gradiente e descida do gradiente (base de redes neurais).
- Gradiente/Hessiana, convexidade, multiplicadores de Lagrange.
- Autovetores, diagonalização, decomposição SVD (ligada ao PCA, ver arquivo 04).
- Posto (rank), núcleo, sistemas lineares, normas de vetores.
