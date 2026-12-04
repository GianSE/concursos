# 06 – DevOps/DevSecOps (6 Cs), IaC, Ansible, nuvem e contêineres

Itens: 71, 72, 73, 74, 75, 76, 77, 97 (8 itens)

## O que estudar
- IaC: declarativa x imperativa; ferramentas (Terraform, CloudFormation, Ansible, Puppet, Chef)
- Os 6 Cs do DevOps: Integração Contínua, Entrega Contínua, Implantação Contínua, Testes Contínuos, Monitoração Contínua, Feedback/Colaboração Contínua (e segurança contínua no DevSecOps)
- Modelos de serviço em nuvem: IaaS, PaaS, SaaS (NIST SP 800-145) e responsabilidades
- Contêineres: Docker; orquestração: Kubernetes
- Ansible: agentless; Puppet: agente

## Teoria

### IaC declarativa x imperativa
| | Declarativa | Imperativa |
|---|---|---|
| Você descreve | O **estado final desejado** (o "o quê") | Os **passos** (o "como") |
| Ferramenta | Descobre sozinha como chegar lá (plano, diff) | Executa sequência escrita por você |
| Exemplos | Terraform, CloudFormation, Kubernetes YAML, Puppet | Scripts shell, Ansible com tarefas procedurais (híbrido), Pulumi (código) |
Declarativa favorece **idempotência**: aplicar várias vezes dá o mesmo resultado.
```hcl
resource "aws_instance" "web" { ami = "ami-123" instance_type = "t3.micro" }  # estado desejado
```

### Os 6 Cs (DevOps / DevSecOps)
| C | O que é |
|---|---|
| **Integração contínua (CI)** | Desenvolvedores integram código **com frequência** em um repositório compartilhado; cada integração dispara **build e testes automatizados** |
| **Entrega contínua (CDelivery)** | Estende a CI: todo código que passa nos testes fica **pronto para ser implantado** em produção; o deploy final normalmente exige **aprovação/acionamento manual** |
| **Implantação contínua (CDeployment)** | Vai além: **toda** mudança que passa nos testes é **lançada automaticamente em produção**, sem intervenção humana |
| **Testes contínuos** | Automação de testes ao longo do pipeline |
| **Monitoração contínua** | Coleta de métricas/logs/alertas de desempenho e disponibilidade, antes e depois do deploy, com **feedback constante** a devs e testers |
| **Feedback/colaboração contínua** | Ciclo de melhoria e comunicação entre áreas |
No DevSecOps, a segurança é incorporada em todas as fases (SAST, DAST, SCA, varredura de segredos, scan de imagens).

### Modelos de serviço de nuvem (NIST SP 800-145)
| Modelo | O provedor entrega | O consumidor gerencia |
|---|---|---|
| **SaaS** | Aplicação pronta, acessada via navegador ou API (ex.: e-mail, CRM) | Só configurações do usuário/dados |
| **PaaS** | Plataforma para **implantar e executar suas aplicações** (runtime, banco, middleware) | Aplicações e seus dados/configuração |
| **IaaS** | Computação, armazenamento e rede virtualizados | **SO, middleware, runtime, aplicações e dados** (e config. de rede/segurança do que é seu) |
Usar a aplicação "de qualquer lugar via navegador" descreve **SaaS**. No IaaS o consumidor não gerencia a infraestrutura física/hipervisor, mas gerencia da camada de SO para cima.

### Contêineres e Kubernetes
**Contêiner**: processo isolado (namespaces, cgroups) que empacota app + dependências; compartilha o kernel do host; leve. **Docker** constrói e executa contêineres (imagens, Dockerfile, registry). **Kubernetes (K8s)** é a plataforma de **orquestração**: agenda e mantém grupos de contêineres (Pods) em cluster, faz escala, auto-recuperação, rollouts, service discovery. Muito usado com Docker (ou outros runtimes compatíveis com CRI, como containerd/CRI-O) para implantar e gerenciar aplicações conteinerizadas.
```yaml
apiVersion: apps/v1
kind: Deployment
metadata: { name: web }
spec:
  replicas: 3
  selector: { matchLabels: { app: web } }
  template:
    metadata: { labels: { app: web } }
    spec: { containers: [ { name: web, image: nginx:1.25 } ] }
```

### Ansible x Puppet
- **Ansible** (Red Hat): automação **sem agente (agentless)**; o nó de controle usa **SSH** (Linux) ou WinRM (Windows) para executar módulos nos nós gerenciados; playbooks em **YAML**; inventário; idempotência; push.
- **Puppet**: modelo **declarativo** em manifests; normalmente usa **agente** instalado nos nós que consulta o servidor (pull); também há modo sem agente (bolt).
```yaml
- hosts: web
  tasks:
    - name: instalar nginx
      ansible.builtin.package: { name: nginx, state: present }
```

