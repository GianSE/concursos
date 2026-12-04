# 10 – Java EE, JVM, JBoss, NGINX, microsserviços, antipadrões e controle de versão

Itens: 111, 112, 113, 114, 115, 118, 119, 120 (8 itens)

## O que estudar
- Java EE (hoje Jakarta EE): contêineres web e EJB, tipos de clientes, anotações x descritores de implantação (web.xml, ejb-jar.xml)
- JVM e bytecode; portabilidade ("write once, run anywhere")
- JBoss/WildFly e JGroups (clustering)
- NGINX: configuração (nginx.conf), autenticação básica, controle de acesso; Apache e .htaccess
- Monolito x microsserviços
- Antipadrões: boat anchor (âncora de barco), spaghetti code, god object, copy-paste, lava flow, golden hammer
- Controle de versão centralizado (SVN) x distribuído (Git)

## Teoria

### Java EE: contêineres e clientes
Java EE define uma plataforma em **camadas**: cliente, web, negócio (EJB) e dados (EIS). Servidores de aplicação oferecem **contêineres**: **web container** (servlets, JSP, JSF), **EJB container** (Enterprise JavaBeans: session beans, message-driven beans; entidades via JPA), e contêiner de cliente/applet.
Tipos de clientes: **cliente web** (navegador, páginas dinâmicas geradas na camada web), **applet** (executa no navegador com plug-in Java), **application client** (aplicação Java independente) e clientes de serviços web. **EJBs são componentes do lado do servidor**, que executam no EJB container; clientes acessam via injeção, JNDI ou serviços. Descrição de "máquinas cliente que funcionam como gateway... navegador e plug-in Java" não define EJB.

### Anotações x descritores
Antes (J2EE) a configuração ficava em **descritores de implantação** XML (`web.xml`, `ejb-jar.xml`). A partir do Java EE 5, **anotações** (`@Stateless`, `@WebServlet`, `@Entity`, `@Inject`) embutem no código os dados que antes iam no descritor. O descritor continua opcional e, se existir, **sobrescreve** a anotação.
```java
@Stateless
public class PedidoBean { ... }   // antes: declarado em ejb-jar.xml
```

### JVM e bytecode
O compilador `javac` gera **bytecode** (`.class`), conjunto de instruções **independente de plataforma** (não é código de máquina nativo). A **JVM** de cada SO o interpreta e/ou compila em tempo de execução (JIT) para código nativo. É isso que dá portabilidade ao Java.

### JBoss / WildFly e JGroups
JBoss (hoje WildFly / Red Hat JBoss EAP) é servidor de aplicação Java EE/Jakarta EE. **JGroups** é um **toolkit de comunicação em grupo** confiável (multicast/unicast, detecção de falhas, associação de membros) usado pelo JBoss/WildFly (via Infinispan) para **clustering**: cache replicado, failover, balanceamento. "Grupos" do JGroups são grupos de **nós/processos** de um cluster, não grupos de usuários.

### NGINX e .htaccess
`.htaccess` é arquivo de configuração **por diretório do Apache HTTP Server** (reescrita, autenticação, controle de acesso). **NGINX não suporta .htaccess**: toda configuração fica em `nginx.conf` e arquivos incluídos (`conf.d/`, `sites-enabled/`), com `location`, `allow/deny` e `auth_basic`/`auth_basic_user_file` (arquivo de senhas gerado por `htpasswd`) para controle de acesso.
```nginx
location /admin/ {
    auth_basic "Restrito";
    auth_basic_user_file /etc/nginx/.htpasswd;
    allow 10.0.0.0/8;
    deny all;
}
```
Observe também a grafia: o arquivo se chama `.htaccess` (o item grafa ".httpacess").

### Monolito x microsserviços
| | Monolito | Microsserviços |
|---|---|---|
| Implantação | Uma unidade | Serviços **independentes** |
| Escala | Tudo junto | Por serviço |
| Acoplamento | Alto | Baixo, comunicação por API/mensageria |
| Tecnologia | Uniforme | Poliglota |
| Custos | Simples no início | Complexidade operacional (rede, observabilidade, consistência) |
Microsserviço: pequeno, focado em capacidade de negócio, **implantável independentemente**.

### Antipadrões
- **Boat anchor (âncora de barco)**: código/equipamento/componente mantido sem uso, "caso precise um dia"; peso morto.
- **Lava flow**: código obscuro e legado que ninguém ousa remover.
- **Spaghetti code**: fluxo de controle emaranhado.
- **God object/Blob**: classe que faz tudo.
- **Golden hammer**: usar a mesma tecnologia para tudo.
- **Copy-and-paste programming**.

