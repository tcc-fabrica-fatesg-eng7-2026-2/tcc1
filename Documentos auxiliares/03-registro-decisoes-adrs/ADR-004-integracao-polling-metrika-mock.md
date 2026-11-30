# ADR-004: Integração com o Mock da Terceirizada (`system-api-mock` / Metrika) via REST + Polling

- **Data:** 2026-11-29
- **Status:** Aprovada
- **Contexto do Projeto:** `fabrica-backend` / `system-api-mock` / `tcc1`

## Contexto

A empresa terceirizada real não disponibilizou acesso nem documentação de contratos de API para integração direta. Para viabilizar o projeto acadêmico, a equipe realizou engenharia reversa das telas (`crowler-telas`) e construiu o mock funcional `system-api-mock` (**Metrika**, FastAPI + SQLite), expondo endpoints REST `/api/v1`:
- Autenticação: `POST /api/v1/auth/token` e `POST /api/v1/auth/refresh` (JWT Bearer).
- Equipamentos: `GET /api/v1/equipamentos`, `POST /api/v1/equipamentos`.
- Calibrações: `POST /api/v1/calibracoes`, `GET /api/v1/calibracoes/{id}`, `PATCH /api/v1/calibracoes/{id}`.
- Certificado PDF: `GET /api/v1/calibracoes/{id}/certificado`.

A documentação arquitetural anterior do `fabrica-backend` (`2026-08-17-calibration-scheduling-architecture-design.md`) presumia que a terceirizada notificaria o backend via **Webhook** quando o certificado fosse emitido. Contudo, a inspeção do `system-api-mock` confirmou que o sistema da terceirizada **não possui mecanismo de webhook**.

## Alternativas Consideradas

1. **Agendamento via REST (`POST /api/v1/calibracoes`) + Coleta de Certificados via Polling em Segundo Plano no `integration-service` (Escolhida):**
   - Aderente 100% ao contrato real mapeado no `system-api-mock` sem exigir alterações artificiais no mock.
   - Alinhado literalmente ao objetivo específico do Plano do TCC: *"Implementar a rotina de processamento em segundo plano para buscar, processar e persistir os códigos de certificação na base de dados local"*.
   - Inclui endpoint administrativo `/api/v1/integracoes/sincronizar` para disparar a coleta sob demanda durante testes e apresentação à banca.
2. **Alterar o `system-api-mock` para inventar suporte a webhooks:**
   - Descaracterizaria a fidelidade do mock em relação ao sistema legado real da terceirizada (que é um portal web Django sem webhooks).

## Decisão

Implementar a integração no `integration-service` estritamente sobre os contratos REST reais do `system-api-mock` (Metrika), utilizando:
1. **Fluxo de envio (Saga):** consumo de `BookExternalCalibrationCommand` → login JWT no Metrika → resolução/cadastro do equipamento por `tag` → `POST /api/v1/calibracoes` → publicação de `BookingSucceeded` ou `BookingFailed`.
2. **Fluxo de coleta (Background Polling):** job periódico consultando `GET /api/v1/calibracoes/{externalId}` para calibrações em aberto; quando `situacao == 99` e `certificado != null`, coleta dados e URL do PDF (`/certificado`) e publica `CertificateCollected` no Kafka.

## Consequências

- **Positivas:** Fidelidade realista ao problema industrial; elimina divergência entre especificação e mock antes de escrever código (evidência direta de valor do SDD); facilita demonstração determinística na banca via disparo manual de sincronização.
- **Negativas / Trade-offs:** Introduz latência proporcional ao intervalo de polling (aceitável para o domínio de calibração, cujos prazos são medidos em dias/meses) e requer controle de idempotência para não duplicar eventos `CertificateCollected`.
