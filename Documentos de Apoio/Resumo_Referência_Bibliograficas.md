# Guia das Referências Bibliográficas Citadas no TCC

Este documento apresenta o **resumo** e o **objetivo de uso no TCC** de cada uma das **23 referências bibliográficas** efetivamente citadas ao longo da monografia (organizadas na mesma ordem alfabética impressa na seção *Referências Bibliográficas* do `main.pdf`), indicando também a chave BibTeX (`referencias.bib`) e as seções onde cada obra é referenciada.

---

## Sumário Rápido por Eixo Temático

- **Metodologia SDD, Engenharia de Requisitos, Contratos e TDD:** Beck (2003), GitHub (2025), Meyer (1992), Nottingham, Wilde e Dalal (2023), OpenAPI Initiative (2021), Sommerville (2019).
- **Arquitetura de Software, DDD, Microsserviços e Sistemas Distribuídos:** Apache Software Foundation (2024), Evans (2016), Fowler (2006), Kleppmann (2017), Newman (2015), Nygard (2018), Richards e Ford (2020), Richardson (2018), Spring (2024), Vernon (2016).
- **Observabilidade Distribuída:** Majors, Fong-Jones e Miranda (2022), OpenTelemetry (2024).
- **Normas Técnicas de Qualidade e Metrologia Industrial:** ABNT NBR ISO 9001 (2015), ABNT NBR ISO/IEC 17025 (2017).
- **Metodologia Científica:** Dresch, Lacerda e Júnior (2015), Wieringa (2014), Yin (2015).

---

## 1. Referências Citadas no Texto (Ordem Alfabética ABNT)

### 1.1 APACHE SOFTWARE FOUNDATION (2024) — `kafka2024docs`
- **Referência:** APACHE SOFTWARE FOUNDATION. **Apache Kafka Documentation**: distributed event streaming platform (KRaft mode). 2024.
- **Resumo:** Documentação técnica oficial da plataforma distribuída de *streaming* de eventos Apache Kafka, detalhando o funcionamento de tópicos, partições, grupos de consumidores, garantias de entrega e a arquitetura *broker* em modo KRaft (sem dependência do ZooKeeper).
- **Objetivo no TCC:** Fundamentar tecnicamente o barramento de eventos assíncronos utilizado para desacoplar os cinco microsserviços de domínio, sustentar a replicação de projeções de leitura (CQRS) e transportar comandos/eventos da *Saga* de calibração em modo KRaft.
- **Onde é citada:** Seção 2.4.3 (*Comunicação Assíncrona, CQRS, Saga e Transactional Outbox*).

---

### 1.2 ABNT — NBR ISO 9001 (2015) — `abnt2015iso9001`
- **Referência:** ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **NBR ISO 9001**: sistemas de gestão da qualidade – requisitos. Rio de Janeiro, 2015.
- **Resumo:** Norma internacional adotada no Brasil que especifica os requisitos para implantação e auditoria de Sistemas de Gestão da Qualidade (SGQ), incluindo o controle obrigatório de recursos de monitoramento e medição (requisito 7.1.5) e a rastreabilidade metrológica.
- **Objetivo no TCC:** Demonstrar a relevância industrial e regulatória do problema investigado, evidenciando que instrumentos com calibração vencida ou sem trilha de rastreabilidade geram não conformidades graves em auditorias da qualidade.
- **Onde é citada:** Capítulo 1 (introdução e Seção 1.1 — *O Problema Proposto*) e Seção 2.4.1 (*Metrologia Industrial e Conformidade Normativa*).

---

### 1.3 ABNT — NBR ISO/IEC 17025 (2017) — `abnt2017iso17025`
- **Referência:** ASSOCIAÇÃO BRASILEIRA DE NORMAS TÉCNICAS. **NBR ISO/IEC 17025**: requisitos gerais para a competência de laboratórios de ensaio e calibração. Rio de Janeiro, 2017.
- **Resumo:** Norma técnica que define os critérios de competência técnica, imparcialidade e operação de laboratórios de calibração e ensaio, especificando os elementos obrigatórios dos certificados emitidos (identificação do instrumento, erros de medição, incertezas e rastreabilidade).
- **Objetivo no TCC:** Embasar as regras de negócio metrológicas do sistema — em especial a exigência de validação técnica do erro máximo encontrado frente ao erro aceitável antes de aprovar um certificado (`APROVADO` vs. `REPROVADO`) e avançar a data da próxima calibração.
- **Onde é citada:** Capítulo 1 (introdução e Seção 1.1 — *O Problema Proposto*) e Seção 2.4.1 (*Metrologia Industrial e Conformidade Normativa*).

