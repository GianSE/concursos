# 06 – NIST Cybersecurity Framework e resposta a incidentes (NIST SP 800-61)

Itens da prova: 84, 85, 93, 94 (4 itens).

## O que estudar

- NIST CSF (versão 1.1, vigente em 2023): cinco funções, categorias, perfis, níveis de implementação.
- Natureza do CSF: voluntário, baseado em risco, funções **não sequenciais**.
- NIST SP 800-61 (Computer Security Incident Handling Guide): ciclo de vida da resposta a incidentes.
- Atividades de cada fase, em especial lições aprendidas.

## Teoria

### NIST CSF 1.1: as cinco funções

| Função | Objetivo | Exemplos de categorias |
|---|---|---|
| **Identify (Identificar)** | Desenvolver **entendimento organizacional para gerenciar o risco de segurança cibernética** a sistemas, pessoas, ativos, dados e capacidades | Gestão de ativos, ambiente de negócio, governança, avaliação de riscos, estratégia de gestão de riscos, cadeia de suprimentos |
| **Protect (Proteger)** | Implementar salvaguardas | Controle de acesso, conscientização e treinamento, segurança de dados, processos de proteção, manutenção, tecnologia de proteção |
| **Detect (Detectar)** | Descobrir eventos de segurança | Anomalias e eventos, monitoramento contínuo, processos de detecção |
| **Respond (Responder)** | Agir sobre incidente detectado | Planejamento de resposta, comunicações, análise, mitigação, melhorias |
| **Recover (Recuperar)** | Restaurar capacidades e serviços | Planejamento de recuperação, melhorias, comunicações |

Memorize: **I-P-D-R-R**. Observação para estudo futuro: o CSF 2.0 (2024) acrescentou a função **Govern (Governar)**, totalizando seis. Em prova de 2023, valem as cinco.

**As funções não formam sequência.** Devem ser executadas de forma **concorrente e contínua** para formar uma cultura operacional que trata o risco dinâmico. A ordem I-P-D-R-R é lógica de apresentação, não passo a passo obrigatório. (A ideia de "cultura operacional que aborda o risco dinâmico" está no próprio texto do framework, o erro do item 85 foi a palavra "sequência".)

Outros componentes: **Núcleo (Core)** com funções, categorias e subcategorias com referências informativas; **Níveis de implementação (Tiers 1 a 4)**: parcial, informado sobre risco, repetível, adaptável; **Perfis (Profiles)**: atual e alvo.

### NIST SP 800-61 (Rev. 2): ciclo de vida da resposta a incidentes

Quatro fases:

```
1. Preparation  ->  2. Detection & Analysis  ->  3. Containment, Eradication & Recovery  ->  4. Post-Incident Activity
        ^_____________________________ realimentação (lições aprendidas) _______________________________|
```

| Fase | Atividades típicas |
|---|---|
| **Preparação** | Política e plano de resposta, equipe (CSIRT), ferramentas, treinamento, prevenção (patches, hardening) |
| **Detecção e análise** | Fontes de precursores e indicadores, análise, documentação, priorização, notificação |
| **Contenção, erradicação e recuperação** | Escolher estratégia de contenção, coletar evidências, identificar o atacante, eliminar causa, restaurar sistemas |
| **Atividade pós-incidente** | **Lições aprendidas** (reunião), uso dos dados coletados do incidente (métricas), retenção de evidências |

Observação: versões recentes do guia (Rev. 3, 2025) foram realinhadas ao CSF 2.0 e mudam essa estrutura. Para provas de 2023, valem as quatro fases da Rev. 2.

## Itens da prova comentados

### Item 84 — Gabarito: C
**Enunciado:** Das cinco funções do framework de segurança cibernética do NIST, a função identificar é aquela que é destinada a desenvolver um entendimento organizacional para a gestão dos riscos de segurança cibernética.

**Comentário:** Correto. É a descrição oficial da função Identify.

### Item 85 — Gabarito: E
**Enunciado:** As cinco funções principais do referido framework estabelecem uma sequência de execução para formar uma cultura operacional que aborda o risco dinâmico de segurança cibernética.

**Comentário:** Errado. As funções devem ser executadas **concorrente e continuamente**, e **não** em sequência. Versão certa: "As cinco funções... devem ser executadas de forma concorrente e contínua para formar uma cultura operacional..."

### Item 93 — Gabarito: X (anulado)
**Enunciado:** De acordo com o NIST SP 800-61, duas das ações que são tomadas na etapa postpincident activity são: a identificação de controles que detectaram o incidente; e o levantamento de métricas e KPI's.

**Comentário:** Anulado pela banca. O motivo oficial não consta nos arquivos que recebi; levantamentos plausíveis, **sem confirmação**: (a) o texto traz grafia truncada ("postpincident"); (b) as ações listadas (identificar controles que detectaram o incidente, levantar métricas e KPIs) não correspondem literalmente ao texto do guia, que fala em lições aprendidas, uso dos dados do incidente e retenção de evidências, embora sejam compatíveis em espírito com a fase pós-incidente. Seu aprendizado: na fase pós-incidente, o foco é **aprender e melhorar** (lessons learned, métricas, evidências).

### Item 94 — Gabarito: C
**Enunciado:** O guia NIST SP 800-61 (computer security incident handling guide) define quatro etapas a serem projetadas para apoiar tanto no planejamento quanto durante uma crise: preparation; detection and analysis; containment, eradication, and recovery; e post-incident activity.

**Comentário:** Correto, são as quatro fases da Rev. 2.

## Pegadinhas do Cebraspe neste tema

- "Sequência" ou "etapas fixas" para as funções do CSF (são concorrentes).
- Trocar a descrição de uma função por outra (Identify = entendimento para gerir riscos; Protect = salvaguardas).
- Número de fases do 800-61 (quatro, não seis como no modelo PICERL do SANS) e fusão de "contenção, erradicação e recuperação" numa só fase.
- Confundir 800-61 com ISO 27035.

## Para ir além

- Comparar 800-61 (4 fases) com SANS PICERL (6 fases: preparation, identification, containment, eradication, recovery, lessons learned) e com ISO/IEC 27035.
- CSF 2.0 e a função Govern; perfis e tiers.
- NIST SP 800-53 (catálogo de controles), 800-30 (riscos), 800-37 (RMF).
- Estrutura de CSIRT/ETIR, classificação e priorização de incidentes, cadeia de custódia.
- Indicadores: MTTD, MTTR; IoC x IoA.
