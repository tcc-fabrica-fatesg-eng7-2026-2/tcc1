# ADR-006: Hardening Arquitetural Pós-Revisão Sênior (Flyway, Transactional Outbox, Kafka DLT, ShedLock, Eliminação de N+1 e Módulo Técnico Comum)

- **Status:** Proposto / Aguardando aprovação da Spec `006`
- **Data:** 2026-11-30
- **Contexto:** Revisão técnica de Engenharia de Software Sênior realizada após a integração na `main` das Specs `001`–`005` (`PR #4`).
- **Spec Associada:** `fabrica-backend/specs/006-hardening-arquitetural-producao/`

---

## Contexto

Após a entrega funcional completa dos 4 microserviços e da stack de observabilidade OpenTelemetry + Grafana, conduziu-se uma auditoria arquitetural de prontidão para produção que identificou pontos concretos de melhoria:
1. **Divergência de contrato de paginação:** `integration-service` retornava `{content, page, size, totalElements, totalPages}` enquanto `iam`, `equipment` e `scheduling` retornavam `{data, meta}`.
2. **Risco de *dual-write* e perda silenciosa no Kafka:** `kafkaTemplate.send(...)` no `AFTER_COMMIT` descartava o `CompletableFuture`, e consumidores Kafka com `try/catch` genérico commitavam o offset mesmo em falhas transitórias de banco.
3. **Migração e performance:** uso de `ddl-auto: update` sem migrações versionadas, paginação em memória + `2N` queries no `PainelVencimentoService` (~2.447 queries para os 1.223 instrumentos da `AN-NR-MAN-1001`) e `N+1` por página nos serviços de listagem.
4. **Segurança e escala horizontal:** fallbacks de segredos em `application.yml`, ausência de CORS e catch-all `500` RFC 7807, endpoints operacionais globais sem restrição `ADMINISTRADOR`, ausência de lock distribuído nos `@Scheduled` e ausência de checagem de ordem temporal (`updatedAt`) em eventos CQRS.
5. **Duplicação transversal e automação:** ~1.000 linhas repetidas de infraestrutura técnica nos 4 serviços e ausência de `Dockerfile` multi-stage e CI no GitHub Actions.

---

## Decisão

1. **Módulo Técnico Comum (`fabrica-platform-common`):** extrair **apenas primitivas técnicas sem domínio** (`PageResponse<T> {data, meta}`, `AuthenticatedActor`, `JwtTokenValidator`, `ProblemDetailFactory`, `SensitiveDataMaskingConverter`), mantendo intacto o isolamento de Bounded Contexts (Princípio II).
2. **Flyway + Índice Único Parcial + Eliminação de `N+1`:** adotar `flyway-core` com `V1__init.sql` em cada serviço (e índice único parcial `uq_agendamento_aberto_instrumento` no `scheduling_db`), mover `situacaoPrazo` para SQL `Specification` + `Pageable` e resolver associações em lote via `findAllById`/`IN`.
3. **Confiabilidade Kafka:** implementar **Transactional Outbox** (`outbox_events` + relay `@Scheduled`) em `scheduling-service` e `integration-service`, callback `.whenComplete(...)` com métrica `fabrica.kafka.publish.errors` nos 4 publishers, `DefaultErrorHandler` + `DeadLetterPublishingRecoverer` (`.DLT`) nos consumidores e proteção de ordem temporal (`updatedAt`) em `SnapshotSyncService`.
4. **Segurança & Escala Horizontal:** `application-prod.yml` *fail-fast* sem defaults inseguros (`ddl-auto: validate`, JWT 15 min), CORS configurável (`app.cors.allowed-origins`), `hasRole("ADMINISTRADOR")` em `/monitoramento/executar` e `/integracoes/sincronizar`, handler `500` RFC 7807 nos 4 serviços e **ShedLock** JDBC nos jobs agendados.
5. **Empacotamento & CI:** `Dockerfile` multi-stage non-root nos 4 serviços e `.github/workflows/ci.yml`.

---

## Consequências

- **Positivas:** elimina *dual-write* silencioso, reduz queries do Painel de Vencimentos de `O(2N)` para `O(1)` (4 queries fixas por página), unifica 100% dos contratos REST/RFC 7807, garante segurança em `replicas > 1` e automatiza os quality gates em CI.
- **Trade-offs:** adiciona 1 módulo Maven técnico puro (`fabrica-platform-common`) e exige manter sincronizados os scripts Flyway `V1__init.sql` com as entidades JPA.
