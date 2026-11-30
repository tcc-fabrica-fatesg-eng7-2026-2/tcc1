# ADR-007: Expansão da Topologia (API Gateway + Notification Service) e Fechamento Funcional do Fluxo de Calibração

- **Status:** Proposto (aguardando aprovação humana da Spec `007` e da emenda `Constitution v1.1.0`)
- **Data:** 2026-11-30
- **Contexto:** Auditoria de completude funcional ponta a ponta realizada após o encerramento da Spec `006`, somada à solicitação do time de incluir API Gateway unificado e notificações por e-mail/mensageria externa.
- **Spec Associada:** `fabrica-backend/specs/007-gateway-notificacoes-fechamento-fluxo/`

---

## Contexto

Com os 4 microserviços originais (`iam`, `equipment`, `scheduling`, `integration`), observabilidade OpenTelemetry + Grafana e hardening de produção concluídos (`56/56` testes verdes), a auditoria de ponta a ponta identificou 5 refinamentos práticos para operação real e demonstração do TCC, além de 2 componentes transversais estratégicos:

1. **Proxy autenticado do PDF do certificado:** `GET /api/v1/calibracoes/{id}/certificado` no `system-api-mock` (Metrika) exige Bearer Token da terceirizada; o frontend não pode acessar essa URL diretamente.
2. **Propagação de cancelamento externo:** cancelar um agendamento em `AGENDADO_TERCEIRIZADA` não interrompia o polling nem acionava `DELETE /api/v1/calibracoes/{id}` no Metrika.
3. **Rigor metrológico em certificados `REPROVADO`:** `dataProximaCalibracao` avançava na coleta automática (`CertificateCollected`) em vez de aguardar o parecer `APROVADO` do instrumentador.
4. **Parâmetro `DIAS_ANTECEDENCIA_AVISO` dinâmico:** alterações em `/api/v1/parametros` não eram propagadas via Kafka para o `scheduling-service`.
5. **Importação da planilha `AN-NR-MAN-1001` e Stack Completa:** ausência de importação em lote `.xlsx`/`.csv` e de um `docker-compose.stack.yml` unificado.
6. **API Gateway:** ausência de ponto único de entrada (`8080`) com roteamento unificado, JWT edge filter, CORS centralizado, rate limiting e fallback RFC 7807.
7. **Notificações Externas (E-mail/Webhook):** ausência de alertas proativos (SMTP e Webhooks Slack/Teams/WhatsApp) desacoplados da Saga.

---

## Decisão

1. **Propor Emenda `Constitution v1.1.0` (`MINOR`):** expandir formalmente a topologia no Princípio II e na seção *Escopo* para contemplar o **`api-gateway`** (camada de borda stateless, sem banco) e o **`notification-service`** (5º Bounded Context com banco isolado `notification_db`), mantendo intacto o isolamento Database-per-Service.
2. **API Gateway (`api-gateway`, porta `8080`):** adotar Spring Cloud Gateway (`2023.0.3`, WebFlux/Netty) reutilizando `JwtTokenValidator` e `SensitiveDataMaskingConverter` do `fabrica-platform-common`, com rate limiting token-bucket em memória (`429` RFC 7807), fallback downstream (`503` RFC 7807), `X-Correlation-Id` e OTel.
3. **Notification Service (`notification-service`, porta `8085`, `notification_db`):** Bounded Context dedicado que consome `iam.technician.events`, `scheduling.calibration.events` (`CalibrationDueDetected`, `CalibrationConcluded`, `BookingCancelled`) e `integration.calibration.events` (`BookingFailed`, `CertificateCollected`), despachando via **SMTP** (`JavaMailSender` + Mailpit em dev) e **Webhook HTTP POST JSON** configurável por filial, com histórico auditável, idempotência, DLT e mascaramento de segredos.
4. **Fechamento dos 5 Itens Práticos:**
   - Proxy PDF autenticado em `integration-service` (`GET /api/v1/integracoes/{agendamentoId}/certificado/pdf`);
   - Comando `CancelExternalCalibrationCommand` (Outbox) → `DELETE /api/v1/calibracoes/{id}` no Metrika → `IntegracaoCalibracao.status = CANCELADA`;
   - Atualização de `dataProximaCalibracao` movida de `CertificateCollected` para `CertificadoService.validar` (exclusivamente quando `APROVADO`), com suporte a `reagendarCorretiva = true` quando `REPROVADO`;
   - Tópico `equipment.parameter.events` (`ParameterUpdated`) → `scheduling_db.parametro_snapshots` (precedência filial → global → fallback 30);
   - Importador `.xlsx` (Apache POI 5.2.5) e `.csv` em `POST /api/v1/instrumentos/importacao` + `docker-compose.stack.yml` (PostgreSQL 5 bancos, Kafka, Mailpit, `system-api-mock`, 5 serviços e API Gateway).

---

## Consequências

- **Positivas:** entrega uma plataforma industrial completa acessível por porta única (`8080`), fecha 100% do ciclo metrológico sem brechas (PDF, cancelamento, reprovação, parâmetros, carga em lote de 1.223 instrumentos), adiciona alertas proativos auditáveis por e-mail/webhook e permite subir toda a demonstração do TCC com um único `docker compose -f docker-compose.stack.yml up`.
- **Trade-offs:** adiciona 2 módulos Maven (`api-gateway` e `notification-service`), 1 novo banco isolado (`notification_db`), 1 dependência de BOM (`spring-cloud-dependencies:2023.0.3`) e `poi-ooxml` no `equipment-service`; exige ajuste pontual na asserção temporal de `SchedulingKafkaSagaIntegrationTest` pela correção da regra metrológica da US3.
