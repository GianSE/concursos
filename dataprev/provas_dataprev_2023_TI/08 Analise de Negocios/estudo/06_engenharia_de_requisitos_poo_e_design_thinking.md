# 06 - Engenharia de requisitos, orientação a objetos, prototipação, MVP, design thinking e storytelling

Itens da prova: **88, 89, 90, 91, 92, 93, 94, 95** (8 itens).

## O que estudar
- Processo de engenharia de requisitos (Sommerville): elicitação, especificação, validação.
- Técnicas de elicitação: entrevistas, observação/etnografia, casos de uso, cenários, histórias de usuário, workshops, prototipação, questionários.
- Orientação a objetos: classe, objeto, encapsulamento, herança, polimorfismo, abstração.
- Prototipação (descartável x evolutiva), MVP.
- Design thinking (fases) e problemas complexos ("wicked").
- Storytelling com dados (Knaflic).

## Teoria

### 1. Engenharia de requisitos
Tipos: requisitos **funcionais** (o que o sistema faz), **não funcionais** (qualidade/restrições), de **domínio**; de **usuário** (alto nível) e de **sistema** (detalhados).

Processo (Sommerville, "espiral" iterativa): **elicitação e análise -> especificação -> validação**, com **gerenciamento de requisitos** ao longo do tempo (mudanças e rastreabilidade).
- **Elicitação**: descobrir/entender o que as partes interessadas precisam.
- **Especificação**: documentar de forma clara e verificável.
- **Validação**: checar se os requisitos **definem o sistema que o cliente quer** (revisões, **prototipação**, geração de casos de teste, análise de consistência/completude/realismo).

**Casos de uso** (UML): técnica baseada em cenários para elicitar requisitos; identificam **atores** (pessoas ou outros sistemas) e as **interações** entre o ator e o sistema. Diagrama de casos de uso resume; descrição textual detalha fluxo principal, alternativos e exceções.

### 2. Prototipação
**Protótipo** = versão inicial do sistema, usada para demonstrar conceitos, experimentar o design e **esclarecer requisitos**. Tipos:
- **Descartável (throwaway)**: construído para entender requisitos e depois jogado fora.
- **Evolutivo**: refinado até virar o produto final.
Paradigma de prototipação (Pressman): comunicação -> **projeto rápido** -> modelagem/projeto rápido -> construção do protótipo -> **entrega e realimentação** (planejamento, construção e entrega do protótipo). Ele **não dispensa** a identificação de requisitos: ao contrário, **começa com uma comunicação para definir objetivos gerais e identificar requisitos conhecidos**, e o protótipo ajuda a refinar o que ainda não é claro.

Na engenharia de requisitos, a prototipação aparece tanto na elicitação quanto na validação; no modelo de Sommerville ela é destacada principalmente como técnica de **validação** (e para demonstrar viabilidade ao usuário). Veja o ponto de atenção do item 93.

### 3. MVP (Minimum Viable Product)
Termo de Eric Ries (Lean Startup): a **menor versão** do produto que permite completar o ciclo **construir-medir-aprender** com o mínimo de esforço, para **validar hipóteses** com clientes reais. **Não** é o produto completo: é o conjunto **mínimo** de funcionalidades que entrega valor e gera aprendizado. Confundir MVP com "produto completamente funcional, com o maior número de requisitos" é erro.

### 4. Design thinking
Abordagem **centrada no ser humano**, **empática, exploratória e colaborativa**, útil para problemas **complexos, ambíguos (wicked problems)** e para inovação. Modelo clássico (d.school/Stanford): **empatizar -> definir -> idear -> prototipar -> testar**. Outro (IDEO/Double Diamond): descobrir, definir, desenvolver, entregar. Não é ferramenta para problemas simples (nesses, usa-se solução conhecida).

Atenção: o item 94 afirma que ele é "centrado em processos"; a ênfase correta é nas **pessoas** (usuários), com experimentação e iteração.

### 5. Orientação a objetos (POO)
| Conceito | Ideia |
|---|---|
| **Classe/objeto** | Molde x instância |
| **Abstração** | Foco no essencial |
| **Encapsulamento** | Esconde estado; acesso por métodos |
| **Herança** | Subclasse (filha) **reutiliza** atributos/métodos da superclasse (pai); forma **hierarquia**; alterações na classe-pai **propagam-se** às filhas |
| **Polimorfismo** | Mesma mensagem/nome de operação, comportamentos diferentes conforme o objeto. Formas: **sobrecarga** (mesmo nome, assinaturas diferentes), **sobrescrita** (subclasse redefine), polimorfismo de subtipo |

Exemplo:
```java
class Animal { void emitirSom() { System.out.println("..."); } }
class Cao extends Animal { @Override void emitirSom() { System.out.println("Au"); } }
class Gato extends Animal { @Override void emitirSom() { System.out.println("Miau"); } }
Animal a = new Cao(); a.emitirSom(); // Au  (polimorfismo)
```
O polimorfismo reduz o acoplamento: o código cliente depende da abstração (Animal), não da classe concreta.

