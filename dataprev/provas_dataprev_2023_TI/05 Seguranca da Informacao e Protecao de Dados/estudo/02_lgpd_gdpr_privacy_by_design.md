# 02 – LGPD, GDPR e Privacy/Security by Design

Itens desta prova: **53, 66, 67, 68, 69, 70, 71, 72, 73, 74, 94, 95** (12 itens). É o tema de maior peso junto com nuvem.

## O que estudar
- LGPD (Lei 13.709/2018): âmbito de aplicação e exceções, conceitos (art. 5º), princípios, bases legais, direitos do titular (art. 18), agentes de tratamento (controlador, operador, encarregado), sanções (art. 52), ANPD.
- Diferença entre **anonimização** e **pseudonimização**.
- GDPR (Regulamento UE 2016/679): âmbito, relação com a Diretiva 95/46/CE, exceções, liberdade de expressão.
- Privacy by design / by default; security by design.

## Teoria

### 1. LGPD – conceitos-chave (art. 5º)
| Termo | Definição resumida |
|---|---|
| Dado pessoal | Informação relacionada a pessoa natural identificada ou identificável |
| Dado pessoal sensível | Origem racial/étnica, convicção religiosa, opinião política, filiação a sindicato/organização, saúde, vida sexual, dado genético ou **biométrico** |
| Dado anonimizado | Dado de titular que **não pode ser identificado**, considerados os meios técnicos razoáveis e disponíveis na ocasião do tratamento |
| Anonimização | Uso de meios técnicos razoáveis pelos quais o dado **perde a possibilidade de associação, direta ou indireta**, a um indivíduo |
| Pseudonimização | Tratamento pelo qual o dado perde a associação direta/indireta a um indivíduo, **senão pelo uso de informação adicional mantida separadamente pelo controlador em ambiente controlado e seguro** (art. 13, §4º) |
| Titular | Pessoa natural a quem se referem os dados |
| Controlador | Pessoa natural ou jurídica, pública ou privada, a quem competem as **decisões** sobre o tratamento |
| Operador | Pessoa natural ou jurídica, pública ou privada, que realiza o tratamento **em nome do controlador** |
| Encarregado | Pessoa **indicada** pelo controlador (e operador) para atuar como **canal de comunicação** entre controlador, titulares e ANPD |
| ANPD | Órgão (hoje autarquia especial, Lei 14.460/2022) que fiscaliza e aplica sanções |

Fixe: dado anonimizado **não** é dado pessoal (em regra); dado pseudonimizado **continua** sendo dado pessoal.

### 2. Âmbito e exceções (art. 4º)
A LGPD **não se aplica** ao tratamento realizado:
- por pessoa natural para fins exclusivamente particulares e não econômicos;
- para fins **exclusivamente jornalísticos e artísticos**;
- para fins **acadêmicos** (aplicando-se a eles, porém, os arts. 7º e 11 – bases legais);
- para fins de segurança pública, defesa nacional, segurança do Estado, atividades de investigação e repressão de infrações penais;
- de dados provenientes de fora do Brasil que não sejam objeto de comunicação/uso compartilhado com agentes brasileiros nem transferência internacional com país de proteção adequada.

### 3. Direitos do titular (art. 18)
O titular pode obter do controlador, **a qualquer momento e mediante requisição**:
confirmação da existência de tratamento; acesso; correção; **anonimização, bloqueio ou eliminação** de dados desnecessários, excessivos ou tratados em desconformidade; portabilidade; eliminação dos dados tratados com consentimento; informação sobre compartilhamento; informação sobre a possibilidade de não consentir; revogação do consentimento.

### 4. Sanções administrativas (art. 52)
Aplicadas pela ANPD, gradativamente:
1. advertência, com prazo para medidas corretivas;
2. **multa simples de até 2% do faturamento** da pessoa jurídica de direito privado, grupo ou conglomerado no Brasil no último exercício, **excluídos os tributos**, **limitada, no total, a R$ 50.000.000 por infração**;
3. multa diária (respeitado o mesmo teto total);
4. publicização da infração;
5. bloqueio dos dados; 6. eliminação dos dados;
7. suspensão parcial do funcionamento do banco de dados (até 6 meses, prorrogável);
8. suspensão do exercício da atividade de tratamento (até 6 meses, prorrogável);
9. proibição parcial ou total de atividades relacionadas a tratamento.

Decore: **2% e R$ 50 milhões** (não 5%, não 4%). Não misture com o GDPR, cujas multas chegam a 20 milhões de euros ou 4% do faturamento mundial (infrações mais graves), e 10 milhões de euros ou 2% (menos graves).

