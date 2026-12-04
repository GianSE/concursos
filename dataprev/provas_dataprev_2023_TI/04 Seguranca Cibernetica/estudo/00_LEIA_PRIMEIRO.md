# DATAPREV 2023 (Cebraspe) – Analista de TI, Perfil Segurança Cibernética: guia de estudo

## O que é esta prova

- Prova 04 do concurso DATAPREV 2023, banca **Cebraspe**, cargo **Analista de Tecnologia da Informação, perfil Segurança Cibernética**.
- Este material cobre apenas os **Conhecimentos Específicos: itens 51 a 120 (70 itens)**. A **parte básica (itens 1 a 50) não está nos arquivos** usados e não foi tratada aqui.
- Formato **Certo/Errado**: cada item errado **anula um item certo**. Por isso, em certos casos compensa **deixar em branco** o item sobre o qual você não tem segurança. Só chute quando tiver alguma base (por exemplo, eliminar um termo absoluto como "apenas", "somente", "não pode").
- Gabarito usado: oficial definitivo. Há **3 itens anulados** (93, 99, 101).
- Dica de leitura: o texto da prova tem duas colunas e a prova mistura temas bem distintos (redes, gestão de TI, jurídico, segurança). O peso maior está em redes de gerência (SNMP/RMON), segurança defensiva e criptografia.

## Mapa dos temas

| Tema | Nº de itens | Itens | Arquivo |
|---|---|---|---|
| SNMP (v1/v2/v3), MIB e RMON | 10 | 51–60 | [01_snmp_e_rmon.md](01_snmp_e_rmon.md) |
| Proteção de sistemas: malware, IDS/IPS, firewall, proxy, SIEM, BAS, controle de acesso, IoT | 12 | 66, 67, 68, 80, 81, 82, 83, 86, 87, 88, 89, 98 | [03_protecao_de_sistemas_ids_ips_firewall_siem.md](03_protecao_de_sistemas_ids_ips_firewall_siem.md) |
| Redes: 802.11, VLAN, OSI, 802.3, UDP | 10 | 99–108 | [08_redes_80211_vlan_osi_802_3_udp.md](08_redes_80211_vlan_osi_802_3_udp.md) |
| Criptografia, assinatura digital e certificação | 7 | 61, 62, 63, 64, 65, 69, 71 | [02_criptografia_e_pki.md](02_criptografia_e_pki.md) |
| Gestão de riscos e continuidade (27005, 31000, 22301) | 7 | 70, 72, 73, 74, 75, 113, 114 | [04_gestao_de_riscos_e_continuidade.md](04_gestao_de_riscos_e_continuidade.md) |
| Pentest, modelagem de ameaças, ATT&CK, SAST/DAST, Pandas | 6 | 90, 91, 92, 95, 96, 97 | [07_pentest_ameacas_appsec_e_python.md](07_pentest_ameacas_appsec_e_python.md) |
| Governança: POSIN, ITIL 4, COBIT 2019 | 6 | 109, 110, 115, 116, 117, 118 | [09_governanca_posin_itil_cobit.md](09_governanca_posin_itil_cobit.md) |
| LGPD | 4 | 76, 77, 78, 79 | [05_lgpd.md](05_lgpd.md) |
| NIST CSF e resposta a incidentes (800-61) | 4 | 84, 85, 93, 94 | [06_nist_csf_e_resposta_a_incidentes.md](06_nist_csf_e_resposta_a_incidentes.md) |
| PMBOK 7 e BPMN | 4 | 111, 112, 119, 120 | [10_pmbok7_e_bpmn.md](10_pmbok7_e_bpmn.md) |
| **Total** | **70** | 51–120 | |

## Ordem de estudo sugerida

1. **Criptografia e PKI** (02): base para quase tudo em segurança (assinatura, TLS, SNMPv3, certificados).
2. **Proteção de sistemas: IDS/IPS, firewall, SIEM** (03): maior bloco de itens e fácil de pontuar com definições.
3. **Redes: OSI, UDP, 802.3, 802.11, VLAN** (08): fundamentos que sustentam SNMP, firewall e IDS.
4. **SNMP e RMON** (01): 10 itens, matéria decorável (portas, PDUs, versões), retorno alto.
5. **Gestão de riscos e continuidade** (04): vocabulário que reaparece em NIST, COBIT, ITIL e POSIN.
6. **NIST CSF e resposta a incidentes** (06): estruturas curtas (5 funções, 4 fases).
7. **Pentest, ameaças, ATT&CK, SAST/DAST** (07): complementa 03 e 06.
8. **LGPD** (05): poucos itens, mas alta previsibilidade (art. 4, art. 6, consentimento).
9. **Governança: POSIN, ITIL 4, COBIT 2019** (09): memorização de práticas e domínios.
10. **PMBOK 7 e BPMN** (10): poucos itens; BPMN exige saber os símbolos dos gateways.

## Checklist de tópicos

