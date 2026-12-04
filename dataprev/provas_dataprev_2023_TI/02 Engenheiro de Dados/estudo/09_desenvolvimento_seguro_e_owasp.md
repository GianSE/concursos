# 09 – Ciclo de Vida de Desenvolvimento Seguro, Análise Dinâmica e OWASP Top 10

Itens: 114, 115, 116, 117, 118, 119, 120 (7 itens)

## O que estudar

- SDL / SSDLC: fases e atividades de segurança em cada fase
- Modelagem de ameaças (STRIDE)
- Análise estática (SAST) x dinâmica (DAST) x interativa (IAST) x composição (SCA)
- OWASP Top 10 – 2021: lista e o que cada categoria prega
- Prevenção de SQL injection

## Teoria

### 1. Ciclo de vida de desenvolvimento seguro (ex.: Microsoft SDL)

Segurança integrada em **todas** as fases, não só no fim.

| Fase | Atividades de segurança |
|---|---|
| Treinamento | Capacitar equipe em segurança |
| Requisitos | Requisitos de segurança e privacidade, classificação, análise de risco inicial |
| Design/Projeto | Princípios de design seguro, **modelagem de ameaças**, redução da superfície de ataque |
| **Implementação** | **Padrões de codificação segura**, uso de ferramentas aprovadas, **análise estática (SAST)**, revisão de código, testes unitários, gerenciamento de dependências |
| Verificação/Testes | **Análise dinâmica (DAST)**, fuzzing, testes de penetração, revisão de superfície de ataque |
| Liberação | Revisão final de segurança, **plano de resposta a incidentes e definição do time/grupo responsável**, arquivar |
| Suporte/Manutenção/Resposta | **Execução** do plano de resposta a incidentes (o time já deve existir), gestão de vulnerabilidades e patches, monitoramento |

**Modelagem de ameaças**: identificar ameaças, vulnerabilidades e contramedidas sobre um sistema ou **componente**, apoiando a **seleção de controles/recursos de segurança**. Técnica comum: STRIDE (Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege).

### 2. Análise estática x dinâmica

| | Estática (SAST) | Dinâmica (DAST) |
|---|---|---|
| Executa o software? | **Não** (analisa código-fonte/binário) | **Sim** (software em execução) |
| Visão | Caixa-branca; revisa **todo** o código | Caixa-preta; só o que é exercitado |
| Quando | Cedo (codificação) | Mais tarde (testes/homologação) |
| Acha | Padrões inseguros no código, secrets, SQLi por fluxo de dados | Falhas de runtime: **exceções não tratadas**, erros de configuração, autenticação/sessão, injeção explorável, vazamento em mensagens de erro |
| Limitação | Falsos positivos; não vê comportamento em runtime | Cobertura depende dos testes/entradas |

Além de SAST/DAST: **IAST** (instrumentação em runtime), **SCA** (dependências vulneráveis), revisão manual, pentest, fuzzing.

Nos testes de segurança da fase de implementação é **comum e recomendado** usar soluções de **análise de código** (SAST, linters de segurança), e não apenas testes manuais.

### 3. OWASP Top 10 – 2021

| Posição | Categoria | Ideia central |
|---|---|---|
| A01 | Broken Access Control (Quebra de controle de acesso) | Usuário age fora de suas permissões |
| A02 | Cryptographic Failures (Falhas criptográficas) | Dados sensíveis sem/mal protegidos |
| A03 | **Injection** | Entrada não confiável interpretada como comando (SQL, NoSQL, OS, LDAP, XSS agora aqui) |
| A04 | **Insecure Design** (Design inseguro) | Falta de controles de segurança no **projeto/arquitetura**; modelagem de ameaças, padrões seguros, ciclo de vida seguro |
| A05 | Security Misconfiguration | Configurações padrão/incompletas |
| A06 | Vulnerable and Outdated Components | Bibliotecas desatualizadas |
| A07 | Identification and Authentication Failures | Falhas de autenticação |
| A08 | Software and Data Integrity Failures | Atualizações/pipelines sem verificação de integridade |
| A09 | Security Logging and Monitoring Failures | Falta de logs e alertas |
| A10 | Server-Side Request Forgery (SSRF) | Servidor induzido a requisitar recursos arbitrários |

