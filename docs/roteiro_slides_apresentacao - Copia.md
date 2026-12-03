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
- Daniel Douglas Melo Gomes Neto · José Carlos Vaz Felipe · Lucas Alves dos Reis · Pedro Henrique Pereira Medeiros Spíndola
- Orientador: Prof. Ramyres Aquino
- Goiânia-GO · 2026

**#Imagem**
Fundo limpo em tons de azul-escuro e branco. No canto superior, o logotipo da Faculdade SENAI Fatesg. Ao lado do título, um ícone discreto de um manômetro/termômetro industrial ligado por linhas finas a um ícone de documento (especificação), simbolizando "metrologia + especificação".

---

## BLOCO 1 — SOLUÇÃO (3 min · 2 slides)

### Slide 2
**#Page**
2 — A Dor: Calibração Controlada na Planilha

**#Texto**
- Hoje, **1.223 instrumentos** industriais são controlados manualmente na planilha **AN-NR-MAN-1001**
  - 561 semestrais + 662 anuais · 32 colunas · 8 áreas · 2 terceirizadas
- Os problemas:
  - **Esforço repetitivo:** conferir vencimentos, abrir chamado na terceirizada, cobrar e digitar o certificado
  - **Risco humano:** erro de data ou de número de certificado quebra a rastreabilidade
  - **Sem alerta:** a terceirizada não avisa quando o certificado sai (sem *webhook*)
- **Consequência:** instrumento vencido em ponto crítico (PCC/PPRO) = **não conformidade em auditoria ISO 9001 / ISO/IEC 17025**

**#Imagem**
Recorte (print desfocado ou ilustrativo) de uma planilha Excel cheia de linhas e colunas, com algumas células de data destacadas em vermelho ("VENCIDO"). Ao lado, um ícone de alerta amarelo e um pequeno selo "Auditoria ISO" com um X vermelho.

---

### Slide 3
**#Page**
3 — O Que Resolvemos e Por Que (Motivação)

