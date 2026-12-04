# 08 – Redes: 802.11, VLAN, modelo OSI, IEEE 802.3 e UDP

Itens da prova: 99, 100, 101, 102, 103, 104, 105, 106, 107, 108 (10 itens).

## O que estudar

- Padrões Wi-Fi: 802.11b, 802.11a, 802.11g, 802.11n/ac/ax (faixas, taxas, modulações).
- VLANs, trunk 802.1Q, roteamento entre VLANs (router-on-a-stick, switch L3).
- Modelo OSI: funções das 7 camadas, protocolos de transporte.
- Ethernet IEEE 802.3: CSMA/CD, camadas física e MAC.
- UDP x TCP.

## Teoria

### Wi-Fi 802.11

| Padrão | Faixa | Taxa nominal máx. | Técnica |
|---|---|---|---|
| 802.11 (original) | 2,4 GHz | 1 a 2 Mbps | FHSS ou DSSS |
| **802.11b** | 2,4 GHz | **11 Mbps** | **DSSS** (HR-DSSS) |
| 802.11a | 5 GHz | 54 Mbps | OFDM |
| **802.11g** | **2,4 GHz** | **54 Mbps** | **OFDM** (compatível com 802.11b, que usa DSSS) |
| 802.11n | 2,4 e 5 GHz | até 600 Mbps | MIMO, OFDM |
| 802.11ac | 5 GHz | Gbps | MU-MIMO |
| 802.11ax (Wi-Fi 6) | 2,4/5 (e 6) GHz | Gbps | OFDMA |

O 802.11g usa DSSS apenas no modo de compatibilidade com o 802.11b. Seu desempenho a 54 Mbps usa OFDM. Dica: **b = 11 Mbps; a e g = 54 Mbps; g = 2,4 GHz; a = 5 GHz**.

### VLAN e roteamento entre VLANs

- **VLAN**: domínio de broadcast lógico num switch. Separa tráfego em camada 2.
- **Trunk 802.1Q**: enlace que carrega várias VLANs com **tag de 4 bytes** (VLAN ID de 12 bits, 1 a 4094). O padrão é **IEEE 802.1Q** (e não "801.Q").
- Hosts de VLANs diferentes só se comunicam por um dispositivo de **camada 3**.
- **Roteamento entre VLANs**: processo de **encaminhar tráfego de uma VLAN para outra** por meio de roteador ou switch L3. Formas:
  - **Router-on-a-stick**: um enlace trunk entre switch e roteador, com **subinterfaces** (cada uma com encapsulamento 802.1Q e IP de gateway da VLAN).
  - **Switch L3 com SVIs** (interfaces virtuais por VLAN).
  - Uma interface física por VLAN (antiquada).
- O roteador/switch L3 precisa suportar trunking 802.1Q para o modelo router-on-a-stick.

```
! Cisco - router-on-a-stick
interface g0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
interface g0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
```

**Isolamento** de tráfego entre VLANs é o efeito da própria segmentação (e de ACLs), o oposto do que o roteamento entre VLANs faz.

### Modelo OSI

| Camada | Nome | Função / PDU | Exemplos |
|---|---|---|---|
| 7 | Aplicação | Serviços de rede ao usuário | HTTP, DNS, SMTP |
| 6 | Apresentação | Formato, criptografia, compressão | TLS (em parte), ASCII |
| 5 | Sessão | Controle de diálogo | NetBIOS, RPC |
| 4 | **Transporte** | Fim a fim, segmentos | **TCP (orientado à conexão), UDP (sem conexão)** |
| 3 | **Rede** | **Endereçamento lógico, roteamento; transferência de pacotes entre nós em redes diferentes** | IP, ICMP, OSPF |
| 2 | Enlace | Quadros, MAC, acesso ao meio | Ethernet, switches |
| 1 | Física | Bits, sinais, meios | Cabos, hubs |

- No OSI, a camada de transporte oferece serviços **orientados à conexão e não orientados à conexão** (a série ITU-T X.224/ISO 8073: TP0 a TP4 e o CLTP). No TCP/IP, TCP e UDP representam as duas modalidades. Afirmar que o transporte é "somente orientado à conexão" é falso.

### IEEE 802.3 (Ethernet)

- Define a **camada física e a subcamada MAC** (parte inferior da camada de enlace) da Ethernet com fio. A subcamada LLC é do 802.2.
- Método de acesso clássico: **CSMA/CD** (detecção de portadora, acesso múltiplo com detecção de colisão), em meio compartilhado/half-duplex. Em full-duplex com switches, colisões não ocorrem e o CSMA/CD é desnecessário.
- Wi-Fi (802.11) usa **CSMA/CA** (prevenção de colisão).

### UDP x TCP

