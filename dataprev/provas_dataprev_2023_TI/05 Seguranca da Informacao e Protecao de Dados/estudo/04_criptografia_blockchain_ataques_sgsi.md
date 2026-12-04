# 04 – Criptografia, Blockchain, Ataques, SGSI e Recuperação de Desastres

Itens desta prova: **75, 78, 79, 80, 81, 82** (6 itens).

## O que estudar
- Criptografia simétrica x assimétrica; hash; assinatura digital; certificado digital/ICP-Brasil.
- Blockchain: conceito, propriedades, consenso.
- Ataques: phishing x man-in-the-middle (MITM) e outros.
- SGSI e ciclo PDCA (Deming).
- Plano de recuperação de desastres (DRP): tipos de teste.

## Teoria

### 1. Criptografia: simétrica x assimétrica
| Característica | Simétrica | Assimétrica (chave pública/privada) |
|---|---|---|
| Chaves | **Uma só**, compartilhada | **Par** de chaves: pública e privada |
| Cifrar / decifrar | Mesma chave | Uma cifra, a **outra** decifra |
| Velocidade | Rápida (bulk data) | Lenta |
| Problema central | Distribuição segura da chave | Gestão/confiança nas chaves públicas |
| Exemplos | AES, 3DES, ChaCha20, (DES, RC4 obsoletos) | RSA, ECC, ElGamal, Diffie-Hellman (troca de chaves) |

Usos do par de chaves:
- **Confidencialidade**: cifro com a chave **pública do destinatário**; só a privada dele decifra.
- **Autenticidade/não repúdio (assinatura digital)**: assino (hash) com a **minha privada**; qualquer um verifica com minha pública.
- Na prática usa-se **criptografia híbrida**: assimétrica para trocar uma chave de sessão simétrica (como no TLS).
- **Hash** (SHA-256, SHA-3): função unidirecional, saída de tamanho fixo; garante **integridade**, não é cifra (não tem chave, não é reversível).

Atalho de prova: "usa duas chaves" = **assimétrica**. "Simétrica" = chave única.

### 2. Blockchain
Definição clássica (NIST IR 8202): livro-razão **distribuído ponto a ponto (P2P)**, protegido por **criptografia**, **apenas anexado** (append-only), **praticamente imutável**, atualizável **apenas por consenso** das partes.
- Blocos ligados por hash do bloco anterior; alterar um bloco exige refazer os seguintes.
- Mecanismos de consenso: prova de trabalho (PoW), prova de participação (PoS) etc.
- Tipos: pública (permissionless) e privada/consorciada (permissioned).
- Limitações: escalabilidade, consumo energético (PoW), privacidade x transparência, conflito com direito ao apagamento (LGPD/GDPR).

### 3. Ataques: phishing x MITM
- **Phishing**: engenharia social, geralmente por e-mail/site falso, para **enganar a vítima e obter credenciais/dados**. Variantes: spear phishing (alvo específico), whaling (executivos), smishing (SMS), vishing (voz), pharming (redirecionamento DNS).
- **Man-in-the-middle (homem no meio)**: o atacante se **coloca entre dois usuários/sistemas válidos**, intercepta e pode **alterar ou bloquear** mensagens, passando-se por uma das partes. Contramedidas: TLS com validação de certificado, HSTS, autenticação mútua.
- Outros que costumam cair: DoS/DDoS, ransomware, SQL injection, XSS, spoofing, sniffing, replay, força bruta, keylogger, rootkit, botnet.

### 4. SGSI e ciclo de Deming (PDCA)
- **PDCA**: Plan (planejar), Do (fazer), Check (verificar), Act (agir). Base da **melhoria contínua**.
- Em SGSI (ISO/IEC 27001): Plan = estabelecer o SGSI (escopo, política, análise e tratamento de riscos); Do = implementar e operar; Check = monitorar e analisar criticamente; Act = manter e melhorar (ações corretivas e preventivas).
- Dá uma abordagem de **prevenção e correção de falhas**. Observação: a edição 2013 e a 2022 da ISO/IEC 27001 não exigem formalmente o PDCA no texto, mas ele segue sendo o modelo conceitual consagrado e é como a banca cobra.

