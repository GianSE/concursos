# 01 – Desenvolvimento web e integração

Itens: **51, 53, 55, 56, 58, 66, 67, 68** (8 itens). Temas: JavaScript, Web Services, intranet/extranet, UDDI, XSLT/XPath, CSS, HTTPS/TLS, PWA.

## O que estudar

- JavaScript: linguagem interpretada/JIT, tipagem dinâmica, `var`/`let`/`const`, hoisting, `undefined`.
- Web Services: conceito, SOAP, WSDL, UDDI, REST; interoperabilidade.
- Intranet x extranet x internet.
- UDDI: registro público e privado.
- XML, XSLT e XPath.
- CSS: separação entre conteúdo (HTML) e apresentação.
- HTTPS = HTTP sobre TLS; handshake; certificados.
- PWA: manifesto, service worker, HTTPS, instalável, offline.

## Teoria

### JavaScript: "compilação" e variáveis
JavaScript é executada por um motor (V8, SpiderMonkey) que interpreta/compila em tempo de execução (JIT). Não existe etapa obrigatória de compilação feita pelo programador e a linguagem é de **tipagem dinâmica**. Consequências:

- Uma variável pode ser declarada sem valor: `let x;` vale `undefined`.
- Com `var`, há **hoisting**: a declaração "sobe" ao topo do escopo da função e a variável existe (como `undefined`) antes da linha onde foi escrita.
- `let` e `const` também sofrem hoisting, mas ficam na *temporal dead zone*: acessar antes da declaração gera `ReferenceError`. `const` exige inicialização na declaração.
- Em modo não estrito, atribuir a um nome nunca declarado cria variável global implícita (má prática). Em `"use strict"` isso gera erro.

```js
console.log(a); // undefined (var sofre hoisting)
var a = 10;

console.log(b); // ReferenceError (let na TDZ)
let b = 5;

let c;          // legal: c === undefined
```
Ou seja: boa prática é declarar e inicializar antes de usar, mas **não é requisito para "compilar"**.

### Web Services
Tecnologia que expõe funcionalidades/recursos por rede usando padrões abertos, de modo que clientes em **plataformas e linguagens diferentes** os consumam (interoperabilidade). Principais famílias:

| Aspecto | SOAP | REST |
|---|---|---|
| Natureza | Protocolo | Estilo arquitetural |
| Formato | XML (envelope) | JSON, XML, outros |
| Contrato | WSDL | OpenAPI (opcional) |
| Transporte | HTTP, SMTP etc. | HTTP |
| Operações | Definidas no WSDL | Verbos HTTP sobre recursos (GET, POST, PUT, DELETE) |

- **WSDL**: descreve o serviço (operações, mensagens, endereço).
- **UDDI**: diretório/registro onde serviços são publicados e descobertos ("páginas amarelas"). Pode ser **público** (aberto na Internet) ou **privado** (dentro de uma organização ou consórcio). Hoje é pouco usado, mas cai em prova.

### Intranet, extranet e Internet
| Rede | Acesso | Quem usa |
|---|---|---|
| Internet | Público | Qualquer pessoa |
| Intranet | Restrito | Funcionários/membros da organização |
| Extranet | Restrito e estendido | Intranet aberta de forma controlada a parceiros, fornecedores, clientes autorizados |

Atenção: **as duas são restritas**. A diferença está em *quem* acessa (interno x externos autorizados), não em ser pública ou privada.

### XML, XSLT e XPath
- **XML**: formato de marcação para dados.
- **XPath**: linguagem de consulta/navegação em documentos XML (`/pedido/item[@id='3']/preco`).
- **XSLT**: linguagem (ela própria em XML) para **transformar** um XML em outro XML, HTML ou texto, usando *templates*. O processador XSLT usa **XPath** em `match` e `select` para localizar os nós.
- XSL-FO é para formatação (ex.: PDF); XSLT é a parte de transformação.

```xml
<xsl:template match="/pedido">
  <h1>Pedido <xsl:value-of select="@numero"/></h1>
</xsl:template>
```

### CSS
Folhas de estilo definem apresentação (cores, fontes, layout) separadas da estrutura (HTML). Vantagens: reuso, manutenção centralizada, mudar o design sem editar o HTML, responsividade (media queries), cache do arquivo `.css`. Cascata: origem, especificidade e ordem decidem qual regra vence.

### HTTPS e TLS
HTTPS = HTTP dentro de um canal **TLS** (sucessor do SSL). Garante confidencialidade (criptografia), integridade (MAC) e autenticação do servidor (certificado X.509 assinado por uma AC).
**Handshake** (resumo): cliente envia versões/cifras suportadas -> servidor escolhe e envia certificado -> cliente valida o certificado -> troca de chaves (no TLS 1.3, ECDHE) -> ambos derivam a **chave de sessão simétrica** -> comunicação cifrada. Cripto assimétrica serve para autenticar e negociar a chave; dados trafegam com cripto simétrica (mais rápida).

