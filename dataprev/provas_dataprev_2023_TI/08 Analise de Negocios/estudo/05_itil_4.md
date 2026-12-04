# 05 - ITIL 4

Itens da prova: **81, 82, 83, 84, 85, 86, 87** (7 itens).

## O que estudar
- Conceitos-chave: serviço, valor, cocriação de valor, resultado, custo, risco, utilidade e garantia.
- Sistema de valor de serviço (SVS) e cadeia de valor de serviço.
- As 34 práticas (gerais de gestão, de gerenciamento de serviços e técnicas): propósito de cada uma das cobradas.
- Princípios orientadores (7) e as 4 dimensões.
- Termos de continuidade: RTO (OTR), RPO (OPR), MTPD.

## Teoria

### 1. Serviço e valor
Definição ITIL 4: **serviço é um meio de possibilitar a cocriação de valor, facilitando os resultados que os clientes querem alcançar, sem que o cliente tenha de gerenciar custos e riscos específicos**.

Ou seja: o provedor assume custos e riscos **específicos do serviço**; o cliente **não precisa** geri-los. Quem escreve "é imprescindível que os clientes gerenciem custos e riscos" inverte a definição.

Termos: **resultado** (outcome), **saída** (output), **custo**, **risco**, **utilidade** (fit for purpose) e **garantia** (fit for use: disponibilidade, capacidade, segurança, continuidade). Relação de serviço: provisão, consumo, gestão de relacionamento.

### 2. SVS - Sistema de Valor de Serviço
Componentes: **princípios orientadores**, **governança**, **cadeia de valor de serviço**, **práticas** e **melhoria contínua**. Entrada: oportunidade/demanda. Saída: valor.

**Cadeia de valor** (6 atividades): planejar; melhorar; engajar; **projetar e fazer a transição**; obter/construir; entregar e dar suporte.

**Sete princípios orientadores**: foque no valor; comece onde você está; progrida iterativamente com feedback; colabore e promova visibilidade; pense e trabalhe de forma holística; mantenha simples e prático; otimize e automatize.

**Quatro dimensões**: organizações e pessoas; informação e tecnologia; parceiros e fornecedores; fluxos de valor e processos.

### 3. Práticas citadas na prova
| Prática | Tipo | Propósito (resumo) |
|---|---|---|
| **Gerenciamento de projetos** | Geral de gestão | Garantir que **todos os projetos** da organização sejam bem-sucedidos, **entregues como esperado** (prazo, custo, qualidade, valor) |
| **Gerenciamento de problemas** | Gestão de serviços | **Reduzir a probabilidade e o impacto de incidentes**, identificando **causas reais e potenciais** e gerenciando **soluções de contorno (workarounds)** e **erros conhecidos** |
| **Gerenciamento de riscos** | Geral de gestão | Garantir que a organização **entenda e trate eficazmente os riscos** |
| **Gerenciamento da arquitetura** | Geral de gestão | Prover **entendimento de todos os elementos** que compõem a organização (processos, pessoas, informação, tecnologia, relacionamentos) e como se inter-relacionam, para **permitir a mudança efetiva** rumo ao estado futuro/estratégia |
| **Análise de negócio (business analysis)** | Geral de gestão | **Analisar um negócio ou algum elemento dele, definir suas necessidades** e recomendar soluções que atendam a essas necessidades e resolvam problemas |
| **Gerenciamento de capacidade e desempenho** | Gestão de serviços | Garantir que serviços **alcancem desempenho acordado e previsto** e atendam à **demanda atual e futura** de modo efetivo e custo-eficiente |
| **Gerenciamento de continuidade do serviço** | Gestão de serviços | Garantir disponibilidade e desempenho em **nível suficiente** após um desastre/interrupção grave |
| **Gerenciamento de incidentes** | Gestão de serviços | **Minimizar o impacto negativo** restaurando a operação normal o mais rápido possível |

Incidente x problema x erro conhecido: incidente = interrupção/redução de qualidade; problema = **causa** de um ou mais incidentes; erro conhecido = problema com causa-raiz documentada e ainda sem correção definitiva (com workaround).

### 4. Termos de continuidade
- **RTO / OTR (objetivo de tempo de recuperação)**: **tempo máximo aceitável** que pode transcorrer após a interrupção do serviço **até que a falta de funcionalidade cause impacto severo na organização**.
- **RPO / OPR (objetivo de ponto de recuperação)**: **ponto no tempo** até o qual os dados devem ser recuperáveis (perda máxima de dados aceitável).
- **MTPD**: tempo máximo tolerável de paralisação.
- Mnemônico: RTO = *quanto tempo* para voltar; RPO = *quantos dados* posso perder.

