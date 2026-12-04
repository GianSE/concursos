# 09 - Segurança da informação: POSIN, TLS/SSH, controle de acesso, AES e ICP-Brasil

Itens da prova: **111 a 120** (10 itens).

## O que estudar
- Política de Segurança da Informação (POSIN): conteúdo, responsabilidades, conformidade.
- TLS x SSL; SSH e métodos de autenticação.
- Controle de acesso e princípio do privilégio mínimo; OWASP Top 10 (Broken Access Control).
- Criptografia simétrica x assimétrica; cifra de bloco x fluxo; AES.
- Certificado digital, ICP-Brasil, assinatura digital.

## Teoria

### 1. POSIN
Documento de alto nível que expressa a direção da organização. Deve estar **alinhado à legislação, normas, requisitos regulamentares e contratuais e boas práticas** (ABNT NBR ISO/IEC 27001 e 27002). Conteúdo típico: objetivos, escopo, princípios, **papéis, competências e responsabilidades** (de todos, não só da alta direção), consequências de violação, referências a normas específicas. É aprovada pela alta direção, mas a **responsabilidade é de todos**.

### 2. TLS e SSH
- **SSL** (obsoleto) -> **TLS** (1.2/1.3), evolução com diferenças em handshake, derivação de chaves, MAC (HMAC), alertas e cipher suites; **não são idênticos** (SSL 3.0 e anteriores estão em desuso por falhas como POODLE).
- **SSH**: acesso remoto seguro (porta 22). Métodos de autenticação: **senha**, **chave pública** (usuário + chave pública autorizada em `authorized_keys`), host-based, keyboard-interactive/MFA, certificados.

### 3. Controle de acesso e privilégio mínimo
- **Privilégio mínimo**: usuários/processos têm só o acesso necessário. Controles de acesso devem **negar por padrão** e fazer valer a **propriedade do registro** (cada usuário só cria/lê/atualiza/exclui os **seus** registros), e não conceder acesso irrestrito.
- OWASP Top 10 (2021) A01 Broken Access Control: exemplos: violação do privilégio mínimo/negação por padrão, acesso a recursos de outros usuários (IDOR), **os controles deveriam impor propriedade do registro** em vez de aceitar que qualquer usuário crie, leia, atualize ou exclua qualquer registro.

### 4. AES
- Cifra **simétrica de bloco** (blocos de 128 bits; chaves de 128, 192 ou 256 bits; 10/12/14 rodadas), padrão NIST (FIPS 197), Rijndael.
- Rápida e eficiente em **software e hardware** (instruções AES-NI).
- Modos de operação: ECB (evitar), CBC, CTR, GCM.
- "Cifra de fluxo" é outra categoria (RC4, ChaCha20). A resistência à força bruta vem do **tamanho da chave**, não de ser fluxo ou bloco.

### 5. Certificado digital e ICP-Brasil
- Certificado: documento eletrônico que vincula uma identidade a uma **chave pública**, assinado por uma AC. Contém: dados do titular, **chave pública**, número de série, validade, algoritmo, assinatura da AC. A **chave privada nunca está no certificado**; é mantida em sigilo pelo titular (token, cartão, HSM).
- Hierarquia ICP-Brasil: AC-Raiz (ITI) -> ACs -> ARs.
- **Assinatura digital**: garante **autenticidade, integridade e não repúdio** (hash + chave privada). **Sigilo/confidencialidade** exige criptografar o conteúdo (assinatura sozinha não faz). Textos da ICP-Brasil costumam listar também "confiabilidade" entre os atributos.

## Itens da prova comentados

**111 - Gabarito: CERTO (C)**
> Uma POSIN deve estar em conformidade com a legislação vigente, com as normas pertinentes, com os requisitos regulamentares e contratuais e com as melhores práticas de segurança da informação.

Correto.

**112 - Gabarito: ERRADO (E)**
> Competências e responsabilidades, apesar de serem importantes, não devem constar da POSIN, pois sua definição é restrita à alta administração da organização.

Papéis e responsabilidades devem constar da POSIN.

**113 - Gabarito: ERRADO (E)**
> No caso do TLS (transport layer security), as regras de autenticação são idênticas às do SSL (secure socket layer).

TLS é evolução do SSL e muda o processo (handshake, MAC, suites); não são idênticas.

**114 - Gabarito: CERTO (C)**
> O SSH (secure shell) suporta método de autenticação baseado em nome de usuário e chave pública.

Correto.

**115 - Gabarito: CERTO (C)**
> A violação do princípio de privilégio mínimo está relacionada a um recurso que deveria estar protegido, mas está disponível para qualquer pessoa.

Gabarito oficial certo, seguindo o OWASP (quebra de controle de acesso: acesso além do permitido). Ponto de atenção: em sentido estrito, privilégio mínimo trata de conceder só o necessário, e recurso aberto a todos é um caso extremo da violação.

**116 - Gabarito: ERRADO (E)**
> Para reduzir vulnerabilidades, os controles de acesso devem liberar a propriedade do registro para que usuário possa criar, ler, atualizar ou excluir qualquer registro.

Os controles devem **impor** a propriedade do registro: o usuário só opera nos seus registros. Liberar acesso a qualquer registro é a vulnerabilidade.

**117 - Gabarito: CERTO (C)**
> O AES, devido as suas características, é considerado eficiente tanto em software quanto em hardware.

Correto.

**118 - Gabarito: ERRADO (E)**
> O AES, por ser considerado um algoritmo de cifra de fluxo, é resistente a ataques de força bruta.

AES é cifra de **bloco**. A resistência à força bruta decorre do espaço de chaves (128/192/256 bits).

**119 - Gabarito: ERRADO (E)**
> Entre as informações que estão dentro de um certificado digital da ICP-Brasil, a chave privada do titular é a mais importante.

A chave privada **não** está no certificado; no certificado está a chave **pública**.

**120 - Gabarito: CERTO (C)**
> No âmbito da ICP-Brasil, a assinatura digital possui autenticidade, integridade, confiabilidade e o não repúdio.

Gabarito oficial certo. Ponto de atenção: tecnicamente a assinatura não garante sigilo; a banca seguiu a lista de propriedades usada nos materiais da ICP-Brasil.

## Pegadinhas do Cebraspe neste tema
- "Idênticas", "somente", "restrita à alta administração".
- Chave privada x pública no certificado.
- Cifra de bloco x fluxo; confundir resistência a força bruta com tipo de cifra.
- Verbo invertido: "liberar" no lugar de "restringir/impor".

## Para ir além
- ABNT NBR ISO/IEC 27001/27002:2022 (temas organizacional, pessoas, físico, tecnológico), 27005, 27701.
- OWASP Top 10 2021 completo; SQL injection, XSS, CSRF.
- RSA, ECC, Diffie-Hellman, SHA-2/3, HMAC, PKI, CRL/OCSP, tipos A1/A3/S1 de certificado ICP-Brasil, MP 2.200-2/2001.
- LGPD (Lei 13.709/2018), Política Nacional de Segurança da Informação, MFA, Zero Trust.
