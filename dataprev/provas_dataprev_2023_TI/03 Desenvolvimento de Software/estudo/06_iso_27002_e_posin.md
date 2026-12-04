# 06 – ABNT NBR ISO/IEC 27002:2022 e Política de Segurança da Informação (POSIN)

Itens: **74, 75, 76, 77, 78, 79, 92, 93** (8 itens).

## O que estudar

- Estrutura da 27002:2022: 93 controles em 4 temas (Organizacionais, Pessoas, Físicos, Tecnológicos); atributos.
- Controles que caíram: acesso privilegiado, informação de autenticação, criptografia e gestão de chaves, acesso ao código-fonte, perímetros de segurança física.
- POSIN: conteúdo, responsabilidades, conformidade, aprovação e revisão.

## Teoria

### Estrutura da ISO/IEC 27002:2022
É um **guia de boas práticas** (controles e orientações de implementação), não é certificável (a certificação é da 27001). A versão 2022 reorganizou os controles em **4 temas**: 5 Organizacionais (37 controles), 6 Pessoas (8), 7 Físicos (14), 8 Tecnológicos (34), total 93. Os verbos das orientações: "**deve**" indica o que a norma recomenda fortemente; "pode" admite flexibilidade. Em prova, atenção a afirmações absolutas que contrariem o texto.

### Acesso privilegiado (controle 8.2)
Direitos de acesso privilegiado (administrador, root) devem ser **restritos e controlados**. Orientações típicas: processo formal de autorização; identificar usuários que precisam de privilégio por sistema; conceder **conforme necessidade de uso e evento a evento** (princípio do mínimo privilégio); **estabelecer requisitos para expiração** do acesso privilegiado; usar identidade distinta da de uso comum; competências verificadas; registrar e analisar uso.

### Informação de autenticação (controle 5.17)
Senhas e outros segredos: alocação por processo formal; senha **temporária** entregue de forma segura e trocada no primeiro uso; verificar identidade antes de fornecer substituição; **evitar** envio por mensagens de **terceiros** ou **correio eletrônico sem proteção (texto claro)**; usuários confirmam recebimento; senhas padrão de fornecedores alteradas após instalação.

### Criptografia e gestão de chaves (controle 8.24)
A **política de uso de criptografia** deve definir: abordagem da organização, nível de proteção conforme análise de riscos, **proteção de informações em dispositivos/mídias móveis e em transmissão em linhas de comunicação**, gestão de chaves, papéis, padrões e algoritmos.
A **gestão de chaves** cobre geração, armazenamento, distribuição, uso, troca, **revogação, recuperação, destruição** e arquivamento. Chaves **comprometidas** devem ser tratadas na política (revogadas/desativadas e, quando for o caso, **destruídas**); mantém-se registro e auditoria das atividades. Arquivar chaves antigas (para decifrar dados históricos) é diferente de nunca destruir chave comprometida.

### Acesso ao código-fonte (controle 8.4)
Acesso de leitura e escrita ao código-fonte, ferramentas de desenvolvimento e bibliotecas deve ser **gerenciado e restrito por necessidade**, com **privilégio mínimo**: **não** dar acesso irrestrito às bibliotecas de código a todos os desenvolvedores *nem a nenhum grupo* por conveniência (incluindo suporte); usar gerência de configuração, controle de versão, registros de acesso (log) e autorização para alterações.

### Segurança física (7.1 perímetros; 7.3 escritórios e instalações)
Perímetros de segurança física: definir limites e **níveis de resistência** conforme requisitos; barreiras físicas sólidas; áreas de acesso controlado. Sobre **portas corta-fogo**: devem ter **alarme, ser monitoradas e testadas junto com as paredes** para estabelecer o nível de resistência exigido, e operar conforme normas de incêndio locais, de modo a funcionar de forma segura (fail-safe).

### Mídias e transporte
Controles sobre mídias de armazenamento (7.10) tratam do transporte seguro (rastreamento, proteção física, lacre). A política de criptografia, porém, trata de **proteger com criptografia** informações em mídias móveis e em trânsito; a **lacração e rastreamento** são medidas complementares, não substitutas "opcionais".

### POSIN
A Política de Segurança da Informação é o documento de mais alto nível (controle 5.1), **aprovado pela direção**, publicado e comunicado, **revisado a intervalos planejados** ou em mudanças significativas. Deve ser **consistente com a estratégia de negócio** e **estar em conformidade** com legislação, regulamentos, contratos e boas práticas. Conteúdo típico: definição de segurança da informação, objetivos, princípios, **atribuição de responsabilidades gerais e específicas** (papéis e competências), processos de exceção e tratamento de desvios, referências a políticas específicas. A alta administração aprova e dá suporte, mas as responsabilidades **constam** da POSIN.

