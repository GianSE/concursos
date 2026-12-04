# 05 - Engenharia de software: gerência de configuração, requisitos, projeto OO e usabilidade

Itens da prova: **73, 74, 75, 76, 77, 78, 79, 80** (8 itens). Base: livro de Sommerville, *Engenharia de Software*.

## O que estudar
- Gerência de configuração (GCS): controle de versões, construção do sistema, gerência de mudanças, gerência de releases; ferramentas (workbenches).
- Engenharia de requisitos: tipos (usuário x sistema; funcional x não funcional), elicitação, especificação (linguagem natural, estruturada, casos de uso).
- UML e casos de uso; modelos estáticos x dinâmicos.
- Projeto de interface de objetos.
- Usabilidade: atributos.

## Teoria

### 1. Gerência de configuração
Atividades: **controle de versões**, **construção do sistema** (build), **gestão de mudanças**, **gestão de releases**.
- **Workbenches de GC**: *integradas* (um conjunto fechado que fornece versões, build e rastreio de mudanças, com banco de dados integrado de mudanças) x *abertas* (ferramentas independentes que trocam dados por interfaces/formatos abertos; ex.: Git + Make + sistema de tickets).
- **Release**: versão distribuída a clientes. Ao criá-la, coletam-se e identificam-se o **código executável e todos os arquivos de dados associados**, e escrevem-se descrições de configuração para diferentes hardwares/SOs e instruções para clientes que configuram o sistema por conta própria.

### 2. Requisitos
| Tipo | Público | Estilo |
|---|---|---|
| Requisitos de **usuário** | Clientes/usuários sem conhecimento técnico | Linguagem natural, diagramas simples; descrevem requisitos **funcionais e não funcionais** |
| Requisitos de **sistema** | Desenvolvedores | Detalhados, mais técnicos |

- Funcional: o que o sistema faz. Não funcional: restrições e qualidades (desempenho, segurança, usabilidade, confiabilidade).
- **Formas de especificar**: linguagem natural; **linguagem natural estruturada** (liberdade do redator limitada e requisitos em **formato padronizado**, em formulário/template); linguagem de descrição de projeto; notações gráficas (UML); especificações matemáticas.
- **Casos de uso**: técnica baseada em **cenários** para elicitação de requisitos, fundamental na UML; identifica atores e interações com o sistema. (Observe "elicitação", escrita correta; o enunciado traz "elicidação".)

### 3. Projeto orientado a objetos
- **Modelos estáticos**: descrevem a estrutura estática do sistema usando classes e relacionamentos: **generalização**, "**utiliza/é utilizado por**" (uso/associação) e **composição/agregação**.
- **Modelos dinâmicos**: descrevem a estrutura dinâmica e as **interações** entre objetos (diagramas de sequência, de estados, de atividades).
- **Interface de objeto**: detalhes de representação (atributos internos) devem ser **ocultados** (encapsulamento); oferecem-se operações para acessar e atualizar os dados.

### 4. Usabilidade (atributos de Nielsen/Sommerville)
Facilidade de aprendizado (learnability), velocidade de operação, robustez, facilidade de recuperação (recoverability), adaptabilidade. (Nielsen: aprendizado, eficiência, memorização, erros, satisfação.)

## Itens da prova comentados

**73 - Gabarito: ERRADO (E)**
> As ferramentas de workbenches abertas fornecem recursos integrados para controlar versões de software, a construção de sistemas e o rastreamento de mudanças, facilitando e simplificando a troca de dados, incluindo um banco de dados integrado de controle de mudanças.

Recursos integrados com banco de dados integrado de mudanças descrevem as workbenches **integradas**. As **abertas** são conjuntos de ferramentas separadas que se comunicam por formatos abertos. Ponto de atenção: o item foi construído trocando "integradas" por "abertas".

**74 - Gabarito: CERTO (C)**
> Na criação de um release de um sistema, o código executável de programas e todos os arquivos de dados associados devem ser coletados e identificados, e as descrições de configuração podem ter que ser escritas para hardwares diferentes e para instruções e sistemas operacionais preparados para clientes que necessitem configurar os próprios sistemas.

Resume o texto de Sommerville sobre criação de release.

**75 - Gabarito: CERTO (C)**
> Uma das características fundamentais da UML são os casos de uso, os quais constituem uma técnica baseada em elicidação de requisitos.

Casos de uso são técnica de elicitação (baseada em cenários) e parte central da UML. A grafia "elicidação" foi ignorada.

**76 - Gabarito: CERTO (C)**
> A linguagem natural estruturada é uma forma de escrever os requisitos de sistema na qual a liberdade do elaborador de requisitos é limitada e todos os requisitos são redigidos de maneira padronizada.

Definição de Sommerville.

**77 - Gabarito: ERRADO (E)**
> Os requisitos de usuário de um sistema devem descrever os requisitos funcionais, de modo que eles sejam compreensíveis pelos usuários do sistema que não possuem conhecimento técnico detalhado, abstendo-se de inserir requisitos não funcionais.

Requisitos de usuário devem descrever **funcionais e não funcionais** em linguagem compreensível. Versão certa: remover "abstendo-se de inserir não funcionais".

**78 - Gabarito: CERTO (C)**
> A inclusão de detalhes de representação de interface entre objetos deve ser evitada em um projeto de interface, pois a representação deve ser ocultada e as operações de objeto para acessar e atualizar os dados devem ser fornecidas.

Encapsulamento/ocultação de informação.

**79 - Gabarito: ERRADO (E)**
> Os modelos dinâmicos de projetos orientados a objetos descrevem a estrutura dinâmica do sistema, usando classes de objetos e seus relacionamentos, destacando-se os relacionamentos de generalização, do tipo "utiliza/é-utilizado-por" e de composição.

Classes e seus relacionamentos (generalização, utiliza, composição) são **modelos estáticos**. Dinâmicos mostram interações entre objetos.

**80 - Gabarito: CERTO (C)**
> Facilidade de aprendizado, velocidade de operação, robustez, facilidade de recuperação e adaptabilidade são os atributos de uma interface de software.

Lista de atributos de usabilidade (Sommerville).

## Pegadinhas do Cebraspe neste tema
- Trocar termos próximos: integradas x abertas; estático x dinâmico; usuário x sistema.
- "Abstendo-se de", "somente", "apenas" - excluem algo que deveria estar incluído.
- Texto muito fiel ao livro: quem leu Sommerville acerta; quem só intui erra.

## Para ir além
- Requisitos: validação, gerenciamento de mudanças, rastreabilidade, priorização (MoSCoW), user stories.
- UML: diagramas de classes, sequência, atividades, estados, componentes; relacionamentos include/extend.
- Padrões de projeto (GoF), princípios SOLID.
- Heurísticas de Nielsen, ISO 9241-11, acessibilidade (WCAG, eMAG).
- Semantic versioning, CI/CD, branching.
