# Diário de Bordo — Aplicação da Metodologia SDD com SpecKit

Registro cronológico das atividades realizadas no projeto de automação de calibração de instrumentos industriais sob a metodologia **Specification-Driven Development (SDD)**.

---

## Sessão 01 — 2026-11-29 — Diagnóstico do Ecossistema, Adoção do SpecKit e Ratificação da Constitution

### Objetivo da Sessão
- Realizar o levantamento do estado atual dos repositórios (`fabrica-backend`, `system-api-mock`, `crowler-telas`, `tcc1`) e dos insumos de negócio (`AN-NR-MAN-1001 v 07 - Registro de Calibração..xlsx` e Plano do TCC).
- Definir a governança arquitetural e metodológica do projeto sob SDD.
- Inicializar o **GitHub Spec Kit (`specify`)** no repositório `fabrica-backend`.
- Redigir a **Constitution v1.0.0** (`.specify/memory/constitution.md`) e criar a estrutura versionada `Documentos auxiliares/` no repositório `tcc1`.

### Diagnóstico Inicial Levantado
1. **Planilha de controle manual (`AN-NR-MAN-1001 v 07`):** 6 abas (`SEMESTRAL`, `ANUAL`, `REVISÃO`, `Planilha1`, `APOIO`, `Plan1`) e 32 colunas operacionais (TAG, etiqueta anterior, cor, instrumento, área/setor, localização, equipamento, descrição, range, faixa de uso, classificações PCC/PPRO/Norma/Controle, criticidade, datas de calibração e vencimento, nº de certificados atual e anterior, erro máximo encontrado, ponto de maior erro, erro aceitável, unidade de medida, correção, status, nº SAP, nº plano, empresa terceirizada, responsável pela validação, status em dias e observação).
2. **Mock do sistema da terceirizada (`system-api-mock` — Metrika):** API FastAPI/SQLite com prefixo `/api/v1`, autenticação JWT (`/auth/token`), cadastro/consulta de equipamentos (`/equipamentos`), abertura e consulta de calibrações (`/calibracoes`) e download de certificados PDF (`/calibracoes/{id}/certificado`). **Achado arquitetural relevante:** a especificação anterior do backend previa recebimento de certificados via *webhook*, porém o mock da terceirizada não expõe webhooks — exigindo uma rotina de **polling em segundo plano** no `integration-service` (alinhada ao objetivo específico do Plano do TCC).
3. **Estado pré-SpecKit do `fabrica-backend`:**
   - Branch `main` (`ab0d54f`) continha `iam-service` (autenticação JWT sem CRUD de instrumentadores) e `equipment-service` (entidades iniciais e apenas `POST /api/instrumentos`, tratando `area` como string simples sem CRUD de Departamentos/Áreas), ambos em Spring Boot `3.2.0` + H2, coexistindo com um `pom.xml` raiz não integrado em Spring Boot `4.1.0` (`com.calibratiom-schedule`).
   - Branch `feature/scheduling-service` possuía 4 arquivos modificados e 5 novos arquivos não commitados em `scheduling-service/`.

### Ações Executadas
1. **Brainstorming arquitetural estruturado (3 perguntas + aprovação em 3 seções):**
   - Decisão de evoluir a partir da `main` em nova branch SDD, preservando o rascunho da `feature/scheduling-service` em commit WIP (`9f3aba5`).
   - Definição da topologia de 4 microserviços com Apache Kafka (`iam-service`, `equipment-service`, `scheduling-service`, `integration-service`), mantendo o ERP SAP apenas como contrato de evento futuro (`CalibrationConcluded`) na v1.
   - Padronização da stack na Constitution: Java 21, Spring Boot `3.2.x`, PostgreSQL (database-per-service) + Kafka via Docker Compose em dev, H2 + EmbeddedKafka nos testes.
   - Escolha da estratégia de **Constitution única na raiz + 4 Specs modulares** (`001-iam-instrumentadores`, `002-cadastros-equipamentos`, `003-agendamento-certificados`, `004-integracao-terceirizada`).
2. **Preservação de linha de base Git e criação da branch SDD:**
   - Commit WIP na `feature/scheduling-service` (`9f3aba5`).
   - Criação da branch `sdd/speckit-setup` a partir da `main` (`ab0d54f`).
3. **Inicialização do SpecKit (`specify 1.4.6.dev0`):**
   - Primeira tentativa com `--integration antigravity` retornou erro (`Unknown integration 'antigravity'`), apesar de `specify check` listar o nome de exibição `Antigravity`.
   - Inspeção do catálogo revelou o identificador interno `agy`.
   - Execução bem-sucedida de `specify init --here --integration agy --script sh --force --non-interactive`, instalando `.specify/` (templates, scripts bash, workflows, `memory/constitution.md`) e `.agents/skills/speckit-*` (9 skills SDD).
4. **Elaboração da Constitution (`v1.0.0`):**
   - Resolução do template via `.specify/scripts/bash/resolve-template.sh constitution-template --json`.
   - Redação de `.specify/memory/constitution.md` com 7 princípios inegociáveis, restrições de stack/domínio, gates de qualidade e política de governança.
5. **Criação dos Documentos Auxiliares no `tcc1`:**
   - Criação do índice, Diário de Bordo, documento de análise do SpecKit, ADRs `001` a `004`, planilha de métricas e baseline do comparativo pré-SDD vs. SDD.

### Obstáculos Encontrados e Lições Aprendidas
- **Discrepância de nomeação na CLI do SpecKit:** `specify check` exibe o rótulo amigável `Antigravity`, mas o comando `specify init --integration` exige a chave curta `agy`. Além disso, `specify integration list` falha fora de um diretório que já contenha `.specify/`. Esse comportamento constitui um dado prático relevante de usabilidade da ferramenta para o capítulo de resultados do TCC.
- **Descoberta precoce de inconsistência arquitetural:** A revisão estruturada pré-código identificou imediatamente três lacunas que gerariam retrabalho se a codificação tivesse continuado sem SDD: (i) ausência de webhook no mock Metrika, (ii) `pom.xml` raiz incompatível com os submódulos (`4.1.0` vs. `3.2.0`), e (iii) ausência de modelagem dedicada para Departamentos/Áreas e Instrumentadores.

### Próximos Passos Planejados
- Revisão final e commit do setup SpecKit + `constitution.md` na branch `sdd/speckit-setup` do `fabrica-backend`.
- Execução do ciclo SDD (`/speckit-specify` → `/speckit-clarify` → `/speckit-plan` → `/speckit-tasks`) para a primeira especificação: `001-iam-instrumentadores` (ou ajuste estrutural do POM multi-módulo + Docker Compose como base).


---

## Sessão 01 (Continuação) — 2026-11-29 — Commit da Constitution e Especificação `001-iam-instrumentadores`

### Objetivo da Etapa
- Finalizar a aprovação e o commit da `Constitution v1.0.0` na branch `sdd/speckit-setup` (`790f7b4`).
- Executar o fluxo `/speckit-specify` para gerar a primeira especificação funcional do projeto: `001-iam-instrumentadores`.

### Ações Executadas
1. Remoção do bloco temporário de *Sync Impact Report* em `.specify/memory/constitution.md` (conforme protocolo `speckit-constitution`) e commit da infraestrutura SpecKit + Constitution na branch `sdd/speckit-setup` (`790f7b4`, 30 arquivos).
2. Criação da branch dedicada `001-iam-instrumentadores` a partir de `sdd/speckit-setup`.
3. Resolução do template oficial via `.specify/scripts/bash/resolve-template.sh spec-template --json` e registro do contexto ativo em `.specify/feature.json`.
4. Redação de `specs/001-iam-instrumentadores/spec.md` estritamente agnóstica de tecnologia (4 User Stories priorizadas P1–P3, 5 Edge Cases, 18 Requisitos Funcionais `FR-001` a `FR-018`, 3 Entidades-Chave, 5 Critérios de Sucesso mensuráveis `SC-001` a `SC-005` e premissas de escopo).
5. Validação da especificação via checklist oficial (`specs/001-iam-instrumentadores/checklists/requirements.md`), com aprovação integral nos 16 critérios de qualidade na primeira iteração.

### Observações Metodológicas (SDD / SpecKit)
- A exigência do `speckit-specify` de manter a especificação **livre de detalhes técnicos** (sem mencionar Java, Spring, JWT, Kafka ou HTTP) forçou a explicitação de regras de negócio que não estavam contempladas no `iam-service` pré-SpecKit:
  - Inativação lógica obrigatória (preservação de rastreabilidade de auditoria de certificados);
  - Proteção contra auto-inativação e contra inativação do último administrador ativo;
  - Unicidade *case-insensitive* de login e e-mail + unicidade de matrícula funcional;
  - Isolamento estrito por filial para administradores locais vs. administrador global;
  - Publicação de eventos de ciclo de vida sem vazamento de credenciais para consumo pelo módulo de agendamentos.
