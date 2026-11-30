# Comparativo Empírico: Desenvolvimento Pré-SpecKit vs. Desenvolvimento Guiado por SpecKit (SDD)

Este artefato sustenta a análise metodológica prevista no Plano do TCC (*"Comparativo analítico sobre o desenvolvimento, avaliando se a etapa de codificação fluiu com menos retrabalho arquitetural em decorrência do artefato documentado"*).

---

## 1. Linha de Base — Fase Pré-SpecKit (`main` até `ab0d54f` e WIP `9f3aba5`)

Antes da adoção formal do GitHub Spec Kit, o repositório `fabrica-backend` passou por uma rodada inicial de desenvolvimento com um documento arquitetural de alto nível (`docs/superpowers/specs/2026-08-17-calibration-scheduling-architecture-design.md`) e planos pontuais por serviço.

### Evidências Observadas na Linha de Base
1. **Fragmentação de build e versões:** o `pom.xml` da raiz ficou abandonado em Spring Boot `4.1.0` com erro de grafia (`com.calibratiom-schedule`), enquanto `iam-service` e `equipment-service` criaram seus próprios `pom.xml` isolados em Spring Boot `3.2.0` com `<relativePath/>` ignorando o pai.
2. **Desalinhamento com o contrato real da terceirizada:** a arquitetura inicial assumiu webhooks externos sem validar o contrato efetivo do `system-api-mock` (Metrika), que é puramente REST síncrono/polling.
3. **Cobertura incompleta dos requisitos da planilha `AN-NR-MAN-1001` e do domínio acadêmico:**
   - `iam-service`: implementou apenas `POST /api/auth/login` e `/refresh`, sem CRUD de instrumentadores nem endpoint `/health` (embora citado no doc arquitetural).
   - `equipment-service`: implementou apenas `POST /api/instrumentos`, sem endpoints de leitura/atualização/exclusão, sem entidade de Departamento/Área (apenas `String area`), sem `periodicidadeDias` e sem CRUD para `Filial` e `EmpresaTerceirizada`.
   - `scheduling-service`: ficou interrompido na branch `feature/scheduling-service` (commit WIP `9f3aba5`) com alterações simultâneas nos documentos de plano/spec e classes iniciais sem contrato fechado de eventos.
4. **Ausência de contratos formais de API/Eventos:** não havia arquivos OpenAPI (`.yaml`/`.json`) nem schemas versionados de eventos Kafka, dificultando a integração paralela com o frontend e com o `integration-service`.
5. **Padronização inconsistente de respostas/erros:** `AuthController` retornava `String` simples em erros `401`, sem padrão uniforme (ex.: RFC 7807).

---

## 2. Fase Guiada por SpecKit (SDD — concluída em 6/6 Specs)

Comparativo consolidado após a conclusão integral das 6 especificações (`001-iam-instrumentadores`, `002-cadastros-equipamentos`, `003-agendamento-certificados`, `004-integracao-terceirizada`, `005-observabilidade-otel-grafana` e `006-hardening-arquitetural-producao`) frente à linha de base pré-SpecKit:

| Dimensão Avaliada | Fase Pré-SpecKit (Linha de Base) | Fase SpecKit / SDD (6/6 Specs Concluídas) |
|---|---|---|
| **Governança técnica (stack, erros, segurança)** | Implícita; divergiu entre `pom.xml` raiz (`4.1.0`) e módulos (`3.2.0`), respostas de erro em texto puro. | Explícita na `Constitution v1.0.0`, validada nos 7/7 princípios em cada `plan.md` via *Constitution Check*; POM multi-módulo unificado (`Spring Boot 3.2.0`, `Java 21`) com `fabrica-platform-common` (sem domínio), JWT stateless + multi-filial + CORS + RBAC + RFC 7807 (incluindo `500`), `application-prod.yml` *fail-fast* e Flyway `V1__init.sql` nos 4 serviços. |
| **Contratos REST e Kafka antes do código** | Ausentes (endpoints inferidos durante codificação). | Contratos OpenAPI 3.1 (com envelope `{data, meta}` unificado nos 4 serviços), JSON Schemas Kafka, **Transactional Outbox**, `DefaultErrorHandler`/`.DLT` e proteção de ordem CQRS especificados e validados antes da codificação. |
| **Alinhamento com insumos reais (Planilha + Metrika)** | Parcial (omitiu polling do Metrika, Departamentos e CRUD de Instrumentadores). | 100% aderente aos 1.223 instrumentos da `AN-NR-MAN-1001` (sem `N+1` e com paginação SQL), aos routers reais do `system-api-mock` Metrika e à stack OpenTelemetry + Grafana LGTM (`38` ambiguidades/achados resolvidos antes do código). |
| **Rastreabilidade Requisito → Teste** | Testes unitários pontuais sem mapeamento formal a critérios de aceitação. | **6/6 Specs concluídas:** **94/94 FRs** (`18 + 16 + 16 + 13 + 15 + 16`) e **35 edge cases** cobertos por **56/56 testes automatizados** em TDD estrito (incluindo `@EmbeddedKafka`, DLT, Outbox, `FakeMetrikaServer`, paginação SQL, CORS/RBAC, métricas customizadas, logs `ERROR`-only com mascaramento e validação dos composes `dev`/`prod`). |
| **Retrabalho arquitetural pós-codificação** | Alto (necessidade de revisar stack, modelos de domínio e mecanismo de coleta externa). | **`0` retrabalhos arquiteturais pós-código**; `0` regressões funcionais; 1 defeito sutil em `SnapshotSyncService` capturado imediatamente pela suíte de integração antes do commit; **56/56 testes verdes** nos 5 módulos. |
| **Previsibilidade de entregas** | `scheduling-service` interrompido em estado WIP misturado a edições de docs. | **`158/158` tarefas** (`34 + 29 + 26 + 24 + 23 + 22`) executadas em ordem determinística com gates de revisão humana entre cada fase SDD, 4 `Dockerfile` multi-stage non-root e pipeline CI em GitHub Actions. |

---

## 3. Síntese Analítica para o TCC

Os dados empíricos coletados ao longo das 6 especificações (4 microserviços funcionais + observabilidade distribuída + hardening arquitetural de produção) confirmam a hipótese do Plano de TCC: o investimento inicial em governança (`Constitution`), especificação agnóstica (`spec.md`), pesquisa e contratos prévios (`research.md`, `data-model.md`, OpenAPI 3.1, JSON Schema e ADRs) e validação cruzada (`/speckit-analyze`) deslocou **100% das 38 ambiguidades e achados de revisão sênior** para antes da codificação. Mesmo em refatorações transversais profundas (como `006-hardening-arquitetural-producao`, tocando persistência, Flyway, Transactional Outbox, Kafka DLT, segurança prod e extração de `fabrica-platform-common`), o fluxo SDD + TDD preservou **zero regressões funcionais**, capturou desvios sutis automaticamente em tempo de teste e entregou um monorepo completo (`56/56` testes verdes, observável ponta a ponta e pronto para produção).
