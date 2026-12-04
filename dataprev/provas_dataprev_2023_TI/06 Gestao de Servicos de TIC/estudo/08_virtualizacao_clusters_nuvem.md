# 08 - Virtualização (VMware), clusters e computação em nuvem

Itens desta prova: **76, 77, 78, 79, 82, 83** (6 itens). O **item 76 foi anulado**.

## O que estudar
- Virtualização: hypervisor tipo 1 e tipo 2, máquina virtual, contêiner.
- Produtos VMware: ESXi, vCenter, vSphere (HA, DRS, vMotion), Workstation, Fusion.
- Outros hypervisors: KVM/QEMU, Hyper-V, Xen.
- Clusters: alta disponibilidade (HA), alto desempenho (HPC), balanceamento de carga.
- Nuvem (NIST SP 800-145): 5 características essenciais, 3 modelos de serviço, 4 modelos de implantação.

## Teoria

### Virtualização
- **Hypervisor** (monitor de máquina virtual): software que cria e executa VMs, abstraindo o hardware.
  - **Tipo 1 (bare metal)**: roda direto no hardware. Ex.: **VMware ESXi**, Hyper-V, Xen, KVM (integrado ao kernel Linux).
  - **Tipo 2 (hosted)**: roda sobre um SO hospedeiro. Ex.: VMware Workstation/Fusion, VirtualBox.
- **QEMU** é um emulador/virtualizador de código aberto, muito usado junto com o **KVM** no Linux. **Não é o hypervisor do VMware**: o hypervisor do VMware vSphere é o **ESXi**.
- VMs de **alta disponibilidade** no VMware: **vSphere HA** (reinicia VMs de um host que falhou em outro host do cluster), **DRS** (balanceamento de carga entre hosts), **vMotion** (migração a quente), **Fault Tolerance**. Ou seja, o VMware virtualiza e gerencia ambientes e clusters de alta disponibilidade.
- Sistemas convidados: Windows, Linux e outros. O suporte a macOS como convidado é restrito: depende de hardware Apple e de licenciamento da Apple (ver item 76).

### Clusters
| Tipo | Objetivo | Característica |
|---|---|---|
| Alta disponibilidade (HA / failover) | Manter o serviço no ar quando um nó falha | Nós redundantes, heartbeat, failover |
| Alta performance (HPC) | Aumentar desempenho | Aplicações **paralelas** distribuídas em vários nós (MPI, Slurm) |
| Balanceamento de carga | Distribuir requisições | Front-end (HAProxy, Nginx), nós equivalentes |

### Computação em nuvem (NIST)
- **Características essenciais**: autosserviço sob demanda, amplo acesso à rede, agrupamento de recursos (multi-tenant), **elasticidade rápida** (provisionar e liberar rapidamente, de forma que o consumidor veja recursos como ilimitados) e **serviço mensurado**.
- **Modelos de serviço**: IaaS (infraestrutura: VMs, redes, armazenamento), PaaS (plataforma), SaaS (software).
- **Implantação**: pública, privada, comunitária, híbrida.
- Na nuvem **pública**, em IaaS, o consumidor provisiona recursos de rede (redes virtuais/VPC, sub-redes, grupos de segurança), VMs e armazenamento, por exemplo para servidores web.

## Itens da prova comentados

**Item 76 - Gabarito: ANULADO (X)**
Enunciado: O VMWare suporta servidores virtuais com sistemas operacionais MacOs.
Comentário: anulado pela banca. Motivo provável (não confirmado): a resposta depende de contexto, pois o VMware oferece suporte a macOS como convidado apenas em hardware Apple (e o Workstation/Fusion de forma não oficial ou restrita), o que torna o item ambíguo entre "suporta" e "não suporta". Sem informação oficial do motivo.

**Item 77 - Gabarito: ERRADO (E)**
Enunciado: O hypervisor utilizado no VMWare chama-se QEMU.
Comentário: o hypervisor do VMware é o **ESXi**. QEMU é de outro ecossistema (KVM).

**Item 78 - Gabarito: CERTO (C)**
Enunciado: Um cluster de alta performance tem a característica de permitir que aplicativos funcionem em paralelo, o que pode aumentar o desempenho desses aplicativos.
Comentário: C. É a definição de cluster HPC.

**Item 79 - Gabarito: ERRADO (E)**
Enunciado: O VMWare é incapaz de virtualizar clusters de alta disponibilidade de serviços.
Comentário: o VMware vSphere oferece HA e outros recursos justamente para isso; o "incapaz" torna o item errado.

**Item 82 - Gabarito: CERTO (C)**
Enunciado: Uma nuvem pública possibilita que o consumidor provisione recursos de rede e sub-redes para servidores web.
Comentário: C. Em IaaS na nuvem pública o consumidor define redes virtuais, sub-redes e demais recursos de rede.

**Item 83 - Gabarito: CERTO (C)**
Enunciado: A elasticidade rápida de recursos que podem ser provisionados e liberados é uma das características de uma nuvem.
Comentário: C. É uma das cinco características essenciais do NIST.

## Pegadinhas do Cebraspe neste tema
- "Incapaz de...", "não possui...": negações absolutas sobre produtos amplamente capazes.
- Trocar nomes de produto e componente (ESXi x QEMU x KVM).
- Itens sobre compatibilidade de sistemas operacionais podem ser anulados por dependerem de versão ou hardware.

## Para ir além
- Contêineres (Docker, Kubernetes) x máquinas virtuais.
- Orquestração e infraestrutura como código (Terraform, Ansible).
- Modelos de responsabilidade compartilhada na nuvem; custos (CapEx x OpEx); lock-in.
- Tipos de virtualização (completa, para-virtualização, assistida por hardware); snapshots; thin provisioning.
- Escalabilidade vertical x horizontal; zonas de disponibilidade e regiões.
- Segurança em nuvem na administração federal (ver arquivo 01).
