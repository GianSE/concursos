# 07 - Redes: modelo OSI, IEEE 802.3, 802.11g, VLAN e UDP

Itens da prova: **91, 92, 93, 94, 95, 96, 97, 98, 99, 100** (10 itens). Itens 91 e 93 anulados.

## O que estudar
- Camadas OSI e funções; protocolos por camada.
- Ethernet (IEEE 802.3): CSMA/CD, camadas física e enlace.
- Wi-Fi: 802.11b/g/a/n/ac/ax, frequências, taxas, DSSS/OFDM.
- VLAN (IEEE 802.1Q), trunk, roteamento entre VLANs (router-on-a-stick, switch L3).
- TCP x UDP.

## Teoria

### 1. Modelo OSI
| Camada | Função | Exemplos |
|---|---|---|
| 7 Aplicação | Serviços ao usuário | HTTP, DNS, SMTP |
| 6 Apresentação | Formato, criptografia, compressão | TLS (conceitual), JPEG |
| 5 Sessão | Controle de diálogo | RPC |
| 4 Transporte | Fim a fim, portas, segmentos | **TCP, UDP** |
| 3 Rede | Endereçamento lógico e **roteamento de pacotes entre redes diferentes** | IP, ICMP, roteadores |
| 2 Enlace | Quadros, MAC, acesso ao meio, detecção de erros | Ethernet, switches |
| 1 Física | Bits, sinais, meios | cabos, hubs |

A camada de transporte do OSI oferece serviços **orientados à conexão e não orientados à conexão** (TP0-TP4 de conexão; CLTS). No TCP/IP: TCP (conexão) e UDP (sem conexão).

### 2. IEEE 802.3 (Ethernet)
Define as especificações da **camada física e da subcamada MAC** da camada de enlace. Método de acesso clássico **CSMA/CD** (escuta a portadora, acesso múltiplo, detecção de colisão), usado em meio compartilhado/half-duplex; em redes full-duplex comutadas, colisões não ocorrem. (CSMA/CA é do Wi-Fi 802.11.)

### 3. 802.11b e 802.11g
| Padrão | Frequência | Taxa nominal | Técnica |
|---|---|---|---|
| 802.11b | 2,4 GHz | até 11 Mbps | DSSS (HR-DSSS) |
| 802.11g | 2,4 GHz | até **54 Mbps** | OFDM (compatível com b, usa DSSS nas taxas b) |
| 802.11a | 5 GHz | 54 Mbps | OFDM |
| 802.11n | 2,4/5 GHz | até 600 Mbps | MIMO |

### 4. VLAN e roteamento entre VLANs
- **VLAN**: segmentação lógica em camada 2; cada VLAN é um domínio de broadcast distinto. Isola tráfego.
- **802.1Q**: padrão de **tagging** de quadros (trunk) que carrega o VLAN ID.
- Hosts em VLANs diferentes só se comunicam por um dispositivo de **camada 3**. **Roteamento entre VLANs** = processo que **permite** o tráfego entre VLANs (router-on-a-stick com subinterfaces 802.1Q ou switch L3 com SVIs).

### 5. UDP x TCP
| | TCP | UDP |
|---|---|---|
| Conexão | Orientado (3-way handshake) | **Sem conexão** |
| Confiabilidade | Confirmação, retransmissão, ordem | **Sem garantia** de entrega/ordem |
| Overhead | Maior | Menor (cabeçalho 8 bytes) |
| Uso | Web, e-mail, SSH | DNS, VoIP, streaming, DHCP |
O UDP não implementa criptografia (para isso usa-se DTLS, QUIC etc.).

## Itens da prova comentados

**91 - Gabarito: ANULADO (X)**
> A camada física do 802.11b não usa o espalhamento espectral por sequência direta (DSSS) ao passo que o 802.11b usa transmissão fechada em unicast de rádio.

O enunciado trata de "802.11g" e menciona 802.11b nos dois lados, o que indica erro de redação (provavelmente o primeiro deveria ser 802.11g). Esse tipo de inconsistência costuma ser motivo de anulação; o motivo oficial não consta no material. Conteúdo útil: 802.11b usa DSSS.

**92 - Gabarito: CERTO (C)**
> O 802.11g utiliza a frequência de 2,4 GHz e permite até 54 Mbps de taxa nominal de transmissão.

Correto.

**93 - Gabarito: ANULADO (X)**
> O protocolo 801.Q deve ser suportado em um roteador capaz de realizar o roteamento entre VLANs.

Provável motivo: o padrão correto é **802.1Q**, e o item grafou "801.Q". Não afirmo o motivo oficial. Conceito: roteadores que fazem inter-VLAN com trunk precisam de 802.1Q.

**94 - Gabarito: ERRADO (E)**
> O roteamento entre VLANs consiste no processo de confinamento do tráfego de rede de uma VLAN para que este não seja encaminhado para outra VLAN.

É o contrário: o roteamento entre VLANs **permite** encaminhar tráfego de uma VLAN para outra. O confinamento é o papel da própria VLAN.

**95 - Gabarito: ERRADO (E)**
> Os protocolos de transporte no modelo OSI são orientados à conexão somente.

O OSI prevê transporte orientado e não orientado à conexão.

**96 - Gabarito: CERTO (C)**
> Por fundamento, no modelo OSI, a camada de rede fornece os meios necessários para fazer a transferência de pacotes de um nó para outro nó conectado em redes diferentes.

Roteamento e endereçamento lógico entre redes distintas.

**97 - Gabarito: CERTO (C)**
> O IEEE 802.3 define o método de acesso à rede local usando o CSMA/CD.

Correto.

**98 - Gabarito: CERTO (C)**
> O IEEE 802.3 define como deve ser o controle de acesso da camada física e da camada de enlace de dados do padrão Ethernet com fio.

802.3 abrange a camada física e a subcamada MAC do enlace.

**99 - Gabarito: ERRADO (E)**
> O UDP implementa por padrão a criptografia 3DES no modo de entrega de datagrama USER-MODE.

UDP não tem criptografia nativa; 3DES nem é padrão do UDP.

**100 - Gabarito: ERRADO (E)**
> O UDP é um protocolo orientado à conexão e garante a entrega dos dados.

UDP é não orientado à conexão e não garante entrega.

## Pegadinhas do Cebraspe neste tema
- "Somente", "apenas" sobre OSI/transporte.
- Inverter função (roteamento entre VLANs x isolamento de VLANs).
- Atribuir a UDP características de TCP; inventar recursos (3DES, USER-MODE).
- Padrão 802.3 (cabeada) x 802.11 (sem fio); CSMA/CD x CSMA/CA.

## Para ir além
- 802.11n/ac/ax, WPA2/WPA3, 802.1X.
- Spanning Tree, VTP, native VLAN, switch L3, OSPF/BGP.
- TCP: controle de fluxo/congestionamento, flags; ICMP, ARP, DHCP, DNS.
- Sub-redes IPv4/IPv6 e CIDR.