**#Texto**
- **Solução:** uma plataforma *backend* que automatiza todo o ciclo da calibração
  - Monitora vencimentos → agenda na terceirizada → coleta o certificado → valida (APROVADO/REPROVADO) → avisa por e-mail/*webhook*
- **Dupla motivação:**
  - **Industrial:** tirar o processo da planilha e garantir trilha auditável
  - **Acadêmica:** avaliar na prática se o **SDD** reduz ambiguidades e retrabalho quando se desenvolve com IA
- **Pergunta de pesquisa:**
  *"Em que medida o SDD reduz ambiguidades e retrabalho arquitetural num backend distribuído?"*

**#Imagem**
Diagrama simples "Antes × Depois" em duas colunas. À esquerda ("Antes"): um boneco cercado de planilhas, telefone e post-its. À direita ("Depois"): uma linha de 5 ícones conectados por setas — relógio (monitor), calendário (agendamento), nuvem (terceirizada), PDF com check (certificado validado) e envelope (alerta).

---

## BLOCO 2 — SDD E APLICAÇÃO (5 min · 6 slides)

### Slide 4
**#Page**
4 — O Que é SDD (Specification-Driven Development)

**#Texto**
- **Ideia central:** a planta vem antes do tijolo. Nenhum código antes de a especificação ser escrita, cruzada e **aprovada por humanos**
- **Contra o *vibe coding*:** pedir código solto para a IA é rápido no dia 1, mas gera retrabalho em sistemas distribuídos
- **Ciclo em 6 etapas:**
  1. `constitution` → leis do projeto
  2. `specify` → **o quê** (sem tecnologia)
  3. `plan` → **como** + contratos (OpenAPI / JSON Schema)
  4. `tasks` → tarefas numeradas com TDD
  5. `analyze` → auditoria cruzada (100% de cobertura)
  6. `implement` → código guiado por testes (*Red–Green–Refactor*)

**#Imagem**
Usar a **Figura 1 do TCC** ("Ciclo de vida operacional do SDD com portões de governança"): seis caixas em linha (Constitution → Specify → Plan → Tasks → Analyze → Implement), com os artefatos embaixo de cada uma, a faixa laranja de "Portões de Revisão Humana" em cima e a seta de retorno indicando a iteração entre as Specs 001 a 007.

---

### Slide 5
**#Page**
5 — Ferramentas, Modelo de IA e Skills

**#Texto**
- **GitHub Spec Kit** (`specify-cli 1.4.6`) → o trilho que impõe as etapas do SDD
- **Antigravity CLI** (`--integration agy`) → agente no terminal que executa as etapas
- **Modelos Gemini** → aceleram a escrita de specs, contratos, testes e código
- **9 *skills* instaladas:** `constitution`, `specify`, `clarify`, `plan`, `tasks`, `checklist`, `analyze`, `implement`, `converge`
- **Regra de ouro:** *Human-in-the-Loop*. A IA propõe, a equipe revisa e aprova cada etapa

**#Imagem**
Fluxo horizontal com três blocos ligados por setas: **Equipe (ícone de pessoas)** → **Antigravity CLI + Gemini (ícone de terminal com uma faísca de IA)** → **GitHub Spec Kit (ícone de trilho/checklist)**. Abaixo do bloco do Spec Kit, nove pequenas "pílulas" coloridas com os nomes das skills. Uma seta de retorno da IA para a equipe com o rótulo "revisão humana".

---

### Slide 6
**#Page**
6 — Estratégia: Governança em Projeto *Brownfield*

**#Texto**
- O repositório **já tinha código** (*brownfield*), com problemas:
  - Spring Boot 4.1.0 × 3.2.0 misturados · sem contratos · erros em texto puro · suposição de *webhook* inexistente · trabalho largado em WIP
- **Estratégia adotada:**
  - Congelar o "antes" (commit `9f3aba5`) como **linha de base** científica
  - **1 Constitution global + 7 especificações** numeradas por contexto
- **Constitution: 7 princípios inegociáveis** (contratos antes do código, banco por serviço, Kafka com Outbox/DLT, TDD obrigatório, segurança + RFC 9457, Camada Anticorrupção, rastreabilidade)
- Evoluída de forma controlada: **v1.0.0 → v1.1.0**

**#Imagem**
Linha do tempo horizontal: à esquerda, um bloco cinza "Pré-SpecKit (commit 9f3aba5)" com ícones de alerta. Uma seta leva a um bloco azul "Constitution v1.0.0", seguido de sete pequenos blocos "Spec 001 … Spec 007" e, no fim, um selo "Constitution v1.1.0". Acima da linha, um ícone de livro de leis (Constitution).

---

### Slide 7
**#Page**
7 — Arquitetura Resultante

**#Texto**
- **7 módulos** Java 21 / Spring Boot 3.2 num *monorepo* Maven
- **api-gateway (:8080)** → portaria única: JWT, *rate limit*, CORS
- **5 microsserviços**, cada um com **seu próprio banco PostgreSQL**:
  - `iam` (login/RBAC) · `equipment` (cadastros + importação da planilha) · `scheduling` (prazos + Saga) · `integration` (Metrika) · `notification` (e-mail/*webhook*)
- **Apache Kafka (KRaft)** conectando tudo por eventos
- **Observabilidade:** OpenTelemetry + Grafana (Tempo, Prometheus, Loki)

**#Imagem**
Usar a **Figura 2 do TCC** ("Arquitetura distribuída resultante do ecossistema backend"): no topo, "Clientes / Futuro Frontend"; abaixo, a faixa azul do api-gateway; depois, os 5 microsserviços lado a lado, cada um com seu cilindro de banco; a faixa roxa do Apache Kafka; a biblioteca comum; e, na base, os sistemas externos (Metrika, Mailpit, OpenTelemetry + Grafana).

---

### Slide 8
**#Page**
8 — Decisões Arquiteturais (7 ADRs)

**#Texto**
- Toda decisão importante virou um **ADR** (registro do "por quê"). Destaques:
  - **ADR-004 — *Polling* em vez de *webhook*:** descobrimos **antes de programar** que a terceirizada não avisa nada; o sistema passa a perguntar periodicamente
  - **ADR-006 — *Hardening*:** *Transactional Outbox* (zero perda de eventos), `.DLT`, Flyway, ShedLock e SQL sem `N+1` (de ~2.447 para **4 consultas** por página)
  - **ADR-007 — Gateway + Notificações:** entrada única na porta 8080 e alertas por SMTP/*webhook*
- **Regra metrológica:** a próxima calibração só avança com parecer **APROVADO**

**#Imagem**
Três "cartões" lado a lado, estilo ficha, cada um com um ícone: (1) lupa sobre uma nuvem com um sino riscado → "ADR-004 Polling"; (2) escudo com engrenagem → "ADR-006 Hardening"; (3) portão com envelope → "ADR-007 Gateway + Notificações". Embaixo, uma faixa estreita com os números "ADR-001 … ADR-007".

---

### Slide 9
**#Page**
9 — Desafios Enfrentados

**#Texto**
- **Na ferramenta (Spec Kit 1.4.6.dev0):**
  - Nome exibido "Antigravity", mas a CLI só aceitava `agy`
  - Templates pensados para monólito; adaptamos para *monorepo* com 7 módulos
  - Não registra automaticamente o consumo de *tokens*
- **No código (capturados pelo TDD antes do commit):**
  - Guarda temporal `updatedAt` descartando eventos novos
  - Arquivo de teste "tampando" a configuração real do Gateway
  - Falha de rede no Netty precisando virar `HTTP 503`
- **Lição:** o SDD não elimina defeitos, mas os mantém **pequenos e locais**

**#Imagem**
Duas colunas com ícones: à esquerda, uma chave inglesa sobre um terminal ("Ferramenta"); à direita, um inseto (bug) dentro de um círculo verde com check ("Capturado pelo TDD"). Entre as colunas, um pequeno semáforo vermelho → verde representando o ciclo Red–Green.

---

## BLOCO 3 — DEMONSTRAÇÃO / HANDS-ON (5 min · 2 slides)

> **Workflow CORE escolhido:** **o ciclo de vida de uma calibração, do vencimento ao certificado aprovado.** É o fluxo que responde à dor do Slide 2, passa por todos os 5 microsserviços, pelo Kafka, pela terceirizada simulada (Metrika) e termina com prova na observabilidade.

### Slide 10
**#Page**
10 — Demonstração: Do Vencimento ao Certificado Aprovado

**#Texto**
- **Roteiro ao vivo (workflow CORE):**
  1. **Login** como ADMINISTRADOR no `api-gateway` (:8080) → recebe o JWT
  2. **Importar** a planilha `AN-NR-MAN-1001` (`.xlsx`) → instrumentos cadastrados
  3. **Rodar o monitor de prazos** → painel mostra o instrumento em `PROXIMO_VENCIMENTO`
  4. **Agendamento** enviado à terceirizada (*Metrika*) via Kafka + Outbox
  5. **Polling** coleta o certificado PDF
  6. **Validação técnica: APROVADO** → próxima data avança
  7. **Alerta** chega no Mailpit (e-mail)
- **Plano B:** vídeo gravado do mesmo fluxo, caso a rede ou o Docker falhem

**#Imagem**
Fluxograma em 7 passos numerados, da esquerda para a direita, com ícones: cadeado (login) → planilha (importação) → relógio (monitor) → calendário (agendamento) → nuvem "Metrika" com setas circulares (polling) → PDF com selo verde "APROVADO" → envelope (Mailpit). Pode ser usada como apoio a **Figura 3 do TCC** (fluxo distribuído da Saga de calibração).

---

### Slide 11
**#Page**
11 — Demonstração: Provando que Funcionou (Observabilidade)

**#Texto**
- No **Grafana**, buscar o `trace_id` da operação demonstrada:
  - **1 único `trace_id` encadeando 11 *spans*:** HTTP → Kafka → integration-service → Metrika → Kafka → Saga
- **Loki:** 100% dos logs são `ERROR` reais · **zero senhas ou *tokens* vazados**
- **Prometheus:** métricas RED (taxa, erros, tempo) + contadores de negócio `fabrica.*`
- **Mensagem para a banca:** dá para enxergar **onde, quando e por que** cada passo aconteceu

**#Imagem**
Print da tela do Grafana (Tempo) mostrando a cascata ("waterfall") de 11 spans coloridos de um mesmo trace. Alternativa: usar a **Figura 4 do TCC** (pipeline OpenTelemetry → OTel Collector → Tempo / Prometheus / Loki → Grafana).

---

## BLOCO 4 — CUSTOS, RESULTADOS, CONCLUSÃO E PROJETO FUTURO (2 min · 2 slides)

### Slide 12
**#Page**
12 — Custos e Resultados

**#Texto**
- **Custos:**
  - **Ferramentas:** stack 100% *open source* (Java, Spring, PostgreSQL, Kafka, Grafana, Docker, Spec Kit)
  - **Infraestrutura:** tudo local via Docker Compose + simulador da terceirizada (sem ambiente pago)
  - **Esforço com IA:** cerca de **30 turnos de interação** em **2 dias** (29–30/11) para as 7 specs
  - **Tokens:** *[PREENCHER com o total do painel/billing, se for apresentado]*
- **Resultados (7 especificações):**

| 112 requisitos | 41 casos de borda | 186 tarefas | 46 ambiguidades resolvidas antes do código | **0 retrabalho arquitetural** | **72/72 testes** |
|---|---|---|---|---|---|

- Repositório: de 2 serviços parciais para **7 módulos** e **20.705 linhas** de código Java

**#Imagem**
Seis "cards" de números grandes (estilo painel/KPI) em duas linhas de três: 112 · 41 · 186 · 46 · **0** (em verde, destacado) · 72/72 (com check verde). Acima, uma faixa fina com ícones de "open source" e Docker indicando custo de infraestrutura zero.

---

### Slide 13
**#Page**
13 — Conclusão e Projeto Futuro

**#Texto**
- **Resposta à pergunta de pesquisa:** o SDD **reduziu ambiguidades e eliminou o retrabalho arquitetural** neste caso
  - Os erros foram achados ao confrontar a spec com a realidade (planilha e Metrika), não no meio do código
- **Objetivos:** 5 atendidos · 1 parcial (avaliação restrita ao *backend*)
- **Limites (ameaças à validade):** estudo de caso único · terceirizada simulada · sem SAP real
- **Próximos passos:**
  - Construir o ***frontend*** usando os contratos OpenAPI já prontos
  - Validar com os **instrumentistas** reais
  - Ampliar a discussão sobre SDD com modelos de linguagem

**#Imagem**
Ilustração de uma ponte em construção: o lado esquerdo já concluído com o rótulo "Backend (pronto)" e o lado direito em andaimes com o rótulo "Frontend (próxima etapa)". Embaixo da ponte, um pequeno selo verde "SDD: 0 retrabalho".

---

## AGRADECIMENTOS

### Slide 14
**#Page**
14 — Agradecimentos

**#Texto**
- **Obrigado!**
- Ao orientador **Prof. Ramyres Aquino**
- À **Faculdade SENAI Fatesg** e ao curso de Engenharia de Software
- Às nossas famílias e a todos que apoiaram o projeto
- **Perguntas?**
- Daniel · José Carlos · Lucas · Pedro

**#Imagem**
Fundo igual ao da capa (azul-escuro e branco), com o logotipo da Faculdade SENAI Fatesg centralizado e, abaixo, a palavra "Obrigado!" em destaque. Opcional: um QR Code no canto inferior direito apontando para o repositório do projeto.
