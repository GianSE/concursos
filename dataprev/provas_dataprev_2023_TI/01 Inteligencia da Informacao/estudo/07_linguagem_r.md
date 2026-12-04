# 07 – Linguagem R: básico, matrizes, dplyr, Leaflet e R Markdown (itens 100 a 108)

## O que estudar
- Sintaxe: atribuição (`<-`, `=`), `print`, comentários `#`, laços `while`/`for` com `{}`.
- Vetores, `matrix()`, operador `*` (elemento a elemento) x `%*%` (matricial), `det`, `dim`.
- `data.frame`, `dim`, `nrow/ncol`, `NA`.
- dplyr: `select`, `filter`, `mutate`, `arrange`, `group_by`, `summarise`, pipe `%>%`.
- Leaflet (mapas), R Markdown (.Rmd).

## Teoria

### Básico
```r
x <- 10          # atribuição idiomática
y = 12           # também funciona
z <- x + y
print(z)         # [1] 22
# isto é um comentário (comentário de linha única só com #)
i <- 1; n <- 5
while (i <= n) { i <- i + 1 }   # R usa chaves, não dois-pontos nem indentação
print(i)         # [1] 6
```
- A saída de `print` em R vem com o índice: `[1] 22`.
- R **não** usa `//` para comentário (isso é C/Java/JS); só `#`.
- A sintaxe `while i <= n:` com dois-pontos e indentação é **Python**, e dá erro de sintaxe em R.

### Matrizes
```r
B <- matrix(1:4, ncol = 2)   # preenche por COLUNA: [1 3; 2 4]
det(B)                       # 1*4 - 3*2 = -2   -> [1] -2
A <- matrix(c(1,2,3,4,5,6), ncol=2, nrow=3)   # 3x2
C <- A * B2                  # elemento a elemento, exige mesmas dimensões -> 3x2
dim(C)                       # [1] 3 2
A %*% t(B2)                  # produto matricial (3x2 por 2x3 = 3x3)
```
Lembre: `matrix` preenche por coluna (`byrow=TRUE` muda). `dim` retorna linhas e colunas, nessa ordem.

### data.frame e dplyr
```r
library(dplyr)
lista <- data.frame(id=c(10,11,12,13),
                    nome=c('pedro','mauro','maria','joana'),
                    sexo=c('M','M','F','F'),
                    uf=c('PA','RJ','AL',NA),
                    row.names=c('r1','r2','r3','r4'))
dim(lista)                      # [1] 4 4   (4 linhas, 4 colunas; row.names não é coluna)
lista %>% select(c(1,3))        # colunas 1 e 3 = id e sexo (não id e nome!)
lista %>% select(id, nome)      # id e nome
```
- `x %>% f(y)` equivale a `f(x, y)` (pipe do magrittr/dplyr; no R base atual há `|>`).
- `select` escolhe colunas (por posição ou nome); `filter` escolhe linhas; `mutate` cria colunas.
- Atenção: funções do dplyr podem não preservar os `row.names` do data.frame – não confie neles na saída.

### Leaflet
Biblioteca R (binding da biblioteca JavaScript Leaflet) para **mapas interativos**: `leaflet() %>% addTiles() %>% addMarkers(lng=..., lat=...)`. Nada a ver com hierarquia de classes/herança. (Diagramas de classes/herança seriam UML.)

### R Markdown
Documentos dinâmicos que juntam **texto em Markdown + chunks de código R** (e resultados/gráficos), em arquivos `.Rmd`, renderizados via knitr/pandoc para HTML, PDF, Word, slides. Sucessor: Quarto (.qmd).

## Itens da prova comentados

**Item 100** – Leafleat (Leaflet) é uma biblioteca R para criar e manipular uma hierarquia de classes, mostrando relacionamentos entre classes de POO.
Gabarito: **E**. Leaflet cria mapas interativos.

**Item 101** – `lista %>% select(c(1,3))` produz colunas id e nome (com r1..r4).
Gabarito: **E**. As colunas 1 e 3 são `id` e `sexo`. Para obter id e nome: `select(c(1,2))`.

**Item 102** – `dim(lista)` resulta em `[1] 4 4`.
Gabarito: **C**. 4 linhas e 4 colunas (id, nome, sexo, uf; os nomes de linha não contam).

**Item 103** – O código `x <- 10; y = 12; z = x+y; print(z)` resultará em 2.
Gabarito: **E**. Resultado `[1] 22`.

**Item 104** – `B <- matrix(1:4, ncol=2); det(B)` resultará `[1] -2`.
Gabarito: **C**. B = [[1,3],[2,4]]; det = 4 − 6 = −2.

**Item 105** – Código com `while i <= n:` e `print(i)` resultará em 6.
Gabarito: **E**. O código está em sintaxe de Python (dois-pontos, sem chaves), logo em R gera **erro de sintaxe** e não imprime 6. (Mesmo se fosse Python, o valor 6 sairia; a banca considerou o item errado por não ser R válido.) Ponto de atenção: o valor 6 estaria "certo" na lógica do laço; o erro está na linguagem.

**Item 106** – Para comentar em R é necessário acrescentar `//`.
Gabarito: **E**. O comentário em R usa `#`.

**Item 107** – `A*B` com matrizes 3x2 e `dim(C)` mostra `[1] 2 2`.
Gabarito: **E**. `*` é elemento a elemento, mantém 3x2: `[1] 3 2`.

**Item 108** – R Markdown junta Markdown com código R; em .rmd é possível adicionar textos, códigos e resultados.
Gabarito: **C**.

## Pegadinhas do Cebraspe neste tema
- Sintaxe de outra linguagem (Python/Java) disfarçada de R.
- Saída numérica errada por conta simples (22 x 2; 3x2 x 2x2).
- Posição de colunas em `select(c(1,3))` (conte do 1).
- Descrição inventada para biblioteca real (Leaflet = mapas).
- `*` x `%*%` em matrizes.

## Para ir além
- Tidyverse completo: `ggplot2`, `tidyr` (`pivot_longer`), `readr`, `stringr`, `purrr`, `group_by + summarise`, `inner_join`.
- `apply/sapply/lapply`, `factor`, `list`, funções, `if/else`, `for`.
- Shiny (apps web em R), flexdashboard, Quarto.
- `lm()`, `glm()`, `summary()`, `t.test()`, `cor()`.
