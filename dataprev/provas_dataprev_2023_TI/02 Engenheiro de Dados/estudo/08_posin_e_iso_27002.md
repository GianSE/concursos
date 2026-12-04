# 08 – POSIN e ABNT NBR ISO/IEC 27002:2022

Itens: 109, 110, 111, 112, 113 (5 itens)

## O que estudar

- Política de Segurança da Informação (POSIN/PSI): conteúdo, aprovação, conformidade
- Estrutura da ISO/IEC 27002:2022 (4 temas: organizacionais, pessoas, físicos, tecnológicos)
- Controles: segurança física, acesso privilegiado, criptografia, mídias removíveis

## Teoria

### 1. POSIN / política de segurança da informação

Documento de alto nível que declara a direção e o comprometimento da organização com a segurança da informação. Boas práticas (ISO 27001/27002; no setor público federal, Decreto/IN do GSI e a PNSI):

- é **aprovada pela direção/alta administração**, publicada e comunicada a pessoal e partes interessadas relevantes;
- é **analisada criticamente** em intervalos planejados e quando houver mudanças significativas;
- deve estar **em conformidade** com legislação, normas pertinentes, requisitos regulamentares e contratuais e boas práticas;
- contém: definição de segurança da informação, objetivos ou princípios, **atribuição de responsabilidades e competências** (papéis) pela gestão da segurança, regras de tratamento de exceções e de sanções, referência a políticas específicas (por tema).

Ou seja: a alta direção **aprova e apoia**, mas as **competências e responsabilidades constam** da política e envolvem todos os níveis (usuários, gestores, TI, segurança).

### 2. ISO/IEC 27002:2022 – visão geral

Código de práticas com **93 controles** em 4 temas: **Organizacionais**, **Pessoas**, **Físicos** e **Tecnológicos**. Atributos: tipo de controle (preventivo, detectivo, corretivo), propriedades de segurança (C, I, D), conceitos de cibersegurança, capacidades operacionais, domínios de segurança.

Controles relacionados aos itens da prova (descritos sem numeração):

- **Perímetros de segurança física**: definir e usar perímetros para proteger áreas com informações e ativos; paredes, portas, controle de entrada. Diretriz: **portas corta-fogo** do perímetro devem ter **alarme, ser monitoradas e testadas junto com as paredes** para estabelecer o nível de resistência exigido (e operar de forma segura contra falhas, conforme códigos locais).
- **Direitos de acesso privilegiado**: a alocação e o uso de acessos privilegiados devem ser **restritos e gerenciados**: identificar quem precisa, conceder conforme necessidade e eventos, **manter requisitos para expiração** do acesso privilegiado, usar identidades distintas das de uso regular, registrar/analisar uso.
- **Uso de criptografia**: definir **regras** (política específica de tema) para uso efetivo de criptografia e gestão de chaves. A política considera a abordagem da direção, identificação do nível de proteção, **criptografia de informações em dispositivos móveis, mídias de armazenamento removíveis e em transmissão** etc.
- **Transferência física de mídias**: proteger durante o transporte (lacre, rastreamento, criptografia) conforme classificação.

## Itens da prova comentados

**Item 109 – Gabarito: CERTO**
"Uma POSIN deve estar em conformidade com a legislação vigente, com as normas pertinentes, com os requisitos regulamentares e contratuais e com as melhores práticas de segurança da informação."
Comentário: princípio básico de conformidade da política.

**Item 110 – Gabarito: ERRADO**
"Competências e responsabilidades, apesar de serem importantes, não devem constar da POSIN, pois sua definição é restrita à alta administração da organização."
Comentário: a POSIN **deve** definir competências e responsabilidades (atribuições de papéis), e estas não se restringem à alta administração; abrangem todos.

**Item 111 – Gabarito: CERTO**
"Em um perímetro de segurança física, as portas corta-fogo devem ser providas de alarme e monitoramentos e devem ser testadas em conjunto com as paredes, a fim de se estabelecer o nível de resistência exigido."
Comentário: diretriz do controle de perímetros de segurança física da ISO 27002.

**Item 112 – Gabarito: CERTO**
"Os direitos concedidos a usuários com acessos privilegiados são restritos e controlados, sendo necessário ter requisitos para expirar esse tipo de acesso."
Comentário: diretriz do controle de direitos de acesso privilegiado (restringir, gerenciar, expiração).

**Item 113 – Gabarito: ERRADO**
"No desenvolvimento de uma política para criptografia, o uso de criptografia no transporte de mídias móveis é opcional, desde que, para o transporte, as mídias sejam lacradas e rastreadas durante todo o tempo em que estiverem em trânsito."
Comentário: a política de criptografia deve tratar da criptografia de informações em mídias removíveis e em transmissão; lacre e rastreamento são controles complementares, não substituem a criptografia nem a tornam "opcional" por padrão. Ponto de atenção: o que decide é a classificação e a análise de risco, mas o item afirma opcionalidade condicionada de forma incorreta.

## Pegadinhas do Cebraspe neste tema

- Frases que dizem que algo importante "não deve constar" ou "é restrito à alta administração".
- Detalhes literais da norma (portas corta-fogo, expiração de acesso privilegiado): leia as diretrizes dos controles, não só os títulos.
- Trocar "deve" por "opcional" ou "pode ser dispensado".
- Itens que combinam controles diferentes (lacre/rastreio x criptografia).

## Para ir além

- Os 93 controles agrupados por tema e a correspondência com a ISO 27001:2022 (Anexo A); declaração de aplicabilidade (SoA).
- Novos controles de 2022 (inteligência de ameaças, segurança na nuvem, prevenção de vazamento de dados, codificação segura, gestão de configuração, exclusão de informações, mascaramento, monitoramento de atividades, filtragem web, continuidade das TIC).
- Classificação da informação, controle de acesso (mínimo privilégio, segregação de funções), gestão de chaves, BCP/DRP.
- LGPD (Lei 13.709/2018): princípios, bases legais, direitos dos titulares, papéis (controlador, operador, encarregado), incidentes.
- Legislação federal de segurança da informação (PNSI e atos do GSI/PR) para o setor público.
