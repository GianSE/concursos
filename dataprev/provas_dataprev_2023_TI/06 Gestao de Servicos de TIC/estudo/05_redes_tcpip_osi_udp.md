# 05 - Redes: modelo TCP/IP, modelo OSI, TCP, UDP, ICMP, IP

Itens desta prova: **66, 67, 68, 69, 70, 71, 115, 116, 119, 120** (10 itens).

## O que estudar
- Camadas do modelo TCP/IP e do modelo OSI e a correspondência entre elas.
- IPv4 (32 bits) x IPv6 (128 bits), endereçamento.
- TCP x UDP: conexão, confiabilidade, controle de fluxo e congestionamento.
- ICMP, gateway, roteador.
- Protocolos de aplicação: HTTP, HTTPS, SMTP, POP3, IMAP, DNS, FTP, DHCP.

## Teoria

### Modelos de camadas
| OSI (7) | TCP/IP (4) | Exemplos |
|---|---|---|
| 7 Aplicação | Aplicação | HTTP, HTTPS, SMTP, POP3, IMAP, DNS, FTP, DHCP, SSH |
| 6 Apresentação | Aplicação | Criptografia/formatos (TLS por vezes associado) |
| 5 Sessão | Aplicação | Controle de diálogo |
| 4 Transporte | Transporte | **TCP**, **UDP** |
| 3 Rede | Internet | **IP**, **ICMP**, ARP (limítrofe), roteamento |
| 2 Enlace de dados | Acesso à rede (Enlace + Física) | Ethernet (MAC), Wi-Fi |
| 1 Física | Acesso à rede | Cabos, sinais |

Regra de bolso: **HTTP, SMTP, DNS, FTP = aplicação**; **TCP/UDP = transporte**; **IP/ICMP = internet (rede)**.

### Endereçamento IP
- **IPv4**: **32 bits** (quatro octetos, ex.: 192.168.0.1), ~4,3 bilhões de endereços.
- **IPv6**: **128 bits** (oito grupos hexadecimais).
- 64 bits é o tamanho típico do identificador de interface do IPv6 (a metade final do endereço), mas não do IPv4. Também é o tamanho do endereço MAC EUI-64.

### TCP x UDP
| | TCP | UDP |
|---|---|---|
| Conexão | **Orientado à conexão** (handshake de 3 vias: SYN, SYN-ACK, ACK) | **Sem conexão** |
| Confiabilidade | Confirmações, retransmissão, ordenação, controle de fluxo e de congestionamento | **Sem garantia** de entrega, ordem ou duplicidade (best effort) |
| Cabeçalho | 20 bytes ou mais | 8 bytes |
| Uso típico | Web, e-mail, transferência de arquivos | DNS (consultas), streaming, VoIP, jogos, DHCP |
| Criptografia | Nenhuma nativa (usa-se TLS por cima) | Nenhuma nativa (usa-se DTLS/QUIC por cima) |

### ICMP
Protocolo da camada de **Internet**, usado para **mensagens de controle e diagnóstico/erro** (ping = echo request/reply, traceroute, destination unreachable, time exceeded). **Não é protocolo de roteamento.** Protocolos de roteamento: RIP, OSPF, EGP/BGP (OSPF e RIP rodam sobre IP/UDP; BGP sobre TCP).

### Gateway, roteador
- **Roteador** encaminha pacotes entre redes diferentes com base no endereço IP de destino.
- **Gateway** (gateway padrão): equipamento ou host que conecta uma rede a outra e encaminha pacotes entre elas; em sentido amplo, também traduz entre protocolos/arquiteturas diferentes. Um computador com duas interfaces e roteamento ativado pode atuar como gateway.

### OSI: camada de rede e transporte
- **Rede (camada 3)**: entrega de pacotes **de um nó a outro, mesmo em redes diferentes** (endereçamento lógico e roteamento).
- **Transporte (camada 4)**: comunicação fim a fim entre processos. No OSI existem protocolos de transporte **orientados à conexão e não orientados à conexão** (o conjunto OSI também define os dois modos). No TCP/IP, TCP e UDP representam essas duas categorias.

