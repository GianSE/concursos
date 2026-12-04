# 04 - DevSecOps e GitLab (CI/CD)

Itens da prova: **71, 72, 81, 82, 83, 84** (6 itens). Itens 83 anulado.

## O que estudar
- DevOps x DevSecOps; "shift left"; automação de segurança no pipeline (SAST, DAST, SCA, secrets scanning, scan de container/IaC).
- Segurança da cadeia de fornecimento de software (supply chain), SBOM.
- GitLab: repositório, branches, merge request, pipeline, stages, jobs, runners, artifacts, cache, variáveis, `.gitlab-ci.yml`.

## Teoria

### 1. DevSecOps
Integra segurança em **todo o ciclo** DevOps (plan, code, build, test, release, deploy, operate, monitor), em vez de uma verificação final no perímetro. Princípios:
- **Shift left**: testar segurança cedo.
- **Automatizar** verificações e barreiras (quality/security gates) para não frear a entrega; checagem manual lenta é que atrasa e gera falhas.
- Responsabilidade compartilhada (dev, sec, ops).
- Inclui riscos da **cadeia de fornecimento** (dependências, imagens, bibliotecas de terceiros).

| Técnica | Quando | O que faz |
|---|---|---|
| SAST | Código/commit | Análise estática do código-fonte |
| SCA | Build | Vulnerabilidades em dependências |
| DAST | Aplicação rodando | Testa de fora, como atacante |
| IAST | Em teste | Instrumentação interna |
| Secret detection | Commit | Acha senhas/chaves no repositório |

### 2. GitLab
```yaml
stages: [build, test, deploy]
build-job:
  stage: build
  script: [ "mvn package" ]
  artifacts:
    paths: [ target/*.jar ]   # passado para jobs de estágios seguintes
    expire_in: 1 week
test-job:
  stage: test
  script: [ "mvn test" ]
```
- **Pipeline**: conjunto de jobs organizados em stages, definido em `.gitlab-ci.yml`.
- **Job**: unidade de trabalho (scripts).
- **Runner**: agente que **executa os jobs** (shell, Docker, Kubernetes). Não versiona código; o versionamento é do Git/repositório.
- **Merge Request (MR)**: pedido para mesclar uma branch de origem (source) em uma branch alvo (target), com revisão, discussão e execução de pipeline.
- **Artefatos**: arquivos produzidos por um job, armazenados e **compartilhados com jobs seguintes** (por padrão de estágios anteriores, ou via `dependencies`/`needs`) e baixáveis pela interface.
- **Cache**: reaproveita dependências entre execuções (diferente de artefato).
- Na tela de um job é possível ver o log, **cancelar, tentar novamente (retry)** e também **apagar o log/artefatos** (erase), dentro das permissões.

## Itens da prova comentados

**71 - Gabarito: ERRADO (E)**
> O DevSecOps deve evitar que o ciclo de trabalho do DevOps fique muito lento, observando sempre a segurança da aplicação e a infraestrutura, e, para isso, um dos cuidados que se deve ter é evitar automatizar barreiras de segurança, o que pode inserir pontos de fragilidade no software, comprometendo a segurança e o tempo de desenvolvimento.

Inverte a lógica: o cuidado é **automatizar** as barreiras de segurança; deixá-las manuais é que torna o processo lento e frágil.

**72 - Gabarito: CERTO (C)**
> O DevSecOps trata de segurança integrada, e não da segurança que funciona no perímetro em torno de aplicativos e dados, a qual também inclui a identificação dos riscos que estão envolvidos na cadeia de fornecimento do software.

Segurança embutida no ciclo e atenta à supply chain.

**81 - Gabarito: ERRADO (E)**
> O runner tem como função a execução de pipelines e o versionamento automático do código-fonte de um repositório.

Runner executa jobs dos pipelines; versionamento é função do Git/repositório, não do runner.

**82 - Gabarito: CERTO (C)**
> O Gitlab suporta MR (merge request) que é capaz de mesclar a branch de origem com uma branch alvo.

Definição de MR.

**83 - Gabarito: ANULADO (X)**
> O Gitlab suporta o uso de artefatos por jobs, mas não consegue compartilhar os artefatos.

Anulado pela banca. Pelo conteúdo, o item seria tecnicamente errado (artefatos podem ser compartilhados entre jobs/estágios e baixados). A justificativa oficial da anulação não consta no material que recebi; não afirmo o motivo.

**84 - Gabarito: ERRADO (E)**
> É possível visualizar jobs de um pipeline e executar operações como cancelar e tentar novamente se der erro, mas os registros de log não podem ser apagados, pois registram o comportamento da execução dos jobs.

O GitLab permite apagar (erase) o log de um job. A parte final torna o item errado.

## Pegadinhas do Cebraspe neste tema
- Trocar "automatizar" por "evitar automatizar".
- Atribuir ao runner função de outro componente (versionar, armazenar código).
- "Não consegue", "não podem" - negativas absolutas sobre recursos do GitLab.

## Para ir além
- Estágios, `rules`, `only/except`, `needs`, variáveis protegidas, ambientes, Auto DevOps.
- Estratégias de deploy: blue/green, canary, rolling.
- Git: merge x rebase, fast-forward, cherry-pick, GitFlow x trunk-based.
- OWASP SAMM, NIST SSDF; SBOM.
