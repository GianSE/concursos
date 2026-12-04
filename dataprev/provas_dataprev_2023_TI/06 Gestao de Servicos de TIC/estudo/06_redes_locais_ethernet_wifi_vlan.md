# 06 - Redes locais: Ethernet (802.3), Wi-Fi (802.11) e VLAN (802.1Q)

Itens desta prova: **111, 112, 113, 114, 117, 118** (6 itens). Os itens **111 e 113 foram anulados**.

## O que estudar
- IEEE 802.3 (Ethernet): CSMA/CD, camadas física e enlace (MAC/LLC), quadro Ethernet.
- IEEE 802.11 (a/b/g/n/ac/ax): frequências, taxas, modulação (DSSS, OFDM).
- VLAN: conceito, 802.1Q (tagging), trunk, roteamento entre VLANs (router-on-a-stick, switch L3).

## Teoria

### IEEE 802.3 (Ethernet)
- Define a **camada física** e a subcamada **MAC (controle de acesso ao meio)** da camada de enlace do Ethernet com fio. A subcamada LLC é definida pelo 802.2.
- Método de acesso clássico: **CSMA/CD** (Carrier Sense Multiple Access with Collision Detection): escutar o meio, transmitir se livre, detectar colisão, interromper e esperar um tempo aleatório (backoff exponencial). Foi essencial em redes com hubs/meio compartilhado. Em redes comutadas full-duplex modernas, o CSMA/CD não é mais necessário.
- Taxas: 10 Mbps (10BASE-T), 100 Mbps (Fast Ethernet), 1 Gbps (1000BASE-T), 10 Gbps etc.

### IEEE 802.11 (Wi-Fi)
| Padrão | Frequência | Taxa nominal máxima | Observações |
|---|---|---|---|
| 802.11b | 2,4 GHz | 11 Mbps | **DSSS** (espalhamento espectral por sequência direta) |
| 802.11a | 5 GHz | 54 Mbps | OFDM |
| **802.11g** | **2,4 GHz** | **54 Mbps** | OFDM; compatível com 802.11b |
| 802.11n | 2,4 e 5 GHz | até 600 Mbps | MIMO |
| 802.11ac | 5 GHz | Gbps | MU-MIMO |
| 802.11ax (Wi-Fi 6) | 2,4/5 (e 6) GHz | Gbps | OFDMA |

### VLAN e 802.1Q
- **VLAN**: segmentação lógica de uma rede em domínios de broadcast distintos, mesmo no mesmo switch. Cada VLAN é, normalmente, uma sub-rede IP.
- **IEEE 802.1Q**: padrão de **tagging** (marcação de quadros com o VLAN ID de 12 bits) usado em links **trunk** entre switches e entre switch e roteador. Atenção: o padrão é "802.1Q", e não "801.Q".
- **Roteamento entre VLANs**: por padrão, VLANs não se comunicam entre si; para que o tráfego passe de uma VLAN para outra é necessário um dispositivo de camada 3. Formas: roteador com subinterfaces 802.1Q (*router-on-a-stick*), ou switch de camada 3 com interfaces virtuais (SVI). O roteador/ switch L3 precisa **entender 802.1Q** para receber o tráfego marcado.

```
Roteador (router-on-a-stick, estilo Cisco)
interface g0/0.10
 encapsulation dot1Q 10
 ip address 192.168.10.1 255.255.255.0
interface g0/0.20
 encapsulation dot1Q 20
 ip address 192.168.20.1 255.255.255.0
```

## Itens da prova comentados

**Item 111 - Gabarito: ANULADO (X)**
Enunciado: A camada física do 802.11b não usa o espalhamento espectral por sequência direta (DSSS) ao passo que o 802.11b usa transmissão fechada em unicast de rádio.
Comentário: anulado. O enunciado se contradiz: compara o 802.11b com ele mesmo e a introdução do bloco fala em 802.11g. Provavelmente havia erro de digitação (o primeiro deveria ser 802.11g) e o conteúdo técnico também fica comprometido: o 802.11b usa DSSS. Motivo exato da anulação não divulgado no gabarito que tenho; a explicação acima é a mais provável.

**Item 112 - Gabarito: CERTO (C)**
Enunciado: O 802.11g utiliza a frequência de 2,4 GHz e permite até 54 Mbps de taxa nominal de transmissão.
Comentário: C. Dado de memória obrigatório: 802.11g = 2,4 GHz e 54 Mbps.

**Item 113 - Gabarito: ANULADO (X)**
Enunciado: O protocolo 801.Q deve ser suportado em um roteador capaz de realizar o roteamento entre VLANs.
Comentário: anulado, quase certamente por erro de grafia: o protocolo é **802.1Q**, não "801.Q". Se fosse lido como 802.1Q, o item seria certo.

**Item 114 - Gabarito: ERRADO (E)**
Enunciado: O roteamento entre VLANs consiste no processo de confinamento do tráfego de rede de uma VLAN para que este não seja encaminhado para outra VLAN.
Comentário: o oposto. O **confinamento** é a função da própria VLAN (isolar domínios de broadcast). O roteamento entre VLANs é o processo que **permite o encaminhamento** do tráfego de uma VLAN para outra.

**Item 117 - Gabarito: CERTO (C)**
Enunciado: O IEEE 802.3 define o método de acesso à rede local usando o CSMA/CD (carrier-sense multiple access with collision detection).
Comentário: C.

**Item 118 - Gabarito: CERTO (C)**
Enunciado: O IEEE 802.3 define como deve ser o controle de acesso da camada física e da camada de enlace de dados do padrão Ethernet com fio.
Comentário: C. O 802.3 abrange a camada física e a subcamada MAC do enlace.

## Pegadinhas do Cebraspe neste tema
- Itens com erro de digitação evidente costumam ser **anulados** (111, 113). Não gaste energia tentando "adivinhar" o que ele quis dizer: no dia, na dúvida, deixe em branco.
- Inverter o conceito (item 114: confinar x permitir roteamento).
- Dados numéricos de padrões Wi-Fi (frequência e taxa) trocados entre a/b/g/n.

## Para ir além
- Wi-Fi: WPA2/WPA3, SSID, canais não sobrepostos (1, 6, 11), CSMA/CA (usado no Wi-Fi em vez de CD), RTS/CTS.
- Ethernet: switches x hubs, tabela MAC, domínios de colisão e de broadcast, Spanning Tree (STP, 802.1D), agregação de links (802.3ad/LACP), PoE (802.3af/at).
- VLAN nativa, VLAN de voz, VTP, trunk x access.
- 802.1X (autenticação por porta).
