# 07 – Serviços de rede (Samba), LDAP, virtualização e TCP

Itens: 92, 98, 99, 107 (4 itens)

## O que estudar
- Samba: arquivo smb.conf e suas seções ([global], [homes], [printers], compartilhamentos)
- LDAP/OpenLDAP: DIT, entradas, DN, RDN, atributos, objectClass, base DN
- Virtualização: hipervisores tipo 1 e 2 (Xen, KVM, VMware ESXi, Hyper-V, VirtualBox) e ferramentas de gerenciamento
- TCP x UDP

## Teoria

### Samba e smb.conf
Samba implementa SMB/CIFS no Linux (compartilhamento de arquivos/impressoras e integração com domínios Windows). Arquivo principal: `/etc/samba/smb.conf`, com seções entre colchetes:
| Seção | Função |
|---|---|
| **[global]** | Parâmetros que se aplicam a **todo o servidor** (workgroup, security, logs, interfaces) e valores padrão para os compartilhamentos |
| **[homes]** | Compartilha automaticamente o diretório pessoal de cada usuário |
| **[printers]** | Compartilha as impressoras do sistema |
| **[nome]** | Cada compartilhamento específico (path, read only, valid users...) |
```ini
[global]
   workgroup = EMPRESA
   security = user
[publico]
   path = /srv/publico
   read only = no
```
Teste com `testparm`; reinicie com `systemctl restart smb`.

### LDAP / OpenLDAP
Protocolo de acesso a serviços de diretório (porta 389, 636 para LDAPS). Os dados formam uma árvore, o **DIT (Directory Information Tree)**. Cada **entrada** tem atributos (cn, sn, mail, uid) e classes de objeto (objectClass).
- **DN (Distinguished Name)**: nome distinto que identifica **exclusivamente** a entrada e descreve sua posição no DIT, do nó até a raiz. Ex.: `uid=maria,ou=pessoas,dc=empresa,dc=com,dc=br`.
- **RDN**: parte relativa (`uid=maria`), única entre irmãos.
- Operações: bind, search, add, modify, delete, compare. Formato de intercâmbio: LDIF. Servidor OpenLDAP: `slapd`.

### Virtualização
**Hipervisor tipo 1 (bare-metal)**: roda direto no hardware: **Xen**, KVM (módulo do kernel Linux), VMware ESXi, Hyper-V. **Tipo 2 (hosted)**: roda sobre um SO: VirtualBox, VMware Workstation. **Xen** é hipervisor open source (domínio 0 privilegiado + domínios guest, para/hardware virtualization). Plataformas de gerenciamento em massa de VMs: oVirt/RHV, OpenStack, Proxmox, vCenter, libvirt/virt-manager.

### TCP x UDP
| | TCP | UDP |
|---|---|---|
| Conexão | Orientado a conexão (3-way handshake) | Sem conexão |
| Confiabilidade | **Garante** entrega, ordem, sem duplicação (ACK, retransmissão) | Sem garantias ("melhor esforço") |
| Controle de fluxo/congestionamento | Sim | Não |
| Unidade | Segmento | **Datagrama** |
| Usos | HTTP/S, SSH, SMTP, bancos | DNS, VoIP, streaming, DHCP |
O IP (v4/v6) é que não garante entrega; o TCP, sobre o IP, a garante.

## Itens da prova comentados

**Item 92 – Gabarito: E**
"A seção [home] do arquivo smb.conf é onde o responsável pela administração da rede insere as configurações e opções que se aplicam a todo o servidor."
Errado: a seção das configurações globais do servidor é **[global]**. ([homes] trata dos diretórios pessoais.)

**Item 98 – Gabarito: C**
"Um LDAP tem um nome distinto, geralmente abreviado para DN, que identifica exclusivamente uma entrada e descreve sua posição no DIT (directory information tree)."
Correto (a redação trata "um LDAP" de forma solta, mas o conceito de DN está certo).

**Item 99 – Gabarito: E**
"Xen é uma solução de virtualização de computadores e o Chemosphere uma plataforma que implementa e gerencia massivamente a infraestrutura de máquinas virtuais."
Errado. Xen realmente é solução de virtualização (a primeira metade está certa); a segunda é que falha: "Chemosphere" não é uma plataforma conhecida de gerenciamento de VMs (nome trocado/inventado). Não encontrei referência segura a esse nome; a linha provável da banca é essa troca de nome. Plataformas reais: OpenStack, oVirt, Proxmox, vCenter.

**Item 107 – Gabarito: E**
"O protocolo TCP tem como principal característica o envio de um datagrama em um pacote de dados tipo IPv4 (ou IPv6) para determinado destino, sem oferecer garantia de que o pacote não sofreu perdas no processo de transmissão."
Errado: a descrição é do **UDP** (datagrama, sem garantias). O TCP oferece transporte confiável e orientado a conexão.

## Pegadinhas do Cebraspe neste tema
- Nome de seção/arquivo quase correto: [home] x [homes] x [global].
- Descrever UDP e chamar de TCP.
- Item com duas metades; uma delas troca o nome de um produto.

## Para ir além
- Samba: `smbclient`, `smbpasswd`, `net`, integração com AD (winbind), SMB1 x SMB2/3.
- LDAP: filtros de busca, ACLs no OpenLDAP, TLS, SASL, replicação (syncrepl), schemas.
- Virtualização: KVM/QEMU/libvirt, snapshots, migração ao vivo, containers x VMs, para-virtualização x virtualização total.
- Redes: modelo OSI/TCP-IP, DNS, DHCP, NAT, VLAN, portas conhecidas, camada de transporte.
