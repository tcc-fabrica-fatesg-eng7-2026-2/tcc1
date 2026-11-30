# ADR-002: Topologia de 4 Microserviços Orientados a Eventos (Apache Kafka)

- **Data:** 2026-11-29
- **Status:** Aprovada
- **Contexto do Projeto:** `fabrica-backend` / `tcc1`

## Contexto

O sistema precisa substituir o controle manual via planilha (`AN-NR-MAN-1001 v 07`) cobrindo cadastros de instrumentadores, instrumentos, departamentos/áreas, filiais e empresas terceirizadas, além de agendamento automático/manual de calibrações e coleta automatizada de certificados emitidos pela empresa terceirizada. O Plano do TCC estabelece o uso de DDD (*Bounded Contexts*), mensageria assíncrona e avaliação do SDD na definição prévia de contratos entre serviços.

## Alternativas Consideradas

1. **4 microserviços com Kafka e Database-per-Service (Escolhida):**
   - `iam-service`: autenticação JWT, RBAC, health check e cadastro de instrumentadores.
   - `equipment-service`: cadastro de filiais, departamentos/áreas, terceirizadas, instrumentos e parâmetros + eventos CQRS.
   - `scheduling-service`: snapshots CQRS, monitoramento de vencimentos, máquina de estados de agendamento, gestão/validação de certificados e orquestração da Saga.
   - `integration-service`: camada anticorrupção (ACL) para comunicação REST/JWT e polling com o `system-api-mock` (Metrika), publicando resultado de agendamento e certificados coletados via Kafka.
   - Exportação ao ERP SAP mantida fora da implementação operacional da v1, porém prevista no contrato de evento `CalibrationConcluded`.
2. **3 microserviços (unificando `scheduling-service` e `integration-service` em um único `calibration-service`):**
   - Reduziria um serviço operacional, mas acoplaria regras de negócio metrológicas ao protocolo volátil da API da empresa terceirizada, enfraquecendo o isolamento de ACL.
3. **4 microserviços incluindo adaptador/mock de ERP SAP já na v1:**
   - Ampliaria o escopo além dos insumos disponíveis (não há mock do ERP SAP no workspace, apenas do sistema da terceirizada), gerando risco ao cronograma acadêmico.

## Decisão

Manter a topologia de **4 microserviços orientados a eventos via Apache Kafka** com isolamento estrito de banco de dados (*Database-per-Service*), sincronização CQRS por snapshots de leitura e orquestração de calibração via padrão Saga, deixando a exportação para o ERP SAP como contrato futuro acionado pelo evento `CalibrationConcluded`.

## Consequências

- **Positivas:** Alinhamento direto aos objetivos específicos e bibliografia do TCC (Evans, Newman, Vernon, Kleppmann); desacoplamento claro entre domínio interno e integração externa; cada microserviço corresponde a uma Spec independente no SpecKit (`001` a `004`).
- **Negativas / Trade-offs:** Maior sobrecarga de infraestrutura local (mitigada via Docker Compose com Kafka KRaft e PostgreSQL) e necessidade de contratos de eventos rigorosamente versionados.
