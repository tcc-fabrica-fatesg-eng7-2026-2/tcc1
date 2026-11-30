# ADR-005: Adoção de Observabilidade Distribuída (OpenTelemetry + Grafana LGTM) com Logs Críticos e Composes Segregados (`dev` vs. `prod`)

- **Status:** Proposto / Aguardando aprovação do plano da Spec `005`
- **Data:** 2026-11-30
- **Contexto:** Conclusão dos 4 microserviços orientados a eventos (`iam-service`, `equipment-service`, `scheduling-service`, `integration-service`) e necessidade de rastreabilidade operacional fim a fim em desenvolvimento e produção.
- **Spec Associada:** `fabrica-backend/specs/005-observabilidade-otel-grafana/`

---

## Contexto

Com a arquitetura de 4 microserviços comunicando-se via REST e Apache Kafka (CQRS + Saga de calibração) e integrando com a API externa Metrika, falhas ou gargalos distribuídos exigem correlação unificada entre **traces**, **métricas** e **logs**. Ao mesmo tempo, o time definiu duas diretrizes operacionais explícitas:
1. Na fase inicial, a ingestão centralizada de logs deve capturar **somente eventos `ERROR` e `CRITICAL`/`FATAL`** (evitando explosão de volume e custo de armazenamento, com ajuste futuro via variável de ambiente).
2. A orquestração da stack de observabilidade deve possuir **Docker Composes separados para desenvolvimento e produção**, evitando vazar práticas permissivas de dev para produção ou dificultar a depuração local.

---

## Decisão

1. **Padronização vendor-neutral em OpenTelemetry (OTLP):** todos os 4 microserviços enviam traces, métricas e logs exclusivamente via OTLP (`HTTP :4318` / `gRPC :4317`) para um **OpenTelemetry Collector (`otel-collector-contrib`)**, utilizando Spring Boot `3.2.0` Actuator + Micrometer Tracing Bridge OTel + `micrometer-registry-otlp` + `opentelemetry-logback-appender-1.0`, com `KafkaTemplate.setObservationEnabled(true)`, `spring.kafka.listener.observation-enabled=true` e `RestClient.Builder` instrumentado no `MetrikaApiClient`.
2. **Grafana LGTM Stack:** o Collector roteia:
   - Traces → **Grafana Tempo** (OTLP gRPC);
   - Métricas → **Prometheus** (OTLP HTTP nativo com `--web.enable-otlp-receiver` e exemplars);
   - Logs (`ERROR`/`CRITICAL`) → **Grafana Loki 3.x** (OTLP HTTP nativo `/otlp` com *structured metadata* para `trace_id`/`span_id` sem explosão de cardinalidade);
   - Visualização → **Grafana** provisionado como código com datasources interligados e dashboards iniciais.
3. **Defesa em Profundidade para Logs Críticos e Segurança:**
   - **Filtragem dupla (`ERROR`/`CRITICAL`):** `ThresholdFilter(${OTEL_LOG_LEVEL_THRESHOLD:-ERROR})` no `logback-spring.xml` + processor `filter/logs_error_only` (`severity_number < 17`) no OTel Collector.
   - **Sanitização dupla (Constitution Princípio V):** mascaramento de `Bearer`, `password`, `secret`, `token` na aplicação e no processor `transform/redact_secrets` do Collector.
4. **Composes Separados (`dev` vs. `prod`):**
   - `docker-compose.observability.dev.yml`: sampling `100%`, portas locais em `127.0.0.1`, retenção curta (`24h`–`72h`), zPages ativo.
   - `docker-compose.observability.prod.yml`: rede interna isolada (`observability-internal: internal: true`), credenciais obrigatórias via env (`${GRAFANA_ADMIN_PASSWORD:?}`), *tail-based sampling* (100% erros + 100% latência >= 1s + 15% saudáveis), `memory_limiter`, `deploy.resources.limits`, healthchecks e retenção estendida (`7d`–`30d`).

---

## Consequências

- **Positivas:**
  - Correlação completa Metric ↔ Trace ↔ Log (`trace_id`) atravessando HTTP, Kafka e Metrika.
  - Baixo volume de logs na entrada em produção com caminho trivial para flexibilizar o limiar sem recompilar.
  - Nenhum acoplamento de domínio entre microserviços e nenhuma abertura pública de `/actuator/prometheus`.
  - Operação *fail-open*: indisponibilidade da stack de observabilidade não derruba os microserviços nem os testes automatizados (`mvn test`).
- **Trade-offs:**
  - Exige manutenção de dois conjuntos de arquivos de configuração (`infra/observability/dev/` e `infra/observability/prod/`).
  - *Tail-based sampling* em produção exige dimensionamento explícito de RAM no OTel Collector (mitigado por `memory_limiter` e `deploy.resources.limits`).

---

## Alternativas Consideradas

- **Promtail/Alloy lendo arquivos `.log` em disco:** descartada na v1 por exigir volumes compartilhados e parsing textual regex, perdendo a simplicidade do OTLP unificado com `trace_id`/`span_id` nativos.
- **Compose único com overrides parciais:** descartada para atender de forma inequívoca à separação operacional e de segurança entre desenvolvimento e produção, facilitando auditoria e deploy.
