# 02 – Sistemas operacionais (conceitos), Linux/RedHat e Windows

Itens: 78, 79, 91, 93, 94, 95, 96, 100, 101 (9 itens)

## O que estudar
- Processos, concorrência, condição de corrida, seção crítica, IPC (memória compartilhada e troca de mensagens)
- Memória virtual e swap
- Sistemas de arquivos: journaling (ext3/ext4/XFS), "tudo é arquivo" no Unix
- Permissões Linux (rwx, chmod, octal)
- Estrutura de diretórios (FHS): /var/log, /etc, /home etc.
- Comandos: tail, head, cat, less, grep, journalctl
- Active Directory (Windows)

## Teoria

### Processos, condição de corrida e IPC
Processos concorrentes que compartilham dados precisam de **sincronização**. **Condição de corrida (race condition)**: dois ou mais processos/threads leem ou escrevem dados compartilhados e o resultado final depende da ordem exata de execução (do escalonamento). Solução: garantir **exclusão mútua** na **seção crítica** (mutex, semáforos, monitores, spinlocks).

Mecanismos de **IPC (comunicação entre processos)**:
| Modelo | Como funciona | Exemplos |
|---|---|---|
| Memória compartilhada | Processos mapeiam a mesma região de memória; rápido, exige sincronização manual | shm, mmap |
| Troca de mensagens | O SO transporta mensagens; mais simples de sincronizar | pipes, filas de mensagens, sockets |
Outros: sinais, semáforos, RPC.

### Memória virtual e swap
**Swap** é área **em disco** (partição ou arquivo) usada pelo SO para guardar páginas de memória menos usadas quando a RAM aperta. Não é parte da RAM e não "acelera" nada: é a extensão mais lenta da memória. Quem guarda dados mais acessados para ficar mais rápido é a **cache** (ou o *page cache* do SO na RAM).
```
free -h        # mostra RAM e swap
swapon --show  # swaps ativos
```

### Sistemas de arquivos com journaling
O **journal (diário)** registra, antes de aplicar, as operações de metadados (e, conforme o modo, dados) que serão feitas. Se houver queda de energia no meio, na reinicialização o SO lê o diário e refaz (ou descarta) as operações pendentes, evitando a longa verificação completa (fsck). Exemplos: ext3, ext4, XFS (padrão no RHEL), JFS, NTFS.

### Tudo é arquivo
No Unix/Linux, dispositivos são representados como arquivos especiais em `/dev` (`/dev/sda`, `/dev/null`, `/dev/tty`), e lidos/escritos com as mesmas chamadas (open, read, write). Também existem pseudo-arquivos em `/proc` e `/sys`.

### Permissões em Linux
`ls -l` mostra 10 caracteres: tipo + 3 trios (dono, grupo, outros).
```
-rw-r-----   => tipo "-" (arquivo comum)
 rw-         => dono: ler e escrever
 r--         => grupo: só ler
 ---         => outros: nada
```
Octal: r=4, w=2, x=1. `rw-r-----` = 640. `chmod 640 arquivo`; `chmod g+w arquivo`; `chown dono:grupo arquivo`.

### Diretórios e logs no RedHat (RHEL)
FHS: `/etc` configurações, `/var` dados variáveis, **`/var/log`** logs (messages, secure, audit/, dnf.log...), `/home` usuários, `/boot`, `/dev`, `/proc`, `/tmp`, `/usr`, `/opt`. No RHEL moderno, o journal do systemd também é consultado por `journalctl`.

### tail
```
tail arquivo            # últimas 10 linhas e termina
tail -n 50 arquivo      # últimas 50
tail -f arquivo         # "follow": fica acompanhando novas linhas
tail -F arquivo         # idem, e reabre se o arquivo for rotacionado
```
Leitura contínua em tempo real = `-f`. Sem `-f`, não acompanha.

