# 08 - Computação em nuvem, IaC e VMware

Itens da prova: **101 a 110** (10 itens).

## O que estudar
- Modelos de serviço: IaaS, PaaS, SaaS; modelos de implantação: pública, privada, híbrida, comunidade.
- Características essenciais (NIST SP 800-145): autoatendimento, amplo acesso, pool de recursos, **elasticidade rápida**, serviço medido.
- Regiões e zonas de disponibilidade.
- Arquitetura em nuvem: front-end x back-end.
- IaC (Terraform, Ansible, CloudFormation).
- VMware: vSphere, ESXi, vCenter Server, vSphere Client, vRealize Orchestrator (hoje VMware Aria Automation Orchestrator).

## Teoria

### 1. IaaS, PaaS, SaaS
| Modelo | Provedor gerencia | Cliente gerencia | Exemplo |
|---|---|---|---|
| **IaaS** | Hardware, rede, virtualização | SO, middleware, aplicação, dados | VMs (EC2) |
| **PaaS** | Infra + SO + runtime/middleware | **Aplicação e dados** | App Engine, Heroku |
| **SaaS** | Tudo | Uso/configuração | E-mail web, CRM |
Cobrança: **pay-per-use** (pagamento por uso/demanda) é característica de nuvem em geral, em particular de IaaS.

### 2. Escalabilidade x elasticidade
- **Escalabilidade**: capacidade de crescer (vertical: mais CPU/RAM; horizontal: mais instâncias) para atender maior demanda.
- **Elasticidade**: ajuste **automático e rápido** (quase em tempo real) para aumentar **e reduzir** recursos conforme a demanda. A definição "redimensiona de forma automatizada e instantânea em tempo real" descreve elasticidade.

### 3. Nuvem pública x privada
- **Pública**: infraestrutura **compartilhada** entre vários clientes (multilocação), do provedor.
- **Privada**: infraestrutura **dedicada** a uma organização (no local ou hospedada).
- **Híbrida**: combinação.

### 4. Arquitetura
- **Front-end (plataforma do cliente)**: o que o usuário vê/usa: dispositivo, navegador, aplicação cliente, interface.
- **Back-end (plataforma do provedor)**: servidores, armazenamento, virtualização, segurança, gerenciamento (middleware).
- **Região**: área geográfica com vários **data centers isolados entre si**, as **zonas de disponibilidade (AZ)**, ligados por rede de baixa latência.

### 5. IaC
Gerenciar e provisionar infraestrutura por **código** declarativo/imperativo, com **controle de versão** (Git), repetibilidade, revisão e testes. Ao automatizar o provisionamento, o desenvolvedor **não precisa ajustar/gerenciar manualmente servidores e SO** a cada criação ou implantação de aplicação; o código já os define.
```hcl
resource "aws_instance" "web" {
  ami           = "ami-123456"
  instance_type = "t3.micro"
}
```

### 6. VMware
- **ESXi**: hypervisor tipo 1 instalado direto no hardware.
- **vCenter Server**: gerenciamento centralizado de hosts ESXi e VMs (vMotion, DRS, HA). A instalação/implantação do vCenter inclui seus componentes (por exemplo, Platform Services Controller/serviços, **vSphere Client**, etc.).
- **vRealize Orchestrator (vRO)**: plataforma de **desenvolvimento e automação de processos** (workflows) que gerencia produtos VMware e **tecnologias de terceiros** por plug-ins/APIs.

## Itens da prova comentados

**101 - Gabarito: CERTO (C)**
> O IaaS é o serviço de computação em nuvem que utiliza um modelo de pagamento por demanda, de maneira que o cliente paga apenas pelos serviços utilizados.

Pay-as-you-go.

**102 - Gabarito: CERTO (C)**
> Em PaaS, o cliente não tem de se preocupar com a camada de infraestrutura, podendo concentrar-se somente nas aplicações que deseja disponibilizar.

Correto: cliente foca em aplicação (e dados).

**103 - Gabarito: ERRADO (E)**
> Escalabilidade é a característica flexível de um serviço em nuvem que permite o redimensionamento de recursos de acordo com a demanda do cliente em tempo real, de forma automatizada e instantânea.

Descreve **elasticidade**. Ponto de atenção: muitos textos tratam os termos quase como sinônimos, mas a banca separou: escalabilidade = capacidade de crescer; elasticidade = ajuste automático e dinâmico.

**104 - Gabarito: ERRADO (E)**
> Uma das diferenças entre nuvens privadas e nuvens públicas é o fato de que as primeiras usam uma infraestrutura compartilhada.

A nuvem **pública** é que usa infraestrutura compartilhada; a privada é dedicada.

**105 - Gabarito: ERRADO (E)**
> Apesar da automação do provisionamento da infraestrutura com a IaC, ainda é preciso fazer ajustes no gerenciamento de servidores e sistemas operacionais quando uma aplicação é criada ou implantada.

Com IaC, o provisionamento (inclusive servidores e SO) é automatizado, dispensando esses ajustes manuais a cada criação/implantação. Ponto de atenção: na prática ainda há gestão de patches, mas o item reproduz o texto-base da banca.

**106 - Gabarito: ERRADO (E)**
> Entre os componentes de uma arquitetura em nuvem, a plataforma de front-end é aquela que contém a infraestrutura do cliente, incluindo, por exemplo, recursos de armazenamento e mecanismos de segurança e gerenciamento.

Armazenamento, segurança e gerenciamento ficam no **back-end** (lado do provedor). O front-end é a interface/dispositivo do cliente.

**107 - Gabarito: CERTO (C)**
> Uma região é composta por um conjunto de data centers isolados uns dos outros, o que se denomina zonas de disponibilidade.

Correto.

**108 - Gabarito: CERTO (C)**
> IaC refere-se ao gerenciamento e provisionamento da infraestrutura por meio de códigos, em vez de processos manuais, e o controle de versão é uma parte importante desse gerenciamento.

Correto.

**109 - Gabarito: CERTO (C)**
> VMware vRealize Orchestrator é uma plataforma de desenvolvimento e automação de processos cuja finalidade é gerenciar produtos VMware, bem como tecnologias de terceiros.

Correto.

**110 - Gabarito: ERRADO (E)**
> Quando o VMware vCenter Server é instalado, seus componentes adicionais também são instalados, exceto o vSphere Client, que possui instalador próprio.

O vSphere Client é instalado junto com o vCenter Server (não há instalador separado).

## Pegadinhas do Cebraspe neste tema
- Trocar pública/privada; front-end/back-end; escalabilidade/elasticidade.
- "Apesar de..., ainda é preciso..." negando o benefício central da tecnologia.
- Exceções inventadas ("exceto o...").
- Responsabilidades por modelo (IaaS/PaaS/SaaS): decorar quem gerencia o quê.

## Para ir além
- Responsabilidade compartilhada, FaaS/serverless, containers e Kubernetes, multi-cloud, FinOps.
- Terraform (state, plan/apply), Ansible (idempotência, playbooks), imutabilidade e drift.
- vMotion, DRS, HA, vSAN, NSX; Alta disponibilidade e RPO/RTO.
- NIST SP 800-145 (definição de nuvem).