- Essas regras, descobertas na fase de especificação antes de qualquer edição em código, constituem evidência concreta de prevenção de ambiguidades e retrabalho pelo SDD.


---

## Sessão 01 (Continuação 2) — 2026-11-29 — Planejamento Técnico (`/speckit-plan`) da `001-iam-instrumentadores`

### Objetivo da Etapa
- Executar o fluxo `/speckit-plan` (Fases 0 e 1) sobre a especificação aprovada `001-iam-instrumentadores`.
- Produzir o pacote completo de design técnico e contratos formais antes da geração de tarefas e da codificação.

### Ações Executadas
1. Execução do script oficial `.specify/scripts/bash/setup-plan.sh --json` na branch `001-iam-instrumentadores`.
2. **Phase 0 (`research.md`):** análise brownfield do `iam-service` existente e resolução de 6 decisões técnicas:
   - Migração limpa para `/api/v1/...` e perfis `ADMINISTRADOR` / `INSTRUMENTADOR`;
   - Conversão da raiz do repositório em POM pai multi-módulo (`Spring Boot 3.2.0` + `Java 21`) + `docker-compose.yml` com PostgreSQL 16 (4 bancos isolados) e Kafka KRaft;
   - Implementação de `JwtAuthenticationFilter` (ausente no código pré-SpecKit!) com separação de `tokenType` (`ACCESS` vs `REFRESH`) e verificação de status `ativo` para bloqueio imediato de contas inativadas;
   - Adoção de `ProblemDetail` (RFC 7807) via `GlobalExceptionHandler`;
   - Normalização case-insensitive de `login`/`email` e separação de perfis (`PostgreSQL` em dev, `H2 MODE=PostgreSQL` + `@EmbeddedKafka` em testes);
   - Publicação pós-commit (`AFTER_COMMIT`) de eventos de ciclo de vida no tópico `iam.technician.events`.
3. **Phase 1 (Design & Contratos):**
   - `specs/001-iam-instrumentadores/data-model.md`: tabela `instrumentadores`, índices, invariantes e máquina de estados.
   - `specs/001-iam-instrumentadores/contracts/iam-openapi.yaml`: contrato REST OpenAPI 3.1.0 completo (`/api/v1/health`, `/api/v1/auth/login`, `/refresh`, `/me`, CRUD `/api/v1/instrumentadores` com erros RFC 7807).
   - `specs/001-iam-instrumentadores/contracts/iam-technician-events.json`: JSON Schema Draft 2020-12 para o tópico Kafka `iam.technician.events`.
   - `specs/001-iam-instrumentadores/quickstart.md`: guia de validação TDD e ponta a ponta via Docker Compose + `curl`.
   - `specs/001-iam-instrumentadores/plan.md`: plano consolidado com *Constitution Check* pré e pós-design **APROVADO** em todos os princípios aplicáveis.

### Evidências Metodológicas Relevantes para o TCC
Durante a pesquisa brownfield da Phase 0, o processo estruturado do `/speckit-plan` revelou **3 defeitos latentes no código pré-SpecKit** antes de tocar em qualquer arquivo Java:
1. O `SecurityConfig` anterior exigia autenticação para rotas fora de `/api/auth/*`, mas **não possuía filtro de validação JWT (`JwtAuthenticationFilter`)**, o que impediria qualquer rota autenticada de funcionar.
2. O `JwtService` anterior não diferenciava *access token* de *refresh token*, permitindo uso indevido de um no lugar do outro.
3. O `DataSeeder` anterior criava a senha `"admin"` (5 caracteres), violando a política mínima de 6 caracteres especificada no `FR-003`.


---

## Sessão 01 (Continuação 3) — 2026-11-29 — Geração de Tarefas (`/speckit-tasks`) e Análise de Consistência (`/speckit-analyze`) da `001-iam-instrumentadores`

### Objetivo da Etapa
- Executar `/speckit-tasks` para decompor o plano técnico `001-iam-instrumentadores` em tarefas executáveis e ordenadas em TDD.
- Executar `/speckit-analyze` (análise read-only de consistência cruzada entre `constitution.md`, `spec.md`, `plan.md`, `data-model.md`, `contracts/` e `tasks.md`) antes da codificação.

### Ações Executadas
1. Execução de `.specify/scripts/bash/check-prerequisites.sh --json` e `.specify/scripts/bash/setup-tasks.sh --json`.
2. Geração de `specs/001-iam-instrumentadores/tasks.md` com **34 tarefas** (`T001` a `T034`) organizadas em **7 fases**:
   - Phase 1 (Setup): 5 tarefas (`T001`–`T005`)
   - Phase 2 (Foundational): 7 tarefas (`T006`–`T012`)
   - Phase 3 (`US1` — P1 MVP): 5 tarefas (`T013`–`T017`)
   - Phase 4 (`US2` — P1): 5 tarefas (`T018`–`T022`)
   - Phase 5 (`US3` — P2): 4 tarefas (`T023`–`T026`)
   - Phase 6 (`US4` — P3): 4 tarefas (`T027`–`T030`)
   - Phase 7 (Polish & TCC): 4 tarefas (`T031`–`T034`)
3. Execução de `.specify/scripts/bash/check-prerequisites.sh --json --require-spec --require-tasks --include-tasks` e validação cruzada (`/speckit-analyze`):
   - **Cobertura de Requisitos Funcionais:** 18/18 (`FR-001` a `FR-018` — **100%**).
   - **Cobertura de Campos com Restrições (`data-model.md`):** 12/12 campos de `Instrumentador` explicitamente citados e consistentes (**100%**).
   - **Alinhamento com a Constitution (`v1.0.0`):** 0 violações críticas, 0 violações altas, 0 ambiguidades residuais.


---

## Sessão 01 (Conclusão) — 2026-11-29 — Implementação TDD (`/speckit-implement`) da `001-iam-instrumentadores`

### Objetivo da Etapa
- Executar as 34 tarefas (`T001`–`T034`) de `specs/001-iam-instrumentadores/tasks.md` seguindo estritamente o ciclo TDD (Red-Green-Refactor) e a `Constitution v1.0.0`.

### Execução e Evidências Empíricas
1. **Phase 1 (Setup):**
   - Raiz do `fabrica-backend` convertida em POM pai multi-módulo (`Spring Boot 3.2.0`, `Java 21`) com remoção do diretório órfão `src/` (`4.1.0`).
   - Criados `docker-compose.yml` (PostgreSQL 16 + Apache Kafka KRaft), `infra/postgres/init-databases.sql` (4 bancos isolados) e `.dockerignore`, validados via `docker compose config -q`.
   - `iam-service/pom.xml` migrado para herdar o POM pai com `validation`, `postgresql`, `spring-kafka`, `spring-kafka-test` e `h2` (`test`).
2. **Phase 2 (Foundational):**
   - Implementados `Role` (`ADMINISTRADOR`/`INSTRUMENTADOR`), `Instrumentador` (12 campos com normalização e constraints únicas), `InstrumentadorRepository` (`JpaSpecificationExecutor` + queries `IgnoreCase`), `GlobalExceptionHandler` (RFC 7807 `ProblemDetail`), `AuthenticatedActor`, `JwtService` (`ACCESS`/`REFRESH`), `JwtAuthenticationFilter` (validação de assinatura + status `ativo`), `SecurityConfig` (401/403 em `application/problem+json`) e `DataSeeder` (senha >= 6 chars).
3. **Ciclo TDD — Estado RED (antes da implementação das US1–US4):**
   - Comando: `mvn -pl iam-service test -B`
   - Resultado observado: `Tests run: 13, Failures: 8, Errors: 0, Skipped: 0` (5 testes fundacionais verdes; 8 testes de contrato/integração das `US1`–`US4` falhando conforme esperado com `404`).
4. **Phases 3–6 (Implementação `US1`–`US4`) e Estado GREEN:**
   - Implementados 8 DTOs, eventos Kafka (`TechnicianEvent*`, `KafkaProducerConfig`, `TechnicianEventPublisher` com `@TransactionalEventListener(AFTER_COMMIT)`), `InstrumentadorService`, `AuthService`, `InstrumentadorController`, `AuthController` e `HealthController`.
   - **Primeira execução GREEN (`mvn -pl iam-service test -B && mvn test-compile -B && docker compose config -q`):**
     - `34` arquivos Java de produção + `6` classes de teste compilados com **0 erros de compilação na primeira tentativa**.
     - `Tests run: 13, Failures: 0, Errors: 0, Skipped: 0` (**100% verdes na primeira execução**, incluindo testes de mensageria com `@EmbeddedKafka` e bloqueio imediato de token após inativação).
     - Reactor multi-módulo (`fabrica-backend`, `iam-service`, `equipment-service`): **BUILD SUCCESS** sem regressão no `equipment-service`.
