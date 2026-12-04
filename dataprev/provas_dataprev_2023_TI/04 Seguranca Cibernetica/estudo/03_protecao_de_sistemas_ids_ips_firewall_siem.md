# 03 – Proteção de sistemas: malware, IDS/IPS, firewall, proxy, SIEM, BAS, controle de acesso e IoT

Itens da prova: 66, 67, 68, 80, 81, 82, 83, 86, 87, 88, 89, 98 (12 itens).

## O que estudar

- Malware: tipos e definições (spyware, vírus, worm, trojan, ransomware, rootkit, botnet).
- IDS x IPS: HIDS/NIDS, detecção por assinatura e por anomalia, passivo x ativo.
- Firewall: filtro de pacotes, stateful, proxy, NAT, NGFW.
- Proxy de aplicação x proxy de circuito.
- SIEM e uso forense; BAS; diferença para threat intelligence platform (TIP).
- Domínios de proteção em sistemas operacionais: matriz de acesso, ACL, capabilities.
- Segurança de IoT.

## Teoria

### Malware

| Tipo | Característica |
|---|---|
| Vírus | Infecta arquivos, precisa de hospedeiro e de execução |
| Worm | Propaga-se sozinho pela rede, sem hospedeiro |
| Trojan (cavalo de troia) | Parece legítimo, abre porta/instala algo |
| **Spyware** | **Coleta informações do usuário e envia a terceiros**, violando privacidade (keylogger, screenlogger, adware espião) |
| Ransomware | Cifra dados e exige resgate |
| Rootkit | Esconde presença do invasor/malware no sistema |
| Botnet/bot | Máquina controlada remotamente por C2 |

### IDS x IPS

| | IDS | IPS |
|---|---|---|
| Função | **Detectar** e alertar | Detectar **e bloquear/prevenir** |
| Posição | Fora do caminho (espelhamento/SPAN, tap): **passivo** | **Em linha (inline)** no caminho do tráfego: **ativo** |
| Ação | Gera alarme, log | Descarta pacote, derruba conexão, bloqueia origem, altera regra de firewall |
| Risco | Não impede o ataque | Falso positivo pode derrubar tráfego legítimo; vira ponto de falha |

- **NIDS** (rede) x **HIDS** (host).
- **Assinatura**: compara com padrões conhecidos (bom contra ataque conhecido, cego contra zero-day).
- **Anomalia/comportamento**: compara com perfil normal (pega o novo, mas gera falsos positivos).
- O IDS inspeciona o tráfego inclusive nas **camadas superiores** (aplicação, payload), diferentemente de um filtro de pacotes simples.
- **Ataques por portas permitidas no firewall**: o firewall deixa passar (por exemplo, HTTP na porta 80, com SQL injection no conteúdo). Justamente por isso o IDS é complementar: ele olha o conteúdo e **pode detectar** esse tipo de ataque.

### Firewall

| Tecnologia | O que faz |
|---|---|
| Filtro de pacotes (stateless) | Decide por pacote, com IP, porta e protocolo |
| Filtro dinâmico / stateful | Mantém tabela de estado das conexões |
| Proxy (gateway de aplicação/circuito) | Intermedia a conexão; cliente fala com o proxy |
| NAT | Traduz endereços; esconde a rede interna (considerado recurso associado ao firewall) |
| NGFW | Inspeção profunda, identificação de aplicação, IPS integrado |

**Proxy:**

- **Nível de aplicação (application-level gateway):** um proxy **diferente para cada aplicação** (HTTP, FTP, SMTP). Entende o protocolo e filtra o conteúdo.
- **Nível de circuito/transporte (circuit-level, ex.: SOCKS):** **proxy genérico** para conexões TCP e UDP, sem entender a aplicação.

### SIEM, BAS e TIP

