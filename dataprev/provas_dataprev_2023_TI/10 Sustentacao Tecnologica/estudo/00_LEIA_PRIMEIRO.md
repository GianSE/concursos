# DATAPREV 2023 (Cebraspe) – Analista de TI, Perfil Sustentação Tecnológica – Guia de estudo

## O que é esta prova
- Concurso DATAPREV 2023, banca **Cebraspe**, cargo **Analista de Tecnologia da Informação – Perfil: Sustentação Tecnológica**.
- Material baseado só nos **Conhecimentos Específicos: 70 itens, numerados de 51 a 120**. A **parte básica (itens 1 a 50) não está nos arquivos usados** e não é coberta aqui.
- Formato **Certo/Errado**. No Cebraspe, cada item **errado anula um item certo**; ou seja, chutar tem custo esperado negativo se você não tiver convicção acima de 50%. Em itens em que você está realmente em dúvida, deixar em branco pode compensar. Confira no edital como a nota é calculada para o seu caso.
- Gabarito usado: **oficial definitivo** (nesta prova, nenhum dos 70 itens foi anulado). Distribuição: 39 certos e 31 errados.
- Perfil muito **amplo e disperso**: arquitetura, SO, mainframe, bancos, DevOps, big data, programação. Muitos itens são definições de livro-texto; a dificuldade está em reconhecer a **troca sutil** (conceito trocado, "exclusivamente", inversão lógica).

## Mapa dos temas

| Tema | Nº de itens | Quais itens | Arquivo |
|---|---|---|---|
| Arquitetura de computadores e hardware | 6 | 51, 52, 53, 58, 60, 102 | [01_arquitetura_e_hardware.md](01_arquitetura_e_hardware.md) |
| Sistemas operacionais, Linux/RedHat, Windows | 9 | 78, 79, 91, 93, 94, 95, 96, 100, 101 | [02_sistemas_operacionais_linux_windows.md](02_sistemas_operacionais_linux_windows.md) |
| Mainframe e COBOL | 6 | 103, 104, 106, 108, 109, 110 | [03_mainframe_e_cobol.md](03_mainframe_e_cobol.md) |
| Proteção de dados, backup, LGPD, armazenamento | 5 | 54, 55, 56, 57, 59 | [04_protecao_de_dados_backup_lgpd_armazenamento.md](04_protecao_de_dados_backup_lgpd_armazenamento.md) |
| Banco de dados: recuperação, backup remoto, SQL, PostgreSQL, índices, NoSQL | 11 | 61 a 70, 105 | [05_banco_de_dados_recuperacao_sql_postgres.md](05_banco_de_dados_recuperacao_sql_postgres.md) |
| DevOps/6 Cs, IaC, nuvem, contêineres, Ansible | 8 | 71, 72, 73, 74, 75, 76, 77, 97 | [06_devops_iac_nuvem_conteineres.md](06_devops_iac_nuvem_conteineres.md) |
| Samba, LDAP, virtualização, TCP | 4 | 92, 98, 99, 107 | [07_redes_diretorio_virtualizacao.md](07_redes_diretorio_virtualizacao.md) |
| Big Data, BI, ML, mineração, Hadoop/CDP, SAS Viya | 8 | 81, 82, 83, 84, 85, 86, 87, 90 | [08_bigdata_bi_ml_sas_cdp.md](08_bigdata_bi_ml_sas_cdp.md) |
| Programação: JavaScript, Python, R, Java, Shell | 5 | 80, 88, 89, 116, 117 | [09_programacao_javascript_python_r_java_shell.md](09_programacao_javascript_python_r_java_shell.md) |
| Java EE, JVM, JBoss, NGINX, microsserviços, antipadrões, versionamento | 8 | 111, 112, 113, 114, 115, 118, 119, 120 | [10_java_ee_jboss_nginx_microsservicos_versionamento.md](10_java_ee_jboss_nginx_microsservicos_versionamento.md) |
| **Total** | **70** | 51 a 120 | |

## Ordem de estudo sugerida
1. **05 – Banco de dados** (maior peso, 11 itens; as questões de backup remoto e recuperação seguem texto de Silberschatz, então vale ler o capítulo).
2. **02 – Sistemas operacionais/Linux/Windows** (9 itens; base para mainframe, contêineres e Samba).
3. **06 – DevOps, IaC, nuvem, contêineres** (8 itens; conceitos curtos e muito cobrados em TI).
4. **10 – Java EE, JVM, NGINX, microsserviços, versionamento** (8 itens; depende de conhecer Java e web server).
5. **08 – Big Data/BI/ML/SAS/CDP** (8 itens; aprendizado supervisionado e Hadoop rendem pontos fáceis).
6. **01 – Arquitetura e hardware** (6 itens; base de memória e cache que também ajuda no tema 02).
7. **03 – Mainframe e COBOL** (6 itens; conteúdo específico e menos intuitivo).
8. **04 – Proteção de dados, backup e LGPD** (5 itens).
9. **09 – Programação** (5 itens; treine lendo código à mão).
10. **07 – Samba, LDAP, virtualização, TCP** (4 itens).