### Active Directory (Windows)
**AD DS (Active Directory Domain Services)** é o serviço de diretório da Microsoft: armazena objetos (usuários, grupos, computadores, políticas), autentica (Kerberos/NTLM) e autoriza (via LDAP, GPO). Roda em servidores Windows Server (controladores de domínio), tipicamente no ambiente corporativo local (on-premises). Organiza-se em domínios, árvores, florestas e OUs. **Não é** um serviço de armazenamento de arquivos em nuvem; para nuvem existe o Microsoft Entra ID (antigo Azure AD) para identidade, e OneDrive/SharePoint/Azure Files para arquivos.

## Itens da prova comentados

**Item 78 – Gabarito: C**
"O diretório padrão para armazenamento de logs do Linux RedHat é /var/log."
Correto.

**Item 79 – Gabarito: E**
"Para a realização da leitura contínua de um arquivo com atualização em tempo real, como um arquivo de log, utiliza-se o comando tail /var/log/meu_arquivo.log."
Errado: sem opção, `tail` mostra as 10 últimas linhas e sai. Certo: `tail -f /var/log/meu_arquivo.log`.

**Item 91 – Gabarito: C**
"Condições de corrida ocorrem quando dois ou mais processos de um sistema operacional estão lendo ou escrevendo alguns dados compartilhados e o resultado final depende de quem executa precisamente e quando."
Definição quase literal de Tanenbaum. Correto.

**Item 93 – Gabarito: E**
"Swap é uma área da memória principal utilizada para armazenar as informações mais acessadas, fazendo com que essas informações fiquem disponíveis mais rapidamente para o usuário."
Errado: swap fica em disco (memória secundária) e guarda páginas pouco usadas, liberando RAM. A descrição do item se parece com cache.

**Item 94 – Gabarito: C**
"Os sistemas de arquivos journaling mantêm uma cópia, como se fosse um diário, do que o sistema de arquivos vai fazer antes que ele o faça, para que, caso o sistema falhe antes de executar o trabalho planejado, ao ser reinicializado, o sistema possa procurar no diário para verificar o que seria executado no momento da falha e concluir o trabalho."
Correto.

**Item 95 – Gabarito: C**
"Se um arquivo do Linux tiver as permissões rw–r-----, então o proprietário e o grupo poderão ler este arquivo."
Correto: dono rw-, grupo r--. Outros: nenhuma permissão.

**Item 96 – Gabarito: C**
"Nos sistemas operacionais como o Unix, todos os dispositivos de entrada e saída são tratados como arquivos e podem ser lidos e escritos como arquivos comuns."
Correto (filosofia "tudo é arquivo").

**Item 100 – Gabarito: E**
"O Active Directory do Windows fornece uma estrutura de arquivos disponível em uma nuvem pública para ser utilizado exclusivamente para o usuário."
Errado: AD é serviço de diretório/identidade (autenticação, autorização, políticas), tradicionalmente local à organização, para vários usuários e recursos; não é armazenamento de arquivos em nuvem de uso exclusivo de um usuário. Versão certa: "O AD fornece serviços de diretório para gerenciamento centralizado de usuários, grupos, computadores e políticas em uma rede Windows."

**Item 101 – Gabarito: C**
"As abordagens de comunicação e sincronização de processos em sistemas operacionais modernos podem ser realizadas utilizando-se o método baseado em memória compartilhada."
Correto: memória compartilhada é um dos dois modelos clássicos de IPC.

## Pegadinhas do Cebraspe neste tema
- Descrição de um conceito colada ao nome de outro (swap descrito como cache; AD descrito como OneDrive).
- Comando "quase certo": `tail` sem `-f`.
- Permissões: ler o trio certo (dono/grupo/outros). Cuidado com itens que perguntam "outros".
- "Memória principal" x "memória secundária".

## Para ir além
- chmod com notação octal e umask, SUID/SGID/sticky bit, ACLs (setfacl).
- systemd (systemctl, journalctl, units), SELinux (muito cobrado em RHEL), firewalld, dnf/rpm, LVM, cron.
- Escalonamento (FCFS, SJF, Round Robin, prioridades), deadlock (4 condições de Coffman), semáforos.
- Sistemas de arquivos: ext4 x XFS x NTFS, inodes, links simbólicos x físicos.
- Windows: GPO, DNS/DHCP no AD, Kerberos, NTFS permissions, PowerShell.
