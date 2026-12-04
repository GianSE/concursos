# 01 - Contratações de TIC (IN SGD 1/2019, IN 5/2021 sobre nuvem, IN SGD 94/2022)

Itens desta prova: **51, 52, 53, 61, 62, 63, 64, 65** (8 itens).

## O que estudar
- Fases da contratação de soluções de TIC: Planejamento, Seleção do Fornecedor, Gestão do Contrato.
- Documento de Oficialização da Demanda (DOD), Estudo Técnico Preliminar (ETP), Termo de Referência (TR) / Projeto Básico (PB), Análise de Riscos, Mapa de Gerenciamento de Riscos.
- Equipe de Planejamento da Contratação e papéis: integrante requisitante, técnico e administrativo; gestor do contrato; fiscais (requisitante, técnico, administrativo, setorial).
- Adesão a ata de registro de preços ("carona").
- Vedações: métrica homem-hora, postos de trabalho, remuneração por horas.
- Requisitos mínimos de segurança da informação para computação em nuvem na administração pública federal: chaves criptográficas, SSO, segregação lógica, informação classificada, localização dos dados.

## Teoria

### Visão geral das normas
| Norma | Do que trata | Situação |
|---|---|---|
| IN SGD/ME 1/2019 | Processo de contratação de soluções de TIC (SISP) | Foi substituída pela IN SGD 94/2022, mas a prova ainda a cobrou |
| IN SGD 94/2022 | Nova regulamentação do processo de contratação de soluções de TIC, alinhada à Lei 14.133/2021 | Vigente |
| Norma de nuvem (itens 61-63) | Requisitos mínimos de segurança da informação para uso de computação em nuvem na administração pública federal | Confira o ato exato no texto oficial; a prova a trata como "IN SGD 5/2021" |

Dica prática: a banca cobra o texto da norma quase literalmente. Memorize **quem faz o quê**, **o que é obrigatório** e **o que é vedado**.

### Fluxo do planejamento (ideia geral)
1. **DOD** (Documento de Oficialização da Demanda): feito pela área requisitante. Traz a necessidade, a motivação e os resultados pretendidos. Vai à área de TIC, que o encaminha à autoridade competente da área administrativa. Essa autoridade decide, de forma motivada, se a contratação prossegue.
2. **ETP** (Estudo Técnico Preliminar): primeira etapa do planejamento da solução. Levanta necessidades, requisitos, alternativas de mercado, estimativa de custos, justificativa da escolha. Embasa o TR/PB.
3. **Análise de riscos**: identifica riscos da contratação e as respostas a eles.
4. **TR / PB**: especifica o objeto, os critérios de aceitação, o modelo de execução e a gestão do contrato. O TR vale para a contratação de serviços e fornecimento, o PB para obras e serviços de engenharia.
5. **Seleção do fornecedor** e **gestão do contrato** (fiscalização técnica, administrativa, requisitante, setorial; gestor do contrato).

### Equipe de planejamento e fiscalização
- **Equipe de Planejamento da Contratação**: integrantes requisitante, técnico e administrativo. O ETP, em regra, é produzido por essa equipe (com destaque para os integrantes técnico e requisitante), e não pelo gestor do contrato.
- **Gestor do contrato**: coordena e comanda o processo de gestão e fiscalização da execução contratual.
- **Fiscais**: requisitante (aspectos de negócio), técnico (aspectos técnicos da solução), administrativo (aspectos administrativos) e **setorial** (quando a execução envolve unidades/setores distintos; representa o setor e acompanha a execução, em geral nos aspectos técnicos).

### Adesão à ata de registro de preços (carona)
Um órgão não participante ("carona") pode aderir a uma ata gerenciada por outro órgão, mediante autorização do gerenciador e com justificativa. Pelas regras da IN de TIC, o interessado tem de dar **transparência ao seu planejamento**: publicar e compartilhar os documentos do planejamento, incluindo o **ETP** e o **TR/PB**. Não basta publicar só o TR.

### Métrica homem-hora e postos de trabalho
Regra geral: a contratação de TIC deve ser por **resultados/entregas mensuráveis**, e não por esforço. Fica vedado prever a métrica **homem-hora** ou equivalente, e a contratação de **postos de trabalho** alocados. A ressalva é **excepcional**: só se admite quando houver **justificativa** vinculada à entrega de produtos ou **comprovação obrigatória de resultados**. A banca gosta de transformar "regra com exceção" em "proibição absoluta".

### Computação em nuvem na administração federal (itens 61-63)
Pontos centrais dos requisitos de segurança:
- **Gestão de chaves criptográficas**: o provedor deve ser capaz de validar a integridade das operações de gerenciamento de chaves. Deve também suportar **single sign-on (SSO)** para autenticação.
- **Segregação lógica/separação de dados**: o órgão, junto com o provedor, garante a separação dos recursos usados pelo provedor para o órgão daqueles usados pela administração interna do órgão e por outros clientes.
- **Informação classificada em grau de sigilo**: tem regime mais rígido do que o do item 63. A informação classificada recebe tratamento restritivo, e a exigência de **hospedagem em território nacional** aparece como regra para outras categorias (por exemplo, informações com sigilo legal e dados pessoais). Não é suficiente "estar hospedada no Brasil" para liberar o tratamento de informação classificada.
- Conceito de base: modelos de serviço (IaaS, PaaS, SaaS) e de implantação (pública, privada, comunitária, híbrida) do NIST (ver arquivo de virtualização e nuvem).

## Itens da prova comentados

