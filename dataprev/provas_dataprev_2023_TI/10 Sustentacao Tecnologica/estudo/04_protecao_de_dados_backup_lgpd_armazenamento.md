# 04 – Proteção de dados, backup, LGPD e armazenamento

Itens: 54, 55, 56, 57, 59 (5 itens)

## O que estudar
- Políticas de proteção de dados: criptografia em repouso e em trânsito
- Tipos de backup: completo (full), incremental, diferencial; regra 3-2-1
- LGPD: tratamento de dados de crianças e adolescentes, consentimento
- Armazenamento virtualizado (SAN/NAS virtualizados, thin provisioning, SDS)
- Segurança de servidores físicos: física, ambiental, lógica, disponibilidade

## Teoria

### Criptografia
| Estado do dado | Exemplos | Proteção típica |
|---|---|---|
| Em repouso | disco, banco, backup | AES, BitLocker, LUKS, TDE |
| Em trânsito | rede, upload/download | TLS/HTTPS, VPN (IPsec), SSH, SFTP |
| Em uso | memória | enclaves, computação confidencial |
Políticas de proteção de dados devem prever criptografia **também na transmissão** (ambiente cibernético = redes). Cifrar arquivos antes de enviá-los, ou cifrar o canal, é parte integrante dessas políticas.

### Backup
| Tipo | O que copia | Restauração | Espaço/tempo do backup |
|---|---|---|---|
| Completo (full) | Tudo | Só a última cópia full | Maior |
| Incremental | Só o que mudou desde o último backup (de qualquer tipo) | Full + todos os incrementais em sequência | Menor |
| Diferencial | O que mudou desde o último **full** | Full + último diferencial | Intermediário |

Uma **política de backup** define o quê, com que frequência, tipo, retenção, local, criptografia, testes de restauração. Normalmente combina tipos (ex.: full semanal + incremental diário). Afirmar que "em cada procedimento é feita a cópia completa" descreve só uma estratégia (a de backup completo), não a política em geral.
**Regra 3-2-1**: 3 cópias, em 2 mídias diferentes, 1 delas fora do local (offsite). Variante moderna: 3-2-1-1-0 (1 imutável/offline, 0 erros na verificação).

### LGPD – crianças e adolescentes (Lei 13.709/2018, art. 14)
O tratamento de dados pessoais de **crianças e adolescentes** deve ser feito em seu melhor interesse. Para crianças, exige **consentimento específico e em destaque dado por pelo menos um dos pais ou responsável legal**. Há exceção: a coleta **sem** consentimento é possível quando necessária para **contatar os pais ou responsável legal**, utilizada uma única vez e **sem armazenamento**, ou para **proteção da criança**; em nenhum caso pode ser repassada a terceiro sem consentimento. A lei também se aplica independentemente do meio (físico ou digital) e do país de sede, desde que o tratamento ocorra no Brasil ou vise oferta de bens/serviços no Brasil. Outras bases legais existem (art. 7) e há base específica para dados sensíveis (art. 11).

### Armazenamento virtualizado
Virtualização de armazenamento abstrai o hardware físico em um pool lógico (SAN virtualizada, SDS, volumes lógicos, nuvem). Vantagens: **flexibilidade e expansão fácil** (thin provisioning, aumento de volume sem parar), migração transparente, melhor aproveitamento, gestão centralizada, snapshots e replicação. Desvantagens: camada extra (overhead/latência), complexidade, dependência do software de virtualização/fornecedor, ponto único de falha se mal projetada.

### Segurança de servidores físicos
Camadas: **física** (acesso ao datacenter, controle por biometria/cartão, câmeras, racks trancados), **ambiental** (climatização, energia/nobreak/gerador, detecção e combate a incêndio, umidade, inundação), **lógica** (autenticação, patches, hardening, firewall, antimalware, logs) e **contra indisponibilidade** (redundância de fontes/discos/rede, clusters, backup, planos de continuidade).

## Itens da prova comentados

**Item 54 – Gabarito: E**
"A aplicação das técnicas de criptografia de arquivos durante a transmissão de dados no ambiente cibernético não é parte integrante das políticas de sistemas de proteção de dados."
Errado: a criptografia (inclusive em trânsito) é componente central dessas políticas. Versão certa: "...é parte integrante das políticas...".

**Item 55 – Gabarito: E**
"Na utilização da política de backup, é realizada a cópia completa dos arquivos em cada procedimento realizado."
Errado: a política pode usar backups incrementais e diferenciais, que copiam só o que mudou; completo em todo procedimento é só uma das estratégias. Versão certa: "...podem ser realizadas cópias completas, incrementais ou diferenciais, conforme a política."

**Item 56 – Gabarito: E**
"A Lei Geral de Proteção de Dados Pessoais veda a coleta de dados pessoais de crianças sem o consentimento, independentemente da forma de armazenamento a ser utilizada."
Errado: a LGPD (art. 14) exige consentimento dos pais/responsável, mas admite exceções: coleta sem consentimento quando necessária para contatar os pais ou para proteção da criança, desde que usada uma única vez e **sem armazenamento**. Ou seja, a forma de armazenamento é relevante para a exceção, e a vedação não é absoluta como no item. Ponto de atenção: o "veda... sem consentimento" parece certo à primeira vista; a armadilha é o "independentemente".

**Item 57 – Gabarito: E**
"Uma das limitações do armazenamento de dados virtualizado é a baixa flexibilidade na expansão do tamanho do espaço utilizado para armazenamento dos dados."
Errado: a flexibilidade de expansão é uma das **vantagens** da virtualização de armazenamento.

**Item 59 – Gabarito: C**
"Os pilares formantes da segurança de servidores físicos são norteados pelas seguintes políticas de segurança: física, contra indisponibilidade, ambiental e lógica."
Correto pelo oficial. Ponto de atenção: a classificação não é de norma conhecida (a ISO/IEC 27002 fala em controles físicos, tecnológicos, organizacionais e de pessoas); a banca se baseou em material específico. Memorize esse quarteto para esta banca: física, ambiental, lógica e contra indisponibilidade.

## Pegadinhas do Cebraspe neste tema
- Negação inserida ("não é parte integrante") em frase cujo conteúdo original seria afirmativo.
- Generalização do backup: "completo em cada procedimento".
- Vantagem apresentada como limitação (virtualização -> flexibilidade).
- Lei com exceções tratada como regra absoluta ("independentemente").

## Para ir além
- LGPD: princípios (art. 6), bases legais (art. 7), direitos do titular (art. 18), agentes (controlador, operador, encarregado), ANPD, incidentes, sanções, transferência internacional.
- ISO/IEC 27001 e 27002:2022, Política de backup (RPO, RTO), PCN, BCP/DRP.
- Criptografia simétrica x assimétrica, hash, assinatura digital, PKI, TLS 1.3.
- RAID, snapshots, deduplicação, fitas (LTO), imutabilidade (WORM), ransomware.
- NAS x SAN x DAS; iSCSI, Fibre Channel, NFS, SMB.