## Checklist de tópicos
- [ ] Abstração, ISA, RISC x CISC, LRU, cache x page fault, interleave de disco
- [ ] Condição de corrida, IPC (memória compartilhada x mensagens), swap, journaling
- [ ] Permissões Linux (rwx/octal), /var/log, `tail -f`, "tudo é arquivo", Active Directory
- [ ] Mainframe: datasets/registros, terminal 3270, segurança e monitoramento, COBOL 2002 (OO)
- [ ] Criptografia em trânsito, tipos de backup (full/incremental/diferencial), LGPD art. 14 (crianças), virtualização de armazenamento, segurança de servidores físicos
- [ ] Transações/ACID, log (UNDO/REDO, `<Ti, Xj, V1, V2>`), modificação adiada x imediata, recuperação x concorrência
- [ ] Backup remoto: takeover, hot-spare, replicação síncrona
- [ ] Views atualizáveis, arquitetura PostgreSQL (postmaster x back-end), B-tree x hash, NoSQL
- [ ] IaC declarativa x imperativa, Ansible agentless x Puppet agente
- [ ] 6 Cs: integração x entrega x implantação contínua, monitoração contínua
- [ ] IaaS x PaaS x SaaS (quem gerencia o quê)
- [ ] Kubernetes + Docker
- [ ] Samba ([global] x [homes]), LDAP (DN, DIT), Xen/hipervisores, TCP x UDP
- [ ] ML supervisionado x não supervisionado, limpeza de dados no BI, Big Data (estruturado ou não)
- [ ] Hadoop: HDFS, YARN, MapReduce, Common; mineração de dados
- [ ] SAS Viya: Environment Manager x Manage Workflows x Studio (snippets); CDP: credenciais de API
- [ ] JavaScript const, Python join, R fromJSON, Java construtores/polimorfismo, sed -i s///g
- [ ] Java EE: anotações x descritores, EJB, bytecode/JVM, JGroups, NGINX (sem .htaccess)
- [ ] Microsserviços, antipadrão boat anchor, controle de versão centralizado x distribuído

## Fontes oficiais e de referência (por tema)
- **Arquitetura/SO/hardware:** Tanenbaum, *Sistemas Operacionais Modernos*; Patterson e Hennessy, *Organização e Projeto de Computadores*; Stallings, *Arquitetura e Organização de Computadores*. Páginas `man` do Linux e documentação do Red Hat Enterprise Linux (docs.redhat.com) e da Microsoft (Active Directory Domain Services).
- **Mainframe/COBOL:** documentação IBM z/OS (IBM Documentation); material "z/OS Basic Skills" (IBM); padrão ISO/IEC 1989 (COBOL).
- **Proteção de dados:** Lei 13.709/2018 (LGPD); ABNT NBR ISO/IEC 27001 e 27002:2022; guias da ANPD.
- **Banco de dados:** Silberschatz, Korth e Sudarshan, *Sistemas de Banco de Dados*; Elmasri e Navathe, *Sistemas de Banco de Dados*; documentação oficial do PostgreSQL (postgresql.org/docs), em especial capítulos de arquitetura, CREATE VIEW e índices.
- **DevOps/nuvem/contêineres:** NIST SP 800-145 (definição de computação em nuvem); documentação oficial do Kubernetes (kubernetes.io/docs), do Docker (docs.docker.com), do Ansible (docs.ansible.com) e do Puppet; documentação do Terraform.
- **Big Data/BI/ML/SAS/CDP:** documentação do Apache Hadoop (hadoop.apache.org); documentação da Cloudera (CDP Public Cloud, CLI); documentação do SAS Viya (SAS Environment Manager, SAS Studio); Han, Kamber e Pei, *Data Mining: Concepts and Techniques*; Géron, *Mãos à obra: aprendizado de máquina*.
- **Programação:** MDN Web Docs (JavaScript, `const`); documentação oficial do Python (docs.python.org); documentação do pacote jsonlite (CRAN); *The Java Language Specification* e Java Tutorials (Oracle); manual do GNU sed.
- **Java EE/JBoss/NGINX:** The Java EE Tutorial (Oracle/Jakarta EE); documentação Red Hat JBoss EAP e WildFly; site oficial do JGroups (jgroups.org); documentação oficial do NGINX (nginx.org/en/docs); documentação do Samba (samba.org) e do OpenLDAP (openldap.org); Pro Git (git-scm.com/book); Brown et al., *AntiPatterns* (boat anchor e outros).

## Como usar os arquivos
Em cada arquivo: **O que estudar**, **Teoria**, **Itens da prova comentados** (com o gabarito oficial), **Pegadinhas** e **Para ir além**. Onde o gabarito oficial é discutível, aparece como **Ponto de atenção** (itens 59, 76, 89, 108, 110, 111, 117, entre outros); o oficial sempre prevalece.