### 5. ITIL 4 x COBIT 2019
Ambos possuem tratamento de **riscos** (ITIL 4: prática "gerenciamento de riscos"; COBIT 2019: processo APO12 "Gerenciar o risco"). Ambos também tratam segurança e análise de requisitos/negócio. Quando um item disser que "não existe prática para X", desconfie.

## Itens da prova comentados

### Item 81 - Gabarito: **CERTO**
> A prática de gerenciamento de projetos da ITIL visa garantir que eles sejam entregues da forma esperada.

Propósito da prática "gerenciamento de projetos": assegurar o sucesso de todos os projetos da organização, entregues como esperado.

### Item 82 - Gabarito: **CERTO**
> A prática de gerenciamento de problema da ITIL visa diminuir o impacto de incidentes mediante a identificação de suas causas e o gerenciamento de soluções de contorno.

Bate com o propósito oficial (reduzir probabilidade e impacto de incidentes, identificar causas, gerenciar workarounds e erros conhecidos).

### Item 83 - Gabarito: **ERRADO**
> Assim como o COBIT 2019, a ITIL 4 também não possui prática que garanta a uma organização a compreensão e o tratamento eficazes dos riscos.

Ambos possuem: ITIL 4 tem a prática **Gerenciamento de riscos**; COBIT 2019 tem o processo **APO12**. (O item 79, sobre segurança, é parecido: "não há processo específico" = errado.)

### Item 84 - Gabarito: **ERRADO**
> Na ITIL 4, a prática de gerenciamento da arquitetura destina-se a verificar os níveis de desempenho previstos dos serviços que atendam à demanda futura de maneira eficaz.

A descrição é a de **gerenciamento de capacidade e desempenho**. Arquitetura = entender os elementos da organização e como se relacionam para viabilizar a mudança.

### Item 85 - Gabarito: **CERTO**
> O objetivo do tempo de recuperação (OTR) descreve o tempo máximo aceitável que pode decorrer após a interrupção do serviço até que a sua falta cause impacto na organização.

É o RTO do glossário ITIL 4 (tempo máximo aceitável após interrupção antes de a falta de funcionalidade impactar severamente a organização).

### Item 86 - Gabarito: **ERRADO**
> A ITIL 4 é baseada em princípios ágeis, logo não há prática específica para análise do negócio que vise definir suas necessidades, pois a análise deve ser realizada a cada entrega, de forma iterativa e incremental, do projeto do serviço.

A ITIL 4 **tem a prática "Análise de negócio"** (business analysis). Os princípios (ex.: progrida iterativamente com feedback) não eliminam práticas específicas. Versão certa: "...há prática específica de análise do negócio que visa analisar o negócio e definir suas necessidades."

### Item 87 - Gabarito: **ERRADO**
> Na ITIL 4, um serviço permite a cocriação de valor com a finalidade de obter os resultados desejados pelos clientes, sendo imprescindível que eles gerenciem custos e riscos específicos desse serviço.

Inversão da definição: o serviço permite o cliente alcançar resultados **sem** precisar gerenciar custos e riscos específicos. Versão certa: "...sem que eles tenham de gerenciar custos e riscos específicos desse serviço."

## Pegadinhas do Cebraspe neste tema
- **Inverter a definição** com uma palavra ("sem" x "sendo imprescindível").
- **Propósito de uma prática atribuído a outra** (arquitetura x capacidade e desempenho).
- **"Não possui prática para..."**: quase sempre falso; ITIL 4 tem 34 práticas e cobre riscos, análise de negócio, segurança, projetos, arquitetura.
- Siglas em português: OTR (RTO) e OPR (RPO).
- Comparar com COBIT no mesmo item: verifique cada metade.

## Para ir além
- Lista das 34 práticas e seus tipos; as mais cobradas: gerenciamento de incidentes, problemas, mudanças (habilitação de mudança), nível de serviço, central de serviços, requisição de serviço, configuração, liberação, disponibilidade, segurança da informação.
- Fluxos de valor e cadeia de valor de serviço (atividades x práticas).
- Os 3 tipos de **mudança** (padrão, normal, emergencial) e autoridade de mudança.
- Modelo de maturidade ITIL; ITIL 4 x ITIL v3.
- Governança no SVS e melhoria contínua (modelo de melhoria).
