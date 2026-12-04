# 05 – Redes (TCP/IP, IPsec), Linguagens e Contêineres

Itens desta prova: **87, 88, 89, 90, 91, 92** (6 itens).

## O que estudar
- Modelo TCP/IP: camadas e protocolos em cada uma; TCP x UDP.
- IPsec: modos, protocolos (AH, ESP), custo de processamento.
- Linguagens: Assembly x linguagens de alto nível; Python em segurança.
- Contêineres: imagem x contêiner, isolamento, diferença para VM.

## Teoria

### 1. Modelo TCP/IP (4 camadas)
| Camada | Função | Protocolos típicos |
|---|---|---|
| Aplicação | Serviços ao usuário/aplicação | HTTP/HTTPS, DNS, DHCP, FTP, SFTP, SSH, Telnet, SMTP, POP3, IMAP, SNMP, NTP |
| Transporte | Comunicação fim a fim, portas | **TCP**, **UDP** (também SCTP, QUIC sobre UDP) |
| Internet (Rede) | Endereçamento e roteamento | IP (IPv4/IPv6), ICMP, ARP*, **IPsec**, rotas (OSPF, BGP) |
| Acesso à rede (Enlace/Física) | Meio físico, quadros | Ethernet, Wi-Fi (802.11), PPP |

(*ARP é frequentemente alocado entre internet e enlace.)

**TCP x UDP**
| | TCP | UDP |
|---|---|---|
| Conexão | Orientado a conexão (handshake de 3 vias) | Sem conexão |
| Confiabilidade | Confirmação, retransmissão, ordem, controle de fluxo e de congestionamento | Nenhuma garantia |
| Overhead | Maior | Menor |
| Uso | Web, e-mail, transferência de arquivos | DNS (consultas), VoIP, vídeo/streaming, jogos |

**X.25** é um protocolo de **comutação de pacotes de rede de longa distância (WAN)**, das camadas física/enlace/rede do modelo OSI. **Não** é de aplicação.

### 2. IPsec
- Conjunto de protocolos da camada de **rede/internet** que oferece **confidencialidade, integridade e autenticação** de pacotes IP.
- Protocolos: **AH** (autenticação e integridade, sem cifrar) e **ESP** (cifra + integridade + autenticação). Troca de chaves por **IKE**.
- Modos: **transporte** (protege só o payload) e **túnel** (encapsula o pacote IP inteiro; usado em VPN site a site).
- Custo: cifrar/autenticar todo pacote consome CPU e aumenta overhead (cabeçalhos extras, MTU). Mesmo assim, afirmar que "necessita de maior carga de processamento que os **demais protocolos**" é generalização que a banca considerou errada (comparação com um conjunto indefinido de protocolos).

