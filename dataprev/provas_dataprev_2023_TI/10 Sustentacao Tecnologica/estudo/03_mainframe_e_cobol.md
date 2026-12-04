# 03 – Mainframe e COBOL

Itens: 103, 104, 106, 108, 109, 110 (6 itens)

## O que estudar
- Arquitetura do mainframe (IBM Z, z/OS), características (RAS: confiabilidade, disponibilidade, facilidade de manutenção), alto volume de E/S
- Acesso: terminais 3270 ("burros"), emuladores, TSO/ISPF
- Sistema de arquivos: datasets, organizações sequencial, PDS, VSAM; orientação a registros
- Segurança em mainframe (RACF, ACF2, Top Secret), monitoramento de acesso
- Componentes do z/OS: JES, SDSF, utilitários, monitores de desempenho (ex.: RMF), impressão
- COBOL: histórico, padrões (COBOL 85, 2002, 2014), orientação a objetos

## Teoria

### Mainframe
Computador de grande porte para cargas de trabalho críticas (bancos, governo, Dataprev, seguradoras): processamento transacional massivo, enorme throughput de E/S, alta disponibilidade, virtualização nativa (LPARs) e segurança forte. Sistema operacional mais conhecido: **z/OS** da IBM.

### Acesso lógico
- **Terminal 3270** ("burro"): não tem capacidade de processamento local relevante; só exibe telas e envia entradas; depende do host.
- **Emulador 3270** em PC (TN3270), acesso via **TSO/ISPF** (interface interativa), CICS (transações online), batch via **JCL** (linguagem de controle de jobs) submetido ao **JES**.

### Arquivos: datasets e orientação a registros
No z/OS, a unidade de armazenamento é o **dataset** (não "arquivo de cadeia de bytes" como no Unix). Os dados são organizados em **registros** de formato e tamanho definidos (RECFM, LRECL, BLKSIZE).
| Tipo | Observação |
|---|---|
| Sequencial (PS) | Registros em ordem |
| PDS/PDSE | Biblioteca com "membros" (código-fonte, JCL) |
| VSAM (KSDS, ESDS, RRDS) | Acesso indexado/por chave, usado por bancos e CICS |
| Arquivos z/OS UNIX (zFS) | Existem, orientados a bytes, mas **não** são o padrão principal |

Compare: Unix/Linux/Windows tratam arquivo como **fluxo de bytes**.

### Segurança em mainframe
Objetivos: confidencialidade, integridade e disponibilidade (e resiliência/continuidade do negócio). Controles: autenticação, autorização via gerenciador de segurança externo (**RACF**, CA ACF2, CA Top Secret), criptografia (hardware criptográfico), **auditoria e monitoramento contínuo** de padrões de acesso e uso de dados (SMF registra eventos), segregação de funções, proteção física. Monitorar é o que **permite detectar** atividades suspeitas; **não** monitorar impede a detecção.

### Componentes após a instalação
Um z/OS recém-instalado traz o núcleo (sistema de controle, JES2/JES3, utilitários básicos, SDSF, TSO/ISPF etc.). Produtos adicionais como monitores de desempenho avançados, sistemas de impressão (Infoprint Server) e gerenciadores de transações (CICS, IMS), bancos (Db2) são produtos **licenciados e instalados/configurados à parte**, em geral.

### COBOL
COBOL (Common Business-Oriented Language, 1959) é a linguagem dominante em sistemas legados de mainframe. Padrões: COBOL-85, **ISO/IEC 1989:2002 (COBOL 2002)**, que acrescentou **orientação a objetos** (classes, métodos), tipos de dados novos, ponteiros, funções definidas pelo usuário, e COBOL 2014. Manutenção de código COBOL: divisões IDENTIFICATION, ENVIRONMENT, DATA e PROCEDURE.

## Itens da prova comentados

**Item 103 – Gabarito: E**
"Os principais padrões de sistemas de arquivos utilizados em mainframes são orientados a cadeia de bytes (bytes streams)."
Errado: os padrões principais do z/OS (datasets, VSAM) são orientados a **registros**. Cadeia de bytes é o modelo Unix/Windows.

**Item 104 – Gabarito: C**
"O acesso lógico a um mainframe pode ser feito, entre outras formas, pelo uso de 'terminais burros', cuja principal característica é não possuir capacidades de processamento e memória, de maneira que eles dependem exclusivamente dos recursos computacionais disponíveis do host ao qual se encontra conectado."
Correto.

**Item 106 – Gabarito: E**
"De acordo com os procedimentos de segurança e proteção de dados em um mainframe, a prática de não monitoramento dos padrões de acesso e uso de dados permite detectar atividades suspeitas rapidamente."
Errado: é o **monitoramento** que permite detectar rapidamente atividades suspeitas. Item com lógica invertida.

**Item 108 – Gabarito: C**
"A segurança em ambientes de mainframes tem como objetivo a implementação do conceito de resiliência e continuidade do negócio."
Correto pelo gabarito. Ponto de atenção: a frase é bem genérica; a banca aceitou como correta por associar segurança a resiliência/continuidade (disponibilidade). Não estranhe afirmações assim, de caráter conceitual amplo.

**Item 109 – Gabarito: C**
"Atualmente, ainda empregada na manutenção de sistemas legados, a linguagem de programação COBOL, em sua versão publicada em 2002 (ISO COBOL 2002), inclui diversos recursos, entre eles o suporte à orientação de objetos."
Correto.

**Item 110 – Gabarito: E**
"Os componentes e recursos presentes disponibilizados para uso após a instalação inicial do sistema operacional em um mainframe incluem utilitários como sistemas monitores de desempenho e sistemas de impressão."
Errado. Ponto de atenção: a linha de raciocínio provável da banca é que monitores de desempenho e sistemas de impressão **não** vêm prontos/disponíveis logo após a instalação inicial do SO; são produtos/componentes que precisam ser instalados e configurados depois (a questão trata de "ferramentas de monitoramento... gestão de impressão" como itens à parte). Não há como confirmar a redação-fonte; mantenha o oficial.

## Pegadinhas do Cebraspe neste tema
- Inversão lógica ("a prática de **não** monitorar permite detectar").
- Modelo de arquivos: registros (mainframe) x bytes (Unix).
- Terminal "burro" é exatamente isso, sem processamento: afirmação correta, não se deixe levar pela desconfiança.
- Itens de "conceito amplo" (segurança -> resiliência) tendem a vir certos.

## Para ir além
- JCL (JOB, EXEC, DD), JES2 x JES3, SDSF, SMF, RMF.
- CICS, IMS, Db2 for z/OS, MQ.
- LPAR, Parallel Sysplex, coupling facility, GDPS (continuidade).
- VSAM em detalhe, GDG (generation data groups), catálogos.
- Estrutura de programa COBOL: PICTURE, COMP/COMP-3, PERFORM, READ/WRITE, SORT, copybooks.
- RACF: perfis, classes, UACC.