### 5. ANPD
- Natureza jurídica: autarquia de natureza especial (antes órgão da Presidência).
- Estrutura: **Conselho Diretor** (órgão máximo de direção, **5 diretores, incluído o diretor-presidente**), Conselho Nacional de Proteção de Dados e da Privacidade, Corregedoria, Ouvidoria, assessoria jurídica, unidades administrativas.

### 6. GDPR – essencial
- Regulamento do **direito europeu** sobre privacidade e proteção de dados pessoais; aplica-se a indivíduos na UE e no Espaço Econômico Europeu (EEE) e também a quem, fora da UE, oferece bens/serviços ou monitora pessoas na UE.
- **Revogou** a Diretiva 95/46/CE (não a "complementa"). Em vigor plena desde 25/05/2018.
- Aplica-se ao tratamento por meios **total ou parcialmente automatizados** **e** ao tratamento por meios **não automatizados** de dados contidos ou destinados a um sistema de ficheiros (filing system).
- Não se aplica a atividades exclusivamente pessoais/domésticas, nem a atividades fora do direito da União, nem a autoridades competentes em matéria penal (regida por outra diretiva).
- Liberdade de expressão (art. 85): os Estados-membros conciliam por lei o direito à proteção de dados com a liberdade de expressão e informação, inclusive tratamento para fins jornalísticos e de expressão acadêmica, artística ou literária, **prevendo isenções ou derrogações** quando necessárias.
- Princípios: licitude, lealdade e transparência; limitação de finalidade; minimização; exatidão; limitação de armazenamento; integridade e confidencialidade; responsabilização (accountability).
- Direitos: acesso, retificação, apagamento ("direito de ser esquecido"), limitação, portabilidade, oposição. Notificação de violação à autoridade em até **72 horas**.
- DPO (encarregado) é obrigatório em certos casos.

### 7. Privacy by design / by default e Security by design
- **Privacy by design**: privacidade incorporada desde a concepção, **ao longo de todo o ciclo de vida** do produto, serviço, processo (proativo, não reativo; privacidade como padrão; privacidade incorporada ao design; funcionalidade total, soma positiva; segurança de ponta a ponta; visibilidade e transparência; respeito pelo usuário). Sete princípios de Ann Cavoukian.
- **Privacy by default**: a configuração padrão já é a mais protetora; os dados pessoais são **automaticamente protegidos** sem que o usuário precise agir (ex.: coletar só o necessário, perfil privado por padrão).
- **Security by design**: segurança considerada **desde o início** (requisitos e design) e em todo o ciclo de vida de desenvolvimento (SDLC), não "depois" como remendo. Exemplos: modelagem de ameaças na fase de design, mínimo privilégio, defesa em profundidade, falha segura.
- Na LGPD, a ideia está no princípio da prevenção/segurança e no art. 46 (medidas de segurança desde a fase de concepção do produto ou serviço até sua execução).

## Itens da prova comentados

**Item 53 – Gabarito oficial: C**
> Quando o tratamento de dados pessoais for realizado para fins exclusivamente jornalísticos e artísticos, a Lei Geral de Proteção de Dados Pessoais não é aplicável.

Certo. Está na lista de exceções do art. 4º. Cuidado: o fim **acadêmico** também é exceção, mas com ressalva (arts. 7º e 11 se aplicam). Se o item dissesse "fins exclusivamente acadêmicos, a LGPD não é aplicável", seria uma pegadinha.

**Item 66 – Gabarito oficial: C**
> O titular dos dados pessoais tem direito a obter do controlador, em relação aos dados do titular por ele tratados, anonimização a qualquer momento e mediante requisição.

Certo, conforme o caput do art. 18 ("a qualquer momento e mediante requisição") e o inciso de anonimização, bloqueio ou eliminação. *Ponto de atenção*: tecnicamente o direito de anonimização refere-se a dados desnecessários, excessivos ou tratados em desconformidade; a banca cobrou a leitura do caput e considerou certo.

**Item 67 – Gabarito oficial: E**
> A multa simples, de 5% do faturamento da pessoa jurídica de direito privado, grupo ou conglomerado no Brasil no seu último exercício, excluídos os tributos, limitada, no total, a R$ 50.000.000 por infração constitui sanção administrativa aplicável pela autoridade nacional aos agentes de tratamento de dados em razão das infrações cometidas às normas previstas nessa lei.

Errado. O percentual é **até 2%**, não 5%. O restante (excluídos tributos, teto de R$ 50 milhões por infração) está correto.