5. **Fechamento:** Todas as 34 tarefas marcadas `[X]` em `specs/001-iam-instrumentadores/tasks.md`.

### Resultado Relevante para o TCC
A combinação de **Constitution + Spec agnóstica + Contratos OpenAPI/JSON Schema prévios + Tasks ordenadas em TDD** permitiu implementar integralmente o primeiro microserviço (34 arquivos de produção, 6 suítes de teste com 13 casos cobrindo 18 FRs e 5 edge cases) com **zero erros de compilação, zero falhas de teste na passagem GREEN e zero retrabalho arquitetural pós-codificação**.


---

## Sessão 02 — 2026-11-29 — Especificação (`/speckit-specify`) da `002-cadastros-equipamentos`

### Objetivo da Etapa
- Executar `/speckit-specify` para o segundo Bounded Context (`equipment-service`), cobrindo Filiais, Departamentos/Áreas, Empresas Terceirizadas, Instrumentos alinhados à planilha `AN-NR-MAN-1001` e Parâmetros Operacionais.

### Diagnóstico Brownfield da Planilha vs. `equipment-service` Pré-SpecKit
A inspeção quantitativa da planilha `AN-NR-MAN-1001 v 07` revelou **1.223 instrumentos** (`561` na aba `SEMESTRAL` e `662` na aba `ANUAL`), distribuídos em **8 áreas/departamentos** (`ALMOXARIFADO`, `ATOMATADOS`, `CEREAIS`, `INSTRUMENTAÇÃO`, `LABORATÓRIO`, `LOGÍSTICA`, `MOAGEM`, `UTILIDADES`), **4 cores de etiqueta** (`VERMELHA`, `VERDE`, `BRANCA`, `PLAQUETA`) e **2 empresas terceirizadas** (`SUPORTY`, `TOLEDO`).

Comparando com o código pré-SpecKit do `equipment-service`, o levantamento pré-especificação detectou **5 lacunas estruturais** antes de qualquer codificação:
1. O `InstrumentoService` legado publicava evento Kafka **apenas quando `agendamentoAutomatico == true`** (em tópico ad-hoc `instrument-created-topic`), deixando instrumentos de agendamento manual invisíveis para o `scheduling-service`.
2. Inexistência de entidade `Departamento` (a área era armazenada como texto livre em `Instrumento.area`).
3. Ausência de `periodicidadeDias`, `frequencia`, `terceirizadaPadraoId`, `tagAnterior`, `ativo` (soft delete) e classificações `NORMA`/`CONTROLE` no enum `Criticidade`.
4. Ausência completa de endpoints CRUD (havia apenas `POST /api/instrumentos`) e ausência de proteção JWT/RBAC/multi-filial.
5. Inexistência de regras de integridade referencial para inativação (impedir inativar departamento/filial/terceirizada com instrumentos ativos).

### Ações Executadas
1. Criação da branch `002-cadastros-equipamentos` a partir de `001-iam-instrumentadores`.
2. Atualização de `.specify/feature.json` e resolução do `spec-template`.
3. Redação de `specs/002-cadastros-equipamentos/spec.md` (4 User Stories P1–P2, 6 Edge Cases, 16 Requisitos Funcionais `FR-001` a `FR-016`, 5 Entidades-Chave, 5 Critérios Mensuráveis `SC-001` a `SC-005`) e validação 16/16 em `checklists/requirements.md`.


---

## Sessão 02 (Continuação) — 2026-11-29 — Planejamento Técnico (`/speckit-plan`) da `002-cadastros-equipamentos`

### Ações Executadas
1. Execução de `.specify/scripts/bash/setup-plan.sh --json` na branch `002-cadastros-equipamentos`.
2. **Phase 0 (`research.md`):** definidas 5 decisões técnicas:
   - Migração de `equipment-service/pom.xml` para o POM pai multi-módulo (`Spring Boot 3.2.0`, `Java 21`);
   - Segurança JWT stateless (`JwtTokenValidator` + `JwtAuthenticationFilter` compartilhando `jwt.secret` sem acoplamento ao `iam_db`);
   - Normalização de CNPJ (14 dígitos, unicidade global), unicidade por filial de `Departamento.nome` e `Instrumento.tag`, e bloqueio referencial (`409`) na inativação lógica;
   - Substituição do tópico legado `instrument-created-topic` pelos 4 tópicos CQRS (`equipment.instrument.events`, `equipment.department.events`, `equipment.vendor.events`, `equipment.tenant.events`) com publicação `AFTER_COMMIT` para **todos** os instrumentos;
   - Evolução de `Parametro*` com seed padrão (`DIAS_ANTECEDENCIA_AVISO = 30`, `TIPO_CERTIFICADO_PADRAO = Rastreado`) e precedência filial → global.
3. **Phase 1 (Design & Contratos):** gerados e validados `data-model.md`, `contracts/equipment-openapi.yaml` (OpenAPI 3.1.0, 11 paths sob `/api/v1`), `contracts/equipment-events.json` (JSON Schema Draft 2020-12 para 12 tipos de evento), `quickstart.md` e `plan.md` com *Constitution Check* pré e pós-design **APROVADO**.


---

## Sessão 02 (Continuação 2) — 2026-11-29 — Tarefas (`/speckit-tasks`) e Análise (`/speckit-analyze`) da `002-cadastros-equipamentos`

### Ações Executadas
1. Execução de `.specify/scripts/bash/setup-tasks.sh --json` e geração de `specs/002-cadastros-equipamentos/tasks.md` com **29 tarefas** (`T001`–`T029`) em **7 fases** (TDD obrigatório antes de cada implementação).
2. Execução de `/speckit-analyze` (validação cruzada entre `constitution.md`, `spec.md`, `plan.md`, `data-model.md`, `contracts/` e `tasks.md`):
   - **Cobertura de Requisitos (`FR-001`–`FR-016`):** 16/16 (**100%**).
   - **Cobertura de Campos com Restrições (`data-model.md`):** 100% dos campos das 7 entidades (`Filial`, `Departamento`, `EmpresaTerceirizada`, `Instrumento`, `ParametroMetadado`, `ParametroValor`, `ParametroListaValores`) explicitamente citados.
   - **Achados Críticos/Altos:** `0` (`0 CRITICAL`, `0 HIGH`, `0 MEDIUM`, `0 LOW`).


---

## Sessão 02 (Conclusão) — 2026-11-29 — Implementação TDD (`/speckit-implement`) da `002-cadastros-equipamentos`

### Execução e Evidências Empíricas
1. **Phase 1 & 2 (Setup e Foundational):**
   - `equipment-service/pom.xml` migrado para o POM pai multi-módulo (`Spring Boot 3.2.0`, `Java 21`) com `security`, `validation`, `jjwt`, `postgresql`, `spring-kafka`, `h2` (`test`).
   - Implementados 7 modelos JPA (`Filial`, `Departamento`, `EmpresaTerceirizada`, `Instrumento` com 26 campos da `AN-NR-MAN-1001`, `ParametroMetadado`, `ParametroValor`, `ParametroListaValores`), 7 repositórios JPA, segurança JWT stateless (`JwtTokenValidator` + `JwtAuthenticationFilter` + `SecurityConfig` RFC 7807), `GlobalExceptionHandler` RFC 7807 e infraestrutura Kafka pós-commit nos 4 tópicos CQRS.
2. **TDD RED → GREEN:**
   - Na tentativa RED, detectou-se imediatamente conflito de bean legado (`messaging/KafkaProducerConfig.java` antigo vs `config/KafkaProducerConfig.java` novo), prontamente removido.
   - Implementados todos os 15 DTOs, `ParametroSeeder`, `FilialService`/`Controller`, `DepartamentoService`/`Controller`, `TerceirizadaService`/`Controller`, `InstrumentoService`/`Controller` e `ParametroService`/`Controller`.
   - **Execução completa do monorepo (`mvn test -B`):**
     - `IAM Service`: **13/13** testes passando (`0` falhas, `0` erros, `0` skips).
     - `Equipment Service`: **8/8** suítes de testes passando (`0` falhas, `0` erros, `0` skips), incluindo `@EmbeddedKafka` validando publicação nos 4 tópicos (`equipment.tenant.events`, `equipment.department.events`, `equipment.vendor.events`, `equipment.instrument.events`) inclusive para instrumentos de agendamento **manual**.
     - **Total monorepo:** `21/21` verdes na primeira passagem GREEN (**BUILD SUCCESS** em 53s), **0 erros de compilação** e **0 retrabalhos pós-codificação**.
