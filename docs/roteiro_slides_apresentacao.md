# Roteiro de Slides para a Apresentação do TCC

**Total:** 14 slides · **Tempo total:** cerca de 15 minutos

| Bloco | Tempo | Slides |
|---|---|---|
| Capa | — | 1 |
| Solução (dor, o que resolve, motivação) | 3 min | 2 a 3 |
| SDD e Aplicação | 5 min | 4 a 9 |
| Demonstração — *Hands-on* (workflow CORE) | 5 min | 10 a 11 |
| Custos, Resultados, Conclusão e Projeto Futuro | 2 min | 12 a 13 |
| Agradecimentos | — | 14 |

> **Como usar:** cada slide tem três campos. **#Page** é o número e o título do slide, **#Texto** é o que vai escrito no slide e **#Imagem** descreve o visual (quando existir). As figuras citadas como "Figura X do TCC" já existem no `main.pdf` e podem ser exportadas direto de lá.

---

## CAPA

### Slide 1
**#Page**
1 — Capa

**#Texto**
- FACULDADE SENAI FATESG
- CURSO SUPERIOR DE BACHARELADO EM ENGENHARIA DE SOFTWARE
- **DESENVOLVIMENTO DE APLICAÇÃO PARA GESTÃO DE CERTIFICADOS DE CALIBRAÇÃO: AVALIAÇÃO DO USO DE SPECIFICATION-DRIVEN DEVELOPMENT (SDD) EM SOLUÇÕES INDUSTRIAIS**
- Subtítulo de apoio: *Backend distribuído com microsserviços, Apache Kafka e desenvolvimento guiado por especificação com IA*
- **Integrantes:**
  - Daniel Douglas Melo Gomes Neto
  - José Carlos Vaz Felipe
  - Lucas Alves dos Reis
  - Pedro Henrique Pereira Medeiros Spíndola
- **Orientador:** Prof. Ramyres Aquino
- Projeto integrado da disciplina de Fábrica de Software
- Goiânia-GO · 2026

**#Imagem**
Fundo limpo em tons de azul-escuro e branco. No canto superior, o logotipo da Faculdade SENAI Fatesg. Ao lado do título, um ícone discreto de um manômetro/termômetro industrial ligado por linhas finas a um ícone de documento (especificação), simbolizando "metrologia + especificação". Rodapé com uma faixa fina contendo pequenos ícones das tecnologias principais (Java, Spring, Kafka, PostgreSQL, Docker).

---

## BLOCO 1 — SOLUÇÃO (3 min · 2 slides)

### Slide 2
**#Page**
2 — A Dor: Calibração Controlada na Planilha

**#Texto**
- **Contexto:** em indústrias de alimentos, bebidas e fármacos, todo instrumento que mede temperatura, pressão, vazão, massa ou condutividade precisa ser **calibrado periodicamente** (exigência da ISO 9001, item 7.1.5, e da ISO/IEC 17025)
- **Como é hoje:** controle 100% manual na planilha **AN-NR-MAN-1001 v07 — Registro de Calibração**

| 1.223 instrumentos ativos | 561 semestrais (180 dias) | 662 anuais (365 dias) |
|---|---|---|
| **32 colunas** por registro | **8 áreas** fabris | **2 terceirizadas** (Suporty e Toledo) |

- **Cada linha guarda:** TAG, faixa nominal e de uso, criticidade (PCC / PPRO / Norma), datas de última e próxima calibração, nº do certificado atual e anterior, erro máximo encontrado × aceitável, responsável e código SAP
- **Os 3 problemas principais:**
  - **Esforço repetitivo:** conferir vencimentos, abrir chamado no portal da terceirizada, cobrar o certificado e digitar o resultado na mão
  - **Risco de erro humano:** uma data ou número de certificado digitado errado quebra a rastreabilidade exigida em auditoria
  - **Sem aviso automático:** o sistema da terceirizada **não tem *webhook*** — alguém precisa entrar e consultar se o PDF já saiu
