# 01 – SNMP (v1, v2, v3), MIB e RMON

Itens da prova: 51 a 60 (10 itens).

## O que estudar

- Arquitetura de gerência de redes: gerente (NMS), agente, MIB, SMI.
- SNMPv1: comunidades, operações (PDUs), portas, ausência de segurança real.
- SNMPv2 (v2c): novas PDUs (GetBulk, Inform), mudanças em relação ao v1.
- SNMPv3: modelo de segurança (USM), autenticação, privacidade, controle de acesso (VACM).
- MIB-II: o que é, grupos, gerência "por dispositivo".
- RMON (RMON1 e RMON2): sondas (probes), grupos, coleta de dados e alarmes.

## Teoria

### Arquitetura SNMP

- **Gerente (manager/NMS)**: estação que consulta e configura.
- **Agente**: software no dispositivo gerenciado (roteador, switch, servidor) que responde ao gerente e envia notificações.
- **MIB (Management Information Base)**: base de objetos gerenciáveis, organizada em árvore e identificada por OIDs.
- **SMI**: regras para definir e nomear objetos da MIB.
- Transporte: **UDP**. O agente escuta na **porta 161** (get/set). O gerente escuta na **porta 162** (traps e informs). Isso vale para v1, v2c e v3. Nunca são as portas 31 e 32.

### PDUs (mensagens)

| PDU | Versão | Função |
|---|---|---|
| GetRequest | v1 em diante | Lê o valor de um objeto |
| GetNextRequest | v1 em diante | Lê o próximo objeto na árvore (percorrer tabelas) |
| SetRequest | v1 em diante | Altera valor de um objeto |
| GetResponse / Response | v1 / v2 em diante | Resposta do agente |
| Trap | v1 (v2: SNMPv2-Trap) | Notificação assíncrona do agente ao gerente, sem confirmação |
| **GetBulkRequest** | **v2 em diante** | Lê grandes blocos de dados de uma vez (eficiente para tabelas) |
| **InformRequest** | **v2 em diante** | Notificação com confirmação, também usada entre gerentes |
| Report | v3 (uso interno) | Usada no tratamento de erros/engine ID |

### SNMPv1

- Segurança baseada em **community string**: uma "senha" em **texto simples** (plaintext) enviada em cada mensagem. Quem captura o tráfego lê a comunidade.
- Tipos clássicos de comunidade: **somente leitura (read-only)**, **leitura e escrita (read-write)** e, em vários textos, a comunidade usada para **traps**. Por isso afirmar que "só existem dois tipos" é arriscado.
- Padrões famosos e fracos: `public` (leitura) e `private` (escrita).
- Sem criptografia, sem autenticação de origem real, sem proteção de integridade.

### SNMPv2 / v2c

- Acrescentou **GetBulk** e **Inform**, contadores de 64 bits, melhor tratamento de erros.
- O v2c manteve o modelo de **comunidade** (o "c"). Segurança não melhorou de fato.

### SNMPv3

Não mudou a operação básica; mudou a **segurança**:

| Serviço | O que faz | Exemplos |
|---|---|---|
| Autenticação | Confirma a origem e garante integridade da mensagem | HMAC-MD5, HMAC-SHA |
| Privacidade | Cifra o conteúdo (confidencialidade) | DES, AES |
| Controle de acesso | Define quem lê/escreve em quais objetos | VACM (view-based access control) |

- Modelo de usuário: **USM (User-based Security Model)**.
- Níveis de segurança: `noAuthNoPriv`, `authNoPriv`, `authPriv`.
- Proteção contra replay (janela de tempo e contador de boots).
- Sobre **integridade**: o v3 permite **detectar** que o pacote foi alterado em trânsito. Ele não "permite violação" de integridade.

### MIB-II

- Padronizada para gerência TCP/IP (RFC 1213). Grupos como `system`, `interfaces`, `ip`, `icmp`, `tcp`, `udp`, `snmp`.
- É **orientada ao dispositivo**: cada equipamento tem sua MIB e seu agente, e o gerente consulta um por um. Não oferece visão consolidada de segmentos de rede.

### RMON (Remote Network Monitoring)

- É uma MIB (RFC 1757 para RMON1) cujos objetos ficam em **sondas (probes/monitores remotos)** que coletam estatísticas de um segmento inteiro, com análise local e envio ao gerente só do necessário.
- A MIB RMON permite ao gerente: **configurar e controlar** o monitor remoto, **coletar dados** e **receber alarmes/eventos**.
- **RMON1**: camadas 1 e 2 (Ethernet, Token Ring). Grupos clássicos: statistics, history, alarm, hosts, hostTopN, matrix, filter, capture (packet capture), event, e o grupo extra de Token Ring. Em resumo, **nove grupos** (dez contando Token Ring), e não vinte e dois.
- **RMON2**: estende para camadas superiores (rede até aplicação): diretório de protocolos, distribuição de protocolos, hosts e matrizes na camada de rede e de aplicação, etc.
- Existem duas versões: RMON1 (RMONv1) e RMON2 (RMONv2).