3. **Fechamento:** Todas as 29 tarefas marcadas `[X]` em `specs/002-cadastros-equipamentos/tasks.md`.


---

## Sessão 03 — 2026-11-29 — Especificação (`/speckit-specify`) da `003-agendamento-certificados`

### Objetivo da Etapa
- Executar `/speckit-specify` para o terceiro Bounded Context (`scheduling-service`): snapshots CQRS, painel de vencimentos, rotina de monitoramento de prazos, aprovação manual/automática, orquestração da Saga de calibração, recepção e validação técnica de certificados metrológicos e publicação de `CalibrationConcluded`.

### Ações Executadas
1. Criação da branch `003-agendamento-certificados` a partir de `002-cadastros-equipamentos`.
2. Atualização de `.specify/feature.json` e resolução do `spec-template`.
3. Redação de `specs/003-agendamento-certificados/spec.md` (4 User Stories P1–P2, 6 Edge Cases, 16 Requisitos Funcionais `FR-001`–`FR-016`, 5 Entidades-Chave e 5 Critérios Mensuráveis `SC-001`–`SC-005`) e validação 16/16 em `checklists/requirements.md`.

### Regras Críticas Clarificadas Pré-Código (Evidência SDD)
- **Fallback seguro para instrumento automático sem terceirizada padrão:** em vez de falhar silenciosamente ou enviar comando incompleto à integração, cai automaticamente para `PENDENTE_APROVACAO`.
- **Unicidade de agendamento aberto por instrumento:** impede duplicidade nas execuções diárias/sob demanda do scheduler.
- **Idempotência de eventos via `EventoProcessado`:** protege contra reentrega de eventos Kafka (`BookingSucceeded`, `BookingFailed`, `CertificateCollected` e snapshots CQRS).
- **Imutabilidade de parecer técnico final:** após `APROVADO` ou `REPROVADO`, o certificado não pode ser revalidado, preservando integridade para auditorias industriais.


---

## Sessão 03 (Continuação) — 2026-11-29 — Planejamento Técnico (`/speckit-plan`) da `003-agendamento-certificados`

### Ações Executadas
1. Execução de `.specify/scripts/bash/setup-plan.sh --json` na branch `003-agendamento-certificados`.
2. **Phase 0 (`research.md`):** definidas 5 decisões técnicas:
   - Novo módulo `scheduling-service` (porta `8083`, `scheduling_db`) adicionado ao POM pai;
   - Consumidores Kafka desacoplados via `StringDeserializer` + `ObjectMapper` (sem biblioteca Java compartilhada) com idempotência transacional na tabela `eventos_processados`;
   - Máquina de estados oficial (`StatusAgendamento` com 8 estados) e compensação (`FALHA_INTEGRACAO` → `reenviar`);
   - Monitoramento via `@Scheduled` + disparo sob demanda (`POST /api/v1/monitoramento/executar`);
   - Encadeamento automático de `numeroCertificadoAnterior`, recálculo de `dataProximaCalibracao` e validação técnica imutável disparando `CalibrationConcluded`.
3. **Phase 1 (Design & Contratos):** gerados e validados `data-model.md`, `contracts/scheduling-openapi.yaml` (OpenAPI 3.1.0, 11 paths `/api/v1`), `contracts/scheduling-events.json` (JSON Schema Draft 2020-12 para os 5 eventos da Saga — que também fixa o contrato da Spec `004`), `quickstart.md` e `plan.md` (*Constitution Check* pré e pós-design **APROVADO**).


---

## Sessão 03 (Continuação 2) — 2026-11-29 — Tarefas (`/speckit-tasks`) e Análise (`/speckit-analyze`) da `003-agendamento-certificados`

### Ações Executadas
1. Execução de `.specify/scripts/bash/setup-tasks.sh --json` e geração de `specs/003-agendamento-certificados/tasks.md` com **26 tarefas** (`T001`–`T026`) em **6 fases** (TDD obrigatório antes de cada implementação).
2. Execução de `/speckit-analyze`:
   - **Cobertura de Requisitos (`FR-001`–`FR-016`):** 16/16 (**100%**).
   - **Cobertura de Campos com Restrições (`data-model.md`):** 81/81 campos das 7 entidades explicitamente citados (**100%**).
   - **Achados Críticos/Altos:** `0` (`0 CRITICAL`, `0 HIGH`, `0 MEDIUM`, `0 LOW`).


---

## Sessão 03 (Conclusão) — 2026-11-30 — Implementação TDD (`/speckit-implement`) da `003-agendamento-certificados`

### Execução e Evidências Empíricas
1. **Setup e Foundational:**
   - Novo módulo `scheduling-service` adicionado ao POM pai multi-módulo (`Spring Boot 3.2.0`, `Java 21`, porta `8083`, `scheduling_db`).
   - Implementadas 7 entidades JPA (`InstrumentoSnapshot`, `DepartamentoSnapshot`, `TerceirizadaSnapshot`, `InstrumentadorSnapshot`, `AgendamentoCalibracao`, `CertificadoCalibracao`, `EventoProcessado`), 7 repositórios, segurança JWT stateless + RFC 7807 e infraestrutura Kafka produtor/consumidor em JSON puro.
2. **Ciclo TDD — RED → GREEN:**
   - **RED:** `5` suítes executadas — `1` verde (`HealthControllerTest`) e `4` falhando conforme esperado (`404`/timeout consumidor) antes da implementação.
   - **Implementação:** 9 DTOs, 6 Services (`SnapshotSyncService`, `PainelVencimentoService`, `AgendamentoService`, `VencimentoMonitorService`, `SagaOrchestratorService`, `CertificadoService`), 2 Consumidores Kafka (`CqrsSnapshotConsumer`, `IntegrationEventConsumer`) e 4 Controllers (`/painel/vencimentos` + `/cronograma`, `/monitoramento/executar`, `/agendamentos` + ações, `/certificados` + `/validar`).
   - **GREEN (`mvn test -B` em todo o monorepo):**
     - `IAM Service`: **13/13** verdes
     - `Equipment Service`: **8/8** verdes
     - `Scheduling Service`: **5/5** verdes (incluindo `@EmbeddedKafka` ponta a ponta em 7 tópicos cobrindo CQRS, `BookExternalCalibrationCommand`, `BookingSucceeded`, entrega duplicada idempotente de `CertificateCollected`, encadeamento de certificado anterior, recálculo de `dataProximaCalibracao` e emissão de `CalibrationConcluded`).
     - **Total monorepo:** `26/26` verdes na **1ª tentativa GREEN**, `0` erros de compilação e `0` retrabalhos pós-codificação (**BUILD SUCCESS** em 65s).
3. **Fechamento:** Todas as 26 tarefas marcadas `[X]` em `specs/003-agendamento-certificados/tasks.md`.


---

## Sessão 04 — 2026-11-30 — Especificação (`/speckit-specify`) da `004-integracao-terceirizada`

### Objetivo da Etapa
- Executar `/speckit-specify` para o quarto e último microserviço do backend (`integration-service`): Camada Anticorrupção (ACL) para o sistema da empresa terceirizada (`system-api-mock` / Metrika), abertura idempotente de calibrações, rotina de polling em segundo plano para coleta de certificados, trilha de auditoria/falhas e ponto de extensão para futura exportação ERP.

### Ações Executadas
1. Criação da branch `004-integracao-terceirizada` a partir de `003-agendamento-certificados`.
2. Inspeção direta dos routers (`calibracoes.py`, `equipamentos.py`) e do seed do `system-api-mock` para validar regras de negócio reais do mock (ex.: obrigatoriedade de `cliente_id` quando `classificacao = 30`, envelope `data`/`meta`, `situacao = 99` + campo `certificado`).
3. Redação de `specs/004-integracao-terceirizada/spec.md` (4 User Stories P1–P3, 6 Edge Cases, 13 Requisitos Funcionais `FR-001`–`FR-013`, 4 Entidades-Chave e 5 Critérios Mensuráveis `SC-001`–`SC-005`) e validação 16/16 em `checklists/requirements.md`.


---

## Sessão 04 (Continuação) — 2026-11-30 — Planejamento Técnico (`/speckit-plan`) da `004-integracao-terceirizada`

