# 06 – Python: SciPy, Matplotlib, Seaborn, Streamlit e TensorFlow (itens 94 a 99)

## O que estudar
- `scipy.constants`, `scipy.optimize` (root, minimize, curve_fit).
- Matplotlib (`pyplot`) e Seaborn (funções de gráfico estatístico).
- Streamlit (dashboards/apps web em Python).
- TensorFlow: tensores, Keras, `tf.data`, pipelines (TFX).

## Teoria

### SciPy
Biblioteca científica sobre NumPy: `optimize`, `integrate`, `interpolate`, `linalg`, `stats`, `signal`, `constants`...
```python
from scipy import constants
constants.pi      # 3.141592653589793
constants.c       # velocidade da luz (m/s)
```
`optimize.root(f, x0)` procura raiz de f a partir do chute inicial x0 e devolve um objeto de resultado com `.x` (array das raízes), `.success`, etc.
```python
from scipy import optimize
def f(x): return x*x - 1       # raízes: -1 e +1
ra = optimize.root(f, 0.5)     # começando em 0,5 converge para a raiz mais próxima: 1
print("ra %s" % (ra.x))        # imprime: ra [1.]
```
(Como `ra.x` é um array, o `%s` mostra `[1.]`. Partindo de −0,5 convergiria para −1.) Pode haver pequena imprecisão numérica na impressão (ex.: `[1.]` por arredondamento do formato).

### Matplotlib e Seaborn
- **Matplotlib**: biblioteca base de gráficos. `matplotlib.pyplot` é uma coleção de funções ao estilo MATLAB ("command style") – `plt.plot`, `plt.hist`, `plt.bar`, `plt.scatter`, `plt.show` – que mantém estado de figura/eixos.
- **Seaborn**: camada de alto nível sobre Matplotlib, integra com Pandas. Funções atuais: `histplot`, `kdeplot`, `displot`, `boxplot`, `violinplot`, `scatterplot`, `heatmap`, `pairplot`, `countplot`. A antiga `distplot` está obsoleta. **Não existe `histogram()` no Seaborn** (histograma: `sns.histplot`, `plt.hist` ou `numpy.histogram`, que só calcula as contagens).

### Streamlit
Framework open source em Python para criar **aplicações web de dados** (dashboards) com poucas linhas, sem HTML/JS. Widgets (`st.slider`, `st.selectbox`), `st.dataframe`, `st.pyplot`, `st.line_chart`. Executa com `streamlit run app.py`. Concorrentes: Dash, Panel, Gradio, Shiny.

### TensorFlow
Biblioteca do Google para computação numérica e aprendizado de máquina (tensores, diferenciação automática, GPU/TPU), com a API de alto nível **Keras**. "Pipeline":
- `tf.data`: pipeline de entrada de dados (carregar, mapear, embaralhar, batch).
- **TFX (TensorFlow Extended)**: plataforma de pipelines de ML em produção; um pipeline é um conjunto de **componentes** (ExampleGen, StatisticsGen, SchemaGen, Transform, Trainer, Evaluator, Pusher) que podem ser usados em um fluxo de treinamento.

## Itens da prova comentados

**Item 94** – `from scipy import constants; print(constants.pi)` resultará em 3.45359236999999997.
Gabarito: **E**. π ≈ 3,141592653589793.

**Item 95** – O módulo pyplot do Matplotlib é um conjunto de funções de estilo de comando que permite gerar gráficos.
Gabarito: **C**. Definição da própria documentação.

**Item 96** – A função histogram() do Seaborn permite gerar histograma de um array unidimensional.
Gabarito: **E**. Seaborn tem `histplot()` (e `displot`); `histogram` não existe no Seaborn. (`numpy.histogram` existe, mas só calcula contagens e faixas.)

**Item 97** – Código com `optimize.root(f, 0.5)` para f(x) = x*x − 1 e saída `ra [1.]`.
Gabarito: **C**. A raiz mais próxima do chute 0,5 é 1; `ra.x` é o array `[1.]`.

**Item 98** – Streamlit é biblioteca para criar interfaces web, como dashboard com gráficos interativos.
Gabarito: **C**.

**Item 99** – Pipelines, em TensorFlow, são um conjunto de componentes padrão que podem ser utilizados como parte de um script de treinamento de ML.
Gabarito: **C**. Corresponde à descrição de pipelines (TFX) da documentação do TensorFlow. Ponto de atenção: "pipeline" tem sentido diferente em `tf.data` e em scikit-learn; a banca usou a definição de componentes padrão.

## Pegadinhas do Cebraspe neste tema
- Constantes/valores numéricos deturpados (π com dígitos trocados).
- Função inexistente com nome plausível (`histogram()` no Seaborn).
- Saída de código com o tipo certo, mas valor/forma diferente (array `[1.]` x escalar `1`).
- Descrições genéricas (Streamlit, pyplot, TensorFlow pipelines) costumam ser **certas** – não desconfie de tudo.

## Para ir além
- `scipy.optimize.minimize`, `curve_fit`, `scipy.stats` (ttest_ind, norm, pearsonr), `scipy.integrate.quad`.
- Matplotlib: `subplots`, `Figure`/`Axes` (API orientada a objetos), savefig.
- Seaborn: `heatmap` de correlação, `pairplot`, `boxplot`.
- Plotly, Dash, Bokeh, Altair; Power BI e Tableau.
- Keras `Sequential`, `compile`/`fit`, callbacks; PyTorch; TFX; TensorBoard; TF Lite/Serving.
