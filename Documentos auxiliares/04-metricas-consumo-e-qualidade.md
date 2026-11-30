# Métricas Empíricas de Consumo, Esforço e Qualidade — Estudo SDD

Este documento registra os indicadores quantitativos e qualitativos coletados em cada fase do **GitHub Spec Kit** no projeto `fabrica-backend`, subsidiando a avaliação da metodologia SDD no TCC.

> **Instrução de preenchimento de consumo de tokens:** As colunas de turnos, artefatos, linhas, ambiguidades e testes são preenchidas diretamente a cada sessão. A coluna **Tokens (Painel/CLI)** fica reservada para registro do total exato reportado pela interface/billing da plataforma ao término de cada sessão, garantindo rigor contábil caso a banca solicite dados de custo computacional.

---

## 1. Registro por Etapa do Ciclo SDD

| Data | Spec / Escopo | Fase SDD | Modelo de IA | Turnos de Interação | Tokens (Painel/CLI) | Artefatos Gerados / Alterados | Ambiguidades Resolvidas Pré-Código | Retrabalhos Pós-Código | Testes (Passando / Total) | Observações |
|---|---|---|---|---:|---:|---|---:|---:|---|---|
| 2026-11-29 | `sdd/speckit-setup` | Diagnóstico + Setup + `constitution` | Gemini (Antigravity) | 5 | *(preencher do painel)* | `.specify/memory/constitution.md`, infra `.specify/` + `.agents/`, 9 docs em `tcc1/Documentos auxiliares/` | 5 *(branch baseline, topologia 4 serviços, stack 3.2+PG, polling vs webhook, escopo ERP v1)* | 0 | N/A *(fase de governança — Scope Guard)* | Detectou erro de chave `--integration agy` e 3 divergências arquiteturais antes de qualquer linha de código |
| 2026-11-29 | `001-iam-instrumentadores` | `specify` | Gemini (Antigravity) | 1 | *(preencher do painel)* | `specs/001-iam-instrumentadores/spec.md` (18 FRs, 4 USs, 5 SCs), `checklists/requirements.md` (16/16 OK), `.specify/feature.json` | 4 *(inativação lógica, proteção último admin, unicidade case-insensitive, nomenclatura perfis)* | 0 | N/A *(fase de especificação)* | Spec 100% agnóstica de tecnologia; todos os 16 itens do checklist aprovados na iteração 1 |
| 2026-11-29 | `001-iam-instrumentadores` | `plan` | Gemini (Antigravity) | 1 | *(preencher do painel)* | `plan.md`, `research.md`, `data-model.md`, `contracts/iam-openapi.yaml`, `contracts/iam-technician-events.json`, `quickstart.md` | 3 *(falta de JwtFilter no legado, separação ACCESS/REFRESH, senha seed < 6 chars)* | 0 | N/A *(fase de planejamento)* | Constitution Check aprovado pré e pós-design; contratos OpenAPI 3.1 e JSON Schema validados |
| 2026-11-29 | `001-iam-instrumentadores` | `tasks` + `analyze` | Gemini (Antigravity) | 1 | *(preencher do painel)* | `specs/001-iam-instrumentadores/tasks.md` (34 tarefas em 7 fases TDD) + relatório `/speckit-analyze` | 0 *(cobertura 100%: 18/18 FRs, 12/12 campos, 0 issues críticos)* | 0 | N/A *(pré-implementação)* | Pronto para `/speckit-implement` |
| 2026-11-29 | `001-iam-instrumentadores` | `implement` | Gemini (Antigravity) | 1 | *(preencher do painel)* | POM pai, `docker-compose.yml`, `init-databases.sql`, 34 arquivos Java produção + 6 classes de teste (`iam-service`), `tasks.md` (34/34 `[X]`) | 0 *(zero novas ambiguidades na codificação)* | 0 | **13 / 13** *(RED: 5/13 -> GREEN: 13/13 na 1ª tentativa)* | Compilou e passou 100% na 1ª passagem GREEN (incluindo `@EmbeddedKafka` e reactor multi-módulo) |
| 2026-11-29 | `002-cadastros-equipamentos` | `specify` | Gemini (Antigravity) | 1 | *(preencher do painel)* | `specs/002-cadastros-equipamentos/spec.md` (16 FRs, 4 USs, 5 SCs), `checklists/requirements.md` (16/16 OK) | 5 *(eventos só para automáticos no legado, falta de Departamento, periodicidade/classificações ausentes, CRUD/RBAC ausentes, integridade na inativação)* | 0 | N/A *(fase de especificação)* | Validada diretamente sobre 1.223 registros reais da planilha `AN-NR-MAN-1001` |
| 2026-11-29 | `002-cadastros-equipamentos` | `plan` | Gemini (Antigravity) | 1 | *(preencher do painel)* | `plan.md`, `research.md`, `data-model.md`, `contracts/equipment-openapi.yaml` (11 paths), `contracts/equipment-events.json` (12 eventos), `quickstart.md` | 0 *(alinhado integralmente ao padrão da Spec 001)* | 0 | N/A *(fase de planejamento)* | Constitution Check aprovado pré e pós-design; contratos OpenAPI 3.1 e JSON Schema validados |
| 2026-11-29 | `002-cadastros-equipamentos` | `tasks` + `analyze` | Gemini (Antigravity) | 1 | *(preencher do painel)* | `specs/002-cadastros-equipamentos/tasks.md` (29 tarefas em 7 fases TDD) + relatório `/speckit-analyze` | 0 *(cobertura 100%: 16/16 FRs, 100% campos do data-model, 0 issues)* | 0 | N/A *(pré-implementação)* | Pronto para `/speckit-implement` |
| 2026-11-29 | `002-cadastros-equipamentos` | `implement` | Gemini (Antigravity) | 1 | *(preencher do painel)* | `equipment-service` completo (7 entidades, 7 repos, 15 DTOs, 5 services, 6 controllers, JWT stateless, RFC 7807, Kafka 4 tópicos, 8 suítes de teste), `tasks.md` (29/29 `[X]`) | 1 *(conflito de bean com `messaging/KafkaProducerConfig` legado removido na limpeza)* | 0 | **21 / 21** monorepo *(8/8 equipment + 13/13 iam)* | `mvn test` completo no monorepo passou 100% na 1ª tentativa GREEN |
| 2026-11-29 | `003-agendamento-certificados` | `specify` | Gemini (Antigravity) | 1 | *(preencher do painel)* | `specs/003-agendamento-certificados/spec.md` (16 FRs, 4 USs, 5 SCs), `checklists/requirements.md` (16/16 OK) | 4 *(fallback sem terceirizada padrão, unicidade de agendamento aberto, idempotência via EventoProcessado, imutabilidade pós-validação)* | 0 | N/A *(fase de especificação)* | Spec 100% agnóstica de tecnologia cobrindo todas as colunas de calibração/certificado da `AN-NR-MAN-1001` |
| 2026-11-29 | `003-agendamento-certificados` | `plan` | Gemini (Antigravity) | 1 | *(preencher do painel)* | `plan.md`, `research.md`, `data-model.md`, `contracts/scheduling-openapi.yaml` (11 paths), `contracts/scheduling-events.json` (5 eventos Saga), `quickstart.md` | 0 *(alinhado integralmente às Specs 001/002 e já travando contrato da Spec 004)* | 0 | N/A *(fase de planejamento)* | Constitution Check aprovado pré e pós-design; contratos OpenAPI 3.1 e JSON Schema validados |
| 2026-11-29 | `003-agendamento-certificados` | `tasks` + `analyze` | Gemini (Antigravity) | 1 | *(preencher do painel)* | `specs/003-agendamento-certificados/tasks.md` (26 tarefas TDD) + relatório `/speckit-analyze` | 0 *(cobertura 100%: 16/16 FRs, 81/81 campos do data-model, 0 issues)* | 0 | N/A *(pré-implementação)* | Pronto para `/speckit-implement` |
| 2026-11-30 | `003-agendamento-certificados` | `implement` | Gemini (Antigravity) | 1 | *(preencher do painel)* | Novo módulo `scheduling-service` completo (7 entidades, 7 repos, 9 DTOs, 6 services, 2 consumidores Kafka, 5 controllers, 5 suítes de teste), `tasks.md` (26/26 `[X]`) | 0 *(zero novas ambiguidades na codificação)* | 0 | **26 / 26** monorepo *(13 iam + 8 equipment + 5 scheduling)* | RED (1/5) → GREEN (5/5 + 26/26 monorepo) na 1ª passagem sem erros de compilação |
| *(futura)* | `004-integracao-terceirizada` | `specify` → `implement` | — | — | — | — | — | — | — | ACL REST/JWT + Polling no Metrika (`system-api-mock`) |