## Itens da prova comentados

**Item 74 – Gabarito: CERTO.**
"Os direitos concedidos a usuários com acessos privilegiados são restritos e controlados, sendo necessário ter requisitos para expirar esse tipo de acesso."
Reflete a orientação do controle de direitos de acesso privilegiado.

**Item 75 – Gabarito: CERTO.**
"No gerenciamento de informações, deve ser evitado o uso de mensagens de correio eletrônico de terceiros para o fornecimento de informações temporárias de autenticação secreta de usuários."
A norma orienta evitar terceiros ou e-mail em texto claro para passar autenticação temporária.

**Item 76 – Gabarito: ERRADO.**
"Uma política de gerenciamento de chaves deve estabelecer a forma apropriada de lidar com chaves comprometidas: deve-se manter registro e auditoria das atividades que tenham relação com o gerenciamento de chaves e não se deve jamais destruir chaves comprometidas, as quais devem ser somente arquivadas."
O erro está em "jamais destruir... somente arquivadas". A política deve prever o tratamento de chaves comprometidas, incluindo revogação/desativação e destruição. O registro e auditoria estão corretos. Versão certa: "...chaves comprometidas devem ser tratadas conforme a política (revogadas e, quando apropriado, destruídas), mantendo-se registro e auditoria."

**Item 77 – Gabarito: ERRADO.**
"O controle de acesso a código-fonte de programas deve ser vedado à maioria dos times de tecnologia, exceto ao time de suporte, que deve ter acesso irrestrito às bibliotecas de programa-fonte."
A norma pede acesso **restrito e baseado em necessidade**, sem acesso irrestrito para nenhum grupo; o suporte não é exceção automática. Versão certa: "O acesso ao código-fonte deve ser estritamente controlado, concedido por necessidade de trabalho, com privilégios mínimos e registro."

**Item 78 – Gabarito: ERRADO.**
"No desenvolvimento de uma política para criptografia, o uso de criptografia no transporte de mídias móveis é opcional, desde que, para o transporte, as mídias sejam lacradas e rastreadas durante todo o tempo em que estiverem em trânsito."
A política de criptografia deve tratar a proteção de informações em mídias móveis e em trânsito; não se declara o uso "opcional" como regra, por lacre e rastreio. Ponto de atenção: a decisão de usar criptografia vem da análise de riscos, mas a banca interpretou o item como errado ao tornar a criptografia "opcional" substituível por lacre/rastreamento. Versão certa: "A política deve estabelecer o uso de criptografia para proteger informações em mídias móveis e em trânsito, de acordo com o nível de proteção exigido pelo risco."

**Item 79 – Gabarito: CERTO.**
"Em um perímetro de segurança física, as portas corta-fogo devem ser providas de alarme e monitoramentos e devem ser testadas em conjunto com as paredes, a fim de se estabelecer o nível de resistência exigido."
Orientação do controle de perímetros de segurança física.

**Item 92 – Gabarito: CERTO.**
"Uma POSIN deve estar em conformidade com a legislação vigente, com as normas pertinentes, com os requisitos regulamentares e contratuais e com as melhores práticas de segurança da informação."
Conformidade é requisito básico da política.

**Item 93 – Gabarito: ERRADO.**
"Competências e responsabilidades, apesar de serem importantes, não devem constar da POSIN, pois sua definição é restrita à alta administração da organização."
Papéis e responsabilidades **devem constar** da política (a alta direção os atribui e aprova, mas isso não os exclui do documento).

## Pegadinhas do Cebraspe neste tema

- Transformar uma recomendação em **absoluto** ("jamais", "somente", "irrestrito", "vedado a todos", "opcional").
- Item copiado da norma com **uma palavra trocada** (destruir/arquivar, restrito/irrestrito).
- Misturar **quem aprova** (alta direção) com **o que consta no documento**.
- Medida compensatória ("lacre e rastreio") apresentada como substituta de controle principal (criptografia).

## Para ir além

- Diferença 27001 (requisitos, SGSI, certificável) x 27002 (controles/guia) x 27005 (riscos) x 27701 (privacidade).
- Controles novos de 2022 (ex.: inteligência de ameaças, segurança em nuvem, DLP, monitoramento de atividades, codificação segura, prevenção de vazamento, mascaramento de dados).
- Gestão de acesso: ciclo de vida de identidades, revisão periódica de direitos, MFA, segregação de funções.
- Classificação da informação, descarte de mídias, mesa e tela limpas, controles de entrada física, trabalho remoto.
- Criptografia: simétrica x assimétrica, PKI, assinatura digital, ciclo de vida de chaves, HSM.
- Normativos brasileiros de POSIN (ex.: decretos e instruções do GSI) e LGPD (Lei 13.709/2018) em relação à segurança.