### 3. Linguagens de programação
- **Assembly**: linguagem de **baixo nível**, muito próxima do código de máquina, específica de cada arquitetura (x86, ARM). Dá controle total do hardware e é usada em drivers, firmware, otimizações e em **engenharia reversa/análise de malware** (desmontagem). Programas em Assembly são tão capazes de analisar e proteger quanto o programador os escrever; a linguagem em si não "protege". A banca considerou o item certo; veja o comentário.
- **Alto nível** (Python, Java, C#): abstração, portabilidade, produtividade.
- **Python em segurança**: muito usada em automação e pentest. Bibliotecas: **Scapy** (envio, captura e decodificação de pacotes), **socket** (conexões e varredura de portas), **python-nmap**, **requests**, **paramiko** (SSH), **pwntools**, **pefile/YARA** (análise de malware). Exemplo de varredura simples:

```python
import socket
def porta_aberta(host, porta, timeout=1):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout)
        return s.connect_ex((host, porta)) == 0

for p in (22, 80, 443):
    print(p, porta_aberta("127.0.0.1", p))
```
(Use apenas em ambientes que você está autorizado a testar.)

### 4. Contêineres
- **Contêiner**: unidade de software que empacota **código e dependências**; compartilha o **kernel do SO hospedeiro**, isolando processos com **namespaces** e limitando recursos com **cgroups**.
- **Imagem**: modelo imutável em camadas; o **contêiner** é a **instância em execução** da imagem.
- Diferença para VM: VM virtualiza hardware e roda SO convidado completo (hypervisor); contêiner é mais leve, inicia rápido, mas isolamento mais fraco (kernel compartilhado).
- Um aplicativo conteinerizado pode ser **testado como unidade** e implantado como **instância de uma imagem** no SO hospedeiro. Ferramentas: Docker, Podman, containerd; orquestração com Kubernetes.
- Segurança: imagens mínimas e verificadas, scan de vulnerabilidades, não rodar como root, segredos fora da imagem, registro privado.

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
USER 1000
CMD ["python", "app.py"]
```

## Itens da prova comentados

**Item 87 – Gabarito oficial: C**
> TCP e UDP são os principais protocolos da camada de transporte do modelo de referência TCP/IP, desenvolvido para descrever como é feita a comunicação e as funções de uma rede.

Certo. TCP e UDP são os dois protocolos clássicos da camada de transporte.

**Item 88 – Gabarito oficial: E**
> O IPsec necessita de maior carga de processamento que os demais protocolos.

Errado. Embora o IPsec tenha custo adicional por cifrar/autenticar, a comparação com "os demais protocolos" é absoluta e genérica. *Ponto de atenção*: a banca provavelmente entende que a carga depende de algoritmos e modo escolhidos e que não se pode afirmar isso de forma geral. Item de "texto solto" sem base normativa clara.

**Item 89 – Gabarito oficial: E**
> Os protocolos da camada de aplicação do modelo de referência TCP/IP são DNS, DHCP, HTTP, Telnet, FTP, SNMP, SMTP e X.25.

Errado. X.25 não é protocolo de aplicação (é de rede/WAN, comutação de pacotes). Os demais estão corretos. Pegadinha de lista com um intruso.

**Item 90 – Gabarito oficial: C**
> Programas desenvolvidos com a linguagem Assembly possuem alta capacidade de analisar e proteger o computador de vírus.

Certo, segundo o gabarito oficial. *Ponto de atenção*: a afirmação soa estranha, pois a linguagem em si não protege. A linha provável da banca: por ser de baixo nível, com acesso direto a hardware, memória e instruções, o Assembly permite escrever programas (como antivírus, analisadores e depuradores) com alta capacidade de inspeção do sistema. Aceite a regra "Assembly = baixo nível, acesso ao hardware, uso em análise de malware".

**Item 91 – Gabarito oficial: C**
> Um aplicativo conteinerizado pode ser testado como uma unidade e implantado como instância de uma imagem de contêiner no sistema operacional hospedeiro.

Certo. É exatamente o modelo de contêineres.

**Item 92 – Gabarito oficial: C**
> A linguagem Python pode ser adotada para a análise de malwares, o envio e a decodificação de pacotes, o acesso a servidores, a varredura de portas e de redes, e até mesmo para testes de intrusão.

Certo. Python é amplamente usada em todas essas atividades.

## Pegadinhas do Cebraspe neste tema
- **Intruso em lista de protocolos** (X.25, ou protocolo de outra camada).
- Camada x protocolo: DHCP/DNS são de aplicação; ICMP/IPsec de rede; TCP/UDP de transporte.
- Comparações absolutas ("maior que os demais", "sempre", "apenas").
- Itens de tecnologia genérica com redação "positiva" (Python serve para..., contêiner permite...) tendem a ser certos.

## Para ir além
- Modelo OSI x TCP/IP; portas conhecidas (22 SSH, 53 DNS, 80/443 HTTP/HTTPS, 25/587 SMTP, 110 POP3, 143 IMAP, 161 SNMP, 3389 RDP).
- Firewall (filtro de pacotes, stateful, WAF), IDS/IPS, proxy, VPN (IPsec x SSL/TLS), DMZ.
- TLS 1.2/1.3, DNSSEC, DoH/DoT.
- Docker x VM, Kubernetes (pod, deployment, service), segurança de contêineres (CIS Benchmarks).
- Python para segurança: Scapy, requests, sockets.
