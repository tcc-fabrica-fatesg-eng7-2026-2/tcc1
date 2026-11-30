# ADR-001: Adoção do GitHub Spec Kit (SDD) e Evolução a partir da `main`

- **Data:** 2026-11-29
- **Status:** Aprovada
- **Contexto do Projeto:** `fabrica-backend` / `tcc1`

## Contexto

O repositório `fabrica-backend` já possuía uma base inicial desenvolvida anteriormente (sem o uso do GitHub Spec Kit), composta por:
- Branch `main` (`ab0d54f`): módulos iniciais `iam-service` e `equipment-service` com entidades parciais e um esqueleto Maven raiz não integrado.
- Branch `feature/scheduling-service`: alterações locais não commitadas em planos anteriores e primeiras classes de domínio do `scheduling-service`.

Para o TCC (*Avaliação do Uso de SDD em Soluções Industriais*), é necessário estruturar formalmente o projeto sob a metodologia Specification-Driven Development utilizando o **GitHub Spec Kit (`specify`)** e manter rastreabilidade empírica de todo o processo.

## Alternativas Consideradas

1. **Evoluir a partir da `main` em uma nova branch SDD (`sdd/speckit-setup`) com Constitution única + 4 Specs modulares (Escolhida):**
   - Preserva `iam-service` e `equipment-service` já construídos, revisando-os e completando-os sob especificações formais do SpecKit.
   - Salva o trabalho local de `feature/scheduling-service` em commit WIP (`9f3aba5`) naquela branch como registro histórico/linha de base comparativa.
   - Organiza o backend em 1 `constitution.md` global e 4 specs independentes (`001` a `004`).
2. **Recomeçar o repositório do marco zero em branch limpa:**
   - Descartaria trabalho válido já feito em autenticação JWT e entidades iniciais, aumentando o esforço operacional sem ganho proporcional para o prazo acadêmico.
3. **Inicializar o SpecKit diretamente sobre a branch `feature/scheduling-service` suja:**
   - Misturaria rascunhos não revisados de uma abordagem anterior com os novos artefatos SpecKit, prejudicando a clareza científica do marco de adoção do SDD.
4. **Inicializar SpecKit separadamente dentro de cada subpasta de microserviço:**
   - Fragmentaria a `constitution.md` e quebraria a governança unificada dos contratos assíncronos (Kafka CQRS/Saga).

## Decisão

Adotar a **Alternativa 1**: preservar o WIP em `feature/scheduling-service` (`9f3aba5`), criar a branch `sdd/speckit-setup` a partir da `main`, inicializar o GitHub Spec Kit (`specify init --here --integration agy --script sh`) na raiz do `fabrica-backend`, ratificar uma única `constitution.md` global e decompor o desenvolvimento em 4 specs modulares por Bounded Context (`001` a `004`).

## Consequências

- **Positivas:** Mantém um marco claro no histórico Git entre a fase pré-SpecKit e a fase SDD; aproveita o investimento anterior em `iam-service` e `equipment-service`; garante governança unificada de contratos entre microserviços.
- **Negativas / Trade-offs:** Exige esforço inicial de reconciliação entre o código já existente na `main` e as novas especificações (`001` e `002`), além da limpeza do `pom.xml` raiz legado.