### PWA (Progressive Web App)
Aplicação web com experiência próxima à de app nativo. Pilares:
- **Service Worker**: script em segundo plano; cache, funcionamento offline, push.
- **Web App Manifest**: nome, ícones, cores; permite "instalar" na tela inicial.
- Exige **HTTPS**.
- Responsivo e entregue por qualquer navegador moderno; é *progressivo*: o que o navegador suportar, usa. **Não é restrito a navegadores específicos**, embora o nível de suporte a recursos varie.

## Itens da prova comentados

**Item 51 – Gabarito: ERRADO.**
"Para garantir uma correta compilação de um código escrito em JavaScript, é necessário que as variáveis sejam definidas e inicializadas antes de seu uso no código."
Errado por dois motivos: JavaScript não depende de compilação prévia pelo programador e variáveis podem ser usadas antes de declaradas (`var` com hoisting, valendo `undefined`) e declaradas sem inicialização. Versão certa: "Em JavaScript, é boa prática declarar e inicializar variáveis antes do uso, embora a linguagem permita uso de variável declarada e não inicializada (valor `undefined`)."

**Item 53 – Gabarito: CERTO.**
"Web Service possibilita que recursos sejam disponibilizados para aplicações clientes, mesmo que estejam em sistemas diferentes e usando linguagens distintas."
Essa é a definição clássica de interoperabilidade dos Web Services.

**Item 55 – Gabarito: ERRADO.**
"A principal diferença entre uma intranet e uma extranet é que a primeira é uma rede de uso restrito, enquanto a segunda é uma rede de uso público."
A extranet também é restrita: é a extensão controlada da intranet a usuários externos autorizados (parceiros, fornecedores). Rede de uso público é a Internet. Versão certa: "...a primeira é restrita aos membros da organização, enquanto a segunda estende o acesso, de forma controlada, a usuários externos autorizados."

**Item 56 – Gabarito: CERTO.**
"Os registros UDDI podem estar disponíveis de forma pública ou privada."
UDDI admite registros públicos (UBR, histórico) e privados (corporativos).

**Item 58 – Gabarito: CERTO.**
"No XSLT, o processo de transformação do documento XML usa XPath."
O XSLT usa expressões XPath para selecionar e casar nós do XML de origem.

**Item 66 – Gabarito: CERTO.**
"Uma vantagem no uso de CSS é que, com ele, é possível fazer alteração no design sem afetar o código HTML."
Separação entre conteúdo e apresentação: troca-se a folha de estilos sem mexer na marcação.

**Item 67 – Gabarito: CERTO.**
"Ao se utilizar o HTTPS, uma sequência de passos denominada handshake precisa ser realizada para garantir a segurança da comunicação entre as partes."
O handshake TLS autentica o servidor e negocia algoritmos e chaves de sessão antes de os dados da aplicação trafegarem.

**Item 68 – Gabarito: ERRADO.**
"O uso de PWA traz praticidade e velocidade à interação com o usuário, estando restrito a alguns browsers específicos."
A primeira metade é verdadeira; a segunda não: PWA é baseado em padrões web e funciona em diversos navegadores (Chrome, Edge, Firefox, Safari), com suporte variável de recursos. Versão certa: "...funcionando em diversos navegadores, com os recursos avançados dependendo do suporte de cada um."

## Pegadinhas do Cebraspe neste tema

- Item com **meia verdade**: começa certo e termina com restrição falsa ("restrito a alguns browsers", "uso público").
- Troca de conceitos vizinhos: intranet/extranet/Internet; SOAP/REST; XPath/XSLT; SSL/TLS.
- Termos absolutos ("é necessário", "somente", "apenas", "jamais") em linguagens flexíveis como JavaScript.
- Confundir *boa prática* com *requisito da linguagem*.

## Para ir além

- REST em detalhe: níveis de maturidade de Richardson, HATEOAS, códigos de status HTTP, idempotência dos verbos.
- SOAP: estrutura Envelope/Header/Body/Fault; WS-Security.
- JSON x XML; JSON Schema; XSD e DTD.
- ES6+: closures, promises, `async/await`, escopo, `this`, `==` x `===`.
- HTTP/2 e HTTP/3; cabeçalhos de segurança (HSTS, CSP).
- Seletores e especificidade em CSS; Flexbox e Grid.
- Service workers: estratégias de cache; Lighthouse.
