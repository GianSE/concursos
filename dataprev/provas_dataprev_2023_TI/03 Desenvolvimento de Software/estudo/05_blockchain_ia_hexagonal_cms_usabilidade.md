# 05 – Blockchain, inteligência artificial, arquitetura hexagonal, usabilidade e CMS

Itens: **69, 70, 71, 72, 73** (5 itens).

## O que estudar

- Blockchain: descentralização, hash, bloco, consenso, imutabilidade, tipos de rede.
- IA: tipos por capacidade (reativa, memória limitada, teoria da mente, autoconsciente) e por escopo (estreita, geral, superinteligência); aprendizado de máquina.
- Arquitetura hexagonal (Ports and Adapters).
- Usabilidade e melhoria contínua.
- CMS acoplado (tradicional), desacoplado e *headless*.

## Teoria

### Blockchain
Registro distribuído (*ledger*) em blocos encadeados por **hash criptográfico**: cada bloco guarda o hash do anterior; alterar um bloco quebra a cadeia. Segurança e confiabilidade vêm de **criptografia + consenso distribuído entre os nós**, e **não de uma terceira parte confiável**. Essa é justamente a inovação: dispensar intermediário (banco, cartório).

| Mecanismo de consenso | Ideia |
|---|---|
| Proof of Work | Mineradores resolvem quebra-cabeça computacional (Bitcoin) |
| Proof of Stake | Validadores colocam ativos em garantia |
| PBFT/Raft e afins | Comuns em redes permissionadas |

Redes **públicas** (qualquer um participa) x **privadas/permissionadas** (participantes autorizados; ex.: Hyperledger Fabric). *Smart contracts* = código executado na rede (Ethereum).

### Inteligência artificial: tipos
Classificação por capacidade (Arend Hintze):

| Tipo | Característica |
|---|---|
| **Máquinas reativas** | Respondem ao estado atual; **sem memória** nem aprendizado com o passado (Deep Blue) |
| **Memória limitada** | Usam dados passados recentes (carros autônomos, assistentes) |
| **Teoria da mente** | Entenderiam **estados mentais** (crenças, intenções, emoções) de humanos; ainda teórica/experimental |
| **Autoconsciente** | Teria consciência própria; hipotética |

Por escopo: IA estreita (ANI, a que existe), geral (AGI), superinteligência (ASI). Aprendizado de máquina: supervisionado, não supervisionado, por reforço; aprendizado profundo (redes neurais).

### Arquitetura hexagonal (Ports and Adapters, Alistair Cockburn)
Isola o **núcleo da aplicação (domínio)** das tecnologias externas.
- **Domínio/aplicação** no centro: regras de negócio, entidades, casos de uso; **não conhece** banco, web, filas, frameworks.
- **Portas (ports)**: interfaces que o núcleo define (de entrada: casos de uso; de saída: ex. `RepositorioPessoa`).
- **Adaptadores (adapters)**: implementações que conectam o mundo externo às portas (controller REST, CLI, adaptador JDBC/JPA, cliente de mensageria).
Resultado: domínio testável sem infraestrutura, troca fácil de banco/UI (inversão de dependência). Logo, **persistência é responsabilidade de adaptador**, não das classes de domínio.

```java
// Porta de saída (no domínio)
interface PessoaRepository { void salvar(Pessoa p); }
// Adaptador (na borda)
class PessoaJpaAdapter implements PessoaRepository { /* usa JPA */ }
```

### Usabilidade
Facilidade de uso (eficácia, eficiência, satisfação - ISO 9241-11). Heurísticas de Nielsen, testes com usuários, métricas de uso/analytics. Usabilidade **não é conquistada uma vez**: requer **evolução constante**, apoiada no comportamento real do usuário (analytics, A/B, feedback, mapas de calor).

### CMS: acoplado x desacoplado x headless
| Modelo | Back-end (criação) e front-end (publicação) | Flexibilidade |
|---|---|---|
| **Acoplado** (tradicional, ex.: WordPress clássico) | Juntos, mesmo sistema e templates | Menor: conteúdo preso ao tema/apresentação do CMS |
| **Desacoplado** | Separados; o back-end entrega o conteúdo (via API/publicação) a um front-end independente, podendo manter um front padrão | **Maior**: várias interfaces e canais, linguagens livres |
| **Headless** | Sem front-end: só repositório de conteúdo e API | Máxima flexibilidade, exige desenvolver o front |

## Itens da prova comentados

**Item 69 – Gabarito: ERRADO.**
"A garantia de segurança e confiabilidade de um blockchain é feita por meio de uma terceira parte mediadora, cuja confiabilidade é publicamente aceita."
Blockchain existe para **eliminar** a terceira parte confiável: a confiança vem da criptografia, do encadeamento de hashes e do consenso entre nós. Versão certa: "...é feita por meio de mecanismos criptográficos e de consenso distribuído, sem necessidade de terceira parte mediadora."

**Item 70 – Gabarito: ERRADO.**
"Em uma arquitetura hexagonal, como as classes de domínio estão relacionadas ao negócio do sistema e seus dados, elas devem ser responsáveis pelo armazenamento de dados e as tecnologias usadas para esse fim."
Na hexagonal o domínio fica **isolado** de persistência e tecnologia; isso é tarefa dos adaptadores (via portas). Versão certa: "...as classes de domínio não devem conhecer o armazenamento; este é implementado por adaptadores conectados às portas."

**Item 71 – Gabarito: ERRADO.**
"De acordo com os conceitos de inteligência artificial, as máquinas reativas têm a capacidade compreender os seres humanos, entendendo seus estados mentais."
Isso descreve a **teoria da mente**. Máquinas reativas só reagem ao presente, sem memória e sem modelo de estados mentais.

**Item 72 – Gabarito: CERTO.**
"A garantia de usabilidade de uma aplicação exige atualizações constantes que podem se basear no comportamento do usuário."
Usabilidade é melhorada continuamente com base em observação/uso real.

**Item 73 – Gabarito: ERRADO.**
"Um sistema de gerenciamento de conteúdo desacoplado oferece menos flexibilidade do que um sistema acoplado, quanto à interação com o conteúdo criado no back-end."
É o inverso: o desacoplado oferece **mais** flexibilidade, pois separa criação de conteúdo e apresentação, permitindo consumir o conteúdo por APIs em diferentes front-ends/canais.

## Pegadinhas do Cebraspe neste tema

- Inverter comparações (mais x menos) entre modelos arquiteturais (item 73).
- Atribuir a um tipo de IA a característica de outro (item 71): decore uma frase para cada tipo.
- "Terceira parte confiável" em blockchain: sempre errado.
- Domínio "responsável por persistência" em arquiteturas limpas/hexagonais: errado.

## Para ir além

- Blockchain: Merkle tree, nonce, fork, 51%, smart contracts, tokens, DLT x blockchain.
- IA: machine learning x deep learning, overfitting, métricas (acurácia, precisão, recall, F1), IA generativa e LLMs, viés e ética; Lei geral/PL de IA.
- Clean Architecture, Onion, DDD (entidades, agregados, repositórios), SOLID (inversão de dependência).
- Heurísticas de Nielsen, acessibilidade (WCAG, eMAG para governo brasileiro).
- CMS: Drupal, WordPress, Joomla; JAMstack; API-first.
