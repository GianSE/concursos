# 06 – Computação em Nuvem: Conceitos, Modelos NIST, Arquitetura e IaC

Itens desta prova: **83, 84, 85, 86, 113, 114, 115, 116, 117, 118, 119, 120** (12 itens). Junto com LGPD, é o maior bloco.

## O que estudar
- Definição NIST (SP 800-145): 5 características essenciais, 3 modelos de serviço, 4 modelos de implantação.
- IaaS, PaaS, SaaS: o que o provedor e o cliente gerenciam; exemplos.
- Escalabilidade x elasticidade; pagamento por uso.
- Nuvem pública, privada, comunitária, híbrida; multicloud.
- Componentes da arquitetura: front-end, back-end, regiões e zonas de disponibilidade.
- Infraestrutura como código (IaC).

## Teoria

### 1. Definição NIST
> "Computação em nuvem é um modelo que permite acesso **ubíquo, conveniente e sob demanda**, via rede, a um **pool compartilhado de recursos computacionais configuráveis** (redes, servidores, armazenamento, aplicações e serviços), que podem ser rapidamente provisionados e liberados com **mínimo esforço de gerenciamento ou interação com o provedor**."

Cuidado: recursos **configuráveis** (não "não configuráveis").

**5 características essenciais**: autoatendimento sob demanda (on-demand self-service); amplo acesso pela rede (broad network access); **agrupamento de recursos** (resource pooling, multi-tenant); **elasticidade rápida** (rapid elasticity); **serviço medido** (measured service, pague pelo que usa).

### 2. Modelos de serviço (NIST)
| Modelo | Significado | Provedor gerencia | Cliente gerencia | Exemplos |
|---|---|---|---|---|
| **IaaS** | Infrastructure as a Service | Datacenter, rede, armazenamento, servidores, virtualização | SO, middleware, runtime, dados, aplicações | AWS EC2, Azure VMs, Google Compute Engine |
| **PaaS** | Platform as a Service | Tudo do IaaS + SO, **middleware, runtime, banco de dados gerenciado** | Aplicações e dados | Azure App Service, Google App Engine, AWS Elastic Beanstalk |
| **SaaS** | **Software** as a Service | Tudo, inclusive a aplicação | Configuração/uso e dados | Microsoft 365, Google Workspace, Salesforce |

Regra: quanto mais à direita (IaaS -> PaaS -> SaaS), **menos** o cliente gerencia. SaaS é "Software as a Service" (não "service as a software").
- **Business Intelligence (BI)**: plataformas de BI/analytics em nuvem são citadas pela banca como exemplo de PaaS (modelo em que se constroem e executam análises sobre a plataforma). Na prática, ferramentas como Power BI também são consumidas como SaaS; siga o gabarito oficial para esta prova.
- Fora do NIST, existem FaaS/serverless, CaaS, DBaaS.

### 3. Modelos de implantação
| Modelo | Características |
|---|---|
| **Pública** | Infraestrutura de um provedor, **compartilhada** entre vários clientes (multitenant), acesso pela internet |
| **Privada** | Infraestrutura **dedicada a uma única organização** (on-premises ou hospedada); maior controle |
| **Comunitária** | Compartilhada por organizações com interesses comuns (ex.: nuvem de governo) |
| **Híbrida** | Combinação de duas ou mais, ligadas por tecnologia que permite portabilidade de dados e aplicações |
| **Multicloud** | Uso de **vários provedores** de nuvem |

### 4. Escalabilidade x elasticidade
- **Escalabilidade**: capacidade de **aumentar ou reduzir** recursos para suportar mais carga (vertical: mais CPU/RAM; horizontal: mais instâncias). Não implica ser automática nem instantânea.
- **Elasticidade**: ajuste **automático, rápido e em tempo real** conforme a demanda (sobe e desce sozinho). É o que o enunciado do item 115 descreve.
- Pay-per-use (pagamento por demanda) é característica da nuvem em geral (serviço medido) e vale para IaaS, PaaS e SaaS.

### 5. Componentes da arquitetura em nuvem
- **Front-end**: parte **do cliente**: dispositivos e interfaces (navegador, aplicativo) usados para acessar o serviço.
- **Back-end**: parte do **provedor**: servidores, armazenamento, bancos, redes, virtualização, segurança e gerenciamento. É onde está a infraestrutura.
- **Região**: área geográfica com um **conjunto de datacenters** agrupados em **zonas de disponibilidade (AZ)**, isoladas entre si (falha de energia, rede ou refrigeração em uma não afeta as outras) e interligadas por rede de baixa latência.
- Boas práticas: distribuir entre AZs para alta disponibilidade; entre regiões para recuperação de desastres; modelo de **responsabilidade compartilhada** (provedor: segurança "da" nuvem; cliente: segurança "na" nuvem).

### 6. Infraestrutura como código (IaC)
- Gerencia e provisiona infraestrutura por **arquivos de código/configuração**, em vez de processos manuais (console clicando).
- Ganhos: repetibilidade, **controle de versão (Git)**, revisão por pares, testes, auditoria, ambientes idênticos (dev/hml/prod), recuperação rápida.
- Abordagens: **declarativa** (descreve o estado desejado: Terraform, CloudFormation, ARM/Bicep) x **imperativa** (descreve passos: scripts, SDKs).
- IaC automatiza o **provisionamento**, e com isso **dispensa** ajustes manuais de servidores e SO a cada criação/implantação de aplicação (o código já descreve tudo, ex.: imagem pronta, user data, gerenciadores de configuração como Ansible).

