# 09 - Servidores web (Apache e Nginx) e sistemas de mensageria

Itens desta prova: **80, 81, 84, 85** (4 itens).

## O que estudar
- Apache HTTP Server: módulos (mod_proxy, mod_php, mod_rewrite), MPMs, virtual hosts.
- Nginx: arquitetura orientada a eventos, proxy reverso, balanceador, cache.
- Conteúdo estático x dinâmico e como cada servidor o serve.
- Mensageria: filas e tópicos, produtor/consumidor, entrega garantida, durabilidade (RabbitMQ, Apache Kafka, ActiveMQ).

## Teoria

### Apache x Nginx
| | Apache HTTP Server | Nginx |
|---|---|---|
| Modelo | Processos/threads (MPM prefork, worker, event) | Orientado a eventos, assíncrono |
| Conteúdo estático | Sim | Sim, com excelente desempenho |
| Conteúdo dinâmico | Sim, via módulos (mod_php) ou FastCGI/proxy | Sim, via FastCGI/proxy (PHP-FPM, uWSGI, etc.) |
| **Proxy reverso** | **Sim** (mod_proxy, mod_proxy_http, mod_proxy_balancer) | **Sim** (proxy_pass) |
| Balanceamento de carga | Sim | Sim |
| Configuração por diretório (.htaccess) | Sim | Não |

Ambos servem sites estáticos (HTML, CSS, imagens) e dinâmicos (PHP, aplicações em Python, Java, Node etc., geralmente por integração com um interpretador/aplicação). Uma arquitetura comum: Nginx na frente como proxy reverso, atrás um Apache ou aplicação.

```nginx
# Nginx como proxy reverso
server {
  listen 80;
  location / { proxy_pass http://127.0.0.1:8080; }
}
```
```apache
# Apache como proxy reverso
ProxyPass "/" "http://127.0.0.1:8080/"
ProxyPassReverse "/" "http://127.0.0.1:8080/"
```

### Mensageria
Sistemas de mensageria (message brokers) permitem comunicação **assíncrona e desacoplada** entre aplicações.
- **Produtor** (remetente) publica mensagens; **consumidores** as leem. Remetente e consumidores **não precisam se conhecer nem estar ativos ao mesmo tempo**.
- **Fila (queue)**: cada mensagem é consumida por um consumidor. **Tópico (publish/subscribe)**: mensagem entregue a vários assinantes.
- **Garantias**: confirmações (ack) e reentrega, **persistência/durabilidade** em disco, replicação entre nós, ordenação (em partições/filas), semânticas de entrega (at-most-once, at-least-once, exactly-once em cenários específicos).
- Benefícios: desacoplamento, absorção de picos, resiliência, escalabilidade horizontal.

## Itens da prova comentados

**Item 80 - Gabarito: CERTO (C)**
Enunciado: Sistemas de mensageria são capazes de separar o remetente de uma mensagem e seus consumidores.
Comentário: C. Desacoplamento é o propósito central.

**Item 81 - Gabarito: ERRADO (E)**
Enunciado: Os sistemas de mensageria enviam e recebem mensagens, mas são incapazes de garantir que entregas aconteçam e que haja durabilidade das mensagens em caso de falhas dos servidores.
Comentário: brokers oferecem confirmações, reentrega e mensagens persistentes/replicadas. Versão certa: "...são capazes de garantir entregas e durabilidade das mensagens, mesmo em caso de falhas".

**Item 84 - Gabarito: ERRADO (E)**
Enunciado: O Nginx suporta atuar como um proxy de páginas HTTP, capacidade que o Apache não possui.
Comentário: o Apache também atua como proxy (mod_proxy). O trecho "capacidade que o Apache não possui" é o erro.

**Item 85 - Gabarito: CERTO (C)**
Enunciado: Esses servidores são capazes de suportar a execução de websites estáticos e dinâmicos.
Comentário: C. Os dois servem conteúdo estático e dinâmico (este por módulos ou integração com interpretadores/aplicações).

## Pegadinhas do Cebraspe neste tema
- "Capacidade que X não possui" em comparações Apache x Nginx: normalmente ambos têm o recurso; a diferença está na arquitetura e no desempenho.
- "Incapaz de garantir": mensageria existe, em boa parte, para dar garantias.

## Para ir além
- RabbitMQ (AMQP, exchanges, bindings), Apache Kafka (log distribuído, partições, consumer groups, retenção), MQTT.
- Padrões: pub/sub, dead letter queue, idempotência, retry com backoff.
- TLS no servidor web, HTTP/2, cache, compressão, balanceamento (round-robin, least connections), rate limiting, WAF.
- Servidores de aplicação (Tomcat, Gunicorn) x servidores web.
