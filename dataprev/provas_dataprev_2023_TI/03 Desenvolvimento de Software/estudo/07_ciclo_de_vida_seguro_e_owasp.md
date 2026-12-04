# 07 – Ciclo de vida de desenvolvimento seguro (SSDLC) e OWASP Top 10

Itens: **80, 81, 82, 83, 84, 89, 90, 91** (8 itens). Item 90 foi **anulado**.

## O que estudar

- Fases de um SDLC seguro: treinamento, requisitos, design, implementação, verificação/testes, release, suporte/resposta.
- Modelagem de ameaças (STRIDE), revisão de código, SAST/DAST, plano de resposta a incidentes.
- OWASP Top 10 (edição 2021): as 10 categorias e a prevenção típica de cada.

## Teoria

### SSDLC (referência: Microsoft SDL e modelos equivalentes)
Segurança embutida em **todas** as fases, não só no final:

| Fase | Atividades de segurança típicas |
|---|---|
| Treinamento | Capacitação em segurança para as equipes |
| Requisitos | Requisitos de segurança e privacidade, classificação de riscos |
| **Design** | **Definir a arquitetura/estrutura geral de segurança**, superfície de ataque, **modelagem de ameaças**, princípios de design seguro |
| **Implementação** | **Padrões de codificação segura**, uso de ferramentas aprovadas, **análise estática (SAST)**, **revisão de código**, testes unitários de segurança |
| Verificação/testes | DAST, fuzzing, testes de penetração, revisão da superfície de ataque |
| Release | Revisão final de segurança, **plano de resposta a incidentes** pronto, arquivamento |
| Suporte/Resposta | Executar o plano de resposta, correções (patches), monitoramento de vulnerabilidades |

**Modelagem de ameaças**: identificar ativos, fronteiras de confiança, ameaças e mitigações. Pode ser feita no **sistema todo ou em um componente**, e subsidia a **escolha de recursos/controles de segurança**. STRIDE: Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege.

Pontos frequentes: **testes de segurança incluem ferramentas automatizadas de análise de código** (SAST); **revisão de código** é atividade de implementação/verificação, não de design; o **time/plano de resposta a incidentes** precisa estar definido **antes da liberação** (e é executado na fase de resposta/suporte).

### OWASP Top 10 – 2021
| Código | Categoria | Ideia e prevenção |
|---|---|---|
| A01 | Broken Access Control | Usuário age fora de sua permissão. Negar por padrão, validar no servidor, *deny by default* |
| A02 | **Cryptographic Failures** | Falta/erro de cripto em dados sensíveis. Classificar dados, cifrar em trânsito (TLS) e em repouso, algoritmos fortes, gerência de chaves, hash de senha (bcrypt/Argon2) |
| A03 | **Injection** | SQLi, XSS, comandos. Consultas parametrizadas, validação, **uso de LIMIT e outros controles SQL para evitar divulgação em massa de registros** em caso de SQLi |
| A04 | **Insecure Design** | Falhas de **projeto**, não de implementação. Modelagem de ameaças, padrões de design seguro, arquiteturas de referência, *threat modeling*, limites de recursos por usuário |
| A05 | **Security Misconfiguration** | Configuração insegura: **contas e senhas padrão habilitadas**, mensagens de erro verbosas, recursos desnecessários, cabeçalhos faltando. Hardening, processo repetível |
| A06 | Vulnerable and Outdated Components | Dependências vulneráveis/desatualizadas. Inventário, SCA, atualizar |
| A07 | Identification and Authentication Failures | Senhas fracas, sem MFA, sessão mal gerida |
| A08 | Software and Data Integrity Failures | Atualizações/CI/CD sem verificação de integridade, desserialização insegura |
| A09 | Security Logging and Monitoring Failures | Sem logs/alertas; ataque não detectado |
| A10 | **Server-Side Request Forgery (SSRF)** | Servidor faz requisições a destinos fornecidos pelo atacante. Prevenção: segmentar rede, **bloquear (negar por padrão) acesso a recursos internos exceto os realmente necessários**, validar URLs com lista de permissão |

Dica: a edição 2021 consolidou XSS dentro de Injection (A03). O Top 10 é "documento de conscientização", ordenado por risco/incidência.

