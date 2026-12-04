# 02 – Qualidade de código: Clean Code, SonarQube, análise estática e dinâmica

Itens: **52, 54, 85, 86, 87, 88** (6 itens). Item 85 foi **anulado**.

## O que estudar

- Clean Code (Robert C. Martin): variáveis, funções, nomes, comentários.
- Métricas: complexidade ciclomática, complexidade cognitiva, duplicação, cobertura, code smells, bugs, vulnerabilidades, *security hotspots* (SonarQube).
- Análise estática (SAST) x análise dinâmica (DAST/IAST) x revisão manual.
- O que cada abordagem encontra e não encontra.

## Teoria

### Clean Code e declaração de variáveis
Princípio: **código legível**. Sobre variáveis, a recomendação do livro é declarar a variável **o mais próximo possível de onde é usada** (escopo mínimo, vida curta). Declarar tudo no topo (estilo antigo de C/Pascal) afasta a declaração do uso e prejudica a leitura. Exceções citadas: variáveis de instância (campos) ficam no topo da classe.
Outras regras comuns: nomes que revelam intenção; funções pequenas que fazem uma coisa; poucos parâmetros; evitar comentários que só repetem o código; sem duplicação (DRY); tratar erros com exceções.

### SonarQube
Plataforma de inspeção contínua de qualidade e segurança (análise estática). Conceitos:

| Conceito | Significado |
|---|---|
| Bug | Erro provável de lógica/execução |
| Vulnerability | Falha explorável por atacante |
| Security hotspot | Trecho sensível que exige revisão humana |
| Code smell | Problema de manutenibilidade |
| Duplications | Blocos repetidos |
| Coverage | Cobertura de testes (vem de relatório externo) |
| Quality Gate | Conjunto de condições que aprova/reprova o código |
| Complexidade ciclomática | Nº de **caminhos independentes** de execução (cada `if`, `for`, `while`, `case`, `&&`, `||` soma 1) |
| Complexidade cognitiva | O quão difícil é *entender* o código (penaliza aninhamento) |

Complexidade ciclomática de McCabe: `V(G) = E - N + 2P` (arestas, nós, componentes conexos) ou, simplificando, nº de decisões + 1. Também indica o mínimo de casos de teste para cobrir todos os ramos.

### Análise estática x dinâmica
| | Estática (SAST) | Dinâmica (DAST/IAST/testes) |
|---|---|---|
| Executa o software? | **Não** | **Sim** |
| Vê o código-fonte? | Sim (ou bytecode/binário) | Normalmente não (caixa-preta) ou parcialmente |
| Quando | Cedo (IDE, commit, CI) | Com sistema rodando (teste, homologação) |
| Encontra bem | Erros de sintaxe/padrões, código morto, *code smells*, uso de APIs inseguras, fluxos suspeitos de dados (taint analysis: SQLi, XSS, injeção) | Erros de configuração, falhas de runtime, **exceções não tratadas**, problemas de autenticação/sessão, comportamento real, desempenho, vazamento de memória |
| Limitações | Falsos positivos; não vê o comportamento em execução nem configuração do ambiente | Cobre só o que foi exercitado; não revisa todo o código |

Regra de bolso: **revisar todo o código sem executar = estática**; **observar o software em execução = dinâmica**. São complementares.

## Itens da prova comentados

**Item 52 – Gabarito: ERRADO.**
"De acordo com o Clean Code, o programador deve ter o cuidado de declarar todas as variáveis locais em um único ponto, no início do código, como forma de facilitar a compreensão do código escrito."
O Clean Code recomenda declarar variáveis locais **perto do primeiro uso**, com escopo reduzido. Versão certa: "...declarar as variáveis o mais próximo possível de onde são utilizadas."

**Item 54 – Gabarito: CERTO.**
"No SonarQube, a complexidade mede a quantidade de caminhos possíveis na execução do código."
É a complexidade ciclomática (caminhos independentes). A cognitiva mede dificuldade de compreensão, mas a afirmação sobre "caminhos" corresponde à ciclomática.

**Item 85 – Gabarito: ANULADO (X).**
"Com ferramentas de análise estática, é possível identificar vulnerabilidades do tipo XSS (cross-site scripting) em aplicações web."
Na prática, SAST detecta XSS por análise de fluxo de dados (entrada não sanitizada chegando a saída HTML), então o item seria tecnicamente certo. Não tenho o parecer oficial da banca; uma explicação plausível para a anulação é que XSS depende também de contexto de execução/navegador e a literatura costuma associá-lo à análise dinâmica (DAST), gerando ambiguidade. Trate como **ponto de atenção**: em prova, se o item afirmar que SAST *pode* identificar XSS, a leitura técnica é "certo" (com falsos positivos).

**Item 86 – Gabarito: CERTO.**
"O processo de análise estática envolve a identificação de problemas na sintaxe do código-fonte."
Análise estática inspeciona o código sem executá-lo, incluindo sintaxe, padrões, estilo e defeitos potenciais.

**Item 87 – Gabarito: ERRADO.**
"Na análise dinâmica, é possível revisar todo o código-fonte sem a necessidade de execução do software."
Isso descreve a análise **estática**. A dinâmica **exige executar** o software. Versão certa: "Na análise estática, é possível revisar todo o código-fonte sem a necessidade de execução."

**Item 88 – Gabarito: CERTO.**
"Durante a análise dinâmica, é possível identificar exceções que não foram tratadas."
Com o programa em execução, exceções não capturadas se manifestam.

## Pegadinhas do Cebraspe neste tema

- **Troca estática x dinâmica**: a característica de um é atribuída ao outro (item 87).
- Complexidade: ciclomática = caminhos; cognitiva = compreensão.
- Citar autor/livro (Clean Code) e atribuir recomendação oposta à real (item 52).
- Itens sobre "o que a ferramenta consegue identificar" costumam ser certos quando dizem "é possível"; ficam errados com "somente", "todas", "garante".

## Para ir além

- SAST x DAST x IAST x SCA (análise de composição de software, dependências vulneráveis).
- Ferramentas: SonarQube/SonarLint, SpotBugs, Checkmarx, Fortify, OWASP ZAP, Burp Suite, OWASP Dependency-Check.
- Métricas OO: acoplamento, coesão, LCOM, profundidade de herança.
- Princípios SOLID, refatoração, TDD, *code review*.
- Taxonomia de testes: caixa-preta/branca, unitário, integração, regressão, fuzzing.
- Dívida técnica (como o SonarQube estima).