- [ ] Arquitetura SNMP; portas UDP 161/162; PDUs (Get, GetNext, Set, Trap, GetBulk, Inform)
- [ ] Diferenças SNMPv1, v2c e v3 (comunidades x USM, autenticação, privacidade)
- [ ] MIB-II x RMON; RMON1 x RMON2; grupos do RMON1
- [ ] CIDAN (confidencialidade, integridade, disponibilidade, autenticidade, não repúdio)
- [ ] Simétrica x assimétrica; usos da chave pública e da privada
- [ ] DES, 3DES, AES, Blowfish: bloco e chave
- [ ] Hash, assinatura digital, certificado X.509, cadeia de confiança, ICP-Brasil
- [ ] Malware: tipos e definições
- [ ] IDS x IPS; NIDS x HIDS; assinatura x anomalia
- [ ] Firewall (filtro, stateful, proxy, NAT) e proxy de aplicação x circuito
- [ ] SIEM, BAS, TIP, SOAR
- [ ] Matriz de acesso, ACL, capabilities
- [ ] Segurança de IoT
- [ ] Terminologia de risco; nível de risco = consequência x probabilidade
- [ ] ISO 27005 (diretrizes), ISO 31000, ISO 22301 (BIA, RTO, RPO, estratégia, desempenho)
- [ ] LGPD: conceitos, art. 4 (exceções), art. 6 (princípios), consentimento e compartilhamento
- [ ] NIST CSF: cinco funções (I-P-D-R-R), concorrentes e contínuas
- [ ] NIST SP 800-61: quatro fases e atividades pós-incidente
- [ ] Pentest black/gray/white box; fases
- [ ] STRIDE x PASTA; MITRE ATT&CK (priorizar técnicas)
- [ ] SAST x DAST x IAST x SCA
- [ ] Python/Pandas para análise de dados
- [ ] Wi-Fi 802.11a/b/g/n; CSMA/CA
- [ ] VLAN, trunk 802.1Q, roteamento entre VLANs
- [ ] Camadas OSI; TCP x UDP
- [ ] IEEE 802.3, CSMA/CD
- [ ] POSIN: conteúdo e conformidade
- [ ] ITIL 4: incidente x requisição x problema x segurança da informação
- [ ] COBIT 2019: domínios e processos (APO02, DSS01–DSS06)
- [ ] PMBOK 7: 12 princípios, 8 domínios
- [ ] BPMN: gateways exclusivo, paralelo e inclusivo

## Fontes oficiais por tema

| Tema | Fontes (reais) |
|---|---|
| SNMP e RMON | RFCs do IETF: RFC 1157 (SNMPv1), RFC 1213 (MIB-II), RFC 1901–1908 (SNMPv2c), RFC 3410–3418 (SNMPv3), RFC 2819 (RMON1 atualizada; original RFC 1757), RFC 4502 (RMON2/RMON-MIB versão 2); documentação do Net-SNMP |
| Criptografia e PKI | NIST FIPS 197 (AES); NIST SP 800-57 (gestão de chaves); RFC 5280 (certificados X.509 e CRL); site do ITI sobre ICP-Brasil (MP 2.200-2/2001); Schneier, descrição do Blowfish |
| Proteção de sistemas | NIST SP 800-94 (IDPS); NIST SP 800-41 (firewalls); NIST SP 800-92 (gestão de logs); NIST SP 800-83 (malware); documentação de Snort e Suricata |
| Redes | IEEE 802.3, IEEE 802.11, IEEE 802.1Q; RFC 768 (UDP), RFC 9293 (TCP); ISO/IEC 7498-1 (modelo OSI) |
| Riscos e continuidade | ABNT NBR ISO/IEC 27005; ABNT NBR ISO 31000; ABNT NBR ISO 22301; ISO Guide 73 |
| LGPD | Lei 13.709/2018 (Planalto); site da ANPD |
| NIST CSF e incidentes | NIST Cybersecurity Framework 1.1 (e 2.0); NIST SP 800-61 Rev. 2; ABNT NBR ISO/IEC 27035 |
| Pentest, ameaças, AppSec | NIST SP 800-115; MITRE ATT&CK (attack.mitre.org); OWASP Top 10 2021; OWASP Web Security Testing Guide; documentação oficial do Pandas (pandas.pydata.org) |
| POSIN, ITIL, COBIT | ABNT NBR ISO/IEC 27001 e 27002:2022; Decreto 9.637/2018; ITIL 4 Foundation (AXELOS/PeopleCert); COBIT 2019 Framework (ISACA) |
| PMBOK e BPMN | Guia PMBOK 7ª ed. (PMI); especificação BPMN 2.0 (OMG, também ISO/IEC 19510) |

## Pontos de atenção gerais

- Itens anulados: **93** (NIST 800-61, pós-incidente), **99** (802.11) e **101** (802.1Q). Os motivos oficiais não constam nos arquivos; os arquivos de tema trazem hipóteses claramente marcadas.
- Itens com gabarito que merece cuidado ao estudar: **68** (ACL x tabela global), **70** (redação de riscos), **92** (rótulo "teste de conhecimento"), **120** (depende do símbolo do gateway na figura).
