# 03 - Integração de sistemas: web services e APIs (REST, SOAP, OAuth)

Itens da prova: **66, 67, 68, 69, 70** (5 itens).

## O que estudar
- Tipos de integração: nativa (do fornecedor), personalizada/customizada, por plataforma (iPaaS/middleware).
- Web service: conceito, interoperabilidade.
- REST x SOAP (protocolo, formato, WSDL, WS-Security).
- OAuth 2.0: papéis, fluxos, tokens.
- HTTPS = HTTP sobre TLS.

## Teoria

### 1. Tipos de integração de APIs
| Tipo | Ideia |
|---|---|
| **Nativa** | Já vem pronta, **oferecida pelo fabricante** das aplicações (conectores prontos); o cliente só configura. |
| **Personalizada (custom)** | Desenvolvida e mantida **internamente**: equipe projeta, implanta e mantém as APIs. |
| **Plataforma (iPaaS/middleware)** | Ferramenta de terceiros orquestra as integrações. |

### 2. Web service
Modelo de computação distribuída, **independente de plataforma (SO), linguagem e hardware**, que usa padrões abertos (HTTP, XML/JSON) para comunicação entre sistemas heterogêneos.

### 3. REST x SOAP
| | REST | SOAP |
|---|---|---|
| Natureza | Estilo arquitetural | Protocolo |
| Transporte | HTTP (verbos GET, POST, PUT, DELETE, PATCH) | HTTP, SMTP etc. |
| Formato | JSON, XML, outros | **Sempre XML** (envelope, header, body) |
| Contrato | OpenAPI (opcional) | WSDL |
| Segurança | HTTPS/TLS, OAuth, JWT | TLS + WS-Security |
| Estado | Stateless | Pode ter estado |

APIs REST (RESTful) usam HTTP e, quando sobre HTTPS, TLS garante confidencialidade e integridade no transporte.

### 4. OAuth 2.0
Padrão aberto de **autorização delegada**: um aplicativo acessa recursos de um usuário em outro serviço **sem receber a senha**, usando **tokens de acesso**. Papéis: resource owner, client, authorization server, resource server. Não é, em si, autenticação (OpenID Connect é a camada de identidade sobre OAuth 2.0).

## Itens da prova comentados

**66 - Gabarito: ERRADO (E)**
> A integração do tipo nativa é realizada por meio do desenvolvimento e da manutenção de APIs de integração personalizadas internamente, utilizando-se de equipes capazes de projetar, implantar e manter as APIs em conformidade com as especificações da integração.

Isso descreve a integração **personalizada/interna**. A nativa é a fornecida pronta pelo fabricante da aplicação.

**67 - Gabarito: CERTO (C)**
> OAuth é um padrão de tecnologia aberta de delegação de acesso, projetado para permitir que um site ou aplicativo acesse recursos hospedados por outros aplicativos na Web em nome de um usuário, permitindo o compartilhamento de conteúdos sem a necessidade de compartilhamento de senhas.

Descrição correta de OAuth.

**68 - Gabarito: ERRADO (E)**
> Web service é um modelo de computação distribuída que depende dos sistemas operacionais, porém independe da linguagem de desenvolvimento e do hardware onde os sistemas integrados são processados.

Web service independe também do sistema operacional (interoperabilidade total). Basta trocar "depende dos sistemas operacionais" por "independe".

**69 - Gabarito: CERTO (C)**
> As APIs do tipo REST, também chamadas de APIs RESTful, utilizam o protocolo HTTP e oferecem suporte à criptografia TLS (Transport Layer Security), mantendo a privacidade em uma conexão HTTPS na Internet.

Correto.

**70 - Gabarito: ERRADO (E)**
> APIs do tipo SOAP utilizam protocolo com estrutura de mensagem restrita que independe de XML.

SOAP tem estrutura de mensagem rígida e **depende de XML**.

## Pegadinhas do Cebraspe neste tema
- Inversão nativa x personalizada.
- "Depende de" x "independe de" (SO, linguagem, hardware).
- SOAP sem XML; REST "somente JSON" (também errado: REST não obriga formato).
- OAuth como "autenticação" ou "criptografia" (é autorização).

## Para ir além
- Fluxos OAuth 2.0 (authorization code + PKCE, client credentials), JWT, OpenID Connect.
- Níveis de maturidade de Richardson, HATEOAS, códigos de status HTTP, idempotência.
- OpenAPI/Swagger, API Gateway, rate limiting, versionamento, GraphQL, gRPC.
- OWASP API Security Top 10.
