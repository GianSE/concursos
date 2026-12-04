# 06 - Spring Boot, GraalVM native image e Apache/Confluent Kafka

Itens da prova: **85, 86, 87, 88, 89, 90** (6 itens).

## O que estudar
- Spring Boot: Spring Initializr, Spring Boot CLI (`spring init`), starters, Maven/Gradle, JAR executável, requisito de JDK.
- GraalVM native image: AOT x JIT.
- Kafka: evento/mensagem, tópico, partição, offset, producer, consumer, consumer group, broker, replicação, retenção.

## Teoria

### 1. Spring Boot
Framework que simplifica criar aplicações Spring com **autoconfiguração**, **starters** (dependências agrupadas) e servidor embutido (Tomcat). Gera JAR "executável".
- **Pré-requisito**: ter **JDK/Java** instalado em versão compatível (Spring Boot 3 exige Java 17+).
- Criar projeto: Spring Initializr (site start.spring.io, IDEs) ou **Spring Boot CLI**:
```bash
spring init --dependencies=web,data-jpa meu-projeto
```
- Executar: `mvn spring-boot:run`, `./gradlew bootRun` ou `java -jar app.jar`.

### 2. GraalVM Native Image
Compila o Java **antecipadamente (AOT)** em um executável nativo. Em comparação com uma JVM padrão (JIT):
| | JVM padrão | Native image |
|---|---|---|
| Inicialização | Mais lenta (segundos) | **Muito mais rápida** (milissegundos) |
| Memória | Maior | **Menor** |
| Pico de desempenho | Pode ser maior (JIT otimiza em runtime) | Em geral menor/igual |
| Build | Rápido | Mais lento e pesado; reflexão exige configuração |

### 3. Kafka
Plataforma de **streaming de eventos** distribuída.
- **Evento/registro**: chave, valor, timestamp, headers. É **imutável** e é apenas **anexado (append-only)** ao log; não se edita evento já gravado.
- **Tópico**: categoria/fluxo de eventos; precisa ser **criado** (ou auto-criado conforme configuração) antes do uso; é dividido em **partições**.
- **Partição**: log ordenado; dá **paralelismo e escalabilidade**; a ordem é garantida **dentro de uma partição**, não no tópico inteiro. Cada partição é replicada entre brokers.
- **Offset**: posição de um registro na partição.
- **Producer** escreve; **consumer** lê e controla seu offset. Pode ler do início, do fim, de um offset específico (seek) ou reprocessar (re-leitura), pois os eventos **não são apagados ao serem lidos** (ficam até a retenção expirar).
- **Consumer group**: consumidores dividem as partições do tópico.

## Itens da prova comentados

**85 - Gabarito: CERTO (C)**
> O uso do comando spring init é capaz de criar um novo projeto.

Spring Boot CLI: `spring init` gera projeto via Initializr.

**86 - Gabarito: CERTO (C)**
> Como pré-requisito para a execução de um spring boot, é necessário ter uma versão válida do Java instalado.

Spring Boot roda na JVM.

**87 - Gabarito: ERRADO (E)**
> GraalVM native images possibilitam deploy de aplicações Java e, quando comparadas a uma imagem JVM padrão, consomem mais memória e, como consequência, possuem um tempo de inicialização maior.

Native images consomem **menos memória** e **iniciam mais rápido**.

**88 - Gabarito: ERRADO (E)**
> Um tópico pode ser utilizado pela simples adição de um novo evento de mensagem e, se necessário, pode ser editado.

Eventos são imutáveis, não podem ser editados; e (na concepção da banca) o tópico deve ser criado antes. A parte "pode ser editado" é a clara falha. Ponto de atenção: com auto-create habilitado o tópico nasce ao primeiro envio, mas o item erra de qualquer forma na edição.

**89 - Gabarito: ERRADO (E)**
> As partições são capazes de gerenciar eventos, porém os tópicos não podem ser quebrados em partições.

Tópicos **são** divididos em partições; é a base da escalabilidade.

**90 - Gabarito: CERTO (C)**
> Um consumer faz a leitura de eventos e pode consumir os registros em qualquer ordem.

Gabarito oficial: certo. Ponto de atenção: a ordem **padrão** é a do offset dentro da partição, mas o consumidor controla o offset (`seek`), logo pode ler a partir de qualquer posição/reprocessar. Provável raciocínio da banca: eventos não são removidos ao serem lidos e o consumidor pode reposicionar o offset; além disso, a ordem entre partições não é garantida.

## Pegadinhas do Cebraspe neste tema
- Native image: sempre "menos memória, início mais rápido".
- Kafka: "editar evento", "tópico sem partições" são afirmações erradas típicas.
- Não confundir Kafka (log persistente, consumidor controla offset) com fila tradicional (mensagem some após consumo).

## Para ir além
- Kafka Connect, Kafka Streams, ksqlDB, Schema Registry, entrega "at-least-once / exactly-once", compactação de log, fator de replicação e ISR.
- Spring: injeção de dependência, `@RestController`, Spring Data JPA, Actuator, profiles, Spring Security.
- Containers: Docker, imagens Buildpacks.