## Itens da prova comentados

**Item 66 - Gabarito: ERRADO (E)**
Enunciado: O IPv4 funciona como identificador de 64 bits utilizado para identificar dispositivos em uma rede.
Comentário: o IPv4 tem **32 bits**. Versão certa: "...identificador de 32 bits...".

**Item 67 - Gabarito: CERTO (C)**
Enunciado: O TCP é utilizado na camada de transporte e opera orientado à conexão.
Comentário: C. Definição básica.

**Item 68 - Gabarito: ERRADO (E)**
Enunciado: O protocolo ICMP (internet control message protocol) é amplamente utilizado para roteamento de pacotes e opera na camada de Internet do modelo de referência TCP/IP.
Comentário: a camada está certa, mas o ICMP serve para **controle e diagnóstico** (mensagens de erro, ping), não para roteamento de pacotes. Versão certa: "...amplamente utilizado para mensagens de controle e erro...".

**Item 69 - Gabarito: CERTO (C)**
Enunciado: Um computador que atua na função de gateway tem a capacidade de conectar duas redes diferentes, fazendo o roteamento dos pacotes entre elas.
Comentário: C.

**Item 70 - Gabarito: CERTO (C)**
Enunciado: A camada de aplicação do modelo de referência TCP/IP suporta o uso do protocolo SMTP (simple mail transfer protocol) para correio eletrônico.
Comentário: C. SMTP envia e-mails (porta 25/587, TCP), na camada de aplicação.

**Item 71 - Gabarito: ERRADO (E)**
Enunciado: O protocolo HTTP (hypertext transfer protocol) opera na camada de transporte do modelo de referência TCP/IP.
Comentário: HTTP é da camada de **aplicação** (usa TCP no transporte). Versão certa: "...opera na camada de aplicação...".

**Item 115 - Gabarito: ERRADO (E)**
Enunciado: Os protocolos de transporte no modelo OSI são orientados à conexão somente.
Comentário: o modelo OSI admite protocolos de transporte orientados e não orientados à conexão. O "somente" torna o item errado.

**Item 116 - Gabarito: CERTO (C)**
Enunciado: Por fundamento, no modelo OSI, a camada de rede fornece os meios necessários para fazer a transferência de pacotes de um nó para outro nó conectado em redes diferentes.
Comentário: C. Função da camada de rede: roteamento e entrega entre redes.

**Item 119 - Gabarito: ERRADO (E)**
Enunciado: O UDP implementa por padrão a criptografia 3DES no modo de entrega de datagrama USER-MODE.
Comentário: UDP não implementa criptografia (e "USER-MODE" é invenção). Segurança é adicionada por camadas superiores (DTLS, IPsec, QUIC).

**Item 120 - Gabarito: ERRADO (E)**
Enunciado: O UDP é um protocolo orientado à conexão e garante a entrega dos dados.
Comentário: UDP é **não orientado à conexão** e **não garante entrega**. O enunciado descreve o TCP.

## Pegadinhas do Cebraspe neste tema
- Números trocados: IPv4 = 32 bits, IPv6 = 128 bits.
- **Protocolo na camada errada** (HTTP no transporte; ICMP no roteamento).
- Atributos do TCP atribuídos ao UDP (e vice-versa).
- Palavras absolutas: "somente", "sempre", "garante".
- Termos técnicos inventados com cara de real ("3DES", "USER-MODE").

## Para ir além
- Sub-redes e CIDR (máscara, cálculo de hosts), endereços privados (RFC 1918), NAT.
- ARP, DHCP, DNS (tipos de registro A, AAAA, MX, CNAME), portas conhecidas (80, 443, 25, 110, 143, 53, 22).
- Funcionamento de roteamento: estático x dinâmico (RIP, OSPF, BGP), tabela de roteamento, TTL.
- Controle de congestionamento do TCP (slow start), janela deslizante; comparação com QUIC/HTTP3.
- Camadas OSI: PDUs (bit, quadro, pacote, segmento/datagrama, dados).
- IPv6: cabeçalho, tipos de endereço, transição (dual stack, túneis).
