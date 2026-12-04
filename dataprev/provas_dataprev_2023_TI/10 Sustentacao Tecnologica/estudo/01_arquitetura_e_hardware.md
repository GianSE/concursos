# 01 – Arquitetura de computadores e hardware (memória, disco)

Itens: 51, 52, 53, 58, 60, 102 (6 itens)

## O que estudar
- Abstração e camadas de um sistema computacional
- Papel da arquitetura: interface software x hardware (ISA)
- RISC x CISC; técnicas de desempenho (pipeline, superescalar, cache, previsão de desvio)
- Hierarquia de memória, memória cache, memória associativa, políticas de substituição (LRU, FIFO, aleatória)
- Memória virtual e falha de página x falha de cache (miss)
- Discos magnéticos: trilha, setor, cilindro, interleave (entrelaçamento)

## Teoria

### Abstração e camadas
Um computador é construído em camadas: transistores -> portas lógicas -> microarquitetura -> ISA -> sistema operacional -> linguagens/aplicações. **Abstração** é a descrição simplificada ou seletiva de um sistema: mostra o que importa para quem usa a camada e esconde o resto. Quem programa em C não precisa saber quantos estágios tem o pipeline.

### Arquitetura de computadores e ISA
A **ISA (Instruction Set Architecture)** é a fronteira (contrato) entre hardware e software: define instruções, registradores, modos de endereçamento, tipos de dados, tratamento de interrupções. Por isso se diz que a arquitetura "estabelece a conexão entre software e hardware". **Arquitetura** (o que o programador enxerga) difere de **organização/microarquitetura** (como o hardware implementa: pipeline, caches, número de unidades funcionais). Dois processadores com a mesma ISA (ex.: x86-64 da Intel e da AMD) têm microarquiteturas diferentes.

### RISC x CISC
| Aspecto | RISC | CISC |
|---|---|---|
| Instruções | Poucas, simples, tamanho fixo | Muitas, complexas, tamanho variável |
| Acesso à memória | Só load/store | Várias instruções operam direto na memória |
| Registradores | Muitos | Menos |
| Decodificação | Simples (facilita pipeline) | Complexa (microcódigo/tradução para micro-ops) |
| Exemplos | ARM, MIPS, RISC-V, PowerPC | x86, mainframe IBM z (CISC) |

**Importante:** pipeline, superescalaridade, execução fora de ordem, previsão de desvio, caches multiníveis, SIMD e multicore **não são exclusivos de RISC**. Processadores x86 modernos usam todas essas técnicas (traduzem CISC em micro-operações tipo RISC internamente).

### Hierarquia de memória e políticas de substituição
Registradores > cache L1 > L2 > L3 > memória principal > disco. Quanto mais perto da CPU, menor, mais rápida e mais cara. Funciona por causa da **localidade** (temporal e espacial).

Quando a cache (ou memória associativa) está cheia e é preciso trazer um bloco novo, a **política de substituição** escolhe a vítima:
- **LRU (Least Recently Used)**: descarta o bloco há mais tempo sem uso. Boa aproximação do futuro pela localidade temporal. Muito usada (ou aproximações dela).
- **FIFO**: descarta o mais antigo na memória (independe do uso).
- **Aleatória**: simples, barata em hardware.
- **LFU**: descarta o menos frequentemente usado.
- Ótimo (Belady): descarta o que será usado mais tarde; impossível na prática, serve de referência.

### Memória virtual: falha de página x falha de cache
- **Cache miss**: o dado não está na cache, busca-se na memória principal (dezenas a centenas de ciclos, nanossegundos).
- **Page fault**: a página não está na RAM, é preciso buscar no disco/SSD (milhões de ciclos; milissegundos em HDD). O SO trata a falta via interrupção e pode bloquear o processo.
Por isso o impacto de um page fault é muito maior; excesso deles gera **thrashing** (o sistema gasta mais tempo paginando do que executando).

### Discos magnéticos e interleave
HDD: pratos, trilhas, setores, cilindros; tempo de acesso = seek + latência rotacional + transferência. **Interleave factor (fator de entrelaçamento)**: os setores lógicos consecutivos são gravados fisicamente espaçados (ex.: 1:2, 1:3) para que o controlador, lento, tenha tempo de processar um setor antes de o próximo passar sob a cabeça; evita perder uma volta inteira. Hoje com controladoras rápidas é 1:1, mas o conceito pertence ao tema.

## Itens da prova comentados

**Item 51 – Gabarito: C**
"Uma abstração é a descrição simplificada ou seletiva de um sistema computacional."
Definição correta (Patterson/Hennessy e Tanenbaum tratam camadas de abstração assim).

**Item 52 – Gabarito: C**
"Uma das principais características da arquitetura de computadores é o estabelecimento da conexão entre software e hardware."
Correto: a ISA é a interface entre os dois mundos.

**Item 53 – Gabarito: E**
"No desenvolvimento das arquiteturas de conjuntos de instruções (ISAs), destacam-se diversas abordagens e iniciativas focadas no desempenho do sistema computacional e que são exclusivas das arquiteturas do tipo RISC."
Errado por causa de "exclusivas". Técnicas de desempenho (pipeline, superescalar, cache etc.) também são usadas em CISC. Versão certa: "...e que não são exclusivas das arquiteturas do tipo RISC" (ou "...incluindo as do tipo RISC").

**Item 58 – Gabarito: C**
"Entre as diversas políticas de substituição do bloco/registro em memórias associativas, uma das mais utilizadas é a baseada em algoritmos LRU (least recently used), que visam a descartar os dados há mais tempo sem uso."
Correto.

**Item 60 – Gabarito: C**
"Discos rotativos magnéticos usados no armazenamento de dados utilizam técnicas de espalhamento da informação (interleave factor) na realização da gravação e(ou) leitura dos dados."
Correto: o "espalhamento" é o entrelaçamento de setores.

**Item 102 – Gabarito: C**
"O impacto negativo causado no desempenho de sistemas computacionais é maior nas falhas de páginas de memórias virtuais do que nas falhas causadas por memórias caches multiníveis."
Correto: page fault envolve acesso a disco (ordens de grandeza mais lento que um miss de cache).

## Pegadinhas do Cebraspe neste tema
- Palavras absolutas: "exclusivas", "apenas", "somente", "sempre" (item 53).
- Trocar a política: LRU = menos recentemente usado, não "menos frequente" nem "mais antigo".
- Inverter a comparação de custo (cache miss x page fault).
- Dar uma definição vaga (abstração, arquitetura) que costuma estar certa; desconfie mais de itens com quantificadores.

## Para ir além
- Lei de Amdahl, CPI, MIPS/FLOPS, cálculo de tempo de CPU.
- Mapeamento de cache: direto, associativo, associativo por conjunto; políticas de escrita (write-through x write-back).
- Hazards de pipeline (dados, controle, estrutural), forwarding.
- Taxonomia de Flynn (SISD, SIMD, MISD, MIMD), multicore, GPU.
- RAID (0, 1, 5, 6, 10), SSD x HDD, barramentos (PCIe, SATA, NVMe).
- Algoritmos de substituição de páginas: FIFO, Segunda Chance, Clock, anomalia de Belady.
