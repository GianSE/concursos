# 07 - Armazenamento: HDD x SSD, RAID, replicação e object store (S3)

Itens desta prova: **72, 73, 74, 75, 86, 87** (6 itens).

## O que estudar
- HDD x SSD: desempenho, custo, durabilidade.
- Níveis de RAID (0, 1, 5, 6, 10): redundância, capacidade útil, tolerância a falhas.
- Replicação síncrona x assíncrona, RPO e RTO.
- Armazenamento de objetos (S3): buckets, objetos, versionamento, replicação entre regiões, classes de armazenamento.

## Teoria

### HDD x SSD
| | HDD | SSD |
|---|---|---|
| Tecnologia | Pratos magnéticos e cabeça mecânica | Memória flash (sem partes móveis) |
| Velocidade | Menor (latência de milissegundos, ~100-200 MB/s) | **Bem maior** (SATA ~550 MB/s; NVMe vários GB/s) |
| Custo por GB | Menor | Maior |
| Resistência a choque | Menor | Maior |

### RAID
| Nível | Técnica | Discos mínimos | Tolerância | Capacidade útil (n discos de tamanho T) |
|---|---|---|---|---|
| RAID 0 | Striping (divide dados) | 2 | **Nenhuma**: se um disco falha, **todos os dados são perdidos** | n x T |
| RAID 1 | Espelhamento | 2 | 1 disco | T |
| RAID 5 | Striping + paridade distribuída | **3** | 1 disco | (n-1) x T |
| RAID 6 | Striping + dupla paridade | 4 | 2 discos | (n-2) x T |
| RAID 10 (1+0) | Espelho + striping | 4 | 1 por espelho (ao menos 1) | n/2 x T |

Exemplo: 4 discos de 2 TB em RAID 5 = 6 TB úteis (1 disco equivale à paridade). Em RAID 0 seriam 8 TB, sem proteção. RAID **não substitui backup** (não protege contra exclusão acidental, ransomware ou desastre).

### Replicação
- **Síncrona**: a escrita só é confirmada quando concluída na origem **e** no destino. Dados idênticos (RPO ~ 0), mas maior latência e dependência da distância/rede.
- **Assíncrona**: a escrita é confirmada na origem e **replicada depois**. Melhor desempenho e uso para longas distâncias, mas há **atraso (lag)**: pode haver perda dos últimos dados se a origem falhar (RPO > 0).
- **RPO**: quanta perda de dados é tolerável; **RTO**: tempo tolerável para restaurar o serviço.

### Armazenamento de objetos e S3
Dados armazenados como **objetos** (dado + metadados + chave) em **buckets**, acessados via API HTTP, escaláveis e duráveis. No Amazon S3:
- **Versionamento** (versioning): mantém várias versões do mesmo objeto, permitindo recuperar versões anteriores e exclusões.
- **Replicação**: CRR (entre regiões, ou seja, outras localidades/países) e SRR (na mesma região).
- Classes de armazenamento (Standard, IA, Glacier...), ciclo de vida, criptografia, políticas de acesso.
- Fonte oficial: documentação da AWS (Amazon S3 User Guide). Conceitos análogos existem no Azure Blob e no Google Cloud Storage, e em soluções compatíveis (MinIO, Ceph).

## Itens da prova comentados

**Item 72 - Gabarito: ERRADO (E)**
Enunciado: Um disco rígido do tipo HDD (hard disk drive) tem uma taxa de transferência de dados maior e mais rápida que a de um disco do tipo SSD (solid state drive).
Comentário: o SSD é mais rápido. Versão certa: "...um SSD tem taxa de transferência maior que a de um HDD".

**Item 73 - Gabarito: CERTO (C)**
Enunciado: O arranjo de disco do tipo RAID 5 é capaz de fornecer redundância a partir de um conjunto de 3 ou mais discos.
Comentário: C. RAID 5 exige no mínimo 3 discos e tolera falha de 1.

**Item 74 - Gabarito: ERRADO (E)**
Enunciado: Uma replicação que opere de forma assíncrona é capaz de garantir os dados idênticos na origem e na área replicada de forma instantânea, isto é, considerando uma latência próxima de zero.
Comentário: quem garante dados idênticos é a replicação **síncrona**. A assíncrona aceita um atraso entre origem e réplica.

**Item 75 - Gabarito: CERTO (C)**
Enunciado: Se, em um arranjo de disco com RAID 0, um dos discos falhar, então os dados serão perdidos.
Comentário: C. RAID 0 não tem redundância.

**Item 86 - Gabarito: CERTO (C)**
Enunciado: Arquivos armazenados em diferentes localidades de um mesmo país ou em países diferentes podem ser replicados a partir da utilização desse serviço.
Comentário: C. Replicação entre regiões/localidades (cross-region) é recurso típico do S3.

**Item 87 - Gabarito: CERTO (C)**
Enunciado: O armazenamento nesse tipo de serviço é capaz de controlar a versão dos arquivos armazenados.
Comentário: C. Versionamento de objetos.

## Pegadinhas do Cebraspe neste tema
- Trocar síncrono por assíncrono (item 74) e HDD por SSD (item 72).
- Números mínimos de discos por RAID (RAID 5 = 3; RAID 6 = 4; RAID 10 = 4).
- "RAID 0" parece "RAID" mas não tem redundância.
- Itens sobre S3 costumam ser afirmações de capacidade (replicar, versionar, criptografar): normalmente certas.

## Para ir além
- Armazenamento em bloco x arquivo x objeto (SAN, NAS, S3); iSCSI, Fibre Channel, NFS, SMB.
- Deduplicação, compressão, snapshots, tiering, thin provisioning.
- Estratégias de backup: regra 3-2-1, completo/incremental/diferencial, imutabilidade.
- Hot spare e reconstrução (rebuild) em RAID; write hole; RAID por hardware x software.
- Consistência em armazenamento de objetos, S3 Object Lock, MFA Delete, URLs pré-assinadas.