Comparação rápida:

| | MIB-II | RMON |
|---|---|---|
| Foco | Dispositivo individual | Segmento/rede |
| Onde está o agente | Em cada equipamento | Em sondas dedicadas ou no equipamento |
| Dados | Contadores simples | Estatísticas, histórico, alarmes, captura de pacotes |

## Itens da prova comentados

### Item 51 — Gabarito: C
**Enunciado:** Uma das características de segurança do SNMPv1 é o uso de comunidades na forma de textos simples.

**Comentário:** Correto. O v1 só tem como "segurança" a community string em texto claro. A banca chama de "característica de segurança" mesmo sendo fraca. Não confunda: o item não diz que é segura.

### Item 52 — Gabarito: E
**Enunciado:** No SNMPv1, as comunidades estão restritas a dois tipos apenas, leitura e leitura e escrita.

**Comentário:** Errado. Além de leitura e leitura/escrita, a bibliografia costuma citar a comunidade de **traps**. A palavra "apenas/restritas" tornou o item falso. Versão certa: "No SNMPv1, as comunidades podem ser de leitura, de leitura e escrita e de traps."

### Item 53 — Gabarito: E
**Enunciado:** O SNMPv2 utiliza, por padrão, as portas UDP 31 para agente e UDP 32 para o gerente.

**Comentário:** Errado. As portas padrão são **UDP 161** (agente) e **UDP 162** (gerente, traps/informs). Memorize: 161 consulta, 162 trap.

### Item 54 — Gabarito: E
**Enunciado:** Mesmo com funcionalidades adicionais de segurança, o SNMPv3 permite violação de integridade, pois é possível garantir que um pacote foi alterado em trânsito.

**Comentário:** Errado. A frase é contraditória. O v3 **garante integridade** (autenticação via HMAC), isto é, permite **detectar** que o pacote foi alterado. Versão certa: "Com as funcionalidades de segurança, o SNMPv3 evita violação de integridade, pois é possível detectar que um pacote foi alterado em trânsito."

### Item 55 — Gabarito: C
**Enunciado:** No SNMPv2, foram acrescentadas as PDUs (protocols data units) getbulk request e inform.

**Comentário:** Correto. GetBulkRequest e InformRequest são as novidades clássicas do v2. (O texto traz "protocols data units" com pequena imprecisão de grafia, sem efeito no julgamento.)

### Item 56 — Gabarito: C
**Enunciado:** Diferentemente do SNMPv1 e do SNMPv2, o SNMPv3 fornece serviços de autenticação e privacidade.

**Comentário:** Correto. Autenticação (HMAC) e privacidade (criptografia DES/AES) são a grande novidade do v3.

### Item 57 — Gabarito: E
**Enunciado:** A MIB RMON apresenta mecanismos para um gerente configurar e controlar um monitor remoto, mas não consegue coletar seus dados nem receber seus alarmes.

**Comentário:** Errado. Configurar/controlar **e também** coletar dados e receber alarmes. O "mas não consegue" inverte o sentido; o RMON existe justamente para coletar estatísticas e alarmes.

### Item 58 — Gabarito: C
**Enunciado:** Uma das características da MIB-II é que o gerenciamento é realizado em cada dispositivo individualmente, ou seja, cada dispositivo deve ter sua MIB e seu agente.

**Comentário:** Correto. A MIB-II é centrada no dispositivo. Essa limitação (sem visão de segmento) é uma das motivações do RMON.

### Item 59 — Gabarito: E
**Enunciado:** A versão RMON1 define vinte e dois grupos de MIB para o monitoramento básico de rede.

**Comentário:** Errado. O RMON1 define **nove grupos** (dez com o de Token Ring). O número 22 não corresponde ao RMON1. Cuidado: Cebraspe costuma trocar números de grupos, portas e versões.

### Item 60 — Gabarito: C
**Enunciado:** Existem duas versões do RMON, conhecidas por RMON1 ou RMONv1, e RMON2 ou RMONv2.

**Comentário:** Correto.

## Pegadinhas do Cebraspe neste tema

- Palavras absolutas: "apenas", "restritas", "não consegue", "nem". Basta uma para tornar o item errado.
- Troca de números: portas 161/162, quantidade de grupos RMON.
- Inversão de sentido de segurança: v3 "permite violação" quando na verdade impede/detecta.
- Atribuir ao v2 recursos de segurança que só chegaram no v3.
- Confundir MIB-II (por dispositivo) com RMON (por segmento).

## Para ir além

- Diferença entre Trap (sem confirmação) e Inform (com confirmação).
- Estrutura da árvore de OIDs (iso.org.dod.internet.mgmt.mib-2).
- ASN.1/BER e SMI (SMIv1 x SMIv2).
- Comandos `snmpget`, `snmpwalk`, `snmpbulkwalk` (Net-SNMP).
- Grupos do RMON2 e comparação detalhada RMON1 x RMON2.
- Boas práticas: desativar v1/v2c, usar v3 authPriv, trocar `public`/`private`, ACL por origem.
