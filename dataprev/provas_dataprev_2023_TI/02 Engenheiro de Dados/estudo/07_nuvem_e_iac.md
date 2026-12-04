# 07 – Computação em Nuvem e Infraestrutura como Código (IaC)

Itens: 101, 102, 103, 104, 105, 106, 107, 108 (8 itens)

## O que estudar

- Características essenciais da nuvem (NIST SP 800-145)
- Modelos de serviço: IaaS, PaaS, SaaS (e FaaS/serverless)
- Modelos de implantação: pública, privada, híbrida, comunidade
- Escalabilidade x elasticidade
- Componentes da arquitetura: front-end, back-end, regiões, zonas de disponibilidade
- IaC: conceito, declarativa x imperativa, controle de versão, idempotência

## Teoria

### 1. Características essenciais (NIST)

1. Autosserviço sob demanda
2. Amplo acesso à rede
3. **Agrupamento de recursos** (resource pooling, multi-tenant)
4. **Elasticidade rápida**
5. **Serviço medido** (pay-per-use: paga-se pelo que usa)

### 2. Modelos de serviço

| Modelo | O provedor gerencia | O cliente gerencia | Exemplo |
|---|---|---|---|
| **IaaS** | Hardware, rede, virtualização | SO, middleware, runtime, aplicações, dados | EC2, Compute Engine, Azure VMs |
| **PaaS** | Infraestrutura + SO + runtime/plataforma | **Aplicações e dados** | App Engine, Elastic Beanstalk, Heroku |
| **SaaS** | Tudo | Apenas uso/configuração | Gmail, Office 365, Salesforce |
| FaaS/serverless | Também escalonamento e servidores | Funções | Lambda, Cloud Functions |

Em todos os modelos o pagamento por uso/demanda é típico (serviço medido). Em PaaS o cliente não se preocupa com a infraestrutura nem com SO, focando em **aplicações** (e nos dados e configurações delas).

### 3. Escalabilidade x elasticidade

- **Escalabilidade**: capacidade de o sistema **crescer (ou reduzir)** para atender mais carga, vertical (mais recursos por máquina) ou horizontal (mais máquinas). Pode ser planejada/manual.
- **Elasticidade**: ajuste **automático e dinâmico** dos recursos conforme a demanda **em tempo real** (cresce e encolhe sozinho: autoscaling).

Resumo: "redimensionamento automático, em tempo real, de acordo com a demanda" = **elasticidade**.

### 4. Modelos de implantação

| Modelo | Infraestrutura |
|---|---|
| **Pública** | Provedor terceiro; recursos **compartilhados** entre vários clientes (multi-tenant) |
| **Privada** | **Dedicada** a uma única organização (no local ou hospedada) |
| Híbrida | Combina privada e pública, com integração |
| Comunidade | Compartilhada por organizações com interesses comuns |

### 5. Arquitetura em nuvem

- **Plataforma de front-end (lado do cliente)**: o que o usuário usa para acessar o serviço: navegador, aplicativo, dispositivo (thin/fat client, mobile).
- **Plataforma de back-end (lado do provedor)**: servidores, armazenamento, virtualização, bancos de dados, segurança e gerenciamento de recursos.
- **Região**: área geográfica com um conjunto de **zonas de disponibilidade (AZ)**; cada AZ é um ou mais **data centers isolados** entre si (energia, rede, refrigeração), conectados por rede de baixa latência. Usar várias AZs aumenta a disponibilidade e tolerância a falhas.

### 6. IaC (Infrastructure as Code)

Gerenciar e provisionar infraestrutura (VMs, redes, bancos, permissões) por **arquivos de código** versionáveis, em vez de configuração manual por console. Ferramentas: Terraform/OpenTofu, AWS CloudFormation, Pulumi, Ansible (configuração), ARM/Bicep.

Benefícios: automação, repetibilidade, ambientes consistentes, **controle de versão** (Git, revisão por pull request, auditoria, rollback), menos erro humano, documentação viva, idempotência.

```hcl
# Terraform (declarativo)
resource "aws_s3_bucket" "dados" {
  bucket = "meu-datalake-raw"
}
```

Com IaC, a **gestão manual** de servidores e SO a cada criação/implantação de aplicação **deixa de ser necessária**, pois configuração e provisionamento (inclusive imagens/configurações do SO) são definidos em código e aplicados automaticamente (ainda existem tarefas de operação, mas não os "ajustes manuais" por aplicação).

