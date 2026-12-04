# 01 – Legislação: LAI, Delitos Informáticos, Marco Civil e Direito Digital

Itens desta prova: **51, 52, 54, 76, 77** (5 itens).

## O que estudar
- Lei de Acesso à Informação (Lei 12.527/2011): transparência ativa e passiva, prazos, classificação de sigilo, cadeia de recursos.
- Lei de Delitos Informáticos (Lei 12.737/2012, "Lei Carolina Dieckmann", com penas alteradas pela Lei 14.155/2021): invasão de dispositivo informático (art. 154-A do Código Penal) e regra de ação penal (art. 154-B).
- Marco Civil da Internet (Lei 12.965/2014): princípios, direitos dos usuários, guarda de registros, responsabilidade de provedores, neutralidade de rede.
- Direito digital aplicado: biometria como dado pessoal sensível, consentimento, tempo de guarda, IP como identificador.

## Teoria

### 1. Lei de Acesso à Informação (LAI)
- Regra: **acesso é a regra, sigilo é a exceção**. O pedido não precisa de motivação.
- Transparência **ativa** (órgão divulga por iniciativa própria, ex.: portal) x **passiva** (resposta a pedidos).
- Prazo de resposta: imediato se possível; senão até **20 dias**, prorrogáveis por mais **10**, com justificativa.
- Classificação de sigilo: reservada (5 anos), secreta (15 anos), ultrassecreta (25 anos, prorrogável uma vez).
- **Cadeia de recursos (informação NÃO classificada)**, em termos gerais:
  1. pedido ao órgão;
  2. recurso à autoridade hierarquicamente superior;
  3. recurso à **Controladoria-Geral da União (CGU)**;
  4. recurso à **Comissão Mista de Reavaliação de Informações (CMRI)**, que é a **última instância administrativa**.
- Para informação classificada, a CGU também pode atuar, mas a CMRI decide sobre classificação em grau máximo.
- Macete: CGU = penúltima instância; CMRI = "máxima instância recursal".

### 2. Lei de Delitos Informáticos
- Crime: **invadir dispositivo informático alheio**, conectado ou não à rede, com o fim de obter, adulterar ou destruir dados/informações sem autorização, ou instalar vulnerabilidades para obter vantagem ilícita (art. 154-A CP). Também pune produzir/oferecer dispositivo ou programa destinado a permitir a invasão.
- Ação penal: em regra **pública condicionada à representação** da vítima (art. 154-B CP).
- Exceção: procede-se **sem representação (incondicionada)** se o crime for cometido contra:
  - administração pública direta ou indireta de qualquer dos Poderes (União, Estados, DF, Municípios) ou
  - **empresas concessionárias de serviços públicos**.
- Há causas de aumento de pena (ex.: prejuízo econômico, divulgação a terceiros, vítima autoridade pública).
- A Lei 12.737 também tipificou a interrupção de serviço telemático/informação de utilidade pública (art. 266 CP) e a falsificação de cartão (art. 298 CP).

### 3. Marco Civil da Internet
Pilares: **liberdade de expressão, privacidade, neutralidade de rede**.

| Tema | Regra |
|---|---|
| Direitos do usuário | Inviolabilidade da intimidade e vida privada; sigilo do fluxo de comunicações; **não suspensão da conexão, salvo por débito diretamente decorrente de sua utilização**; manutenção da qualidade contratada |
| Guarda de registros de conexão | Provedor de conexão: **1 ano**, em ambiente controlado e seguro |
| Guarda de registros de acesso a aplicações | Provedor de aplicações constituído como pessoa jurídica com atividade econômica: **6 meses** |
| Responsabilidade por conteúdo de terceiros | Provedor só responde civilmente se, após **ordem judicial específica**, não tomar providências (exceção: divulgação não consentida de cenas de nudez/sexo, que exige apenas notificação) |
| Neutralidade | Tratamento isonômico dos pacotes de dados, sem distinção por conteúdo, origem, destino, serviço ou aplicação |

Nota: o regime de responsabilidade dos provedores foi objeto de debate no STF; para prova de 2023 vale o texto da lei.

