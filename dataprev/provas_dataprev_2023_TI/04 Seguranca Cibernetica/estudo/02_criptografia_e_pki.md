# 02 – Criptografia, assinatura digital e certificação digital

Itens da prova: 61, 62, 63, 64, 65, 69, 71 (7 itens).

## O que estudar

- Princípios: confidencialidade, integridade, disponibilidade, autenticidade, irretratabilidade (não repúdio).
- Criptografia simétrica x assimétrica (chave pública): uso de cada chave e o que cada uma garante.
- Algoritmos: DES, 3DES, AES, Blowfish, RSA etc., com tamanhos de bloco e de chave.
- Hash e assinatura digital.
- Certificado digital X.509, ICP-Brasil, autoridade certificadora.

## Teoria

### Princípios (CIDAN)

| Princípio | Significado | O que ajuda |
|---|---|---|
| Confidencialidade | Só quem é autorizado lê | Cifragem |
| Integridade | Dado não foi alterado | Hash, MAC, assinatura |
| Disponibilidade | Dado/serviço acessível quando preciso | Redundância, backup, anti-DDoS |
| Autenticidade | A origem é quem diz ser | Assinatura, certificado, MAC |
| Irretratabilidade (não repúdio) | O autor não pode negar a autoria | Assinatura digital com chave privada |

Criptografia **não** entrega disponibilidade. Ao contrário, perder a chave pode tornar o dado indisponível.

### Simétrica x assimétrica

| | Simétrica | Assimétrica (chave pública) |
|---|---|---|
| Chaves | **Uma** chave compartilhada | **Par**: pública e privada |
| Velocidade | Rápida | Lenta |
| Problema central | Distribuição da chave | Custo computacional |
| Exemplos | AES, DES, 3DES, Blowfish, RC4, ChaCha20 | RSA, ECC, ElGamal, Diffie-Hellman (acordo de chaves) |
| Uso típico | Cifrar volume de dados | Troca de chaves, assinatura, certificados |

Na prática combinam-se (criptografia **híbrida**, como no TLS): a assimétrica negocia/protege a chave de sessão e a simétrica cifra os dados.

Regras de uso da chave assimétrica:

- **Confidencialidade:** cifra com a **pública do destinatário**; só a **privada** dele decifra.
- **Assinatura (autenticidade, integridade, não repúdio):** assina com a **privada do remetente**; qualquer um verifica com a **pública**.

### Algoritmos simétricos para memorizar

| Algoritmo | Bloco | Chave | Observações |
|---|---|---|---|
| DES | 64 bits | 56 bits efetivos | Considerado inseguro (força bruta) |
| 3DES | 64 bits | 112/168 bits | Bloco pequeno, em descontinuação |
| **AES** | **128 bits** | 128, 192 ou 256 bits | Padrão atual (Rijndael, NIST) |
| **Blowfish** | 64 bits | **32 a 448 bits** (variável) | Bruce Schneier, 1993; livre de patente, rápido; sucedido pelo Twofish |
| RC4 | fluxo | 40–2048 bits | Cifra de fluxo, abandonada |

Blocos de 64 bits têm limitações (ataques de colisão tipo Sweet32), por isso DES/3DES/Blowfish são considerados inseguros para muitas aplicações. O AES não tem esse problema.

### Hash e assinatura digital

- **Hash** (SHA-256, SHA-3): resumo de tamanho fixo, irreversível. Garante integridade.
- **Assinatura digital**: calcula o hash do documento e o cifra com a chave privada do signatário. Garante **integridade, autenticidade e não repúdio**. **Não garante confidencialidade**: o documento continua legível, a menos que seja também cifrado.

### Certificado digital X.509