- **Consequência:** instrumento vencido em ponto crítico (PCC/PPRO) = **não conformidade em auditoria**, risco de interdição de linha e de segurança do produto

**#Imagem**
Recorte (print desfocado ou ilustrativo) de uma planilha Excel cheia de linhas e colunas, com algumas células de data destacadas em vermelho ("VENCIDO") e outras em amarelo ("PRÓXIMO"). Ao lado, três ícones empilhados representando os problemas: relógio com seta circular (repetitivo), teclado com um X (erro humano) e sino riscado (sem aviso). No canto, um selo "Auditoria ISO" com um X vermelho.

---

### Slide 3
**#Page**
3 — O Que Resolvemos e Por Que (Motivação)

**#Texto**
- **A solução:** uma plataforma *backend* que automatiza **o ciclo completo da calibração**, do cadastro do instrumento até a validação do certificado
- **O que ela faz, passo a passo:**
  1. **Importa** a planilha AN-NR-MAN-1001 (`.xlsx` / `.csv`) direto para o banco
  2. **Monitora** os prazos todo dia, com antecedência de aviso configurável por filial
  3. **Agenda** a calibração na terceirizada automaticamente (ou envia para aprovação manual)
  4. **Coleta** o certificado PDF por *polling*, sem ninguém precisar entrar no portal
  5. **Valida** tecnicamente: **APROVADO** avança a data · **REPROVADO** abre agendamento corretivo
  6. **Avisa** a equipe por e-mail e *webhook*, com histórico auditável
- **Dupla motivação:**
  - **Industrial:** tirar o processo da planilha, reduzir esforço e garantir trilha auditável para ISO 9001 / 17025
  - **Acadêmica:** a IA acelera o código, mas sem método gera ambiguidade e retrabalho. Queremos **medir na prática** se o SDD resolve isso
- **Pergunta de pesquisa:**
  *"Em que medida a adoção sistemática do SDD reduz ambiguidades e retrabalho arquitetural no desenvolvimento de um backend distribuído para automação de calibrações industriais?"*
- **Escopo desta etapa:** *backend* completo · o *frontend* vem na próxima fase consumindo os mesmos contratos

**#Imagem**
Diagrama "Antes × Depois" em duas colunas. À esquerda ("Antes"): um boneco cercado de planilhas, telefone e post-its, com um ponto de interrogação. À direita ("Depois"): uma linha de 6 ícones conectados por setas, numerados de 1 a 6 — planilha com seta para dentro (importação), relógio (monitor), calendário (agendamento), nuvem com setas circulares (coleta), PDF com check (validação) e envelope (alerta). Abaixo da coluna da direita, uma etiqueta "Pergunta de pesquisa: o SDD funciona?".

---

## BLOCO 2 — SDD E APLICAÇÃO (5 min · 6 slides)

### Slide 4
**#Page**
4 — O Que é SDD (Specification-Driven Development)

**#Texto**
- **Ideia central:** *a planta vem antes do tijolo*. Nenhum código de produção é escrito antes de a especificação estar **escrita, cruzada e aprovada por humanos**
- **De onde vem:** une 4 décadas de Engenharia de Software — Engenharia de Requisitos (Sommerville), *Design by Contract* (Meyer, 1992), TDD (Beck, 2003) e *Contract-First* (OpenAPI)
- **O problema que ataca — *vibe coding*:** pedir código solto para a IA no chat. A intenção se perde na conversa, os módulos não conversam entre si e o retrabalho aparece tarde
- **Ciclo em 6 etapas (GitHub Spec Kit):**

| Etapa | Pergunta que responde | O que gera |
|---|---|---|
| 1. `constitution` | Quais as leis do projeto? | `constitution.md` |
| 2. `specify` | **O quê** fazer? (sem tecnologia) | `spec.md` + checklist |
| 3. `plan` | **Como** fazer? | `plan.md`, `data-model.md`, contratos OpenAPI / JSON Schema |
| 4. `tasks` | Em que ordem? | `tasks.md` (T001, T002…) com TDD |
| 5. `analyze` | Tem contradição ou buraco? | Relatório: 100% de cobertura, 0 problema crítico |
| 6. `implement` | O código passa nos testes? | Código + testes (*Red–Green–Refactor*) |