## Itens da prova comentados

**Item 71 – Gabarito: C**
"A IaC declarativa especifica as propriedades dos recursos de infraestrutura que deseja provisionar e, em seguida, a ferramenta IaC descobre como alcançar esse resultado final por conta própria."
Correto: é a definição de abordagem declarativa.

**Item 72 – Gabarito: E**
"O processo de entrega contínua envolve a automação de processos de desenvolvimento, testes e integração dos códigos de forma frequente e em um repositório compartilhado."
Errado: a descrição (integração frequente em repositório compartilhado, build e testes automatizados) é de **integração contínua**. Entrega contínua mantém o software sempre pronto para ser liberado para produção (com liberação por decisão humana). Versão certa: "A integração contínua envolve a automação..." ou "A entrega contínua automatiza a preparação do código validado para a liberação em produção".

**Item 73 – Gabarito: C**
"A monitoração contínua é uma prática que fornece feedback constante aos desenvolvedores e testadores sobre o desempenho e a disponibilidade de suas aplicações, tanto antes quanto após a implantação."
Correto.

**Item 74 – Gabarito: C**
"A implantação contínua se refere ao lançamento automático das mudanças feitas por um desenvolvedor, do repositório à produção, as quais podem ser utilizadas por clientes."
Correto: continuous deployment = automático até a produção.

**Item 75 – Gabarito: E**
"Na plataforma como serviço (PaaS), as aplicações são hospedadas em nuvem, onde podem ser acessadas pela Internet, de qualquer lugar e a qualquer momento, usando-se um navegador da Web."
Errado: a descrição é de **SaaS** (software como serviço). No PaaS, o consumidor implanta e gerencia suas próprias aplicações sobre uma plataforma.

**Item 76 – Gabarito: C**
"Na infraestrutura como serviço (IaaS), o consumidor é responsável apenas pelo gerenciamento dos componentes do sistema operacional e das suas respectivas configurações."
Gabarito oficial C. Ponto de atenção: na teoria (NIST), no IaaS o consumidor gerencia também middleware, runtime, aplicações e dados; o "apenas" soaria errado. A banca considerou certo, provavelmente seguindo uma fonte que descreve o IaaS como aquele em que o consumidor administra SO e configurações sobre a infraestrutura fornecida (em contraste com PaaS/SaaS). Para provas futuras, não conte com esse "apenas" ser aceito sempre.

**Item 77 – Gabarito: C**
"Kubernetes é uma plataforma utilizada para manter e implantar um grupo de contêineres em tempo de execução, além de ser comumente utilizada junto com a ferramenta Docker, para melhor controle e implementação de aplicativos em contêineres."
Correto.

**Item 97 – Gabarito: E**
"O Ansible é uma solução de software que permite controlar um dispositivo, através de agentes nele instalados, a partir de um local diferente, sendo que a comunicação entre o servidor e o dispositivo ocorre por meio dos referidos agentes."
Errado: o Ansible é **agentless**; usa SSH/WinRM, sem agentes instalados nos nós gerenciados. (Puppet e Chef é que costumam usar agentes.)

## Pegadinhas do Cebraspe neste tema
- Trocar a definição entre os "Cs" (entrega x integração x implantação).
- Descrever SaaS e chamar de PaaS (item 75). Atenção ao "acessadas por navegador".
- Agentes: Ansible = sem agente; Puppet/Chef = com agente.
- "Apenas", "exclusivamente" nas responsabilidades do consumidor em nuvem (item 76 foi exceção).

## Para ir além
- Terraform (state, plan, apply, providers), Helm, GitOps (ArgoCD, Flux).
- Ferramentas CI/CD: Jenkins, GitLab CI, GitHub Actions, SonarQube; SAST x DAST x SCA.
- Docker: Dockerfile, volumes, redes, compose; imagens x contêineres; Podman (nativo no RHEL).
- Kubernetes: Pod, Deployment, Service, Ingress, ConfigMap, Secret, StatefulSet, namespaces.
- Nuvem: modelos de implantação (pública, privada, híbrida, comunidade), responsabilidade compartilhada, FaaS/serverless.
- Ansible: roles, handlers, vault, Galaxy; Puppet: manifests, facter, módulos.
- Métricas DORA (frequência de deploy, lead time, MTTR, taxa de falha).
