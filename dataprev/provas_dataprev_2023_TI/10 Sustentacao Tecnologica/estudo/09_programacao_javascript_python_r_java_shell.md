# 09 – Programação: JavaScript, Python, R, Java e Shell Script (itens com código)

Itens: 80, 88, 89, 116, 117 (5 itens)

## O que estudar
- JavaScript: `const` x `let` x `var`; reatribuição de constante; `if/else`; `++`
- Python: `str.join`, listas, `print`
- R: pacote `jsonlite`, `fromJSON()`, diretório de trabalho
- Java: ordem de construção de objetos, construtores encadeados (`this(...)`), classes abstratas, polimorfismo dentro do construtor
- Shell: `sed -i 's/a/b/g'`

## Teoria

### JavaScript: const
`const` cria uma **ligação imutável**: não se pode **reatribuir** o identificador (nem `=`, nem `++`, nem `+=`). Tentar fazê-lo gera `TypeError: Assignment to constant variable.` em **tempo de execução**, no ponto da tentativa. (O conteúdo de objetos/arrays declarados com const pode mudar; só a referência é fixa.)
```js
const a = 0;
a++;            // TypeError
const o = {x:1};
o.x = 2;        // OK
```
Para variável que muda, usar `let`.

### Python: join
`separador.join(iterável_de_strings)` concatena os elementos usando o separador. Com `''` concatena sem nada entre eles. `"Olá, "` + `"mundo!"` -> `Olá, mundo!`. (Em Python, "array" costuma ser `list`.)
```python
strings = ["Olá, ", "mundo!"]
print(''.join(strings))      # Olá, mundo!
s = ''.join(strings)
print(s)                     # Olá, mundo!
```
Atenção a aspas "curvas" (“ ”) copiadas de documentos: dariam SyntaxError em código real, mas a banca ignora isso na impressão do enunciado.

### R: jsonlite
`library(jsonlite)`; `fromJSON(txt)` aceita string JSON, **URL** ou **caminho de arquivo**, e converte para listas/data.frames. O caminho é relativo ao **diretório de trabalho** (`getwd()`), que **não é necessariamente** a pasta do script (depende de como o R foi iniciado/`setwd()`).
```r
library(jsonlite)
dados <- fromJSON("dataprev.json")
```
Formas de ler: `fromJSON("arquivo.json")` ou `read_json("arquivo.json")`. Escrever `file <- "..."` dentro da chamada faz uma **atribuição** à variável `file` no escopo atual (em vez de argumento nomeado `file = ...`), o que é prática ruim e confusa.

### Java: construtores, abstract e polimorfismo
Regras de ordem para `new SubA()`:
1. O construtor de `SubA` (implícito) chama primeiro o construtor da superclasse `FuncaoA()`.
2. `FuncaoA()` chama `this(null)` -> `FuncaoA(SubA s)`.
3. `FuncaoA(SubA s)` chama `this.init()`. Como `init()` é abstrato e **sobrescrito** em `SubA`, o despacho é **dinâmico**: executa `SubA.init()` (imprime "SubA"), mesmo com o objeto ainda em construção.
4. Retorna a `FuncaoA()`, que imprime "FuncaoA".
Saída: `SubAFuncaoA`. (Chamar método sobrescrevível em construtor é antipadrão: a subclasse pode usar atributos ainda não inicializados.)