**Item 68 – Gabarito oficial: C**
> O Conselho Diretor da Autoridade Nacional de Proteção de Dados (ANPD) será composto de 5 diretores, incluído o diretor-presidente.

Certo. Art. 55-D da LGPD.

**Item 69 – Gabarito oficial: E**
> O encarregado é a pessoa natural ou jurídica, de direito público ou privado, que realiza o tratamento de dados pessoais em nome do controlador.

Errado. Essa é a definição de **operador**. O encarregado é a pessoa indicada pelo controlador e operador para atuar como **canal de comunicação** com titulares e ANPD. Troca clássica de definições dos agentes.

**Item 70 – Gabarito oficial: E**
> Anonimização é o tratamento por meio do qual um dado perde a possibilidade de associação, direta ou indireta, a um indivíduo, senão pelo uso de informação adicional mantida separadamente pelo controlador em ambiente controlado e seguro.

Errado. O trecho "senão pelo uso de informação adicional mantida separadamente..." é a definição de **pseudonimização**. Na anonimização, o dado perde a possibilidade de associação de forma que não se reverte com meios razoáveis. Versão certa: cortar o trecho final.

**Item 71 – Gabarito oficial: C**
> O GDPR é um regulamento do direito europeu a respeito de privacidade e proteção de dados pessoais, aplicável a todos os indivíduos na União Europeia e Espaço Econômico Europeu.

Certo. Descrição padrão do GDPR.

**Item 72 – Gabarito oficial: X (ANULADO)**
> Para o tratamento efetuado para fins jornalísticos ou para fins de expressão acadêmica, artística ou literária, os Estados-membros podem estabelecer isenções ou derrogações se tais ações forem necessárias para conciliar o direito à proteção de dados pessoais com a liberdade de expressão e informação.

Anulado. Não há justificativa oficial neste material; o motivo provável é a redação do art. 85 do GDPR, que diz que os Estados-membros **preveem** (devem prever) por lei a conciliação e as isenções, enquanto o item usa "podem", o que gera divergência de leitura entre "dever" e "faculdade". Trate como hipótese.

**Item 73 – Gabarito oficial: E**
> O referido regulamento complementa a Diretiva de Proteção de Dados Pessoais de 1995 (95/46/CE).

Errado. O GDPR **revoga** a Diretiva 95/46/CE. Versão certa: "...revoga a Diretiva...".

**Item 74 – Gabarito oficial: E**
> O regulamento em questão aplica-se ao tratamento de dados pessoais por meios total ou parcialmente automatizados, mas não ao tratamento por meios não automatizados de dados pessoais contidos em ficheiros ou a eles destinados.

Errado. Aplica-se **também** ao tratamento não automatizado de dados que façam parte de um ficheiro (arquivo estruturado) ou a ele se destinem. A pegadinha está no "mas não".

**Item 94 – Gabarito oficial: E**
> O princípio security by design deve ser implementado após a fase de design do ciclo de vida de desenvolvimento de um produto.

Errado. "By design" significa **desde a concepção/design**, não depois. Segurança tardia sai mais cara e menos eficaz.

**Item 95 – Gabarito oficial: C**
> Privacy by design visa garantir a privacidade do usuário ao longo de todo o ciclo de vida de uma aplicação, serviço ou processo de negócio, ao passo que privacy by default visa garantir que os dados pessoais sejam automaticamente protegidos.

Certo. By design = ciclo de vida inteiro; by default = proteção automática no padrão.

## Pegadinhas do Cebraspe neste tema
- **Trocar definições** de agentes (encarregado x operador x controlador) e de técnicas (anonimização x pseudonimização).
- **Troca de números**: 2% x 5% x 4%; R$ 50 mi; 5 diretores.
- **"Complementa" x "revoga"** (GDPR e diretiva de 1995).
- "**mas não**" inserido para inverter uma regra (GDPR e tratamento não automatizado).
- Exceções do art. 4º: jornalístico/artístico (fora), acadêmico (fora, com ressalva).
- "Depois", "somente", "sempre" em itens de by design.

## Para ir além
- Bases legais (art. 7º e 11), consentimento, legítimo interesse, tratamento de dados de crianças, poder público (arts. 23 a 30).
- Relatório de impacto (RIPD), incidente de segurança e comunicação à ANPD, transferência internacional.
- Responsabilidade e ressarcimento de danos; responsabilidade solidária de controlador e operador (art. 42).
- GDPR: bases legais, DPIA, direitos do titular, multas de 20 milhões de euros/4%.
- Resoluções da ANPD (dosimetria, comunicação de incidentes, encarregado).