**Prevenção de SQL injection (A03)**: consultas **parametrizadas (prepared statements)**, ORMs usados corretamente, validação de entrada positiva (allow-list), escape específico como último recurso e **uso de LIMIT e outros controles SQL dentro das consultas para evitar a divulgação em massa de registros em caso de injeção**. Esta última recomendação consta na seção de prevenção da categoria **Injection**, não na de Insecure Design.

```python
# Errado: concatenação
cur.execute("SELECT * FROM clientes WHERE id = " + entrada)
# Certo: parametrizado
cur.execute("SELECT * FROM clientes WHERE id = %s", (entrada,))
```

## Itens da prova comentados

**Item 114 – Gabarito: CERTO**
"Durante a fase de implementação, são aplicados padrões de codificação e testes."
Comentário: na implementação aplicam-se padrões de codificação segura, revisão e testes (inclusive análise estática).

**Item 115 – Gabarito: CERTO**
"A modelagem de ameaças pode ser aplicada no componente de um software, para apoiar a seleção de recursos de segurança."
Comentário: a modelagem de ameaças pode ser feita no sistema todo ou em componentes, e apoia a escolha de controles.

**Item 116 – Gabarito: ERRADO**
"A fase de implementação contempla a aplicação de testes de segurança sem o uso de soluções para análise de código."
Comentário: a implementação contempla testes de segurança **com** o uso de ferramentas de análise de código (análise estática etc.). Versão certa: "... com o uso de soluções para análise de código".

**Item 117 – Gabarito: ERRADO**
"Na fase de suporte e manutenção, deve ser estabelecido um time ou grupo responsável por respostas a incidentes de segurança."
Comentário: ponto de atenção. Linha provável da banca (modelo tipo Microsoft SDL): o **plano de resposta a incidentes** e o time/contatos responsáveis devem ser **estabelecidos antes**, na fase de **liberação** (release), para que, quando o produto estiver em operação (fase de resposta/suporte), já se possa agir. Na fase de suporte e manutenção o time apenas **executa** o plano; criá-lo ali seria tarde demais. Versão certa: "Na fase de liberação, deve ser estabelecido um time ou grupo responsável por respostas a incidentes de segurança". Gabarito oficial mantido (E).

**Item 118 – Gabarito: ERRADO**
"Na análise dinâmica, é possível revisar todo o código-fonte sem a necessidade de execução do software."
Comentário: descreve a análise **estática**. A dinâmica **exige execução** do software.

**Item 119 – Gabarito: CERTO**
"Durante a análise dinâmica, é possível identificar exceções que não foram tratadas."
Comentário: erros de runtime, como exceções não tratadas, aparecem na execução.

**Item 120 – Gabarito: ANULADO (X)**
"Insecure design recomenda o uso de LIMIT e outros controles SQL para prevenir a divulgação em massa de registros em caso de injeção de SQL."
Comentário: item anulado. Segundo o OWASP Top 10 2021, a recomendação de usar LIMIT e outros controles SQL consta na prevenção da categoria **A03 Injection**, e não em **A04 Insecure Design**; por isso, como redigido, o item seria errado. O motivo oficial da anulação não consta do material disponível, então não tenho como afirmar qual foi. Para estudo, memorize a associação LIMIT -> Injection.

## Pegadinhas do Cebraspe neste tema

- Trocar **estática por dinâmica** (executa ou não o software).
- Itens com "sem o uso de" ferramentas, que invertem a boa prática.
- Associar uma recomendação à categoria OWASP errada (Injection x Insecure Design).
- Atividades de segurança colocadas na fase errada do ciclo de vida (item 117: o time de resposta é estabelecido na liberação, não no suporte).

## Para ir além

- OWASP Top 10 2021 completo com exemplos e prevenção de cada categoria; OWASP ASVS, Cheat Sheets, SAMM.
- OWASP Top 10 para APIs; XSS, CSRF, SSRF em detalhe.
- Microsoft SDL, BSIMM, NIST SSDF (SP 800-218), DevSecOps (SAST/DAST/SCA no pipeline CI/CD).
- Gestão de segredos, SBOM, assinatura de artefatos.
- STRIDE, árvores de ataque, DREAD.