```hcl
resource "aws_instance" "web" {
  ami           = "ami-0abcdef1234567890"
  instance_type = "t3.micro"
  tags = { Name = "web-prod" }
}
```

## Itens da prova comentados

**Item 83 – Gabarito oficial: E**
> A computação em nuvem é um modelo para permitir o acesso onipresente e conveniente à rede sob demanda a um pool compartilhado de recursos de computação não configuráveis.

Errado. Na definição do NIST os recursos são **configuráveis**. Troca de uma palavra no conceito.

**Item 84 – Gabarito oficial: E**
> No infrastructure as a service (IaaS), o provedor de nuvem gerencia toda a infraestrutura da plataforma e executa o software que fornece os componentes da plataforma, como banco de dados e outros de middleware.

Errado. Essa descrição (provedor executa o software de plataforma: banco de dados, middleware) é de **PaaS**. No IaaS o cliente cuida de SO, middleware, banco e aplicações.

**Item 85 – Gabarito oficial: E**
> Entre os modelos de serviço da computação em nuvem definidos pelo National Institute of Standards and Technology (NIST), inclui-se o denominado service as a software (SaaS).

Errado. É **software as a service**. A banca inverteu o nome.

**Item 86 – Gabarito oficial: C**
> O business intelligence (BI) é um exemplo do modelo platform as a service (PaaS).

Certo, pelo gabarito. *Ponto de atenção*: no senso comum, aplicações de BI prontas são SaaS, mas a fonte da banca trata plataformas de BI como exemplo de PaaS. Memorize: nesta banca, BI -> PaaS.

**Item 113 – Gabarito oficial: C**
> O IaaS é o serviço de computação em nuvem que utiliza um modelo de pagamento por demanda, de maneira que o cliente paga apenas pelos serviços utilizados.

Certo. Pagamento por uso é atributo do IaaS (e da nuvem em geral).

**Item 114 – Gabarito oficial: C**
> Em PaaS, o cliente não tem de se preocupar com a camada de infraestrutura, podendo concentrar-se somente nas aplicações que deseja disponibilizar.

Certo. No PaaS o provedor cuida da infraestrutura e da plataforma; o cliente foca em aplicação (e dados).

**Item 115 – Gabarito oficial: E**
> Escalabilidade é a característica flexível de um serviço em nuvem que permite o redimensionamento de recursos de acordo com a demanda do cliente em tempo real, de forma automatizada e instantânea.

Errado. "Em tempo real, automatizada e instantânea" descreve **elasticidade**. Escalabilidade é a capacidade de crescer/reduzir para atender carga, sem exigir automação instantânea.

**Item 116 – Gabarito oficial: E**
> Uma das diferenças entre nuvens privadas e nuvens públicas é o fato de que as primeiras usam uma infraestrutura compartilhada.

Errado. A **pública** usa infraestrutura compartilhada; a **privada** é dedicada a uma organização. Inversão.

**Item 117 – Gabarito oficial: E**
> Apesar da automação do provisionamento da infraestrutura com a IaC, ainda é preciso fazer ajustes no gerenciamento de servidores e sistemas operacionais quando uma aplicação é criada ou implantada.

Errado. A vantagem da IaC é justamente que o provisionamento automatizado **elimina a necessidade** de ajustes manuais de servidores e SO a cada criação/implantação (a configuração fica no código). Versão certa: "...não é mais preciso fazer ajustes manuais...".

**Item 118 – Gabarito oficial: E**
> Entre os componentes de uma arquitetura em nuvem, a plataforma de front-end é aquela que contém a infraestrutura do cliente, incluindo, por exemplo, recursos de armazenamento e mecanismos de segurança e gerenciamento.

Errado. O front-end é a interface/dispositivo do cliente. A descrição de infraestrutura (armazenamento, segurança, gerenciamento) corresponde ao **back-end**. *Ponto de atenção*: o item usa a expressão "infraestrutura do cliente", mas, na arquitetura de referência, recursos de armazenamento e gerenciamento são do back-end.

**Item 119 – Gabarito oficial: C**
> Uma região é composta por um conjunto de data centers isolados uns dos outros, o que se denomina zonas de disponibilidade.

Certo. Região = conjunto de AZs (datacenters isolados, interligados por baixa latência).

**Item 120 – Gabarito oficial: C**
> IaC refere-se ao gerenciamento e provisionamento da infraestrutura por meio de códigos, em vez de processos manuais, e o controle de versão é uma parte importante desse gerenciamento.

Certo. Definição correta de IaC.

## Pegadinhas do Cebraspe neste tema
- **Trocar uma palavra** da definição NIST (configuráveis, onipresente, sob demanda).
- **Descrição de um modelo atribuída a outro** (PaaS descrito como IaaS).
- **Nome por extenso invertido** (service as a software).
- **Escalabilidade x elasticidade**.
- **Pública x privada** (compartilhada x dedicada).
- IaC: item que nega o benefício central (automação) tende a ser errado.

## Para ir além
- NIST SP 800-145 (leia inteiro, tem 7 páginas); ISO/IEC 17788 e 17789; modelo de responsabilidade compartilhada.
- Serverless/FaaS, contêineres como serviço, DBaaS, SECaaS.
- Ferramentas IaC: Terraform, CloudFormation, Ansible, Pulumi; conceitos de idempotência e drift.
- Segurança em nuvem: CASB, CSPM, IAM, criptografia, KMS, CSA CCM, IN GSI 5 (arquivo 03).
- Alta disponibilidade: SLA, RTO/RPO, multi-AZ, multi-região.
