# 07 – Produtos de Nuvem: AWS, Azure, Google Cloud e Microsoft 365

Itens desta prova: **93, 96, 97, 98, 99, 100, 101, 102** (8 itens). Dois itens (99 e 100) dependem da figura de arquitetura AWS.

## O que estudar
- Equivalência de serviços entre provedores (armazenamento, computação, análise de dados, rede).
- Azure: Blob Storage, Bastion, Stream Analytics/Data Services.
- AWS: Direct Connect, VMware Cloud on AWS, modelos de resiliência.
- Google Cloud: Dataproc, BigQuery, Apigee.
- Microsoft 365 E5: segurança e conformidade, Power BI.

## Teoria

### 1. Tabela de equivalências (essencial)
| Categoria | AWS | Azure | Google Cloud |
|---|---|---|---|
| Máquina virtual | EC2 | Virtual Machines | Compute Engine |
| Armazenamento de objetos | **S3** | **Blob Storage** | Cloud Storage |
| Armazenamento de arquivos | EFS / FSx | Azure Files | Filestore |
| Banco relacional gerenciado | RDS / Aurora | Azure SQL Database | Cloud SQL / Spanner |
| NoSQL | DynamoDB | Cosmos DB | Firestore / Bigtable |
| Data warehouse | Redshift | Synapse Analytics | **BigQuery** |
| Hadoop/Spark gerenciado | EMR | HDInsight / Databricks | **Dataproc** |
| Streaming / IoT | Kinesis / IoT Core | **Stream Analytics**, Event Hubs, IoT Hub | Dataflow, Pub/Sub, IoT Core (descontinuado) |
| Contêineres (K8s) | EKS | AKS | GKE |
| Serverless | Lambda | Functions | Cloud Functions / Cloud Run |
| API management | API Gateway | API Management | **Apigee** |
| Conexão dedicada on-premises | **Direct Connect** | ExpressRoute | Cloud Interconnect |
| VPN | Site-to-Site VPN | VPN Gateway | Cloud VPN |
| Acesso seguro a VMs | Systems Manager Session Manager | **Azure Bastion** | IAP (Identity-Aware Proxy) |

### 2. Azure
- **Blob Storage**: armazenamento de objetos para grandes volumes de dados não estruturados (imagens, vídeo, backups, logs). Camadas hot/cool/cold/archive.
- **Azure Bastion**: serviço PaaS para acessar VMs por **RDP/SSH** pelo navegador (portal) via TLS, **sem expor IP público das VMs**. Exige, na rede virtual, uma sub-rede dedicada chamada **`AzureBastionSubnet`** (tamanho mínimo /26). Útil em desenho de DMZ/hub-spoke.
- **Análise quase em tempo real de fluxo de dados (streaming) de dispositivos IoT**: é a função do **Azure Stream Analytics** (com Event Hubs/IoT Hub). "Azure Data Services" é um nome genérico (família de serviços de dados).

### 3. AWS – Direct Connect e VMware Cloud on AWS
- **AWS Direct Connect (DX)**: conexão de rede **dedicada e privada** entre o datacenter do cliente e a AWS, em uma *DX location*; menor latência e mais previsibilidade que a internet.
- **VMware Cloud on AWS (SDDC)**: datacenter definido por software VMware (vSphere, vSAN, NSX) executado na infraestrutura AWS.
- Modelos de resiliência de conectividade recomendados pela AWS:
  | Modelo | Desenho | SLA-alvo |
  |---|---|---|
  | Desenvolvimento/teste (non-resilient) | 1 conexão | sem resiliência |
  | **Alta resiliência** (high resiliency) | **1 conexão em cada um de 2 locais** DX distintos | 99,9% |
  | **Resiliência máxima** (maximum resiliency) | **2 conexões em cada um de 2 locais** (4 no total) | **99,99%** |
- **SLA** = *service level agreement* (acordo de nível de serviço), e não "service layer agreement". Percentuais de SLA altos (99,9%, 99,99%) são desejáveis; "no máximo 89,99%" seria péssimo para carga crítica. Para **cargas críticas** o recomendado é **no mínimo 99,99%**.

### 4. Google Cloud
- **Dataproc**: serviço **gerenciado de Hadoop/Spark** (e ecossistema) para processar dados em lote/ETL e machine learning. A solução principal de **análise de dados/data warehouse** é o **BigQuery**.
- **Apigee**: plataforma de **gerenciamento de APIs** (design, segurança, publicação, análises, monetização). É oferecida como serviço gerenciado em nuvem (comumente classificada como PaaS) e também em opções híbridas/on-premises. Não é um serviço de infraestrutura (IaaS).
- **Multicloud/híbrido**: Anthos (GKE Enterprise) e Apigee Hybrid ilustram gestão em múltiplos ambientes.

### 5. Microsoft 365 E5
- Suíte com licenciamento por usuário que reúne Office, Teams, Exchange, SharePoint, segurança (Defender, Entra ID P2), conformidade (Purview) e analytics (**Power BI Pro** incluído).
- **Power BI Pro** é uma licença também **vendida avulsa** (e há Premium Per User); portanto o Power BI não é "exclusivo" do E5 do ponto de vista comercial. Veja o comentário do item 93.
- Funcionalidades de proteção da informação: rótulos de sensibilidade, DLP, criptografia de mensagens, gestão de direitos (RMS/IRM), retenção, eDiscovery, Defender for Office 365.