### Shell: sed
```bash
sed -i 's/FORA/CIMA/g' texto.txt
```
`-i` edita **no lugar**; `s/padrão/substituição/flags`; `g` troca **todas** as ocorrências em cada linha (sem `g`, só a primeira por linha). O caractere logo após o `s` é o delimitador, e pode ser trocado (`s|a|b|g`, `s#a#b#g`) para evitar escapar barras em caminhos. Cuidado: a barra invertida `\` como delimitador não é portável nem recomendável (é usada para escape).

## Itens da prova comentados

**Item 80 – Gabarito: E**
"Caso o código a seguir seja executado, o console.log() mostrará que a variável inicio tem valor igual a 1." (código: `const inicio = 0; const fim = 10; if (inicio >= fim) { inicio = fim; } else { inicio++; } console.log(inicio);`)
Errado: `0 >= 10` é falso, executa o `else`, `inicio++` tenta alterar uma `const` -> `TypeError`; o programa é interrompido e o `console.log` não chega a imprimir 1. Se `inicio` fosse `let`, imprimiria 1.

**Item 88 – Gabarito: C**
"A execução do código Python seguinte irá imprimir em tela, duas vezes, a concatenação das strings do array lista." (código: `strings = ["Olá, ", "mundo!"]`, `print(''.join(strings))`, `concatena = ''.join(strings)`, `print(concatena)`)
Correto: dois `print`, ambos imprimem `Olá, mundo!`. O fato de o enunciado chamar a lista de "array lista" não invalida (a variável se chama `strings`; a banca foi tolerante).

**Item 89 – Gabarito: E**
"O código a seguir, escrito em R, é capaz de realizar a leitura do arquivo dataprev.json localizado no mesmo diretório que o arquivo que contém o código e converte esse arquivo JSON em um objeto R através da função fromJSON()." (código: `library(jsonlite)`, `json <- fromJSON(file <- "dataprev.json")`)
Gabarito oficial E. Ponto de atenção: `fromJSON` aceita caminho de arquivo e o código, na prática, funcionaria se o diretório de trabalho tivesse o arquivo. A linha provável da banca: o R lê o caminho a partir do **diretório de trabalho**, não necessariamente da pasta do script; e/ou a sintaxe `file <- "..."` dentro da chamada (atribuição, não argumento nomeado `file =`). Eu não consigo afirmar qual das duas foi o motivo. Estude a leitura correta: `fromJSON("dataprev.json")` com `getwd()` conferido.

**Item 116 – Gabarito: E**
"O resultado da execução do código a seguir, escrito em Java, será SubA." (classes `FuncaoA` abstrata e `SubA`)
Errado: a saída é `SubAFuncaoA`. `new SubA()` -> `FuncaoA()` -> `this(null)` -> `FuncaoA(SubA)` -> `init()` (SubA imprime "SubA") -> volta e imprime "FuncaoA".

**Item 117 – Gabarito: C**
"A execução da linha de código apresentada a seguir, em Shell Script, resultará na troca de todas as ocorrências do verbete FORA pelo verbete CIMA no arquivo texto.txt." (`sed -i 's\FORA\CIMA\g' texto.txt`)
Correto pelo oficial: `-i` altera o arquivo, `s` substitui, `g` troca todas as ocorrências. Ponto de atenção: o delimitador usado no enunciado é a barra invertida (o usual é `/`); a banca tratou o delimitador como irrelevante e focou nos conceitos de `-i`, `s`, `g`. Na prática, prefira `/`, `|` ou `#`.

## Pegadinhas do Cebraspe neste tema
- Código que "parece" funcionar mas tem um erro de execução sutil (reatribuir `const`).
- Saída parcial: afirmar que imprime só um trecho quando imprime vários (Java).
- Conhecer ordem de inicialização de Java (superclasse antes da subclasse) e dispatch dinâmico.
- Em código de R/Python/shell, ler o código **linha a linha** antes de olhar o enunciado.

## Para ir além
- JavaScript: `let/var`, hoisting, escopo, `==` x `===`, arrow functions, Promises/async-await, closures, arrays (map/filter/reduce).
- Python: list comprehension, dicionários, tipos mutáveis x imutáveis, exceções, pandas.
- R: data.frame, `read.csv`, `apply`, ggplot2, `getwd()/setwd()`.
- Java: herança x interface, `static`, `final`, ordem de inicializadores, exceções, collections, streams.
- Shell: `grep`, `awk`, `cut`, pipes, redirecionamentos, `$?`, `if`/`for`, `chmod +x`, `xargs`, `find`.
