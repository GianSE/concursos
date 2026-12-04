# 04 – Engenharia de requisitos, pontos de função e reuso de software

Itens: **60, 63, 64, 65** (4 itens). Item 64 foi **anulado**.

## O que estudar

- Requisitos funcionais x não funcionais; requisitos de domínio.
- Elicitação: entrevistas, observação/etnografia, análise de protocolo, questionários, cenários, casos de uso, prototipação, *workshops*.
- Análise de pontos de função (IFPUG/NESMA): funções de dados e de transação.
- Reuso: níveis (função, classe, componente, sistema/aplicação), frameworks, COTS, desafios.

## Teoria

### Requisitos
| Tipo | Descreve | Exemplos |
|---|---|---|
| **Funcional** | O que o sistema **deve fazer**: serviços, funções, reações a entradas | "Emitir boleto", "Cadastrar segurado" |
| **Não funcional** | **Como/qualidade/restrições**: desempenho, segurança, usabilidade, disponibilidade, portabilidade, legais | "Responder em até 2 s para 95% das consultas" |
| **De domínio** | Regras do domínio de aplicação | Cálculo de benefício conforme lei |

**Critérios de desempenho** (tempo de resposta, vazão) são **requisitos não funcionais**. Um requisito funcional diz *qual* funcionalidade existe; o quão rápida/segura ela é são NFR (embora um NFR possa restringir uma função).

### Elicitação
Técnicas mais usadas e tradicionais: **entrevistas** (abertas/fechadas), **observação/etnografia**, **análise de protocolo** (o usuário executa a tarefa e **fala em voz alta** enquanto o analista registra), questionários, cenários/casos de uso/histórias de usuário, prototipação, *brainstorming*, JAD/workshops, análise de documentos. Limitações conhecidas (Sommerville): entrevistas dependem do conhecimento tácito, jargão e do que o entrevistado lembra ou quer dizer; por isso se **combinam técnicas** e se valida com protótipos. Mesmo assim, entrevistas são consideradas **indispensáveis e recomendadas**, não "pouco recomendadas".

### Análise de Pontos de Função (APF)
Mede o **tamanho funcional** do software sob a ótica do usuário, independente de tecnologia.

| Tipo | Sigla | O que é |
|---|---|---|
| Arquivo Lógico Interno | ALI | Grupo lógico de dados **mantido** pela aplicação |
| Arquivo de Interface Externa | AIE | Dados **referenciados** mas mantidos por outra aplicação |
| Entrada Externa | EE | Processo elementar que recebe dados de fora e **mantém ALI** ou altera comportamento do sistema |
| Saída Externa | SE | Envia dados para fora da fronteira e contém **lógica de processamento** além de simples recuperação: cálculo/fórmula, dados derivados, atualiza ALI ou altera comportamento |
| Consulta Externa | CE | Envia dados para fora por **simples recuperação** (sem cálculo, sem dado derivado, sem atualizar ALI) |

Ponto-chave: **apresentar informação ao usuário não basta para ser SE**. Se só recupera dados, é **CE**. Se há ao menos um dos critérios de processamento lógico (cálculo, derivação, atualização de ALI, mudança de comportamento), é SE. Etapas da contagem: definir tipo, fronteira e escopo; contar funções de dados; contar funções de transação; calcular PF não ajustados; aplicar fator de ajuste (opcional); converter em esforço usando produtividade.

### Reuso de software
Níveis: **função/rotina**, **classe/objeto**, **componente** (unidade independente com interface bem definida), **sistema/aplicação** (produto configurável, COTS, linhas de produto), **frameworks**/padrões de projeto. Em nível de componente, é comum haver **adaptação**: configurar, escrever *wrappers* (adaptadores), estender com código próprio (código de ligação/*glue code*) para atender requisitos específicos. Benefícios: menor custo/prazo, maior confiabilidade, conformidade a padrões. Problemas: custo de adaptação e de busca, falta de código-fonte, manutenção da biblioteca, síndrome do "não foi inventado aqui", versões incompatíveis.

## Itens da prova comentados

**Item 60 – Gabarito: ERRADO.**
"Na metodologia de pontos de função, qualquer função que apresente informação para o usuário por meio de processamento lógico é considerada uma saída externa (SE)."
Saída externa exige processamento lógico **específico** (cálculo, dado derivado, atualização de ALI ou alteração de comportamento); "qualquer" processamento não basta, e simples apresentação/recuperação é Consulta Externa. Versão certa: "...a função que envia informação ao usuário e contém fórmula/cálculo, dados derivados, atualização de ALI ou alteração de comportamento do sistema é SE; se só recupera dados, é CE."

**Item 63 – Gabarito: CERTO.**
"O reuso de software no nível de componentes pode exigir que se faça adaptações e ampliações do componente com código próprio."
Componentes raramente encaixam sem ajustes; wrappers e código de ligação são comuns.

**Item 64 – Gabarito: ANULADO (X).**
"As técnicas de entrevistas e análise de protocolos, embora muito usadas, são pouco recomendadas por estarem sujeitas a produzir um produto final com informações pouco confiáveis."
Pela literatura, são técnicas **recomendadas** (com ressalvas de limitação), logo o item tenderia a ser errado. Não tenho a justificativa oficial da anulação; possivelmente a banca viu ambiguidade em "pouco recomendadas/pouco confiáveis" frente à bibliografia. Ponto de atenção: o ideal é combinar técnicas, mas ninguém "desrecomenda" entrevista.

**Item 65 – Gabarito: ERRADO.**
"Os requisitos funcionais de um software descrevem o que o software deve fazer, considerando critérios de desempenho das funcionalidades."
A primeira parte está certa; critérios de desempenho são **não funcionais**. Versão certa: "Os requisitos funcionais descrevem o que o software deve fazer; os critérios de desempenho são requisitos não funcionais."

## Pegadinhas do Cebraspe neste tema

- Colocar **desempenho, segurança, usabilidade** dentro dos funcionais.
- "Qualquer", "todo", "apenas" em itens de contagem de pontos de função.
- Confundir SE, CE e EE: a pergunta-chave é "houve cálculo/derivação/atualização de ALI?".
- Itens "pouco recomendadas" sobre técnicas consagradas (aqui anulado, mas o padrão existe).

## Para ir além

- Documentos: ERS (SRS) e atributos de qualidade (ISO/IEC 25010).
- Casos de uso x histórias de usuário; critérios de aceitação; rastreabilidade.
- Validação de requisitos (revisões, prototipação, testes); gerência de mudanças.
- Contagem estimada (NESMA), PF ajustado, complexidade (baixa/média/alta) de cada função, nº de tipos de dados (TD) e registros (TR/AR).
- COSMIC como alternativa de medição.
- Reuso: padrões de projeto, linha de produtos de software, componentes COTS, microserviços.