### Ações Executadas
1. Execução de `.specify/scripts/bash/setup-plan.sh --json` na branch `004-integracao-terceirizada`.
2. **Phase 0 (`research.md`):** definidas 4 decisões técnicas:
   - Uso de `RestClient` nativo do Spring Boot `3.2.0` (zero dependências externas de cliente HTTP), testado contra servidor HTTP real embarcado (`com.sun.net.httpserver.HttpServer` do JDK 21);
   - Mapeamento exato aos endpoints do `system-api-mock` Metrika (`/api/v1/auth/token`, `/equipamentos`, `/calibracoes` com `Idempotency-Key`, polling de `situacao == 99` + `certificado`);
   - Retries configuráveis em `5xx`/timeout, reautenticação transparente em `401`, sanitização de segredos em logs, publicação de `BookingFailed` + DLQ (`integration.calibration.dlq`) e isolamento de erros por item no lote de polling;
   - Consumo idempotente de `CalibrationConcluded` gravando `LogIntegracao(ERP_EXPORT_AUDIT)`.
3. **Phase 1 (Design & Contratos):** gerados e validados `data-model.md`, `contracts/integration-openapi.yaml`, `contracts/integration-events.json`, `quickstart.md` e `plan.md` (*Constitution Check* **APROVADO** nos 7 princípios — incluindo Princípio VI ACL/Resiliência).


---

## Sessão 04 (Continuação 2) — 2026-11-30 — Tarefas (`/speckit-tasks`) e Análise (`/speckit-analyze`) da `004-integracao-terceirizada`

### Ações Executadas
1. Execução de `.specify/scripts/bash/setup-tasks.sh --json` e geração de `specs/004-integracao-terceirizada/tasks.md` com **24 tarefas** (`T001`–`T024`) em **6 fases** (TDD obrigatório antes de cada implementação, usando `FakeMetrikaServer` HTTP embarcado e `@EmbeddedKafka`).
2. Execução de `/speckit-analyze` (validação cruzada entre `constitution.md`, `spec.md`, `plan.md`, `data-model.md`, `contracts/` e `tasks.md`):
   - **Cobertura de Requisitos (`FR-001`–`FR-013`):** 13/13 (**100%**).
   - **Cobertura de Campos com Restrições (`data-model.md`):** 31/31 campos das 4 entidades (`IntegracaoCalibracao`, `MapeamentoEquipamentoExterno`, `LogIntegracao`, `EventoProcessado`) explicitamente citados (**100%**).
   - **Cobertura de Contratos:** 4/4 endpoints REST e 6/6 eventos Kafka (4 produzidos + 2 consumidos) mapeados (**100%**).
   - **Achados Críticos/Altos:** `0` (`0 CRITICAL`, `0 HIGH`, `0 MEDIUM`, `0 LOW`).


---

## Sessão 04 (Conclusão) — 2026-11-30 — Implementação TDD (`/speckit-implement`) da `004-integracao-terceirizada` e Fechamento do Monorepo (4/4 Specs)

### Execução e Evidências Empíricas
1. **Setup e Foundational (`T001`–`T011`):**
   - Quarto módulo `integration-service` registrado no POM pai multi-módulo (`Spring Boot 3.2.0`, `Java 21`, porta `8084`, banco isolado `integration_db`).
   - Implementadas 4 entidades JPA (`IntegracaoCalibracao`, `MapeamentoEquipamentoExterno`, `LogIntegracao`, `EventoProcessado`), 4 repositórios, segurança JWT stateless + multi-filial + RFC 7807, infraestrutura Kafka produtor/consumidor e `FakeMetrikaServer` HTTP embarcado (`com.sun.net.httpserver.HttpServer` nativo do JDK 21).
2. **Ciclo TDD — RED → GREEN:**
   - **RED (`mvn -pl integration-service test -B`):** `29` classes de produção fundacionais + `6` classes de teste compiladas com `0` erros; `Tests run: 7, Failures: 1, Errors: 5, Skipped: 0` (`1/7` verde — `HealthControllerTest` — e `6` testes das `US1`–`US4` falhando conforme esperado antes da implementação).
   - **Implementação (`T013`–`T022`):** `MetrikaApiClient` (cache thread-safe de token Bearer, reautenticação transparente em `401`, retries com backoff em `503`/timeout, resolução/cadastro automático de equipamento pela TAG, abertura com `Idempotency-Key` e sanitização de segredos), `CalibrationBookingService` (idempotência + `BookingSucceeded`/`BookingFailed` + `BookingDeadLetter` na DLQ + reenvio pós-falha), `CertificatePollingService` (`@Scheduled` + sob demanda com isolamento transacional por item via `TransactionTemplate`, guarda para `situacao=99` sem certificado e emissão única de `CertificateCollected`), `IntegracaoQueryService` + `IntegracaoController` (observabilidade multi-filial + sincronização manual), `ErpAuditService` (`ERP_EXPORT_AUDIT` idempotente) e `SchedulingCommandsConsumer`.
   - **GREEN (`mvn test -B` completo nos 4 microserviços do monorepo):**
     - `IAM Service`: **13/13** verdes (`24.1s`)
     - `Equipment Service`: **8/8** verdes (`21.4s`)
     - `Scheduling Service`: **5/5** verdes (`21.2s`)
     - `Integration Service`: **7/7** verdes (`26.9s`, incluindo `MetrikaApiClientTest` HTTP real, `HealthControllerTest`, `IntegracaoControllerTest` e `IntegrationSagaEndToEndTest` com `@EmbeddedKafka` + `FakeMetrikaServer`)
     - **Total monorepo:** **33/33 testes verdes** na **1ª tentativa GREEN**, `0` erros de compilação, `0` falhas, `0` skips e `0` retrabalhos arquiteturais pós-codificação (**BUILD SUCCESS** em `01:34 min`).
3. **Fechamento:** Todas as `24/24` tarefas marcadas `[X]` em `specs/004-integracao-terceirizada/tasks.md`, concluindo **4/4 Specs SDD** (`113/113` tarefas no total).


---

## Sessão 05 — 2026-11-30 — Especificação (`/speckit-specify`) e Planejamento (`/speckit-plan`) da `005-observabilidade-otel-grafana`

### Objetivo da Etapa
- Expandir o projeto com uma quinta especificação transversal (`005-observabilidade-otel-grafana`) para **observabilidade distribuída** (traces, métricas e logs inicialmente restritos a `ERROR` e `CRITICAL`/`FATAL`) utilizando **OpenTelemetry** e **Grafana LGTM Stack**, com **Docker Composes separados para desenvolvimento e produção**.

### Ações Executadas
1. Criação da branch `005-observabilidade-otel-grafana` via `.specify/scripts/bash/create-new-feature.sh` a partir de `004-integracao-terceirizada`.
2. Redação de `specs/005-observabilidade-otel-grafana/spec.md` (4 User Stories P1, 6 Edge Cases, 15 Requisitos Funcionais `FR-001`–`FR-015`, 5 artefatos de telemetria e 6 Critérios Mensuráveis `SC-001`–`SC-006`) + checklist 16/16 PASS.
3. Execução de `.specify/scripts/bash/setup-plan.sh --json` e elaboração de `research.md`, `data-model.md`, `contracts/observability-contracts.yaml`, `quickstart.md` e `plan.md` (*Constitution Check* 7/7 PASS).
4. Registro formal da decisão em `ADR-005-observabilidade-opentelemetry-grafana-lgtm.md`.

### Descobertas Técnicas Pré-Código (Evidência SDD)
1. **Beans manuais de `KafkaTemplate`:** nos 4 microserviços, `KafkaConfig` define beans explícitos de `KafkaTemplate`; sem chamar `template.setObservationEnabled(true)`, a propriedade `spring.kafka.template.observation-enabled` sozinha não injeta o header W3C `traceparent` nas mensagens Kafka.
2. **`RestClient` no `MetrikaApiClient`:** atualmente instancia `RestClient.builder()` diretamente; migrar para `RestClient.Builder` injetado pelo Spring Boot garante instrumentação automática de spans HTTP de saída ao Metrika.
3. **Filtro duplo de logs e zero exposição de `/actuator/prometheus`:** uso de push OTLP (`micrometer-registry-otlp` + `opentelemetry-logback-appender-1.0`) combinado com `ThresholdFilter(ERROR)` no Logback + `filter/logs_error_only` no OTel Collector garante contenção de volume e reduz superfície de ataque em produção.


---

## Sessão 05 (Continuação) — 2026-11-30 — Tarefas (`/speckit-tasks`) e Análise (`/speckit-analyze`) da `005-observabilidade-otel-grafana`