---

### 1.4 BECK (2003) — `beck2003tdd`
- **Referência:** BECK, K. **Test-driven development**: by example. Boston: Addison-Wesley, 2003.
- **Resumo:** Obra seminal que consolida o Desenvolvimento Guiado por Testes (*Test-Driven Development* — TDD), propondo ciclos iterativos curtos (*Red–Green–Refactor*) nos quais testes automatizados são escritos antes do código de produção como especificações executáveis.
- **Objetivo no TCC:** Fundamentar um dos pilares históricos e operacionais do SDD (Princípio IV da *Constitution* do projeto), conectando cada requisito funcional e tarefa (`tasks.md`) à escrita prévia de testes automatizados e explicando a captura precoce de defeitos locais antes do *commit*.
- **Onde é citada:** Seções 2.1 (*Origens e Evolução Conceitual do SDD*), 2.2 (*Princípios Fundamentais do SDD*) e 4.2 (*Resposta à Questão de Pesquisa*).

---

### 1.5 DRESCH, LACERDA e JÚNIOR (2015) — `dresch2015dsr`
- **Referência:** DRESCH, A.; LACERDA, D. P.; JÚNIOR, J. A. V. A. **Design Science Research**: método de pesquisa para avanço da ciência e tecnologia. Porto Alegre: Bookman, 2015.
- **Resumo:** Livro de metodologia científica voltado à pesquisa tecnológica e de engenharia que estrutura o método *Design Science Research* (DSR), focado na concepção, construção rigorosa e avaliação empírica de artefatos para resolver problemas práticos relevantes.
- **Objetivo no TCC:** Justificar cientificamente o enquadramento metodológico do trabalho (construção do artefato `fabrica-backend` sob SDD para solucionar um problema metrológico real, gerando conhecimento prescritivo e reprodutível em Engenharia de Software).
- **Onde é citada:** Seções 1.2.3 (*Justificativa*), 2.4.5 (*Enquadramento Metodológico Científico do Estudo*) e 4.3 (*Contribuições*).

---

### 1.6 EVANS (2016) — `evans2016ddd`
- **Referência:** EVANS, E. **Domain-Driven Design**: atacando as complexidades no coração do software. 3. ed. Rio de Janeiro: Alta Books, 2016.
- **Resumo:** Obra clássica que introduz o *Domain-Driven Design* (DDD), abordando padrões estratégicos e táticos para modelagem de softwares complexos orientados ao domínio de negócio, como Linguagem Ubíqua (*Ubiquitous Language*), Contextos Delimitados (*Bounded Contexts*) e Camada Anticorrupção (*Anti-Corruption Layer* — ACL).
- **Objetivo no TCC:** Fundamentar a decomposição estratégica do sistema nos contextos delimitados (`iam`, `equipment`, `scheduling`, `integration`, `notification`), a padronização terminológica nas especificações SDD e o isolamento do sistema externo legado (*Metrika*) por meio de uma ACL.
- **Onde é citada:** Seções 1.3 (*Proposta de Solução e Stack Arquitetural*) e 2.4.2 (*Domain-Driven Design e Arquitetura de Microsserviços*).

---

### 1.7 FOWLER (2006) — `fowler2006padroes`
- **Referência:** FOWLER, M. **Padrões de arquitetura de aplicações corporativas**. Porto Alegre: Bookman, 2006.
- **Resumo:** Catálogo de referência de padrões arquiteturais para sistemas corporativos, cobrindo camadas de apresentação, lógica de domínio, mapeamento objeto-relacional, concorrência, distribuição e *gateways* de integração.
- **Objetivo no TCC:** Apoiar a fundamentação arquitetural de sistemas corporativos distribuídos, de encapsulamento de integrações externas e de mediação de acesso via camada de borda (*Gateway*).
- **Onde é citada:** Seção 2.4.2 (*Domain-Driven Design e Arquitetura de Microsserviços*).