### Controle de versão
| | Centralizado (CVS, SVN) | Distribuído (Git, Mercurial) |
|---|---|---|
| Repositório | Um servidor central | Cada clone tem **histórico completo** |
| Trabalho offline | Limitado | Commit, branch, log locais |
| Ponto único de falha | **Sim**: se o servidor cair, ninguém commita nem sincroniza | Não (qualquer clone restaura o repositório) |
| Branches | Mais pesados | Baratos e rápidos |

## Itens da prova comentados

**Item 111 – Gabarito: E**
"EJB (Enterprise Java Beans) utiliza máquinas clientes que funcionam como um gateway para os clientes que usam os componentes de um navegador da Web e um plug-in Java executados juntos no cliente."
Errado: EJB é um modelo de componentes **no servidor** (executado no EJB container) para a lógica de negócio. A descrição de navegador com plug-in Java executando no cliente corresponde ao conceito de **applet**/cliente web, não define EJB. Ponto de atenção: a frase parece vir de texto sobre arquitetura de clientes Java EE (clientes web, applets); a banca a usou como definição trocada.

**Item 112 – Gabarito: C**
"As anotações, no Java EE, geralmente são usadas para incorporar em um programa dados que, de outra forma, seriam fornecidos em um descritor de implantação."
Correto (literal do Java EE Tutorial).

**Item 113 – Gabarito: C**
"Microsserviços são uma abordagem arquitetônica que compõe o software em pequenos componentes ou serviços independentes, de forma que, no desenvolvimento e nas modificações do código, podem ser implantados serviços específicos de forma independente."
Correto.

**Item 114 – Gabarito: C**
"O antipadrão de programação denominado âncora de barco decorre da situação em que os programadores deixam um trecho do código na base de código, com a intenção de utilizá-lo posteriormente, caso precisem."
Correto: boat anchor.

**Item 115 – Gabarito: C**
"É uma desvantagem de um sistema de controle de versão centralizado o ponto único de falha incorporado no servidor centralizado, pois, se o servidor remoto falhar, ninguém da equipe de desenvolvimento poderá trabalhar no código ou enviar alterações."
Correto. (Estritamente, quem já tem cópia de trabalho consegue editar localmente, mas não versionar/sincronizar; a banca considerou o item correto.)

**Item 118 – Gabarito: C**
"Bytecode é um conjunto de instruções independente de plataforma principalmente, pois é interpretado e executado pela JVM."
Correto.

**Item 119 – Gabarito: E**
"JGroups é uma ferramenta do JBoss destinada a gerenciar grupos de usuários com as respectivas aplicações em seus bancos de dados."
Errado: JGroups é um toolkit de **comunicação em grupo** (multicast confiável) para clustering de nós/aplicações; não gerencia grupos de usuários nem bancos.

**Item 120 – Gabarito: E**
"O arquivo .httpacess é utilizado de forma nativa no servidor NGINX para controle de acesso por usuários às páginas web hospedadas no servidor."
Errado: `.htaccess` é do Apache; o NGINX não o suporta nativamente (usa `nginx.conf`, `auth_basic`, `allow/deny`). O nome no item ainda está grafado errado.

## Pegadinhas do Cebraspe neste tema
- Descrição de uma tecnologia colada a outra (EJB x applet; JGroups x gestão de usuários; .htaccess de Apache atribuído ao NGINX).
- Definições de antipadrões: nomes pitorescos (âncora de barco) pedem decorar a definição.
- Vantagens/desvantagens de centralizado x distribuído.
- Bytecode = independente de plataforma; **não** é código de máquina.

## Para ir além
- Jakarta EE: Servlets, JSP, JSF, CDI, JPA, JAX-RS, JMS, transações (JTA), segurança (JAAS).
- EJB: tipos (stateless, stateful, singleton, MDB), ciclo de vida.
- JVM: garbage collection, heap/stack/metaspace, class loader, JIT, flags de tuning (-Xms, -Xmx).
- WildFly/JBoss EAP: modos standalone x domain, subsistemas, `standalone.xml`, `jboss-cli`.
- NGINX: proxy reverso, balanceamento (upstream), cache, SSL/TLS, rate limiting, `nginx -t`.
- Microsserviços: API gateway, service discovery, circuit breaker, saga, eventual consistency, 12-factor app.
- Git: branch, merge x rebase, pull request, GitFlow, trunk-based; SVN: trunk/branches/tags.
- Outros antipadrões: spaghetti, lava flow, golden hammer, magic numbers, dead code, God class.