- **Diferença-chave:** os erros são descobertos **no texto, antes do código** — onde corrigir custa minutos, não semanas

**#Imagem**
Usar a **Figura 1 do TCC** ("Ciclo de vida operacional do SDD com portões de governança"): seis caixas em linha (Constitution → Specify → Plan → Tasks → Analyze → Implement), com os artefatos embaixo de cada uma, a faixa laranja de "Portões de Revisão Humana" em cima e a seta de retorno indicando a iteração entre as Specs 001 a 007.

---

### Slide 5
**#Page**
5 — Ferramentas, Modelo de IA e Skills

**#Texto**
- **O trio que operou o SDD:**

| Ferramenta | Papel |
|---|---|
| **GitHub Spec Kit** (`specify-cli 1.4.6.dev0`, instalado via `uv`) | O "trilho": impõe as etapas, templates e scripts de validação |
| **Antigravity CLI** (`--integration agy`) | O agente no terminal: lê o projeto, roda comandos, edita arquivos e executa testes |
| **Modelos Gemini** (LLMs) | O "cérebro": acelera a escrita de specs, contratos, testes e código |

- **Inicialização no repositório existente:**
  `specify init --here --integration agy --script sh --force --non-interactive`
  → criou `.specify/` (templates + constitution) e `.agents/skills/` **sem sobrescrever nenhum código Java**
- **As 9 *skills* instaladas:**
  - `constitution` · `specify` · `clarify` · `plan` · `tasks` · `checklist` · `analyze` · `implement` · `converge`
- **Apoio:** Git + GitHub (*branches* por spec) · GitHub Actions (CI) · Docker Compose · simulador *Metrika* · Mailpit
- **Regra de ouro — *Human-in-the-Loop*:** a IA propõe, a equipe **revisa e aprova** cada mudança de etapa. A autoria intelectual e as decisões continuam humanas

**#Imagem**
Fluxo horizontal com três blocos ligados por setas: **Equipe (ícone de pessoas)** → **Antigravity CLI + Gemini (ícone de terminal com uma faísca de IA)** → **GitHub Spec Kit (ícone de trilho/checklist)**. Abaixo do bloco do Spec Kit, nove pequenas "pílulas" coloridas com os nomes das skills. Uma seta de retorno da IA para a equipe com o rótulo "revisão humana obrigatória". No rodapé, uma linha de terminal estilizada com o comando `specify init --here --integration agy`.

---

### Slide 6
**#Page**
6 — Estratégia: Governança em Projeto *Brownfield*

**#Texto**
- **Ponto de partida:** o repositório **já tinha código** (*brownfield*) feito do jeito tradicional. Diagnóstico encontrou **5 fragilidades**:
  1. *Build* quebrado: `pom.xml` raiz em Spring Boot **4.1.0** × módulos em **3.2.0** (e nome com erro de grafia)
  2. Suposição falsa: esperava-se receber certificados por ***webhook***, que a terceirizada **não tem**
  3. Segurança fraca: sem filtro JWT, sem separar *access/refresh*, senha inicial `"admin"`
  4. Modelo incompleto: `area` como texto solto, sem entidade Departamento; instrumentos manuais "invisíveis"
  5. Sem contratos e trabalho largado em **WIP** na *branch* `feature/scheduling-service`
- **Estratégia adotada:**
  - **Congelar o "antes"** no commit `9f3aba5` como **linha de base** para comparação científica (ADR-001)
  - Criar a *branch* `sdd/speckit-setup` e adaptar o Spec Kit (pensado para monólito) para **1 Constitution global + 7 especificações** numeradas por contexto