---

### 1.8 GITHUB (2025) — `github2025speckit`
- **Referência:** GITHUB. **Spec Kit**: toolkit for specification-driven development with AI coding agents. 2025. Disponível em: `<https://github.com/github/spec-kit>`.
- **Resumo:** Documentação e repositório oficial do *GitHub Spec Kit*, ferramenta de código aberto criada para operacionalizar o *Specification-Driven Development* (SDD) junto a agentes de IA por meio dos estágios estruturados `constitution`, `specify`, `clarify`, `plan`, `tasks`, `analyze` e `implement`.
- **Objetivo no TCC:** Constituir a referência técnica central do objeto metodológico avaliado no TCC, definindo a terminologia oficial de *Specification-Driven Development*, o contraste com o *vibe coding* e o ciclo operacional aplicado empiricamente nas sete especificações do `fabrica-backend`.
- **Onde é citada:** Capítulo 1 (introdução e nota terminológica), Seções 2.1, 2.2, 2.3 (texto, Figura 1 e Quadro 3) e Seção 4.3 (*Contribuições*).

---

### 1.9 KLEPPMANN (2017) — `kleppmann2017ddia`
- **Referência:** KLEPPMANN, M. **Designing data-intensive applications**: the big ideas behind reliable, scalable, and maintainable systems. Sebastopol: O'Reilly Media, 2017.
- **Resumo:** Obra de referência sobre arquitetura de dados e sistemas distribuídos, analisando profundamente replicação, particionamento, transações, consistência eventual, fluxos de eventos (*event logs*), visões materializadas e problemas de escrita dupla (*dual-write*).
- **Objetivo no TCC:** Fundamentar o uso de logs de eventos para manter projeções locais de leitura otimizadas (CQRS/*snapshots*) e explicar o risco de inconsistência por *dual-write* resolvido pelo padrão *Transactional Outbox*.
- **Onde é citada:** Seção 2.4.3 (*Comunicação Assíncrona, CQRS, Saga e Transactional Outbox*).

---

### 1.10 MAJORS, FONG-JONES e MIRANDA (2022) — `majors2022observability`
- **Referência:** MAJORS, C.; FONG-JONES, L.; MIRANDA, G. **Observability engineering**: achieving production excellence. Sebastopol: O'Reilly Media, 2022.
- **Resumo:** Livro dedicado à engenharia de observabilidade em arquiteturas modernas distribuídas, diferenciando monitoramento reativo tradicional da observabilidade baseada em telemetria correlacionada de alta cardinalidade (*traces*, métricas e logs estruturados).
- **Objetivo no TCC:** Embasar conceitualmente a arquitetura de observabilidade implementada na Especificação `005`, justificando a correlação de sinais pelo identificador único de rastreamento (`trace_id`) através de chamadas HTTP e mensageria Kafka.
- **Onde é citada:** Seção 2.4.4 (*Observabilidade Distribuída*).

---

### 1.11 MEYER (1992) — `meyer1992dbc`
- **Referência:** MEYER, B. Applying “design by contract”. **Computer**, Los Alamitos, v. 25, n. 10, p. 40–51, out. 1992.
- **Resumo:** Artigo clássico da IEEE *Computer* que formaliza o paradigma *Design by Contract* (DbC), estabelecendo que componentes de software devem se comunicar sob contratos explícitos e verificáveis compostos por pré-condições, pós-condições e invariantes.
- **Objetivo no TCC:** Demonstrar as raízes históricas do SDD na Engenharia de Software, fundamentando a exigência de contratos formais prévios (OpenAPI e JSON Schema) e invariantes de domínio antes da implementação.
- **Onde é citada:** Seções 2.1 (*Origens e Evolução Conceitual do SDD*) e 2.2 (*Princípios Fundamentais do SDD*).

---

### 1.12 NEWMAN (2015) — `newman2015microsservicos`
- **Referência:** NEWMAN, S. **Criando microsserviços**: projetando sistemas com componentes menores e mais especializados. São Paulo: Novatec, 2015.
- **Resumo:** Guia arquitetural sobre concepção, modelagem, integração, implantação independente, segurança e operação de sistemas baseados em microsserviços orientados a limites de negócio.
- **Objetivo no TCC:** Fundamentar as características essenciais do estilo arquitetural de microsserviços adotado no projeto: autonomia de implantação, baixo acoplamento, coesão por domínio e segregação de bancos de dados.
- **Onde é citada:** Seção 2.4.2 (*Domain-Driven Design e Arquitetura de Microsserviços*).

---

### 1.13 NOTTINGHAM, WILDE e DALAL (2023) — `nottingham2023rfc9457`
- **Referência:** NOTTINGHAM, M.; WILDE, E.; DALAL, S. **RFC 9457**: problem details for HTTP APIs (obsoletes RFC 7807). Internet Engineering Task Force (IETF), 2023.
- **Resumo:** Especificação padrão da IETF que define o formato JSON padronizado (`application/problem+json`) para transporte legível por máquina de detalhes de erros em APIs HTTP (`type`, `title`, `status`, `detail`, `instance`).
- **Objetivo no TCC:** Fundamentar a padronização contratual das respostas de erro HTTP em todos os microsserviços e no `api-gateway` (centralizada na biblioteca `fabrica-platform-common`), substituindo mensagens de erro em texto puro da linha de base pré-SDD.
- **Onde é citada:** Seções 1.3 (*Proposta de Solução e Stack Arquitetural*) e 2.1 (*Origens e Evolução Conceitual do SDD*).

---

### 1.14 NYGARD (2018) — `nygard2018release`
- **Referência:** NYGARD, M. T. **Release it!**: design and deploy production-ready software. 2. ed. Raleigh: Pragmatic Bookshelf, 2018.
- **Resumo:** Obra voltada à engenharia de resiliência e prontidão para produção em sistemas distribuídos, abordando padrões de estabilidade como *Timeouts*, *Retries* com *Backoff*, *Circuit Breakers*, desacoplamento de falhas e tratamento de mensagens inválidas (*Dead Letter Queues/Topics*).
- **Objetivo no TCC:** Fundamentar os mecanismos de resiliência aplicados nas integrações externas e na mensageria (políticas de retentativa controlada, idempotência no consumidor, isolamento transacional no *polling* e encaminhamento para `.DLT`).
- **Onde é citada:** Seção 2.4.3 (*Comunicação Assíncrona, CQRS, Saga e Transactional Outbox*).

---

### 1.15 OPENAPI INITIATIVE (2021) — `openapi2021spec`
- **Referência:** OPENAPI INITIATIVE. **OpenAPI Specification**: version 3.1.0. 2021. Disponível em: `<https://spec.openapis.org/oas/v3.1.0>`.
- **Resumo:** Especificação aberta e independente de linguagem para descrição formal de APIs HTTP/REST, totalmente compatível na versão 3.1.0 com o padrão JSON Schema moderno.
- **Objetivo no TCC:** Fundamentar a abordagem *Contract-First* exigida pelo Princípio I da *Constitution* SDD, garantindo contratos REST versionados (`/api/v1/...`) estabilizados antes da codificação e prontos para o acoplamento futuro do *frontend*.
- **Onde é citada:** Seções 1.3 (*Proposta de Solução e Stack Arquitetural*) e 2.1 (*Origens e Evolução Conceitual do SDD*).

---

### 1.16 OPENTELEMETRY (2024) — `opentelemetry2024spec`
- **Referência:** OPENTELEMETRY. **OpenTelemetry Specification**: traces, metrics, logs and OTLP protocol. Cloud Native Computing Foundation (CNCF), 2024.
- **Resumo:** Especificação oficial do projeto *OpenTelemetry* da CNCF que padroniza de forma neutra de fornecedor (*vendor-neutral*) APIs, SDKs, convenções semânticas, propagação de contexto W3C (`traceparent`) e o protocolo de exportação de telemetria OTLP.
- **Objetivo no TCC:** Fundamentar a instrumentação unificada de *traces*, métricas e logs restritos a `ERROR`/`CRITICAL` nos serviços Spring Boot e sua exportação via OTLP para o coletor e a pilha Grafana LGTM.
- **Onde é citada:** Seção 2.4.4 (*Observabilidade Distribuída*).

---

### 1.17 RICHARDS e FORD (2020) — `richards2020fundamentals`
- **Referência:** RICHARDS, M.; FORD, N. **Fundamentals of software architecture**: an engineering approach. Sebastopol: O'Reilly Media, 2020.
- **Resumo:** Tratado abrangente de Arquitetura de Software sob perspectiva de engenharia, cobrindo análise de *trade-offs*, características arquiteturais (*-ilities*), estilos distribuídos (microsserviços e arquitetura orientada a eventos), governança arquitetural e documentação via *Architectural Decision Records* (ADRs).
- **Objetivo no TCC:** Sustentar a necessidade de governança arquitetural explícita para evitar acoplamento e retrabalho, fundamentar o estilo distribuído adotado e embasar o registro formal das decisões técnicas nos sete ADRs (`ADR-001` a `ADR-007`).
- **Onde é citada:** Capítulo 1 (introdução) e Seções 2.2 (*Princípios Fundamentais do SDD*), 2.3 (Quadro 3) e 2.4.2 (*DDD e Arquitetura de Microsserviços*).

---

### 1.18 RICHARDSON (2018) — `richardson2018microservices`
- **Referência:** RICHARDSON, C. **Microservices patterns**: with examples in Java. Shelter Island: Manning Publications, 2018.
- **Resumo:** Catálogo prático de padrões arquiteturais para microsserviços no ecossistema Java/Spring, detalhando *Database-per-Service*, *API Gateway*, *Command Query Responsibility Segregation* (CQRS), coordenação de transações distribuídas via *Saga* e publicação confiável via *Transactional Outbox*.
- **Objetivo no TCC:** Servir como referência direta de engenharia para os principais padrões implementados no `fabrica-backend`: o `api-gateway`, os cinco bancos PostgreSQL isolados, as projeções CQRS no agendamento, a *Saga* coreografada/orquestrada de calibração e a tabela `outbox_events`.
- **Onde é citada:** Seções 2.4.2 (*DDD e Arquitetura de Microsserviços*) e 2.4.3 (*Comunicação Assíncrona, CQRS, Saga e Transactional Outbox*).

---

### 1.19 SOMMERVILLE (2019) — `sommerville2019engenharia`
- **Referência:** SOMMERVILLE, I. **Engenharia de software**. 10. ed. São Paulo: Pearson Education do Brasil, 2019.
- **Resumo:** Livro-texto clássico de Engenharia de Software que abrange processos de desenvolvimento, engenharia de requisitos, modelagem de sistemas, arquitetura, verificação e validação, destacando o crescimento exponencial do custo de correção de defeitos de requisitos quando descobertos tardiamente.
- **Objetivo no TCC:** Fundamentar a tese central de Engenharia de Requisitos subjacente ao SDD (*Shift-Left Verification*): identificar e sanar as 46 ambiguidades antes da codificação reduz drasticamente o retrabalho arquitetural e de implementação.
- **Onde é citada:** Capítulo 1 (introdução), Seções 2.1, 2.2, 2.3 (Quadro 3) e Seção 4.2 (*Resposta à Questão de Pesquisa*).

---

### 1.20 SPRING (2024) — `spring2024boot`
- **Referência:** SPRING. **Spring Boot and Spring Cloud Gateway Reference Documentation**. 2024. Disponível em: `<https://docs.spring.io/spring-boot/docs/3.2.x/reference/html/>`.
- **Resumo:** Documentação oficial de referência do ecossistema Spring Boot 3.2.x e Spring Cloud Gateway, cobrindo configuração produtiva, segurança stateless, suporte nativo a `ProblemDetail` (RFC 9457), cliente HTTP síncrono moderno (`RestClient`) e roteamento reativo WebFlux/Netty.
- **Objetivo no TCC:** Embasar tecnicamente as escolhas de implementação dos serviços Java 21 / Spring Boot 3.2 — em especial o uso do `RestClient` nativo na Camada Anticorrupção do `integration-service` e dos recursos da plataforma.
- **Onde é citada:** Seção 3.3.1 (*Síntese das Sete Especificações Executadas* — `Spec 004`).

---

### 1.21 VERNON (2016) — `vernon2016implementando`
- **Referência:** VERNON, V. **Implementando Domain-Driven Design**. Rio de Janeiro: Alta Books, 2016.
- **Resumo:** Obra prática sobre a tradução dos conceitos de *Domain-Driven Design* em arquiteturas reais orientadas a eventos e serviços, detalhando integração entre *Bounded Contexts*, eventos de domínio, consistência eventual, CQRS e Camadas Anticorrupção.
- **Objetivo no TCC:** Complementar Evans (2016) na modelagem prática dos contextos delimitados, agregados metrológicos, publicação de eventos de domínio e desacoplamento entre os microsserviços do `fabrica-backend`.
- **Onde é citada:** Seções 1.3 (*Proposta de Solução e Stack Arquitetural*) e 2.4.2 (*DDD e Arquitetura de Microsserviços*).

---

### 1.22 WIERINGA (2014) — `wieringa2014dsm`
- **Referência:** WIERINGA, R. J. **Design science methodology for information systems and software engineering**. Berlin: Springer, 2014.
- **Resumo:** Obra metodológica específica para Engenharia de Software e Sistemas de Informação que formaliza o ciclo de engenharia e o ciclo empírico da *Design Science*, distinguindo problemas práticos de projeto (*design problems*) e questões de conhecimento (*knowledge questions*).
- **Objetivo no TCC:** Reforçar especificamente no domínio de Engenharia de Software o rigor do protocolo de *Design Science Research*, conectando a construção do artefato (`fabrica-backend`) à questão empírica de investigação sobre o SDD.
- **Onde é citada:** Seção 2.4.5 (*Enquadramento Metodológico Científico do Estudo*).

---

### 1.23 YIN (2015) — `yin2015estudo`
- **Referência:** YIN, R. K. **Estudo de caso**: planejamento e métodos. 5. ed. Porto Alegre: Bookman, 2015.
- **Resumo:** Principal referência metodológica sobre pesquisa empírica baseada em Estudo de Caso, detalhando o desenho de estudos de caso únicos e múltiplos, triangulação de múltiplas fontes de evidência, estabelecimento de linha de base e análise de ameaças à validade externa.
- **Objetivo no TCC:** Fundamentar a condução do estudo de caso empírico comparativo (linha de base pré-SpecKit vs. ciclo SDD sobre o mesmo repositório), a triangulação de evidências (Diário de Bordo, ADRs, métricas e testes) e a discussão transparente das limitações de generalização estatística de um estudo de caso único.
- **Onde é citada:** Seções 1.2.3 (*Justificativa*), 2.4.5 (*Enquadramento Metodológico*), 3.1 (*Diagnóstico da Linha de Base Pré-SpecKit*) e 4.2 (*Resposta à Questão de Pesquisa*).

---

## 2. Normas Auxiliares Presentes em `referencias.bib` (Não Citadas no Corpo Textual)

Além das 23 obras acima listadas na bibliografia impressa, o arquivo `referencias.bib` mantém duas entradas normativas de apoio à editoração acadêmica em `abnTeX2`:

1. **ABNT NBR 14724 (2011) — `abnt2011nbr14724`:** *Informação e documentação – trabalhos acadêmicos – apresentação*. Define a estrutura de elementos pré-textuais, textuais e pós-textuais, margens (`3cm`/`2cm`) e espaçamento (`1,5`) configurados em `main.tex`.
2. **ABNT NBR 10520 (2023) — `abnt2023nbr10520`:** *Informação e documentação – citações em documentos – apresentação*. Define as regras atuais de citação autor-data — como `(Sobrenome, Ano)` em letras minúsculas dentro de parênteses para autores pessoais — parametrizadas no preâmbulo do `main.tex`.