**Item 51 - Gabarito: ERRADO (E)**
Enunciado: Para autorização de adesão à ata de registro de preço exarada pelo órgão gerenciador, é obrigatório que o órgão interessado publique e compartilhe seu termo de referência ou projeto básico, não sendo necessária a publicação do estudo técnico preliminar da contratação por se tratar de documento inicial da fase de planejamento da contratação.
Comentário: o erro está em dizer que o ETP dispensa publicação. O órgão interessado deve publicar e compartilhar **também o ETP**, além do TR/PB. A justificativa dada ("documento inicial") é inventada. Versão certa: "...é obrigatório que o órgão interessado publique e compartilhe seu ETP e seu TR ou PB". (Ponto de atenção: confira o artigo exato no texto da norma.)

**Item 52 - Gabarito: ERRADO (E)**
Enunciado: É vedado prever em edital a adoção da métrica homem-hora e(ou) a contratação de postos de trabalho alocados, ainda que haja justificativa vinculada à entrega de produtos ou comprovação obrigatória de resultados.
Comentário: a vedação existe, mas admite exceção justificada, ligada à entrega de produtos ou à comprovação obrigatória de resultados. O trecho "ainda que haja justificativa..." torna o item errado. Versão certa: "É vedado prever... salvo se houver justificativa vinculada à entrega de produtos ou comprovação obrigatória de resultados".

**Item 53 - Gabarito: CERTO (C)**
Enunciado: O documento de oficialização da demanda deve conter a necessidade da contratação bem como a explicitação da motivação e dos resultados a serem alcançados, com informações suficientes para ser aprovado pela autoridade competente da área administrativa, que deve decidir motivadamente sobre o prosseguimento da contratação, após o encaminhamento do documento de oficialização da demanda pela área de TIC.
Comentário: descreve corretamente o DOD e o fluxo: requisitante elabora, área de TIC encaminha, autoridade competente da área administrativa decide motivadamente.

**Item 61 - Gabarito: CERTO (C)**
Enunciado: É exigido do provedor de serviço de nuvem, para prestar serviços de computação em nuvem para os órgãos da administração pública federal, que ele seja capaz de validar a integridade das operações de gerenciamento de chaves criptográficas bem como de suportar tecnologia single sign-on para autenticação.
Comentário: gabarito oficial C, correspondente ao texto dos requisitos de segurança (validação de integridade na gestão de chaves e suporte a SSO).

**Item 62 - Gabarito: CERTO (C)**
Enunciado: Com relação à segregação de dados e à separação lógica em ambientes de computação em nuvem, um órgão, em conjunto com o provedor de serviço de nuvem, deverá garantir a separação de todos os recursos utilizados pelo provedor de serviço de nuvem daqueles recursos utilizados pela administração interna do órgão.
Comentário: C. Princípio da segregação: recursos do provedor separados dos recursos internos do órgão. Responsabilidade compartilhada entre órgão e provedor.

**Item 63 - Gabarito: ERRADO (E)**
Enunciado: Para que haja o correto tratamento de informação classificada em grau de sigilo em ambiente de computação em nuvem, tal informação, ao ser transferida para o provedor de serviço de nuvem, deve estar hospedada em território brasileiro.
Comentário: a norma não trata a informação classificada como mera questão de "hospedar no Brasil". Para a informação classificada o regime é mais restritivo (a hospedagem em território nacional é condição ligada a outros tipos de informação, como as com sigilo legal e dados pessoais). Ponto de atenção: o texto exato do artigo deve ser conferido na norma; a lógica da banca é que o item simplifica indevidamente a regra aplicável à informação classificada.

**Item 64 - Gabarito: ERRADO (E)**
Enunciado: Cabe ao gestor do contrato e ao integrante administrativo o desenvolvimento do estudo técnico preliminar da contratação, que deve conter a especificação das necessidades tecnológicas bem como dos requisitos necessários e suficientes à escolha da solução de TIC.
Comentário: o conteúdo descrito para o ETP está certo, mas a autoria está trocada. O ETP é desenvolvido pela equipe de planejamento (em especial integrantes técnico e requisitante), não pelo "gestor do contrato e integrante administrativo". Versão certa: "Cabe aos integrantes técnico e requisitante...".

**Item 65 - Gabarito: CERTO (C)**
Enunciado: Um fiscal setorial de contrato faz parte da equipe de fiscalização do contrato, podendo ser servidor representante de um dos diversos setores do órgão, indicado para o acompanhamento da execução do contrato nos aspectos técnicos.
Comentário: C. O fiscal setorial integra a equipe de fiscalização e acompanha a execução nos aspectos técnicos, quando a contratação envolve vários setores.

## Pegadinhas do Cebraspe neste tema
- **Troca de papéis**: gestor do contrato x integrante técnico/requisitante; fiscal técnico x requisitante x administrativo.
- **Omitir documento obrigatório** (item 51: some o ETP) ou **inventar justificativa** ("por se tratar de documento inicial").
- **Exceção virando proibição absoluta** ou o contrário (item 52).
- **Simplificar a regra de sigilo/localização dos dados** (item 63).
- Norma revogada continua cobrada: estude IN 1/2019 e IN 94/2022 em conjunto, observando o que mudou.

## Para ir além
- Lei 14.133/2021 (nova Lei de Licitações): ETP, matriz de riscos, TR, pesquisa de preços.
- Modelos de execução: pagamento por resultado, Acordo de Nível de Serviço (ANS/SLA), glosas, critérios de aceitação.
- Sanções e garantia contratual; reajuste; vigência de contratos de TIC.
- Estratégia Nacional de Governo Digital; SISP; Plano Diretor de TIC; contratação de software (métrica de pontos de função, UST).
- LGPD e o tratamento de dados pessoais em nuvem; norma complementar do GSI sobre segurança em nuvem; classificação de informação (Lei de Acesso à Informação, Lei 12.527/2011).