- **Constitution — 7 princípios inegociáveis:**
  - P1 Contratos antes do código · P2 Contextos isolados e **um banco por serviço** · P3 Kafka com CQRS, Saga, Outbox e DLT · P4 **TDD obrigatório** · P5 Segurança, multi-filial e erros RFC 9457 · P6 Camada Anticorrupção nas integrações · P7 Rastreabilidade científica
- **Evolução controlada:** emenda formal **v1.0.0 → v1.1.0** (ADR-007) para incluir Gateway e Notificações

**#Imagem**
Linha do tempo horizontal: à esquerda, um bloco cinza "Pré-SpecKit (commit 9f3aba5)" com cinco pequenos ícones de alerta numerados. Uma seta leva a um bloco azul "Constitution v1.0.0 — 7 princípios", seguido de sete pequenos blocos "Spec 001 … Spec 007" e, no fim, um selo dourado "Constitution v1.1.0". Acima da linha, um ícone de livro de leis (Constitution).

---

### Slide 7
**#Page**
7 — Arquitetura Resultante

**#Texto**
- **Estilo:** microsserviços orientados a eventos, modelados com **DDD** (contextos delimitados), num *monorepo* Maven com **7 módulos** Java 21 / Spring Boot 3.2

| Módulo (porta) | Banco | Responsabilidade |
|---|---|---|
| **api-gateway** (:8080) | — (*stateless*) | Portaria única: JWT, *rate limit* (429), CORS, *fallback* (503), `X-Correlation-Id` |
| **iam-service** (:8081) | `iam_db` | Login JWT (*access/refresh*), RBAC (ADMINISTRADOR / INSTRUMENTADOR), multi-filial |
| **equipment-service** (:8082) | `equipment_db` | Filiais, departamentos, terceirizadas, instrumentos e **importação `.xlsx`/`.csv`** |
| **scheduling-service** (:8083) | `scheduling_db` | Painel de vencimentos, monitor de prazos, **Saga** e validação de certificados |
| **integration-service** (:8084) | `integration_db` | **Camada Anticorrupção** com o *Metrika*: agendar, cancelar, *polling*, proxy PDF |
| **notification-service** (:8085) | `notification_db` | Alertas por e-mail (SMTP) e *webhook*, com reenvio |
| **fabrica-platform-common** | — | Biblioteca técnica: paginação, JWT, erros RFC 9457, mascaramento de segredos |

- **Comunicação:** **Apache Kafka 3.7 (KRaft)** entre os serviços · **5 bancos PostgreSQL 16 isolados** · migrações com Flyway
- **Observabilidade:** OpenTelemetry → Tempo (*traces*), Prometheus (métricas) e Loki (logs) no Grafana

**#Imagem**
Usar a **Figura 2 do TCC** ("Arquitetura distribuída resultante do ecossistema backend"): no topo, "Clientes / Futuro Frontend"; abaixo, a faixa azul do api-gateway; depois, os 5 microsserviços lado a lado, cada um com seu cilindro de banco; a faixa roxa do Apache Kafka; a biblioteca comum; e, na base, os sistemas externos (Metrika, Mailpit, OpenTelemetry + Grafana).

---

### Slide 8
**#Page**
8 — Decisões Arquiteturais (7 ADRs)

**#Texto**
- Toda decisão de alto impacto virou um **ADR** — registro curto do problema, das opções e do **porquê** da escolha