- Documento eletrônico que **vincula uma identidade a uma chave pública**, assinado por uma Autoridade Certificadora (AC).
- Campos típicos: versão, número de série, algoritmo de assinatura, emissor, validade, titular (subject), **chave pública do titular**, extensões, assinatura da AC.
- **Nunca contém a chave privada**, que fica só com o titular (token, cartão, HSM ou arquivo protegido).
- Cadeia de confiança: AC raiz, ACs intermediárias, certificado final. Revogação por LCR (CRL) ou OCSP.
- No Brasil: ICP-Brasil (MP 2.200-2/2001).

## Itens da prova comentados

### Item 61 — Gabarito: C
**Enunciado:** Utilizando algoritmo de chave pública, a criptografia pode implementar o princípio da autenticidade e o da irretratabilidade ou não repúdio.

**Comentário:** Correto. Cifrando/assinando com a chave privada, só o dono poderia ter gerado aquele conteúdo: autenticidade e não repúdio.

### Item 62 — Gabarito: E
**Enunciado:** Em uma conexão criptografada, o princípio da disponibilidade é, de fato, atingido.

**Comentário:** Errado. A conexão criptografada protege a **confidencialidade** (e, com MAC, a integridade). Disponibilidade não é atingida pela cifragem. Versão certa: "...o princípio da confidencialidade é atingido."

### Item 63 — Gabarito: C
**Enunciado:** Blowfish é uma cifra simétrica de blocos que utiliza chave com tamanho variável de 32 bits a 448 bits e que foi criada como alternativa gratuita e rápida aos algoritmos criptográficos existentes.

**Comentário:** Correto. Todas as características batem (simétrica, bloco de 64 bits, chave de 32 a 448 bits, criada por Schneier como alternativa livre ao DES).

### Item 64 — Gabarito: E
**Enunciado:** AES é um método de criptografia de cifra em bloco, de tamanho de 64 bits, considerado inseguro para muitas aplicações.

**Comentário:** Errado. O AES usa bloco de **128 bits** e é considerado seguro. A descrição "64 bits, inseguro para muitas aplicações" cabe em DES/3DES/Blowfish. Versão certa: "AES é cifra de bloco de 128 bits, considerada segura (chaves de 128, 192 ou 256 bits)."

### Item 65 — Gabarito: E
**Enunciado:** Em algoritmo de criptografia simétrica, a mensagem cifrada com chave pública pode somente ser decifrada pela sua chave privada correspondente.

**Comentário:** Errado. "Chave pública/privada" é característica da criptografia **assimétrica**. Na simétrica existe uma chave única. Versão certa: troque "simétrica" por "assimétrica".

### Item 69 — Gabarito: C
**Enunciado:** Segundo o padrão X.509, o certificado digital não deve conter a chave privada do usuário.

**Comentário:** Correto. O certificado contém a chave pública. A chave privada é secreta.

### Item 71 — Gabarito: E
**Enunciado:** A assinatura digital em um documento garante a confidencialidade dos dados.

**Comentário:** Errado. Assinatura garante integridade, autenticidade e não repúdio. Confidencialidade exige cifrar o conteúdo.

## Pegadinhas do Cebraspe neste tema

- Trocar "simétrica" por "assimétrica" (e vice-versa) em frases sobre chave pública/privada.
- Atribuir a uma garantia o princípio errado: assinatura = confidencialidade, cifra = disponibilidade.
- Trocar números: bloco do AES (128), chave do Blowfish (32–448), DES (56).
- Dizer que o certificado inclui a chave privada.

## Para ir além

- Modos de operação de cifras de bloco: ECB, CBC, CTR, GCM.
- Diffie-Hellman e troca de chaves; perfect forward secrecy.
- Funções de hash e colisões (MD5 e SHA-1 quebrados).
- TLS 1.2/1.3, handshake, certificados de servidor.
- ICP-Brasil: tipos de certificado (A1, A3), carimbo do tempo, formatos de assinatura (CAdES, PAdES, XAdES).
- Esteganografia, MAC/HMAC, gerenciamento e custódia de chaves.