---

## 2. Catálogo de Ambiguidades e Divergências Detectadas Antes da Codificação

| ID | Data | Fase em que foi detectada | Descrição da Ambiguidade / Divergência | Impacto Evitado | Resolução Documentada |
|---|---|---|---|---|---|
| AMB-001 | 2026-11-29 | Diagnóstico / Brainstorming | Arquitetura anterior previa recebimento de certificados via **Webhook**, mas o `system-api-mock` (Metrika) não implementa webhooks. | Implementação de endpoint webhook inútil e retrabalho na comunicação entre `integration-service` e mock. | ADR-004 (Polling periódico + endpoint de sincronização sob demanda). |
| AMB-002 | 2026-11-29 | Diagnóstico / Brainstorming | Conflito de stack no repositório: `pom.xml` raiz em Spring Boot `4.1.0` + PostgreSQL vs. submódulos em Spring Boot `3.2.0` + H2. | Falhas de build/dependência e inconsistência entre microserviços. | ADR-003 e Constitution (Spring Boot `3.2.x`, POM multi-módulo, PostgreSQL em dev, H2 em testes). |
| AMB-003 | 2026-11-29 | Diagnóstico / Brainstorming | `Instrumento.area` estava modelado como `String` livre na `main`, sem entidade/CRUD de Departamentos/Áreas nem CRUD de Instrumentadores. | Retrabalho de schema e quebra de contratos para a tela de cadastros da Fábrica. | Constitution + Specs `001` e `002`. |
| AMB-004 | 2026-11-29 | Diagnóstico / Brainstorming | Escopo da exportação ao ERP SAP indefinido para a v1 acadêmica (sem mock do SAP disponível). | Bloqueio de entrega por dependência externa inexistente. | ADR-002 (evento `CalibrationConcluded` especificado; adaptador SAP fora da v1). |
| AMB-005 | 2026-11-29 | Diagnóstico / Brainstorming | Alterações locais não commitadas em `feature/scheduling-service` misturadas ao início do SDD. | Perda de histórico ou contaminação da linha de base comparativa do TCC. | ADR-001 (commit WIP `9f3aba5` + nova branch `sdd/speckit-setup` a partir da `main`). |

---

## 3. Indicadores Consolidados (Atualizar ao Final de Cada Spec)

- **Total de Specs concluídas:** `3 / 4` (`001`, `002` e `003` concluídas)
- **Total de ADRs registrados:** `4`
- **Total de ambiguidades resolvidas antes do código:** `22`
- **Total de retrabalhos arquiteturais pós-codificação (fase SDD):** `0`
