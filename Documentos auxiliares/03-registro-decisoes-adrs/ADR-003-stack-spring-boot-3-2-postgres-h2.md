# ADR-003: Padronização da Stack em Java 21, Spring Boot 3.2.x, PostgreSQL e H2 em Testes

- **Data:** 2026-11-29
- **Status:** Aprovada
- **Contexto do Projeto:** `fabrica-backend` / `tcc1`

## Contexto

Durante o diagnóstico do `fabrica-backend`, identificou-se uma inconsistência estrutural:
- Os módulos existentes (`iam-service` e `equipment-service`) utilizam **Spring Boot `3.2.0`** com banco em memória **H2** e `pom.xml` independentes.
- O arquivo `pom.xml` da raiz do repositório era um esqueleto Spring Initializr não utilizado em **Spring Boot `4.1.0`** com **PostgreSQL** e `groupId` com erro de digitação (`com.calibratiom-schedule`).

O ambiente local da equipe conta com Java 21, Maven 3.9.12 e Docker/Docker Compose disponíveis.

## Alternativas Consideradas

1. **Java 21 + Spring Boot `3.2.x` + Maven multi-módulo + PostgreSQL/Kafka via Docker Compose em dev + H2/EmbeddedKafka em testes (Escolhida):**
   - Preserva compatibilidade total com `iam-service` e `equipment-service` já existentes.
   - Demonstra isolamento real *Database-per-Service* com 4 bancos PostgreSQL distintos (`iam_db`, `equipment_db`, `scheduling_db`, `integration_db`) em desenvolvimento e na apresentação da banca.
   - Mantém execução rápida e sem dependências externas na suíte de testes (`mvn test` com H2 + `EmbeddedKafka`).
2. **Manter apenas H2 em dev e testes, usando Docker apenas para Kafka:**
   - Mais simples de subir, porém perde persistência realista entre reinicializações e enfraquece a validação de migrações e dialeto SQL de produção.
3. **Migrar todos os serviços para Spring Boot `4.x`:**
   - Introduziria esforço de migração de APIs (`spring-boot-starter-webmvc`, Spring Security, Spring Kafka) em código já existente sem benefício funcional para a pesquisa de SDD.

## Decisão

Padronizar todos os 4 microserviços em **Java 21** e **Spring Boot `3.2.x`** sob um POM agregador multi-módulo na raiz do `fabrica-backend`, utilizando **PostgreSQL (4 bancos isolados) + Apache Kafka (KRaft) via Docker Compose** em ambiente de desenvolvimento/demonstração e **H2 + EmbeddedKafka** nos testes automatizados.

## Consequências

- **Positivas:** Elimina a divergência de versões no repositório; garante reprodutibilidade em qualquer máquina da equipe via Docker Compose; mantém testes rápidos e isolados para o ciclo TDD exigido pela Constitution.
- **Negativas / Trade-offs:** Exige cuidado para evitar SQL proprietário incompatível entre H2 (testes) e PostgreSQL (dev), mitigado pelo uso de JPA/Hibernate padrão e modo de compatibilidade PostgreSQL no H2.