### Ações Executadas
1. Execução de `.specify/scripts/bash/setup-tasks.sh --json` e geração de `specs/005-observabilidade-otel-grafana/tasks.md` com **23 tarefas** (`T001`–`T023`) em **6 fases** sob TDD estrito.
2. Execução de `/speckit-analyze`:
   - **Cobertura de Requisitos (`FR-001`–`FR-015`):** 15/15 (**100%**).
   - **Cobertura de Métricas Customizadas (`data-model.md`):** 7/7 (**100%**).
   - **Cobertura de Resource Attributes e Artefatos (`dev` + `prod` + Grafana):** 4/4 atributos e 9/9 artefatos críticos (**100%**).
   - **Achados Críticos/Altos:** `0` (`0 CRITICAL`, `0 HIGH`, `0 MEDIUM`, `0 LOW`).


---

## Sessão 05 (Conclusão) — 2026-11-30 — Implementação TDD (`/speckit-implement`) da `005-observabilidade-otel-grafana`

### Execução e Evidências Empíricas
1. **Setup (`T001`–`T003`):**
   - Dependências OpenTelemetry + Micrometer (`spring-boot-starter-actuator`, `micrometer-tracing-bridge-otel`, `opentelemetry-exporter-otlp`, `micrometer-registry-otlp`, `opentelemetry-logback-appender-1.0:1.31.0-alpha`) adicionadas aos 4 microserviços sob governança do POM pai; rede `fabrica-net` adicionada ao `docker-compose.yml`.
2. **Ciclo TDD — RED → GREEN:**
   - **RED (`scheduling-service` + `integration-service`):** `8` testes de observabilidade escritos primeiro (`7` falhando como esperado antes da implementação e `1` unitário puro de `ThresholdFilter`).
   - **Implementação (`T005`–`T020`):**
     - **Traces:** OTLP + resource attributes (`service.name`, `service.namespace`, `service.version`, `deployment.environment`) nos 4 `application.yml`, `KafkaTemplate.setObservationEnabled(true)` nos 4 serviços + `spring.kafka.listener.observation-enabled=true` e `RestClient.Builder` injetado no `MetrikaApiClient`.
     - **Métricas:** 7 métricas customizadas de domínio (`fabrica.calibration.*` e `fabrica.integration.*`) instrumentadas via `MeterRegistry`, somadas às métricas RED/JVM/HikariCP/Kafka.
     - **Logs (`ERROR`/`CRITICAL`):** `SensitiveDataMaskingConverter`, `OtelLogbackConfig` e `logback-spring.xml` com `ThresholdFilter(${OTEL_LOG_LEVEL_THRESHOLD:-ERROR})` nos 4 serviços + `log.error(...)` sanitizado nas falhas de booking/polling/consumo Kafka.
     - **Infraestrutura Segregada (`dev` vs `prod`):** `docker-compose.observability.dev.yml` (`infra/observability/dev/*`), `docker-compose.observability.prod.yml` (`infra/observability/prod/*` + `.env.observability.prod.example`) e provisionamento Grafana (`datasources.yaml` correlacionado + 2 dashboards JSON).
   - **Validação Composes (`docker compose config -q`):** `docker-compose.yml`, `docker-compose.observability.dev.yml` e `docker-compose.observability.prod.yml` aprovados (confirmando recusa de `prod` quando `GRAFANA_ADMIN_USER`/`GRAFANA_ADMIN_PASSWORD` não são informados).
   - **GREEN (`mvn test -B` em todos os 4 microserviços):**
     - `IAM Service`: **13/13** verdes
     - `Equipment Service`: **8/8** verdes
     - `Scheduling Service`: **7/7** verdes (5 funcionais + 2 observabilidade)
     - `Integration Service`: **13/13** verdes (7 funcionais + 6 observabilidade)
     - **Total monorepo:** **41/41 testes verdes**, `0` falhas, `0` erros, `0` skips e `0` retrabalhos arquiteturais pós-codificação (**BUILD SUCCESS**).
3. **Fechamento:** Todas as `23/23` tarefas marcadas `[X]` em `specs/005-observabilidade-otel-grafana/tasks.md` (**5/5 Specs concluídas**, `136/136` tarefas).

### Teste Ao Vivo Ponta a Ponta (Containers Reais + 4 Microserviços)
- Subidos em conjunto `docker-compose.yml` (`postgres:16-alpine` + `apache/kafka:3.7.0`) e `docker-compose.observability.dev.yml` (`otel-collector-contrib:0.114.0`, `tempo:2.6.1`, `prometheus:v2.55.1`, `loki:3.2.1`, `grafana:11.3.0`) + os 4 microserviços Spring Boot em execução simultânea (`8081`–`8084`).
- **Ajustes detectados no teste ao vivo (corrigidos imediatamente em `dev` e `prod`):**
  1. Em `prom/prometheus:v2.55.1`, a flag CLI do receptor OTLP é `--enable-feature=otlp-write-receiver` (em vez de `--web.enable-otlp-receiver`, exclusivo da `v3.0+`).
  2. O `micrometer-registry-otlp` (1.12) exporta timers com sufixo `_milliseconds_*` (`http_server_requests_milliseconds_*` e `fabrica_integration_polling_cycles_milliseconds_*`); dashboards Grafana atualizados para as séries exatas.
- **Evidência de Correlação Ponta a Ponta:** um único `trace_id` (`4b2d982d6c83a5b4cd242a147c06128f`) encadeou no Tempo 11 spans atravessando `scheduling-service` (HTTP `POST /api/v1/monitoramento/executar`) → Kafka (`scheduling.calibration.commands`) → `integration-service` → chamada HTTP externa ao Metrika (`STATUS_CODE_ERROR`) → Kafka (`integration.calibration.events` + `integration.calibration.dlq`) → compensação no `scheduling-service`; no Prometheus, todas as métricas HTTP/JVM e customizadas (`fabrica_*`) foram ingeridas; no Loki, **100% dos registros foram `ERROR` (`0` `DEBUG`/`INFO`/`WARN`, `0` vazamentos de segredo)** correlacionados ao mesmo `trace_id`.


---

## Sessão 06 — 2026-11-30 — Revisão Sênior Pós-Merge e Especificação/Plano (`006-hardening-arquitetural-producao`)