## Itens da prova comentados

**Item 93 – Gabarito oficial: E**
> O Power BI Pro não é funcionalidade exclusiva do Microsoft 365 E5.

Errado, segundo o gabarito oficial. *Ponto de atenção*: a leitura literal ("o Power BI Pro pode ser obtido fora do E5") parece verdadeira, pois a licença avulsa existe e também está em outros planos. O gabarito definitivo manteve E, e não consegui identificar com segurança a linha de raciocínio da banca (possivelmente o texto original de referência tratava o Power BI Pro como funcionalidade própria do E5). Memorize o gabarito oficial e lembre que, em itens de produto Microsoft, a banca segue a documentação que usou como fonte, que pode divergir da prática comercial.

**Item 96 – Gabarito oficial: X (ANULADO)**
> Blob Storage é a solução de cloud computing para armazenamento de dados do Microsoft Azure.

Anulado. Provável motivo: o Azure tem **várias** soluções de armazenamento (Blob, Files, Queue, Table, Disk), então "a solução" é imprecisa. Hipótese, sem confirmação oficial.

**Item 97 – Gabarito oficial: C**
> Considere-se que um empregado da área de arquitetura de software esteja desenvolvendo um projeto de DMZ com a utilização da nuvem Microsoft Azure. Considere-se, ainda, que esse empregado, em sua posição, oriente a utilização do Azure Bastion, produto em cloud que permite que logons sejam realizados em máquinas virtuais (VM), na rede virtual, por meio de protocolos, como o SSH ou o RDP, sem expor as VM diretamente à Internet. Nesse caso, o Bastion irá requerer uma sub-rede dedicada chamada AzureBastionSubnet.

Certo. O Bastion exige a sub-rede `AzureBastionSubnet`.

**Item 98 – Gabarito oficial: X (ANULADO)**
> Google Cloud DataProc é a solução para análise de dados da Google Cloud.

Anulado. Provável motivo: Dataproc é uma solução de processamento (Hadoop/Spark) e não "a" solução de análise de dados da Google Cloud (que seria o BigQuery, entre outras). Hipótese.

**Item 99 – Gabarito oficial: E** (depende da figura)
> É recomendado que a arquitetura ilustrada na figura precedente tenha previsão de um SLA (service layer agreement) de, no máximo, 89,99% em cargas de trabalho críticas para conectividade com o Vmware Cloud no AWS SDDC.

Errado. A figura mostra a VMware Cloud on AWS (SDDC) ligada por dois locais AWS Direct Connect ao datacenter corporativo. O recomendado para carga crítica é SLA **mínimo** de **99,99%**, não "máximo de 89,99%". Além disso, a sigla é *service level agreement*.

**Item 100 – Gabarito oficial: E** (depende da figura)
> Na configuração apresentada na figura, um cliente usará duas conexões iguais do AWS Direct Connect de dois locais diferentes, o que garantirá resiliência à falha de conectividade.

Errado. Na figura há um circuito em cada um de dois locais DX (modelo de **alta resiliência**, 99,9%), ligados ao SDDC; o item afirma que isso "garantirá" resiliência, termo absoluto, e descreve o desenho de forma imprecisa. A resiliência máxima exigiria duas conexões independentes em cada local. *Ponto de atenção*: a justificativa exata da banca não é conhecida; a leitura acima é a mais coerente com a documentação AWS.

**Item 101 – Gabarito oficial: E**
> O Google ApiGee é fornecido nas modalidades PaaS e IaaS.

Errado. Apigee é gerenciamento de APIs entregue como serviço de plataforma (PaaS, também com opção híbrida), não como IaaS.

**Item 102 – Gabarito oficial: E**
> A Azure Data Services fornece análise quase em tempo real para fluxo rápido, dados de streaming de inúmeros dispositivos e sensores de IOT.

Errado, segundo o gabarito. A função descrita é de um serviço específico, o **Azure Stream Analytics** (ou Event Hubs/IoT Hub na ingestão), e não da família genérica "Data Services". Troca de nome do produto.

## Pegadinhas do Cebraspe neste tema
- **Nome de produto trocado**: a função certa atribuída ao serviço errado (Dataproc x BigQuery, Data Services x Stream Analytics).
- **Siglas deturpadas** (SLA = service *level* agreement).
- Termos absolutos: "garantirá", "no máximo", "exclusivo".
- Itens com figura: leia o desenho (quantos circuitos, quantos locais).
- Itens anulados costumam ser os de redação ambígua ("a solução").

## Para ir além
- Mapa de serviços AWS x Azure x GCP (documentação oficial de comparação de serviços).
- AWS: VPC, IAM, S3 (classes de armazenamento), CloudTrail, GuardDuty, Security Hub, KMS, Well-Architected Framework (pilares).
- Azure: Entra ID, NSG, Azure Firewall, Key Vault, Sentinel, Defender for Cloud.
- GCP: IAM, VPC Service Controls, Cloud KMS, Security Command Center.
- Microsoft 365: Purview, rótulos de sensibilidade, DLP, Defender XDR, diferenças E3 x E5.