- **SIEM** = SIM (gestão de informações de segurança: logs, retenção) + SEM (gestão de eventos em tempo real: correlação, alertas). Concentra logs de várias fontes (firewall, IDS, servidores, AD), correlaciona, alerta e **serve a investigações forenses e conformidade** por manter o histórico centralizado e pesquisável.
- **BAS (Breach and Attack Simulation):** **simula** ataques de forma contínua e automatizada contra o ambiente para **testar** se os controles funcionam, sem esperar um atacante real. É uma técnica de **validação**, não uma solução de proteção direta.
- **TIP/Threat Intelligence Platform:** plataforma para consultar e **compartilhar informações sobre ameaças** (IoCs, feeds, STIX/TAXII). Essa é a descrição que o item 82 atribuiu, incorretamente, ao BAS.
- Outros termos vizinhos: SOAR (automação e orquestração de resposta), EDR/XDR.

### Controle de acesso em sistemas operacionais (domínios de proteção)

Conceito (Silberschatz e outros): a **matriz de acesso** tem domínios (sujeitos) nas linhas e objetos nas colunas, com os direitos nas células. Ela é grande e esparsa, então se implementa de formas diferentes:

| Implementação | Como armazena | Observação |
|---|---|---|
| **Tabela global** | Triplas (domínio, objeto, direitos) numa tabela só | Simples, mas **fica enorme** e não aproveita agrupamentos: pouco viável em sistemas grandes |
| **Lista de controle de acesso (ACL) – por coluna** | Cada objeto guarda a lista de domínios e direitos | Muito usada (arquivos Unix/Windows); fácil revogar por objeto |
| **Lista de capacidades (capabilities) – por linha** | Cada domínio guarda lista de objetos e operações | Boa para saber o que um sujeito pode; difícil revogar |
| Mecanismo chave-cadeado (lock-key) | Compromisso entre os dois | Menos comum |

### Segurança de IoT

- Firmwares de IoT costumam ser **simples, pouco atualizados, com senhas padrão, serviços desnecessários expostos**, sem ciclo de patch. Por isso são alvos fáceis (botnet Mirai).
- Nenhum firmware é "imune" a vulnerabilidades conhecidas. Mitigações: atualização, troca de credenciais, segmentação de rede, desativar serviços, assinatura de firmware, inventário.

## Itens da prova comentados

### Item 66 — Gabarito: C
**Enunciado:** Spyware é um programa que coleta informações no computador do usuário e as envia para terceiros, violando a privacidade.

**Comentário:** Correto, é a definição de spyware.

### Item 67 — Gabarito: C
**Enunciado:** Os sistemas de detecção de intrusão (IDS, na sigla em inglês) fazem análise de atividades de uma rede, verificando o conteúdo das camadas superiores TCP/IP em busca de tentativas de ataque.

**Comentário:** Correto. O IDS de rede inspeciona o tráfego, inclusive conteúdo de camadas superiores, em busca de assinaturas ou anomalias.

### Item 68 — Gabarito: E
**Enunciado:** Em sistemas operacionais, há três tipos de sistemas de armazenamento de domínios de proteção, dos quais a lista de controle de acesso por coluna é o menos viável para grandes sistemas.

**Comentário:** Errado. A ACL (por coluna da matriz de acesso) é uma das formas **mais usadas** na prática. Quem é pouco viável em sistemas grandes é a **tabela global** (e, com ressalvas, outras estruturas), por causa do tamanho. Versão certa: "...dos quais a tabela global é a menos viável para grandes sistemas."
**Ponto de atenção:** a contagem "três tipos" depende do autor (tabela global, ACL, lista de capacidades; alguns citam lock-key como quarto). A banca focou na troca do "menos viável".

### Item 80 — Gabarito: E
**Enunciado:** O objetivo do IDS (intrusion detection system) é detectar atitudes suspeitas, impróprias, incorretas ou anômalas. No entanto, ataques realizados por meio de portas legítimas do firewall não podem ser detectados por este sistema.

**Comentário:** Errado. A primeira frase está certa; a segunda não. O IDS inspeciona o conteúdo e **pode** detectar ataques que atravessam portas liberadas no firewall (é um dos motivos de existir). Versão certa: "...ataques por portas legítimas do firewall podem ser detectados pelo IDS."