### 6. Storytelling com dados (Cole Nussbaumer Knaflic)
Passos: (1) **entender o contexto** (quem é o público, o que ele precisa saber/fazer, qual o mecanismo de comunicação, big idea); (2) escolher o gráfico adequado; (3) **eliminar a desordem (clutter)**; (4) **chamar a atenção** para onde importa (atributos pré-atentivos: cor, tamanho, posição); (5) pensar como designer; (6) contar uma história (começo, meio e fim). **Carga cognitiva**: tudo que não agrega "consome poder do cérebro" - remover bordas, grades, rótulos redundantes etc., reduzindo a saturação visual.

## Itens da prova comentados

### Item 88 - Gabarito: **CERTO**
> Considerados uma técnica de elicitação de requisitos, os casos de uso identificam os atores envolvidos, assim como interações individuais entre o sistema e seus usuários ou, ainda, com outros sistemas.

Descrição clássica (Sommerville) de casos de uso.

### Item 89 - Gabarito: **CERTO**
> Herança é uma característica do paradigma orientado a objetos, a qual possibilita que haja hierarquia de classes, de forma que as alterações em uma classe-pai possam ser imediatamente propagadas para a classe-filha.

Herança cria hierarquia; mudança na superclasse reflete nas subclasses.

### Item 90 - Gabarito: **CERTO**
> No paradigma da orientação a objetos, o polimorfismo permite que várias operações distintas possuam o mesmo nome, desacoplando, assim, os objetos uns dos outros, tornando-os mais independentes.

Definição de Pressman: polimorfismo permite que várias operações distintas tenham o mesmo nome, reduzindo a necessidade de código "de decisão" e **desacoplando** os objetos. **Ponto de atenção**: alguns autores restringem polimorfismo à sobrescrita/subtipo; aqui vale a definição de Pressman.

### Item 91 - Gabarito: **ERRADO**
> O paradigma da prototipação inclui o planejamento, a construção e a entrega do protótipo e, por ser uma metodologia do tipo projeto rápido, dispensa a identificação dos requisitos do software.

A prototipação **não dispensa** requisitos; começa com comunicação para levantar objetivos e requisitos conhecidos e **ajuda a refiná-los**. Versão certa: "...e, apesar de ser do tipo projeto rápido, requer identificação dos requisitos (ao menos os conhecidos), que serão refinados com o protótipo."

### Item 92 - Gabarito: **CERTO**
> Storytelling com dados abrange entender o contexto circunstancial, incluindo-se o público e o mecanismo de comunicação, sendo importante identificar coisas que estejam absorvendo poder do cérebro desnecessariamente e removê-las da sua tela, diminuindo, assim, sua saturação.

Corresponde à lição 1 (contexto: público, mecanismo, big idea) e à lição 3 (eliminar a desordem, reduzir a carga cognitiva) de Knaflic.

### Item 93 - Gabarito: **ERRADO**
> Considerando-se que o processo de engenharia de requisitos seja uma espiral iterativa com três estágios — elicitação, especificação e validação de requisitos —, é correto afirmar que, nesse contexto, a atividade de prototipação é mais bem relacionada à elicitação do que à validação de requisitos.

Pela linha de Sommerville, a **prototipação é mais associada à validação** (mostrar ao usuário para confirmar que atende), embora também ajude na elicitação. **Ponto de atenção**: a literatura admite prototipação nas duas fases; a banca considerou a afirmação "mais bem relacionada à elicitação" errada. Versão certa: "...mais bem relacionada à validação do que à elicitação."

### Item 94 - Gabarito: **ERRADO**
> O design thinking, por ser uma abordagem empírica e centrada em processos, é uma opção para resolução de problemas que não sejam complexos.

Design thinking é centrado nas **pessoas** e indicado para problemas **complexos/mal definidos**. Versão certa: "...é uma opção para resolução de problemas complexos."

### Item 95 - Gabarito: **ERRADO**
> Embora o objetivo do MVP seja descrever o produto de forma simplificada, é necessário que o produto a ser apresentado seja completamente funcional e identifique o maior número de requisitos que agregam valor ao cliente.

MVP é o **mínimo** necessário para aprender/validar; não precisa ser completo, e a meta é validar o **mínimo** de requisitos essenciais, não "o maior número".

## Pegadinhas do Cebraspe neste tema
- **Inversão de ênfase**: "mais bem relacionada a X do que a Y" (item 93).
- **"Dispensa", "elimina"** com prototipação/ágil: quase sempre errado; protótipo não substitui requisitos.
- **MVP = completo** é erro clássico; MVP é mínimo e para aprendizado.
- Design thinking para problemas **simples** é erro (ele é para complexos).
- Definições "de livro" (Pressman, Sommerville, Knaflic): fique com a formulação do livro.

## Para ir além
- Requisitos: critérios de qualidade (completo, consistente, verificável), matriz de rastreabilidade, priorização (MoSCoW, Kano), user stories (INVEST), critérios de aceitação (BDD/Gherkin).
- UML: diagramas de classes, sequência, atividades; relações (associação, agregação, composição, generalização, dependência).
- Pilares POO e princípios SOLID; sobrecarga x sobrescrita; classes abstratas x interfaces.
- Modelos de processo: cascata, incremental, espiral, RUP.
- Lean Startup: construir-medir-aprender, pivotar; Lean Canvas; Business Model Canvas.
- Design thinking: personas, mapa de empatia, jornada do usuário, brainstorming.