### 4. Direito digital: biometria e IP
- Biometria (digital, face, íris) é **dado pessoal sensível** (LGPD, art. 5º II): exige base legal adequada, geralmente consentimento específico e destacado, ou outra hipótese legal.
- Boa prática: **termo de concessão/consentimento** assinado, finalidade clara, segurança, e **prazo de guarda definido**. Encerrada a finalidade/relação, os dados devem ser **eliminados** (salvo hipóteses legais de conservação). "Guarda indeterminada" é contrária ao princípio da necessidade.
- **Endereço IP**: identifica um ponto na rede; para o direito digital é uma forma de **identificação virtual** (e, ligado a registros de conexão, pode identificar o usuário; a LGPD o trata como dado pessoal quando permite identificar uma pessoa).

## Itens da prova comentados

**Item 51 – Gabarito oficial: E**
> No âmbito da Lei de Acesso à Informação, a Controladoria-Geral da União é a máxima instância recursal administrativa para os casos em que for negado o acesso à informação não classificada como sigilosa.

Errado. A CGU é uma instância intermediária; negado o acesso também pela CGU, cabe recurso à **Comissão Mista de Reavaliação de Informações (CMRI)**, que é a máxima instância recursal administrativa. Versão certa: "...a CGU é a instância recursal que antecede a CMRI...".

**Item 52 – Gabarito oficial: E**
> De acordo com a Lei de Delitos Informáticos, no crime de invadir dispositivo informático alheio, procede-se mediante representação se o crime for cometido contra empresa concessionária de serviço público.

Errado. A regra é a representação, mas a **exceção** é justamente o crime contra administração pública (direta ou indireta) ou contra **empresas concessionárias de serviço público**: aí a ação é pública incondicionada (não depende de representação). Versão certa: "...procede-se mediante representação, salvo se cometido contra empresa concessionária de serviço público".

**Item 54 – Gabarito oficial: C**
> O Marco Civil da Internet assegura ao usuário a não suspensão da sua conexão à internet, salvo por débito diretamente decorrente de sua utilização.

Certo. Reprodução quase literal do rol de direitos do usuário (art. 7º). Atenção ao "diretamente decorrente de sua utilização": débito de outra natureza não autoriza suspensão.

**Item 76 – Gabarito oficial: E**
> É recomendável que as empresas que desejem fazer uso de processos de biometria implementem e colham assinaturas de seus funcionários e(ou) usuários em documento específico de "termo de concessão" referente aos dados biométricos que serão coletados e armazenados, devendo o tempo de guarda desses dados ser sempre indeterminado, pois, após o encerramento da relação entre as partes, a empresa não precisa eliminar os dados biométricos coletados.

Errado. A primeira parte (termo de concessão) está certa; o erro está em "sempre indeterminado" e "não precisa eliminar". O tempo de guarda deve ser **determinado e justificado**, e os dados devem ser eliminados ao fim da finalidade/relação (salvo obrigação legal). Pegadinha clássica: item certo no começo, errado no fim.

**Item 77 – Gabarito oficial: C**
> Para o direito digital, o IP constitui uma forma de identificação virtual.

Certo. O IP (com data/hora e porta) é o principal elemento de identificação do usuário na rede, usado em perícia e em requisições judiciais de registros.

## Pegadinhas do Cebraspe neste tema
- **Troca de instância**: trocar CMRI por CGU (ou vice-versa) como "última instância".
- **Exceção virar regra** (ou o contrário) em ação penal condicionada/incondicionada.
- Palavras absolutas: "sempre", "não precisa", "nunca" em itens de guarda de dados.
- Itens com primeira metade certa e segunda errada.
- Prazos e números: 20+10 dias (LAI), 1 ano / 6 meses (MCI), 5/15/25 anos (sigilo).

## Para ir além
- Decreto 7.724/2012 (regulamenta a LAI no Executivo federal); Lei 13.709/2018 (LGPD) – ver arquivo 02.
- MCI: neutralidade (Decreto 8.771/2016), responsabilidade de provedores (art. 19 e exceção do art. 21), requisição de registros por ordem judicial.
- Código Penal: estelionato eletrônico (art. 171 §2º-A, Lei 14.155/2021), furto mediante fraude eletrônica.
- Marco Civil x LGPD: base legal e dados de navegação.
- Provas digitais e cadeia de custódia (conceito: preservar integridade, hash, registro de quem manuseou).