## Itens da prova comentados

**Item 101 – Gabarito: CERTO**
"O IaaS é o serviço de computação em nuvem que utiliza um modelo de pagamento por demanda, de maneira que o cliente paga apenas pelos serviços utilizados."
Comentário: serviço medido/pay-as-you-go. Embora seja característica geral da nuvem, o item não diz "exclusivamente" o IaaS; foi considerado certo.

**Item 102 – Gabarito: CERTO**
"Em PaaS, o cliente não tem de se preocupar com a camada de infraestrutura, podendo concentrar-se somente nas aplicações que deseja disponibilizar."
Comentário: PaaS abstrai infraestrutura, SO e runtime; o cliente foca nas aplicações.

**Item 103 – Gabarito: ERRADO**
"Escalabilidade é a característica flexível de um serviço em nuvem que permite o redimensionamento de recursos de acordo com a demanda do cliente em tempo real, de forma automatizada e instantânea."
Comentário: descreve **elasticidade**. Escalabilidade é a capacidade de crescer/ampliar recursos para suportar mais carga, sem necessariamente ser automática e instantânea. Versão certa: "Elasticidade é a característica ... em tempo real, automatizada...".

**Item 104 – Gabarito: ERRADO**
"Uma das diferenças entre nuvens privadas e nuvens públicas é o fato de que as primeiras usam uma infraestrutura compartilhada."
Comentário: invertido. Nuvem **pública** usa infraestrutura compartilhada; **privada** é dedicada.

**Item 105 – Gabarito: ERRADO**
"Apesar da automação do provisionamento da infraestrutura com a IaC, ainda é preciso fazer ajustes no gerenciamento de servidores e sistemas operacionais quando uma aplicação é criada ou implantada."
Comentário: o ponto da IaC é eliminar a necessidade de gerenciar manualmente servidores e SO a cada nova aplicação ou implantação: tudo é definido e provisionado por código. Versão certa: "Com a automação da IaC, não é preciso fazer ajustes manuais no gerenciamento de servidores e SO quando uma aplicação é criada ou implantada" (linha provável da banca; texto de material sobre IaC).

**Item 106 – Gabarito: ERRADO**
"Entre os componentes de uma arquitetura em nuvem, a plataforma de front-end é aquela que contém a infraestrutura do cliente, incluindo, por exemplo, recursos de armazenamento e mecanismos de segurança e gerenciamento."
Comentário: o front-end é a interface/plataforma do **cliente** (dispositivo, navegador, aplicativo) para acessar o serviço. Armazenamento, segurança e gerenciamento são componentes do **back-end** (lado do provedor). Ponto de atenção: o item usa "infraestrutura do cliente", expressão que confunde; o que o torna errado é atribuir ao front-end recursos de armazenamento, segurança e gerenciamento.

**Item 107 – Gabarito: CERTO**
"Uma região é composta por um conjunto de data centers isolados uns dos outros, o que se denomina zonas de disponibilidade."
Comentário: região = conjunto de AZs, cada uma formada por data centers isolados.

**Item 108 – Gabarito: CERTO**
"IaC refere-se ao gerenciamento e provisionamento da infraestrutura por meio de códigos, em vez de processos manuais, e o controle de versão é uma parte importante desse gerenciamento."
Comentário: definição correta; versionamento é pilar da IaC.

## Pegadinhas do Cebraspe neste tema

- Escalabilidade x elasticidade (automática, em tempo real = elasticidade).
- Inverter pública x privada (compartilhada x dedicada).
- IaaS/PaaS/SaaS: quem gerencia o quê.
- Front-end x back-end: o que pertence ao cliente e o que pertence ao provedor.
- Frases sobre IaC que dizem que "ainda é preciso" intervenção manual.

## Para ir além

- Modelo de responsabilidade compartilhada.
- Híbrida/multicloud, edge; contêineres e Kubernetes, serverless.
- Terraform: state, plan/apply, módulos; Ansible x Terraform; drift de configuração; GitOps.
- Alta disponibilidade, recuperação de desastres (RTO/RPO), balanceamento de carga, autoscaling.
- FinOps e custos em nuvem; segurança em nuvem (IAM, KMS, criptografia).
- Serviços de dados em nuvem (S3/Glue/Redshift/BigQuery/Databricks).