| ADR | Decisão | Por quê / Impacto |
|---|---|---|
| **001** | Adotar o Spec Kit a partir da `main` | Preserva a linha de base (`9f3aba5`) e unifica a governança |
| **002** | Microsserviços + Kafka | DDD e um banco por serviço; SAP desacoplado pelo evento `CalibrationConcluded` |
| **003** | Java 21 + Spring Boot 3.2 + PostgreSQL / H2 | Acaba com o conflito 4.1.0 × 3.2.0 |
| **004** | ***Polling* em vez de *webhook*** | Descoberto **antes de programar** que o Metrika não avisa nada |
| **005** | OpenTelemetry + Grafana LGTM | Rastreio ponta a ponta; logs só de `ERROR`, com segredos mascarados |
| **006** | ***Hardening* de produção** | *Transactional Outbox*, `.DLT`, Flyway, ShedLock, SQL sem `N+1`, Docker *non-root*, CI |
| **007** | Gateway + Notificações (Constitution v1.1.0) | Entrada única :8080, alertas SMTP/*webhook*, proxy PDF, cancelamento `DELETE` |

- **Ganho concreto do ADR-006:** painel de vencimentos caiu de **~2.447 consultas** para **4 consultas fixas** por página
- **Regra metrológica (ADR-007):** a próxima calibração **só avança com parecer APROVADO**; REPROVADO abre agendamento corretivo

**#Imagem**
Três "cartões" de destaque lado a lado, estilo ficha, cada um com um ícone: (1) lupa sobre uma nuvem com um sino riscado → "ADR-004 Polling"; (2) escudo com engrenagem e um gráfico caindo de 2.447 para 4 → "ADR-006 Hardening"; (3) portão com envelope → "ADR-007 Gateway + Notificações". A tabela completa fica abaixo, em fonte menor.

---

### Slide 9
**#Page**
9 — Desafios Enfrentados

**#Texto**
- **Na ferramenta (GitHub Spec Kit 1.4.6.dev0 — ainda em desenvolvimento):**
  - **Nome trocado:** `specify check` mostrava "Antigravity", mas `--integration antigravity` dava erro; a chave real era **`agy`** (descoberta inspecionando o pacote)
  - **Pensado para monólito:** os templates assumem `src/` + `frontend/`; foi preciso adaptar para *monorepo* com 7 módulos e Kafka
  - **Sem contagem de *tokens*:** a CLI não registra o consumo por etapa — depende de disciplina manual
  - **Disciplina humana constante** para manter métricas e documentação atualizadas
- **No código — 3 defeitos sutis, todos capturados pelo TDD antes do commit:**
  - **Spec 006:** a guarda temporal `updatedAt = Instant.now()` descartava eventos novos por milissegundos
  - **Spec 007:** um `application.yml` de teste "tampava" o arquivo real e escondia as rotas do Gateway
  - **Spec 007:** falha de DNS/conexão no Reactor Netty precisava ser convertida em **HTTP 503**
- **Lição aprendida:** o SDD **não elimina defeitos**, mas os mantém **pequenos, locais e baratos** — nenhum deles virou retrabalho arquitetural

**#Imagem**
Duas colunas com ícones: à esquerda, uma chave inglesa sobre um terminal ("Ferramenta — 4 fricções"); à direita, três insetos (bugs) dentro de círculos verdes com check ("Código — 3 bugs capturados pelo TDD"). Entre as colunas, um pequeno semáforo vermelho → verde representando o ciclo Red–Green. Na base, a frase "0 retrabalho arquitetural" em destaque.

---

## BLOCO 3 — DEMONSTRAÇÃO / HANDS-ON (5 min · 2 slides)

> **Workflow CORE escolhido:** **o ciclo de vida de uma calibração, do vencimento ao certificado aprovado.** É o fluxo que responde à dor do Slide 2, passa por todos os 5 microsserviços, pelo Kafka, pela terceirizada simulada (Metrika) e termina com prova na observabilidade.

### Slide 10
**#Page**
10 — Demonstração: Do Vencimento ao Certificado Aprovado

**#Texto**
- **Ambiente:** `docker-compose.stack.yml` sobe tudo de uma vez — 5 bancos PostgreSQL, Kafka, simulador *Metrika*, Mailpit e os 7 módulos
- **Roteiro ao vivo (workflow CORE):**

| Passo | Ação | Serviço / Rota | O que a banca vê |
|---|---|---|---|
| 1 | **Login** como ADMINISTRADOR | `iam-service` · `POST /api/v1/auth/login` | JWT *access* + *refresh* |
| 2 | **Importar** a planilha AN-NR-MAN-1001 | `equipment-service` · `POST /api/v1/instrumentos/importacao` | Instrumentos cadastrados (*upsert*, sem duplicar) |
| 3 | **Rodar o monitor** de prazos | `scheduling-service` · `POST /api/v1/monitoramento/executar` | Instrumento em `PROXIMO_VENCIMENTO` no painel |
| 4 | **Agendar** na terceirizada | Outbox → Kafka → `integration-service` → *Metrika* | `BookingSucceeded` (com `Idempotency-Key`) |
| 5 | **Coletar** o certificado | `POST /api/v1/integracoes/sincronizar` (*polling*) | `CertificateCollected` + PDF via proxy |
| 6 | **Validar: APROVADO** | `scheduling-service` · `/api/v1/certificados/**` | Próxima data avança · `CalibrationConcluded` |
| 7 | **Alerta** enviado | `notification-service` | E-mail aparece no **Mailpit** |

- **Tudo passa pelo `api-gateway` na porta 8080** — o mesmo endereço que o futuro *frontend* vai usar
- **Plano B:** vídeo gravado do mesmo fluxo, caso a rede ou o Docker falhem

**#Imagem**
Fluxograma em 7 passos numerados, da esquerda para a direita, com ícones: cadeado (login) → planilha (importação) → relógio (monitor) → calendário (agendamento) → nuvem "Metrika" com setas circulares (polling) → PDF com selo verde "APROVADO" → envelope (Mailpit). Pode ser usada como apoio a **Figura 3 do TCC** (fluxo distribuído da Saga de calibração, incluindo os ramos de cancelamento e REPROVADO).

---

### Slide 11
**#Page**
11 — Demonstração: Provando que Funcionou (Observabilidade)

**#Texto**
- **Pergunta:** como provar que os 7 passos realmente aconteceram em serviços diferentes? → **abrindo a "caixa-preta"** no Grafana
- **Grafana Tempo — rastreamento:**
  - **1 único `trace_id` encadeando 11 *spans*:** HTTP no scheduling-service → Kafka (`scheduling.calibration.commands`) → integration-service → chamada ao Metrika → Kafka (`integration.calibration.events` + DLQ) → compensação na Saga
  - O cabeçalho W3C `traceparent` carrega o mesmo código por HTTP, Kafka e `RestClient`
- **Grafana Loki — logs:**
  - **100% dos logs ingeridos são `ERROR`** (zero `DEBUG`/`INFO`/`WARN`)
  - **Zero senhas ou *tokens* vazados** — mascaramento duplo (na aplicação e no coletor)
- **Prometheus — métricas:**
  - Métricas **RED** (taxa, erros, tempo de resposta) + contadores de negócio `fabrica.*`
- **Bônus do teste ao vivo:** ele mesmo revelou e corrigiu 2 detalhes de versão (flag OTLP do Prometheus v2.55.1 e sufixo `_milliseconds` do Micrometer)
- **Mensagem para a banca:** dá para enxergar **onde, quando e por que** cada passo aconteceu

**#Imagem**
Print da tela do Grafana (Tempo) mostrando a cascata ("waterfall") de 11 spans coloridos de um mesmo trace, com o `trace_id` em destaque no topo. Alternativa: usar a **Figura 4 do TCC** (pipeline 6 serviços + Gateway → OTel Collector → Tempo / Prometheus / Loki → Grafana).

---

## BLOCO 4 — CUSTOS, RESULTADOS, CONCLUSÃO E PROJETO FUTURO (2 min · 2 slides)

### Slide 12
**#Page**
12 — Custos e Resultados

**#Texto**
- **Custos:**
  - **Licenças:** zero — stack 100% *open source* (Java, Spring, PostgreSQL, Kafka, Grafana, Docker, Spec Kit)
  - **Infraestrutura:** tudo local via Docker Compose + simulador da terceirizada (nenhum ambiente pago)
  - **Esforço com IA:** cerca de **30 turnos de interação** em **2 dias** (29 e 30/11) para as 7 especificações
  - **Custo de tempo do SDD:** mais esforço no início (especificar e revisar), compensado por **zero retrabalho** depois
  - **Tokens:** *[PREENCHER com o total do painel/billing, se for apresentado]*
- **Resultados das 7 especificações:**

| 112 requisitos funcionais | 41 casos de borda | 186 tarefas executadas na ordem |
|---|---|---|
| **46 ambiguidades resolvidas antes do código** | **0 retrabalho arquitetural** | **72/72 testes passando** (0 falhas) |

- **Antes × Depois:**

| | Pré-SpecKit | Com SDD |
|---|---|---|
| Módulos | 2 serviços parciais | **7 módulos** |
| Código | — | **20.705 linhas** Java (15.114 produção + 5.591 testes) |
| Contratos | Nenhum | OpenAPI 3.1 + JSON Schema + **61 artefatos** em `specs/` |
| Build | 4.1.0 × 3.2.0 quebrado | `BUILD SUCCESS` em ~2 min |

**#Imagem**
Seis "cards" de números grandes (estilo painel/KPI) em duas linhas de três: 112 · 41 · 186 · 46 · **0** (em verde, destacado) · 72/72 (com check verde). Acima, uma faixa fina com ícones de "open source" e Docker indicando custo de infraestrutura zero. Abaixo, a pequena tabela Antes × Depois.

---

### Slide 13
**#Page**
13 — Conclusão e Projeto Futuro

**#Texto**
- **Resposta à pergunta de pesquisa:** neste caso, o SDD **reduziu as ambiguidades e eliminou o retrabalho arquitetural**
  - **46 ambiguidades** resolvidas antes do código · **186/186 tarefas** na ordem prevista · **0 retrabalho**
  - O ganho veio de **confrontar a spec com a realidade** (planilha e Metrika) — ex.: o *webhook* inexistente (ADR-004)
  - Os defeitos que sobraram foram locais e o TDD pegou antes do commit
- **Objetivos específicos:** **5 atendidos** · **1 parcial** (a avaliação do SDD ficou restrita ao *backend*)
- **Contribuições:**
  - **Prática:** *backend* que cobre do cadastro à validação do certificado, pronto para auditoria
  - **Acadêmica:** registro versionado e reproduzível do SDD em projeto *brownfield* (diário de bordo, 7 ADRs, métricas)
- **Limites (ameaças à validade):** estudo de caso único · contexto acadêmico com IA · terceirizada simulada · sem SAP real
- **Próximos passos:**
  - Construir o ***frontend*** consumindo os contratos OpenAPI já prontos e verificar se o ganho se repete
  - Validar o fluxo com os **instrumentistas** reais
  - Ampliar a fundamentação sobre SDD com modelos de linguagem

**#Imagem**
Ilustração de uma ponte em construção: o lado esquerdo já concluído com o rótulo "Backend (pronto)" e o lado direito em andaimes com o rótulo "Frontend (próxima etapa)". Embaixo da ponte, um pequeno selo verde "SDD: 0 retrabalho". No canto, um placar simples "Objetivos: 5 ✔ · 1 ◐".

---

## AGRADECIMENTOS

### Slide 14
**#Page**
14 — Agradecimentos

**#Texto**
- **Obrigado!**
- Ao orientador **Prof. Ramyres Aquino**, pela orientação e pelas revisões ao longo do projeto
- À **Faculdade SENAI Fatesg** e ao curso de **Engenharia de Software**
- À disciplina de **Fábrica de Software**, que deu origem ao projeto integrado
- Às nossas famílias e a todos que apoiaram o trabalho
- **Perguntas?**
- Daniel Douglas Melo Gomes Neto · José Carlos Vaz Felipe · Lucas Alves dos Reis · Pedro Henrique Pereira Medeiros Spíndola

**#Imagem**
Fundo igual ao da capa (azul-escuro e branco), com o logotipo da Faculdade SENAI Fatesg centralizado e, abaixo, a palavra "Obrigado!" em destaque. Opcional: um QR Code no canto inferior direito apontando para o repositório do projeto.