### 5. Recuperação de desastres (DR) e tipos de teste
Plano de recuperação de desastres (DRP) deve ser testado periodicamente. Tipos comuns de teste, do mais simples ao mais completo:
1. **Revisão/checklist** do plano (leitura e conferência);
2. **Passo a passo (walkthrough)/mesa**: equipe discute o plano cenário a cenário;
3. **Simulação**: cenário simulado, sem interromper operação;
4. **Teste paralelo**: ativa o ambiente de recuperação em paralelo à produção;
5. **Interrupção total (full interruption)**: desliga a produção de verdade e opera pelo ambiente de DR.
- Há também a etapa de **acompanhamento (follow-up)**: um grupo é designado para verificar problemas que precisem ser resolvidos e alterações a serem feitas no ambiente de recuperação de desastres, depois do teste.
- Métricas: **RTO** (tempo máximo tolerável para restaurar), **RPO** (perda máxima de dados tolerável, em tempo), **MTD/MTPD**. Sites: hot, warm, cold.

## Itens da prova comentados

**Item 75 – Gabarito oficial: C**
> O ciclo de Deming, modelo de implementação de um sistema de gestão de segurança da informação (SGSI), garante a melhoria contínua e oferece uma abordagem de prevenção e de correção de falhas encontradas.

Certo. PDCA = melhoria contínua, com ações corretivas e preventivas. *Ponto de atenção*: "garante" é forte, mas a banca aceitou por ser a descrição padrão do modelo.

**Item 78 – Gabarito oficial: C**
> A criptografia de chave pública e privada é um método no qual são utilizadas duas chaves, uma para cifrar e outra para decifrar a mensagem.

Certo. É a definição da criptografia assimétrica.

**Item 79 – Gabarito oficial: E**
> A criptografia que utiliza as duas chaves (pública e privada) é também conhecida como criptografia simétrica.

Errado. Duas chaves = **assimétrica**. Simétrica usa uma única chave.

**Item 80 – Gabarito oficial: C**
> No teste de acompanhamento, um grupo é designado para verificar quaisquer problemas que necessitem ser resolvidos e quaisquer alterações que devam ser feitas no ambiente de recuperação de desastres.

Certo. Descreve a etapa de acompanhamento (follow-up) do teste do plano de DR: registrar falhas, corrigir e ajustar o ambiente/plano. Os nomes dos tipos de teste variam entre autores; a lógica (testar, depois tratar achados) é o que sustenta a resposta.

**Item 81 – Gabarito oficial: C**
> Blockchain é um livro-razão distribuído ponto a ponto, protegido por criptografia, apenas anexado, praticamente imutável, que pode ser atualizado apenas por consenso das partes ou com o acordo entre elas.

Certo. Definição do NIST IR 8202.

**Item 82 – Gabarito oficial: E**
> Denomina-se phishing a ação de o agente do ataque colocar-se entre a comunicação de dois usuários válidos, interceptar as mensagens enviadas, passando-se por uma das partes, e poder alterá-las ou bloqueá-las.

Errado. Isso descreve **man-in-the-middle**. Phishing é fraude por engenharia social para obter dados da vítima.

## Pegadinhas do Cebraspe neste tema
- Trocar **simétrica x assimétrica** (e "duas chaves" = assimétrica).
- **Definição de um ataque colada no nome de outro** (phishing x MITM).
- Confundir hash com criptografia; assinatura digital usa **privada para assinar** e **pública para verificar**.
- Blockchain: palavras "imutável" (a banca usa "praticamente imutável") e "consenso".
- Terminologia de testes de DR: leia o conceito, não só o nome.

## Para ir além
- ICP-Brasil, certificado digital, cadeia de certificação, PKI, CRL/OCSP; TLS handshake.
- Algoritmos: tamanhos de chave, AES-128/256, RSA 2048, ECC; modos de operação (CBC, GCM).
- Ataques a hash: colisão, rainbow tables, salting.
- ISO/IEC 27001 e 27002:2022 (organização dos controles em 4 temas: organizacionais, pessoas, físicos, tecnológicos); ISO 22301 (continuidade).
- BIA, RTO/RPO, estratégias de backup (3-2-1), tipos de backup (completo, incremental, diferencial).
