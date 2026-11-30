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

## 2. Fase Guiada por SpecKit (SDD — a partir da branch `sdd/speckit-setup`)

Esta seção será preenchida progressivamente ao final de cada Spec (`001` a `004`) para comparação direta com a linha de base.

| Dimensão Avaliada | Fase Pré-SpecKit (Linha de Base) | Fase SpecKit / SDD (Em coleta) |
|---|---|---|
| **Governança técnica (stack, erros, segurança)** | Implícita; divergiu entre `pom.xml` raiz (`4.1.0`) e módulos (`3.2.0`), respostas de erro em texto puro. | Explícita na `Constitution v1.0.0` (verificada em todo `plan.md` via *Constitution Check*). |
| **Contratos REST e Kafka antes do código** | Ausentes (endpoints inferidos durante codificação). | Obrigatórios em `specs/<NNN>/contracts/` (OpenAPI 3.1 + JSON Schema/AsyncAPI) antes de `implement`. |
| **Alinhamento com insumos reais (Planilha + Metrika)** | Parcial (omitiu polling do Metrika, Departamentos e CRUD de Instrumentadores). | Verificado já no diagnóstico pré-Spec (5 ambiguidades resolvidas antes da 1ª linha de código SDD). |
| **Rastreabilidade Requisito → Teste** | Testes unitários pontuais sem mapeamento formal a critérios de aceitação. | **Specs 001–003 concluídas:** 50/50 FRs (`18 + 16 + 16`) e 17 edge cases cobertos por `26/26` testes automatizados em TDD (incluindo `@EmbeddedKafka` em 7 tópicos CQRS/Saga). |
| **Retrabalho arquitetural pós-codificação** | Alto (necessidade de revisar stack, modelos de domínio e mecanismo de coleta externa). | **Specs 001–003 concluídas:** `0` retrabalhos pós-código; `0` erros de compilação e `26/26` testes verdes na 1ª passagem GREEN. |
| **Previsibilidade de entregas** | `scheduling-service` interrompido em estado WIP misturado a edições de docs. | **Specs 001–003 concluídas:** `89/89` tarefas (`34 + 29 + 26`) executadas na ordem planejada sem desvios de escopo. |