## Itens da prova comentados

**Item 80 – Gabarito: CERTO.**
"A modelagem de ameaças pode ser aplicada no componente de um software, para apoiar a seleção de recursos de segurança."
Pode ser aplicada a sistema, aplicação ou componente e orienta a escolha de controles.

**Item 81 – Gabarito: CERTO.**
"Durante a fase de implementação, são aplicados padrões de codificação e testes."
Implementação inclui padrões de codificação segura e testes (unitários, análise de código).

**Item 82 – Gabarito: ERRADO.**
"A fase de implementação contempla a aplicação de testes de segurança sem o uso de soluções para análise de código."
Na implementação usam-se justamente soluções de análise de código (SAST) além de outros testes. Versão certa: "...contempla testes de segurança com o uso de soluções de análise de código."

**Item 83 – Gabarito: ERRADO.**
"A fase de design prevê a definição da estrutura geral do software relacionado à segurança e a realização de revisões de código."
A primeira parte é de design; **revisão de código** pertence à implementação/verificação (o código ainda nem existe no design). Versão certa: "A fase de design prevê a definição da estrutura geral de segurança e a modelagem de ameaças."

**Item 84 – Gabarito: ERRADO.**
"Na fase de suporte e manutenção, deve ser estabelecido um time ou grupo responsável por respostas a incidentes de segurança."
Ponto de atenção. Na linha dos modelos de SDL, o **plano de resposta a incidentes (e a equipe responsável)** é estabelecido **antes**, na fase de release/liberação; na fase de suporte/resposta ele é *executado*. Daí a banca considerar errado dizer que o time "deve ser estabelecido" na fase de suporte e manutenção. Versão certa: "Antes da liberação (fase de release) deve ser definido o plano e a equipe de resposta a incidentes, que atua na fase de suporte e manutenção."

**Item 89 – Gabarito: CERTO.**
"Security misconfiguration indica que a aplicação pode estar vulnerável devido à utilização de contas e senhas default que estão habilitadas e ainda não foram alteradas."
Contas e senhas padrão ativas são exemplo clássico de configuração insegura (A05).

**Item 90 – Gabarito: ANULADO (X).**
"Insecure design recomenda o uso de LIMIT e outros controles SQL para prevenir a divulgação em massa de registros em caso de injeção de SQL."
Pela documentação OWASP 2021, a recomendação de LIMIT/controles SQL para evitar divulgação em massa em caso de SQLi pertence à categoria **Injection (A03)**, não a Insecure Design (A04); assim, o item parecia errado. A banca anulou; não há como afirmar o motivo oficial (possivelmente divergência de edição/redação do material da OWASP). Para estudo, mantenha: LIMIT -> Injection.

**Item 91 – Gabarito: ERRADO.**
"Cryptographic failures tem como diretiva de prevenção bloquear o acesso a recursos internos de um ambiente, exceto aos recursos que realmente necessitem ser públicos, como websites disponíveis para a Internet."
Essa é a prevenção de **SSRF** (segmentação/negar por padrão). Para Cryptographic Failures, a prevenção é classificar dados, cifrar em trânsito e em repouso, usar algoritmos e chaves fortes e não guardar dados sensíveis sem necessidade.

## Pegadinhas do Cebraspe neste tema

- **Trocar a prevenção de uma categoria OWASP pela de outra** (itens 90 e 91): decore o par "categoria -> medida característica".
- Atividade colocada na **fase errada** (revisão de código em design, time de incidentes em suporte).
- "Sem o uso de ferramentas" / "somente manual": segurança moderna usa automação.
- Ficar atento à **edição** (Top 10 2021 x 2017).

## Para ir além

- Microsoft SDL (as 7 práticas), OWASP SAMM, BSIMM, NIST SSDF (SP 800-218), DevSecOps.
- OWASP ASVS e Cheat Sheets; OWASP Top 10 for APIs; Top 10 2017 para comparação.
- Exemplos de código: SQL injection (concatenação x `PreparedStatement`), XSS (escape/CSP), CSRF (token).
- Gerenciamento de segredos, SBOM, verificação de dependências.
- Resposta a incidentes (preparação, detecção, contenção, erradicação, recuperação, lições aprendidas).
