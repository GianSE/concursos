# 03 – Python: NumPy e Pandas (itens 71 a 75, 91, 92 e 93)

## O que estudar
- ndarray: criação, shape, dtype, operações elementwise, `np.dot`/`@`, broadcasting.
- Métodos estatísticos de array (mean, std, sum, min, max...).
- `numpy.poly1d` (polinômios) x `np.array`.
- Arrays estruturados (dtype com campos) e `shape`.
- Pandas: Series, DataFrame, `head`, `tail`, `describe`, `info`.
- Saída do `describe()` e como ela é calculada.

## Teoria

### NumPy
```python
import numpy as np
a = np.array([[1,2],[3,4]])      # ndarray 2D, shape (2,2)
a.shape, a.ndim, a.dtype
a.mean(), a.std(), a.sum(), a.min(), a.max(), a.var()   # resumo estatístico via métodos
a.mean(axis=0)                    # por coluna
np.median(a); np.percentile(a, 25)   # funções (nem tudo é método)
```
- **Operações elementwise**: `a*b`, `a+b` operam posição a posição.
- **Produto matricial**: `np.dot(a,b)` ou `a @ b`.
- **Broadcasting**: regras que permitem operar arrays de formas diferentes (compara-se os shapes da direita para a esquerda; dimensões iguais ou 1 são compatíveis).
```python
x = np.array([[1,2,3],[4,5,6]])  # (2,3)
x + np.array([10,20,30])          # (3,) é "esticado" para (2,3)
x * 2                              # escalar também
```
- `numpy.poly1d` cria **objeto polinomial** (ex.: `np.poly1d([1,2,3])` = x²+2x+3), com avaliação, derivação e raízes. Não é como se criam arrays multidimensionais (isso é `np.array`, `zeros`, `ones`, `reshape`...).
- **Array estruturado**: `np.array([(1,2),(3,4),(5,6)], dtype=[('x','i4'),('y','i4')])` cria array **1D** de 3 registros com campos x e y. `a.shape` = `(3,)`; `print(a)` mostra `[(1, 2) (3, 4) (5, 6)]`; acesso por campo: `a['x']` → `[1 3 5]`. Não vira matriz 3x2 e os nomes dos campos não são impressos como elementos.

### Pandas
- **Series**: vetor 1D rotulado (índice). **DataFrame**: tabela 2D, com linhas e colunas rotuladas; cada coluna é uma Series.
- `df.head(n)` / `df.tail(n)`: primeiras/últimas linhas (padrão 5). `df.describe()`: resumo estatístico; `df.info()`: tipos e nulos; `df.shape`.
- `describe()` em dados numéricos: `count, mean, std, min, 25%, 50%, 75%, max`. O `std` é amostral (ddof=1). Os quartis usam interpolação linear.

Exemplo do item 91: `pd.Series([10,78,23], index=["x","y","z"]).describe()`:
- count = 3 (não 4); mean = 111/3 = 37,0; std = √(((−27)²+41²+(−14)²)/2) = √1303 ≈ 36,10; min 10; 25% = 16,5; 50% = 23; 75% = 50,5; max 78.
- Repare que 25% = 16,5 e 75% = 50,5 **estão certos** para esses 3 valores, mas count, mean e std do enunciado não correspondem (parecem de um conjunto de 4 valores).

## Itens da prova comentados

**Item 71** – A classe numpy.poly1d() permite a criação de arrays multidimensionais.
Gabarito: **E**. `poly1d` representa polinômios de uma variável (uni-dimensional). Arrays multidimensionais: `np.array`, `np.zeros`, etc.

**Item 72** – Com os dados em um array numpy, métodos pré-definidos fornecem resumo estatístico.
Gabarito: **C**. `mean()`, `std()`, `min()`, `max()`, `sum()`, `var()` etc.

**Item 73** – O Pandas apresenta os dados em DataFrame, composto por linhas e colunas.
Gabarito: **C**.

**Item 74** – `describe()` retorna as linhas superiores e inferiores do DataFrame.
Gabarito: **E**. Isso é `head()` e `tail()`. `describe()` retorna estatísticas descritivas.

**Item 75** – NumPy permite operações entre arrays de dimensões diferentes por broadcasting.
Gabarito: **C**, desde que as formas sejam compatíveis.

**Item 91** – Código `pd.Series([10,78,23], index=["x","y","z"]); print(myvar.describe())` e a saída apresentada (count 4, mean 38 ...).
Gabarito: **E**. Há 3 elementos: count = 3,0; mean = 37,0; std ≈ 36,10. A saída mostrada não corresponde.

**Item 92** – O código com `c = np.dot(a,b)` e `d = a*b` (a = [[1,2],[3,4]], b = [[4,3],[2,1]]) resulta em valores diferentes para c e d.
Gabarito: **C**.
- c = produto matricial = [[8,5],[20,13]] (1·4+2·2 = 8; 1·3+2·1 = 5; 3·4+4·2 = 20; 3·3+4·1 = 13).
- d = elementwise = [[4,6],[6,4]].
São diferentes.

**Item 93** – Array estruturado com dtype `[('x','i4'),('y','i4')]` e a saída apresentada como matriz 3x2 com `['x','i4']` e shape (3, 2).
Gabarito: **E**. A saída real é `[(1, 2) (3, 4) (5, 6)]` e `(3,)`. O dtype não aparece como linhas de dados e o array é unidimensional.

## Pegadinhas do Cebraspe neste tema
- Confundir `describe()` com `head()/tail()`.
- `*` (elementwise) x `np.dot`/`@` (matricial) – clássico.
- Saída de código "inventada": confira count/mean com contas simples; na prova basta checar o `count` e a `mean`.
- Estrutura/shape: array estruturado é 1D.
- Nomes de classes/funções "sósias" (`poly1d`) com função atribuída errada.

## Para ir além
- Indexação booleana, `reshape`, `concatenate`, `axis`, `np.linalg` (inv, det, eig).
- Pandas: `groupby`, `merge/join`, `pivot_table`, `loc/iloc`, `isna/fillna/dropna`, `apply`, `read_csv`.
- Diferença entre `std` do NumPy (ddof=0) e do Pandas (ddof=1) – pegadinha clássica.
- `value_counts`, `corr`, `sort_values`.