### Item 81 — Gabarito: C
**Enunciado:** Ao contrário do IDS (intrusion detection system), que é um sistema passivo e que apenas analisa o tráfego, gerando alarmes, o IPS (intrusion prevention system) não faz só a detecção do acesso indevido, mas o bloqueio desse tráfego também.

**Comentário:** Correto. IDS passivo e só alerta; IPS atua em linha e bloqueia.

### Item 82 — Gabarito: E
**Enunciado:** A técnica BAS (breach attack simulation) é utilizada para proteger sistemas de TI contra ameaças de segurança, com acesso a meios centralizados de consultas e compartilhamento de informações sobre ameaças.

**Comentário:** Errado. BAS **simula ataques** para testar a eficácia dos controles. "Consultas centralizadas e compartilhamento de informações sobre ameaças" descreve uma plataforma de inteligência de ameaças (TIP).

### Item 83 — Gabarito: E
**Enunciado:** Apesar do SIEM ser uma solução usada para identificar ameaças e vulnerabilidades por meio da combinação dos gerenciamentos de informações de segurança e de eventos de segurança, ela não é adequada para investigações forenses de incidentes de segurança.

**Comentário:** Errado. A centralização e retenção de logs com correlação torna o SIEM muito útil em **forense** e resposta a incidentes.

### Item 86 — Gabarito: C
**Enunciado:** As tecnologias de firewall incluem filtros de pacotes, filtros de pacotes dinâmicos, servidores proxy e NAT.

**Comentário:** Correto, é o rol clássico de tecnologias de firewall.

### Item 87 — Gabarito: C
**Enunciado:** Um proxy pode atuar no nível de aplicação, em que haverá um proxy diferente para cada aplicação, ou ainda no nível de transporte, em que haverá um proxy genérico para conexões TCP e UDP.

**Comentário:** Correto: gateway de aplicação (um por aplicação) e gateway de circuito (genérico, ex. SOCKS).

### Item 88 — Gabarito: C
**Enunciado:** O SIEM (security information and event management) é um conjunto de ferramentas de segurança que são integradas e tem o objetivo de concentrar as informações de segurança em uma única ferramenta.

**Comentário:** Correto. Concentração e correlação de informações de segurança.

### Item 89 — Gabarito: E
**Enunciado:** O IPS se diferencia do IDS pelo fato de apenas realizar um monitoramento ativo dos eventos, sem, contudo, interferir neles.

**Comentário:** Errado. É o inverso: o IPS **interfere** (bloqueia). Quem só monitora, sem interferir, é o IDS. Versão certa: "O IPS se diferencia do IDS por, além de monitorar, interferir nos eventos, bloqueando-os."

### Item 98 — Gabarito: E
**Enunciado:** Em função de sua codificação mais robusta, os firmwares de IoT são mais sofisticados que os sistemas operacionais executados em computadores e smartphones, o que os torna imunes a falhas consequentes das vulnerabilidades conhecidas.

**Comentário:** Errado. Firmwares de IoT costumam ser **menos** sofisticados e menos mantidos, e não existe "imunidade". São frequentemente vulneráveis a falhas conhecidas.

## Pegadinhas do Cebraspe neste tema

- Inverter IDS e IPS (passivo/ativo, detecta/bloqueia).
- "Não pode ser detectado", "imune", "não é adequado": afirmações categóricas costumam ser falsas.
- Atribuir a um conceito a definição de outro (BAS x TIP; SIEM x SOAR).
- Trocar o elemento "menos viável" ou "mais usado" em listas de implementação de controle de acesso.

## Para ir além

- Zonas de rede, DMZ, arquiteturas de firewall (screened subnet), WAF.
- Snort e Suricata (regras), Zeek; honeypots.
- Modelos DAC, MAC, RBAC, ABAC; SELinux.
- Hardening de servidores e SO (CIS Benchmarks), EDR, antivírus heurístico.
- Splunk, Wazuh, ELK como SIEM; SOAR; Cyber Kill Chain.
- OWASP IoT Top 10.