| | UDP | TCP |
|---|---|---|
| Conexão | **Sem conexão** | Orientado à conexão (handshake) |
| Confiabilidade | **Não garante entrega**, ordem nem ausência de duplicatas | Entrega confiável, ordenada, controle de fluxo e congestionamento |
| Cabeçalho | 8 bytes (portas, tamanho, checksum) | 20+ bytes |
| Segurança nativa | **Nenhuma** (sem criptografia; use DTLS, IPsec, QUIC/TLS) | Nenhuma (TLS sobre TCP) |
| Usos | DNS, DHCP, SNMP, VoIP, streaming, jogos | HTTP(S), SSH, e-mail |

## Itens da prova comentados

### Item 99 — Gabarito: X (anulado)
**Enunciado:** A camada física do 802.11b não usa o espalhamento espectral por sequência direta (DSSS) ao passo que o 802.11b usa transmissão fechada em unicast de rádio.

**Comentário:** Anulado. A redação é incoerente: o enunciado do bloco fala de 802.11g, mas o item cita 802.11b duas vezes, dizendo que ele não usa DSSS (o 802.11b usa) e que "usa transmissão fechada em unicast de rádio" (expressão sem sentido técnico claro). O motivo oficial não consta nos arquivos; o provável é o erro/ambiguidade de redação. Para estudar: **802.11b usa DSSS**; o 802.11g usa OFDM (e DSSS na compatibilidade).

### Item 100 — Gabarito: C
**Enunciado:** O 802.11g utiliza a frequência de 2,4 GHz e permite até 54 Mbps de taxa nominal de transmissão.

**Comentário:** Correto.

### Item 101 — Gabarito: X (anulado)
**Enunciado:** O protocolo 801.Q deve ser suportado em um roteador capaz de realizar o roteamento entre VLANs.

**Comentário:** Anulado. Provável motivo: o protocolo se chama **802.1Q**, e o item escreveu "801.Q" (erro de digitação que muda o objeto). Motivo oficial não confirmado nos arquivos. Conteúdo conceitual: no modelo router-on-a-stick o roteador precisa suportar trunking 802.1Q.

### Item 102 — Gabarito: E
**Enunciado:** O roteamento entre VLANs consiste no processo de confinamento do tráfego de rede de uma VLAN para que este não seja encaminhado para outra VLAN.

**Comentário:** Errado. É o inverso: o roteamento entre VLANs **permite que o tráfego de uma VLAN seja encaminhado a outra**. Confinar é o papel da segmentação (VLAN em si).

### Item 103 — Gabarito: E
**Enunciado:** Os protocolos de transporte no modelo OSI são orientados à conexão somente.

**Comentário:** Errado. O transporte OSI admite serviços orientados e não orientados à conexão (TCP e UDP no mundo TCP/IP). O "somente" derruba o item.

### Item 104 — Gabarito: C
**Enunciado:** Por fundamento, no modelo OSI, a camada de rede fornece os meios necessários para fazer a transferência de pacotes de um nó para outro nó conectado em redes diferentes.

**Comentário:** Correto: roteamento entre redes é a função da camada 3.

### Item 105 — Gabarito: C
**Enunciado:** O IEEE 802.3 define o método de acesso à rede local usando o CSMA/CD (carrier-sense multiple access with collision detection).

**Comentário:** Correto.

### Item 106 — Gabarito: C
**Enunciado:** O IEEE 802.3 define como deve ser o controle de acesso da camada física e da camada de enlace de dados do padrão Ethernet com fio.

**Comentário:** Correto. O 802.3 cobre a camada física e a subcamada MAC (enlace).

### Item 107 — Gabarito: E
**Enunciado:** O UDP implementa por padrão a criptografia 3DES no modo de entrega de datagrama USER-MODE.

**Comentário:** Errado. O UDP **não tem criptografia** nem esse "modo USER-MODE". É um protocolo simples e sem segurança nativa.

### Item 108 — Gabarito: E
**Enunciado:** O UDP é um protocolo orientado à conexão e garante a entrega dos dados.

**Comentário:** Errado. UDP é **não orientado à conexão** e **não garante entrega**. As duas afirmações descrevem o TCP.

## Pegadinhas do Cebraspe neste tema

- Erros de digitação em siglas (801.Q, 802.11b/g trocados): podem gerar anulação, mas não conte com isso.
- Palavra "somente"/"apenas" em protocolos de transporte.
- Atribuir a UDP características de TCP.
- Inverter o objetivo (roteamento entre VLANs = permitir comunicação).
- Trocar frequência/taxa dos padrões Wi-Fi.

## Para ir além

- CSMA/CA, RTS/CTS, WPA2/WPA3, 802.1X, EAP, RADIUS.
- Spanning Tree (STP/RSTP), VTP, LACP, port security, VLAN hopping (ataques de double tagging).
- Modelo TCP/IP x OSI; PDUs (bit, quadro, pacote, segmento/datagrama).
- Padrões Ethernet: 100BASE-TX, 1000BASE-T, fibra; PoE (802.3af/at).
- Cabeçalhos IPv4/IPv6, ICMP, ARP, DHCP, DNS.