### Objetivo da Etapa
- Após a aprovação e reintegração dos PRs (`fabrica-backend` PR #4 e `tcc1` PR #13) na `main`, realizou-se uma revisão crítica de Engenharia de Software Sênior sobre toda a base (`10.831` LOC de produção + `3.922` LOC de testes), convertida em uma sexta especificação SDD dedicada ao hardening para produção.

### Achados da Revisão Sênior Convertidos em Spec (`006-hardening-arquitetural-producao`)
1. **P0 — Contratos & RFC 7807:** `PageResponse` divergente no `integration-service` (`content` vs `{data, meta}`) e ausência de `@ExceptionHandler(Exception.class)` catch-all `500` em `application/problem+json`.
2. **P0 — Persistência & Performance:** ausência de migrações versionadas (**Flyway**) e paginação em memória + `2N` queries no `PainelVencimentoService` (~2.447 queries para 1.223 instrumentos), além de `N+1` em `InstrumentoService`, `AgendamentoService` e `CertificadoService`.
3. **P0/P1 — Mensageria Kafka:** *dual-write* sem **Transactional Outbox**, consumidores engolindo exceções sem `DefaultErrorHandler`/`DeadLetterPublishingRecoverer` (`.DLT`) e falta de guarda de ordem temporal (`updatedAt`) no `SnapshotSyncService`.
4. **P1 — Segurança & Escala:** falta de `application-prod.yml` *fail-fast* (sem segredos default, `ddl-auto: validate`, access token `15 min`), ausência de CORS, falta de RBAC `ADMINISTRADOR` em endpoints operacionais globais e ausência de **ShedLock** nos jobs `@Scheduled`.
5. **P2 — Modularidade & Entrega:** duplicação de infraestrutura técnica nos 4 serviços (extração de `fabrica-platform-common` sem domínio), ausência de `Dockerfile` multi-stage non-root e pipeline GitHub Actions CI.

### Ações Executadas
1. Sincronização de `main` em ambos os repositórios e criação da branch `006-hardening-arquitetural-producao` (`fabrica-backend`) e `docs/sdd-spec-006-hardening` (`tcc1`).
2. Elaboração de `specs/006-hardening-arquitetural-producao/` (`spec.md`, `checklists/requirements.md` 16/16, `research.md`, `data-model.md`, `contracts/hardening-contracts.yaml`, `quickstart.md`, `plan.md` com *Constitution Check* 7/7 PASS) e `ADR-006`.


---

## Sessão 06 (Continuação) — 2026-11-30 — Tarefas (`/speckit-tasks`) e Análise (`/speckit-analyze`) da `006-hardening-arquitetural-producao`

### Ações Executadas
1. Execução de `.specify/scripts/bash/setup-tasks.sh --json` e geração de `specs/006-hardening-arquitetural-producao/tasks.md` com **22 tarefas** (`T001`–`T022`) em **6 fases** sob TDD estrito.
2. Execução de `/speckit-analyze`:
   - **Cobertura de Requisitos (`FR-001`–`FR-016`):** 16/16 (**100%**).
   - **Cobertura de Campos (`OutboxEvent.*` + `shedlock.*`):** 14/14 (**100%**).
   - **Cobertura de Itens Críticos de Hardening:** 11/11 (**100%**).
   - **Achados Críticos/Altos:** `0` (`0 CRITICAL`, `0 HIGH`, `0 MEDIUM`, `0 LOW`).


---

## Sessão 06 (Conclusão) — 2026-11-30 — Implementação TDD (`/speckit-implement`) da `006-hardening-arquitetural-producao`

### Execução e Evidências Empíricas
1. **Módulo Técnico Comum (`fabrica-platform-common`, `T001`–`T004`):**
   - Criado módulo Maven técnico puro (zero entidades/regras de domínio, preservando o Princípio II da Constitution) contendo `PageResponse<T>` (`{data, meta}`), `ProblemDetailFactory`, `SensitiveDataMaskingConverter`, `AuthenticatedActor` e `JwtTokenValidator`, com `PlatformCommonTest` (`4/4` verdes).
2. **Contratos REST & RFC 7807 (`US1`, `T005`–`T007`):**
   - Unificado `PageResponse<T>` (`{data, meta}`) no `integration-service` e atualizado `specs/004-integracao-terceirizada/contracts/integration-openapi.yaml`.
   - Adicionado `@ExceptionHandler(Exception.class)` nos 4 `GlobalExceptionHandler` retornando `HTTP 500` em `application/problem+json` (`https://fabrica.local/problems/internal-error`) + `log.error` sanitizado sem vazar stack trace.
3. **Migrações Flyway & Performance SQL (`US2`, `T008`–`T011`):**
   - Criados `V1__init.sql` nos 4 microserviços (incluindo `outbox_events`, `shedlock` e índice único parcial `uq_agendamento_aberto_instrumento` no `scheduling_db`).
   - Refatorado `PainelVencimentoService.list` para filtragem e paginação inteiramente em SQL (`Specification` + `PageRequest`) com batch loading (`findAllById` e `findInstrumentoIdsWithOpenBooking`), eliminando paginação em memória e queries `2N`/`N+1` em `PainelVencimentoService`, `InstrumentoService`, `AgendamentoService` e `CertificadoService`.
4. **Confiabilidade Kafka (`US3`, `T012`–`T016`):**
   - Implementado **Transactional Outbox** (`OutboxStatus`, `OutboxEvent`, `OutboxEventRepository`, `OutboxRelayService` com `@SchedulerLock`) em `scheduling-service` e `integration-service`, e callbacks `.whenComplete` com métrica `fabrica.kafka.publish.errors` nos 4 publishers.
   - Configurado `DefaultErrorHandler` (`FixedBackOff`) + `DeadLetterPublishingRecoverer` (`<topic>.DLT`) em `scheduling-service` e `integration-service`, removendo `try/catch` que engoliam exceções nos consumidores.
   - Implementada guarda de ordenação temporal (`updatedAt`) nos 4 handlers de `SnapshotSyncService`.
5. **Segurança, Prod Fail-Fast, Dockerfiles e CI (`US4`/`US5`, `T017`–`T020`):**
   - Configurado CORS (`app.cors.allowed-origins`) nos 4 `SecurityConfig`, RBAC `hasRole("ADMINISTRADOR")` em `POST /api/v1/monitoramento/executar` e `POST /api/v1/integracoes/sincronizar`, e **ShedLock JDBC** (`ShedLockConfig` + `@SchedulerLock`) nos schedulers de monitoramento, polling e relay de Outbox.
   - Criados `application-prod.yml` *fail-fast* nos 4 serviços (sem fallback de `JWT_SECRET`/`DB_PASSWORD`/`IAM_SEED_ADMIN_PASSWORD`, `ddl-auto: validate`, `spring.flyway.enabled: true` e `jwt.expiration: 900000` no IAM), 4 `Dockerfile` multi-stage non-root (`eclipse-temurin:21-jre-alpine`, usuário `fabrica`, `HEALTHCHECK`) e pipeline `.github/workflows/ci.yml`.
6. **Bug Real Capturado pela Suíte de Integração (Evidência Empírica TDD):**
   - Durante a verificação final, `SchedulingKafkaSagaIntegrationTest` detectou um defeito sutil na guarda temporal de `SnapshotSyncService`: como as entidades de snapshot inicializam `updatedAt = Instant.now()` no construtor, `isStaleEvent` comparava o timestamp de criação do evento com o instante de criação da instância vazia em memória, descartando snapshots inéditos com timestamp alguns milissegundos anterior. A correção restringiu a guarda `isStaleEvent` exclusivamente a snapshots já existentes no banco (`existing.isPresent()`).
7. **Verificação Final (`T021` — `mvn test -B` completo nos 5 módulos + 3 Composes):**
   - `Fabrica Platform Common`: **4/4** verdes (`3.3s`)
   - `IAM Service`: **13/13** verdes (`28.6s`)
   - `Equipment Service`: **8/8** verdes (`27.1s`)
   - `Scheduling Service`: **15/15** verdes (`42.5s`, incluindo `HardeningPersistenceAndQueryTest`, `KafkaReliabilityAndOrderTest` com DLT real em `@EmbeddedKafka`, `SecurityAndInfraHardeningTest` e `SchedulingKafkaSagaIntegrationTest`)
   - `Integration Service`: **16/16** verdes (`32.2s`, incluindo `HardeningRestContractTest` e `IntegracaoControllerTest` validando `{data, meta}` + RFC 7807 `500` + RBAC `403` + CORS)
   - **Total monorepo:** **56/56 testes verdes** (`+15` novos testes de hardening), `0` falhas, `0` erros, `0` skips (`BUILD SUCCESS` em `02:14 min`), e `3/3` Docker Composes validados (confirmando *fail-fast* em `prod` sem credenciais).
8. **Fechamento:** Todas as `22/22` tarefas marcadas `[X]` em `specs/006-hardening-arquitetural-producao/tasks.md` (**6/6 Specs concluídas**, `158/158` tarefas no total).


---

## Sessão 07 — 2026-11-30 — Auditoria de Completude Funcional e Especificação/Plano (`007-gateway-notificacoes-fechamento-fluxo`)

### Objetivo da Etapa
- Realizar auditoria de completude ponta a ponta frente ao Plano do TCC e à planilha `AN-NR-MAN-1001` após o push da Spec `006`, e elaborar a Spec `007` + Plano Técnico cobrindo os 5 itens práticos de fechamento do fluxo + expansão arquitetural com **API Gateway** (`api-gateway`) e **Notificações por E-mail/Mensageria Externa** (`notification-service`).

### Ações Executadas
1. Criação das branches `007-gateway-notificacoes-fechamento-fluxo` (`fabrica-backend`, via `.specify/scripts/bash/create-new-feature.sh --number 7`) e `docs/sdd-spec-007-gateway-notificacoes` (`tcc1`).
2. Inspeção direta do `system-api-mock` confirmando:
   - `GET /api/v1/calibracoes/{id}/certificado` exige autenticação Bearer do Metrika (justificando proxy autenticado no `integration-service`);
   - `DELETE /api/v1/calibracoes/{id}` retorna `204 No Content` com exclusão lógica e recálculo do resumo do equipamento (viabilizando propagação idempotente de `CancelExternalCalibrationCommand`).
3. Elaboração completa de `specs/007-gateway-notificacoes-fechamento-fluxo/`:
   - `spec.md` (7 User Stories P1–P2, 6 Edge Cases, 18 Requisitos Funcionais `FR-001`–`FR-018`, 5 Entidades/Artefatos-Chave, 8 Critérios Mensuráveis `SC-001`–`SC-008`);
   - `checklists/requirements.md` (16/16 PASS);
   - `research.md`, `data-model.md`, `contracts/spec007-openapi.yaml`, `contracts/spec007-events.json`, `quickstart.md` e `plan.md`.
4. Registro de `ADR-007-api-gateway-notificacoes-e-fechamento-fluxo.md` com proposta formal de emenda **Constitution `v1.1.0`** (`MINOR`) para aprovação humana antes da geração de tarefas e implementação.


---

## Sessão 07 (Continuação) — 2026-11-30 — Emenda `Constitution v1.1.0`, Tarefas (`/speckit-tasks`) e Análise (`/speckit-analyze`) da `007-gateway-notificacoes-fechamento-fluxo`

### Ações Executadas
1. Após revisão e aprovação humana da Spec `007`, Plano Técnico e `ADR-007`, aplicou-se formalmente a emenda `MINOR` **Constitution `v1.1.0`** em `.specify/memory/constitution.md` (expandindo o Princípio II e o escopo para `api-gateway` stateless + `notification-service` com `notification_db` isolado) e atualizou-se `ADR-007` para status `Aceito`.
2. Execução de `.specify/scripts/bash/setup-tasks.sh --json` e geração de `specs/007-gateway-notificacoes-fechamento-fluxo/tasks.md` com **28 tarefas** (`T001`–`T028`) organizadas em **9 fases** sob TDD estrito.
3. Execução de `/speckit-analyze` (verificação automatizada de consistência cruzada):
   - **Cobertura de Requisitos (`FR-001`–`FR-018`):** 18/18 (**100%**).
   - **Cobertura de User Stories (`US1`–`US7`):** 7/7 (**100%**).
   - **Cobertura de Artefatos, Entidades, Endpoints e Eventos Críticos:** 30/30 (**100%**).
   - **Alinhamento com `Constitution v1.1.0`:** 7/7 princípios **PASS** (`0` issues críticos/altos).


---

## Sessão 07 (Conclusão) — 2026-11-30 — Implementação TDD (`/speckit-implement`) da `007-gateway-notificacoes-fechamento-fluxo`

### Execução e Evidências Empíricas
1. **Governança Multi-Módulo & Infra (`T001`–`T003`, `T025`–`T026`):**
   - POM pai atualizado para **7 módulos executáveis/biblioteca** (`fabrica-platform-common`, `iam-service`, `equipment-service`, `scheduling-service`, `integration-service`, `notification-service`, `api-gateway`), adicionando BOM `spring-cloud-dependencies:2023.0.3` e `poi-ooxml:5.2.5`.
   - `infra/postgres/init-databases.sql` expandido para 5 bancos isolados (`+ notification_db`); criados `infra/metrika/Dockerfile` (Python 3.11-slim + FastAPI/Uvicorn) e `docker-compose.stack.yml` (PostgreSQL 5 DBs, Kafka KRaft, Mailpit `1025`/`8025`, `metrika-mock`, 5 microserviços e `api-gateway:8080` na rede `fabrica-net`), além da atualização dos 4 `Dockerfile` existentes e de `.github/workflows/ci.yml`.
2. **Fechamento Funcional do Fluxo de Calibração (`US1`–`US4` e `US7`, `T004`–`T015`, `T023`–`T024`):**
   - **`US1` (Proxy Autenticado de PDF):** `GET /api/v1/integracoes/{agendamentoId}/certificado/pdf` no `integration-service` validando JWT + `filialId`, baixando do Metrika com reauth `401` e retry `5xx`, gravando `LogIntegracao(PDF_DOWNLOADED)` e retornando `application/pdf`; campo `downloadPdfPath` adicionado ao `CertificadoResponse`.
   - **`US2` (Cancelamento Propagado):** `AgendamentoService.cancelar` publica `CancelExternalCalibrationCommand` via Transactional Outbox quando o status anterior é `SOLICITACAO_ENVIADA` ou `AGENDADO_TERCEIRIZADA`; `integration-service` aciona `DELETE /api/v1/calibracoes/{id}` (tratando `204`/`404` como idempotente), marca `StatusIntegracao.CANCELADA` (cessando polling), registra `LogIntegracao(BOOKING_CANCELLED)` e publica `BookingCancelled`.
   - **`US3` (Rigor Metrológico `APROVADO` vs `REPROVADO`):** `SagaOrchestratorService` deixou de avançar `dataProximaCalibracao` na coleta (`CertificateCollected`) e ignora `CertificateCollected` após `CANCELADO`; `CertificadoService.validar` avança `dataUltimaCalibracao`/`dataProximaCalibracao`/`ultimoNumeroCertificado` exclusivamente em `APROVADO` e, em `REPROVADO` com `reagendarCorretiva == true`, preserva o alerta no painel e abre agendamento corretivo `PENDENTE_APROVACAO`.
   - **`US4` (Parâmetro Dinâmico `DIAS_ANTECEDENCIA_AVISO`):** `equipment-service` valida inteiro `> 0` (`422` em valor inválido) e publica `ParameterUpdated` em `equipment.parameter.events`; `scheduling-service` replica via Flyway `V2__parametro_snapshots.sql` + `ParametroSnapshotResolver` (precedência filial → global → `30`) em `PainelVencimentoService` e `VencimentoMonitorService` (que também emite `CalibrationDueDetected`).
   - **`US7` (Importação `AN-NR-MAN-1001`):** `POST /api/v1/instrumentos/importacao` (`ADMINISTRADOR`) processando `.xlsx` (Apache POI, abas `SEMESTRAL`/`ANUAL`) e `.csv` UTF-8, criando `Departamento`/`EmpresaTerceirizada` ausentes, fazendo upsert idempotente por `(filialId, tag)` e propagando datas iniciais ao `SnapshotSyncService`.
3. **Expansão Arquitetural (`US5` `api-gateway` e `US6` `notification-service`, `T016`–`T022`):**
   - **`api-gateway` (porta `8080`, Spring Cloud Gateway WebFlux/Netty):** roteamento declarativo para os 5 serviços, pré-validação JWT na borda (`401` RFC 7807 reutilizando `JwtTokenValidator` do `fabrica-platform-common`), rate limiting em memória (`429` RFC 7807), tratamento de downstream indisponível (`503`/`504` RFC 7807), `X-Correlation-Id`, CORS global, OTel, `application-prod.yml` *fail-fast* e `Dockerfile` non-root.
   - **`notification-service` (porta `8085`, `notification_db` + Flyway `V1__init.sql`):** consumo idempotente com DLT de `iam.technician.events` (`destinatario_snapshots`), `scheduling.calibration.events` e `integration.calibration.events`; disparo SMTP (`JavaMailSender`/Mailpit em dev, SMTP autenticado *fail-fast* em prod) e Webhook HTTP (`RestClient` + `X-Webhook-Secret` mascarado); métrica `fabrica.notifications.sent`; endpoints `/api/v1/notificacoes` (`{data, meta}` + `POST /{id}/reenviar` `ADMINISTRADOR`) e CRUD `/api/v1/canais-notificacao` (`ADMINISTRADOR`).
4. **Achados Técnicos Capturados pelo Ciclo TDD (Evidências Empíricas):**
   - Em `api-gateway`, a presença de `src/test/resources/application.yml` sombreava `src/main/resources/application.yml` (ocultando rotas declarativas e CORS reais no teste); substituir por `@TestPropertySource` garantiu validação direta das rotas de produção e revelou que falhas DNS/conexão do Reactor Netty propagam `java.io.IOException` (mapeado para `503 Service Unavailable` RFC 7807 no `GatewayErrorWebExceptionHandler`).
   - Em `scheduling-service`, testes que verificam gravação em `outbox_events` via `@TransactionalEventListener(BEFORE_COMMIT)` exigem execução fora de `@Transactional` na classe de teste para disparar o commit real antes da asserção.
5. **Verificação Final (`T027` — `mvn test -B` nos 7 módulos + 4 Docker Composes):**
   - `Fabrica Platform Common`: **4/4** verdes (`2.2s`)
   - `IAM Service`: **13/13** verdes (`19.4s`)
   - `Equipment Service`: **10/10** verdes (`19.9s`, `+2` testes em `Spec007EquipmentImportAndParameterTest`)
   - `Scheduling Service`: **18/18** verdes (`32.0s`, `+3` testes em `Spec007SchedulingFlowTest`)
   - `Integration Service`: **18/18** verdes (`24.5s`, `+2` testes em `CertificatePdfAndCancelTest`)
   - `Notification Service`: **2/2** verdes (`18.7s`, `NotificationServiceEndToEndTest` com `@EmbeddedKafka` + SMTP + Webhook HTTP real)
   - `API Gateway`: **7/7** verdes (`11.3s`, `ApiGatewayRoutingAndSecurityTest` com downstream HTTP real)
   - **Total monorepo:** **72/72 testes verdes** (`+16` novos testes na Spec `007`), `0` falhas, `0` erros, `0` skips (`BUILD SUCCESS` em `02:08 min`), e **4/4 Docker Composes validados** (`docker-compose.yml`, `docker-compose.stack.yml`, `docker-compose.observability.dev.yml` e `docker-compose.observability.prod.yml` com verificação *fail-fast* sem credenciais).
6. **Fechamento (`T028`):** Todas as `28/28` tarefas marcadas `[X]` em `specs/007-gateway-notificacoes-fechamento-fluxo/tasks.md` (**7/7 Specs concluídas**, `186/186` tarefas no total).
