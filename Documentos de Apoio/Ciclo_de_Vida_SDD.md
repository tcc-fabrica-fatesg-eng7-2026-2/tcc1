# Ciclo de Vida do *Specification-Driven Development* (SDD)

Este documento explica de forma clara, didática e completa como funciona o **ciclo de vida do *Specification-Driven Development* (SDD)** — tanto na teoria quanto na prática aplicada no TCC com o **GitHub Spec Kit** integrado ao **Antigravity CLI**.

---

## 1. Visão Geral: Qual é a Lógica do Ciclo SDD?

No desenvolvimento tradicional (ou no uso informal de IA, conhecido como *vibe coding*), é comum começar a escrever código cedo demais, descobrindo falhas de requisitos, conflitos de banco de dados ou erros de integração apenas no meio da programação — quando consertar exige refazer partes inteiras do sistema.

O **ciclo de vida do SDD** inverte essa lógica com uma regra simples:

> **Nenhuma linha de código de produção é escrita antes que as regras globais, os requisitos de negócio, os contratos técnicos e as tarefas de teste estejam documentados, cruzados entre si e aprovados por humanos.**

O código deixa de ser o lugar onde a equipe "improvisa decisões" e passa a ser uma **consequência previsível e verificável** de especificações aprovadas.

### Fluxo Visual do Ciclo SDD

```mermaid
flowchart LR
    C["1. Constitution\n(Regras Globais)"] --> S["2. Specify\n(O Quê — Negócio)"]
    S --> CL["2.1 Clarify\n(Tirar Dúvidas)"]
    CL --> P["3. Plan\n(Como + Contratos)"]
    P --> T["4. Tasks\n(Lista TDD)"]
    T --> A["5. Analyze\n(Auditoria Cruzada)"]
    A --> I["6. Implement\n(Código + Testes)"]
    I -. "Nova funcionalidade / Spec (001 → 007)" .-> S
    I -. "Emenda controlada (v1.0.0 → v1.1.0)" .-> C
```

*(Nota: em todas as transições acima existe um **Portão de Revisão Humana — Human-in-the-Loop**, além de registro contínuo em ADRs e no Diário de Bordo.)*

---

## 2. Os 6 Princípios que Sustentam o Ciclo

Todo o ciclo de vida do SDD apoia-se em seis pilares:

1. **Especificação como Fonte Única de Verdade (*Single Source of Truth*):** a regra oficial mora nos documentos versionados em `specs/`, nunca apenas na cabeça do programador ou perdida no chat da IA.
2. **Governança Explícita via *Constitution*:** antes de criar funcionalidades, fixa-se a "lei maior" arquitetural do repositório.
3. **Separação Estrita entre *"O Quê"* e *"Como"*:** primeiro define-se o problema de negócio sem falar de tecnologia (`Specify`); só depois escolhem-se tabelas, rotas e ferramentas (`Plan`).
4. **Rastreabilidade Determinística (`Requisito → Tarefa → Teste`):** toda regra funcional precisa virar uma tarefa numerada e um teste automatizado.
5. **Verificação Antecipada (*Shift-Left Verification*):** caçar ambiguidades e conflitos **antes** de programar, quando corrigir um texto custa minutos.
6. **Supervisão Humana nos Portões (*Human-in-the-Loop*):** a IA acelera a escrita e o código, mas quem revisa, decide e aprova cada mudança de fase é a equipe humana.

---

## 3. Passo a Passo Detalhado das Etapas do Ciclo SDD

Na operacionalização com o **GitHub Spec Kit** (`specify-cli`), o ciclo é dividido em estágios encadeados, cada um com objetivo claro, restrições próprias e documentos gerados:

---

### Etapa 1 — `constitution` (Governança Arquitetural Global)
- **Pergunta que responde:** *"Quais são as leis inegociáveis deste projeto que nenhum módulo pode quebrar?"*
- **O que acontece:** Define-se a constituição técnica do sistema: padrões de arquitetura, isolamento de bancos, política de segurança, formato de erros e exigência de testes.
- **Trava de segurança (*Scope Guard*):** Durante esta etapa é **proibido alterar código-fonte**. Foca-se 100% em governança. Qualquer mudança futura exige nova versão formal (ex.: `v1.0.0` $\rightarrow$ `v1.1.0`) e justificativa documentada.
- **Artefato gerado:** `.specify/memory/constitution.md` (+ ADRs iniciais).
- **Exemplo real no TCC:** Fixou os 7 princípios obrigatórios do `fabrica-backend` (contratos prévios, *Database-per-Service*, Kafka assíncrono com *Outbox*/DLT, TDD obrigatório, erros em RFC 9457, Camada Anticorrupção e rastreabilidade científica).

---

### Etapa 2 — `specify` (Especificação Funcional Agnóstica)
- **Pergunta que responde:** *"O QUE o sistema precisa fazer para o usuário e para o negócio?"*
- **O que acontece:** Escrevem-se histórias de usuário priorizadas (`P1`, `P2`, `P3`), cenários de aceitação no formato **Dado / Quando / Então** (*Given / When / Then*), requisitos funcionais numerados (`FR-001`, `FR-002`...), casos de borda (*edge cases*) e critérios mensuráveis de sucesso (`SC-001`...).
- **Regra de ouro:** Deve ser **agnóstica de tecnologia** — foca-se na regra metrológica e operacional, sem misturar detalhes prematuros de SQL ou código Java. Ao final, passa por um *checklist* de qualidade (`speckit-checklist`).
- **Artefatos gerados:** `specs/<numero-feature>/spec.md` e `checklists/requirements.md`.
- **Exemplo real no TCC:** Na `Spec 003`, definiu-se que um certificado reprovado jamais pode avançar a data da próxima calibração e que um instrumento não pode ter dois agendamentos abertos ao mesmo tempo.

---

### Etapa 2.1 (Apoio) — `clarify` (Refinamento e Eliminação de Ambiguidades)
- **Pergunta que responde:** *"Ficou alguma dúvida, brecha ou suposição mal explicada na especificação?"*
- **O que acontece:** Etapa direcionada para levantar perguntas críticas sobre pontos cinzentos antes de desenhar a arquitetura técnica, registrando as respostas diretamente na especificação.
- **Exemplo real no TCC:** Resolver o que deveria acontecer quando um instrumento marcado como "agendamento automático" não tivesse empresa terceirizada padrão cadastrada (decisão: cair em *fallback* seguro `PENDENTE_APROVACAO` em vez de quebrar).

---

### Etapa 3 — `plan` (Planejamento Técnico, Pesquisa *Brownfield* e Contratos)
- **Pergunta que responde:** *"COMO vamos construir isso tecnicamente respeitando a Constituição?"*
- **O que acontece:** Aqui entra a Engenharia de Software pesada:
  1. Inspeciona-se o código existente (*diagnóstico brownfield*) e os sistemas externos reais (`research.md`);
  2. Modelam-se as entidades, tabelas, chaves, índices e máquinas de estado (`data-model.md`);
  3. Desenham-se os **contratos formais antes do código** (*Contract-First*): rotas HTTP em **OpenAPI 3.1** e eventos Kafka em **JSON Schema** (`contracts/`);
  4. Escreve-se o roteiro de validação rápida (`quickstart.md`);
  5. Executa-se o ***Constitution Check***: prova formal de que o plano não viola nenhum princípio da Constituição.
- **Artefatos gerados:** `plan.md`, `research.md`, `data-model.md`, pasta `contracts/` e `quickstart.md`.
- **Exemplo real no TCC:** Na fase de pesquisa da `Spec 004`, ao inspecionar o simulador fiel *Metrika*, descobriu-se antes de programar que a terceirizada **não possuía *webhook*** — corrigindo a suposição errada da fase pré-SDD e definindo a coleta por *polling* (`ADR-004`).

---

### Etapa 4 — `tasks` (Decomposição em Tarefas Rastreáveis e TDD)
- **Pergunta que responde:** *"Qual é a ordem exata de passos pequenos e testáveis para implementar esse plano?"*
- **O que acontece:** Quebra-se o `plan.md` em tarefas atômicas numeradas (`T001`, `T002`...), organizadas por fases (infraestrutura $\rightarrow$ fundação $\rightarrow$ histórias de usuário `US1`, `US2`... $\rightarrow$ acabamento), marcando o que pode rodar em paralelo (`[P]`) e exigindo que **as tarefas de teste venham antes das tarefas de código**.
- **Artefato gerado:** `specs/<numero-feature>/tasks.md`.
- **Exemplo real no TCC:** Ao longo das 7 especificações, o trabalho foi quebrado em **186 tarefas determinísticas** executadas exatamente na ordem planejada.

---

### Etapa 5 — `analyze` (Auditoria Cruzada Pré-Codificação — *Shift-Left*)
- **Pergunta que responde:** *"Existe alguma contradição ou requisito esquecido entre `constitution.md`, `spec.md`, `plan.md`, `contracts/` e `tasks.md`?"*
- **O que acontece:** Faz-se uma leitura cruzada rigorosa (somente leitura, ainda sem programar) verificando:
  - Todos os requisitos `FR-NNN` têm tarefa correspondente em `tasks.md`? (Cobertura de 100%);
  - Os campos do `data-model.md` batem exatamente com os contratos OpenAPI e JSON Schema?
  - Há alguma violação da `Constitution`?
- **Trava de passagem:** Só é permitido avançar para o código quando houver **100% de cobertura** e **zero problemas críticos**. (Caso haja divergências entre artefatos ao longo da evolução, a *skill* auxiliar `speckit-converge` reconcilia os documentos.)
- **Exemplo real no TCC:** Somando diagnóstico, planejamento e `analyze`, **46 ambiguidades e riscos técnicos** foram eliminados antes de escrever código de produção.

---

### Etapa 6 — `implement` (Codificação Disciplinada por TDD)
- **Pergunta que responde:** *"O código construído passa em todos os testes que provam a especificação?"*
- **O que acontece:** Executa-se cada tarefa de `tasks.md` seguindo o ciclo **TDD (*Red–Green–Refactor*)**:
  1. **Red:** escreve o teste automatizado alinhado ao cenário *Given/When/Then* e confirma a falha inicial;
  2. **Green:** implementa o código Java/SQL/Kafka respeitando os contratos para fazer o teste passar;
  3. **Refactor:** melhora a organização mantendo toda a suíte verde (`mvn test`).
- **Artefatos gerados:** Código-fonte de produção, suíte de testes automatizados, marcação `[X]` nas tarefas concluídas em `tasks.md` e atualização dos ADRs/métricas.
- **Exemplo real no TCC:** Gerou os 7 módulos Maven (20.705 linhas de código Java totais) com **72 de 72 testes automatizados aprovados** e **zero retrabalhos arquiteturais**.

---

## 4. Como o Ciclo Roda em Projetos Reais Grandes (Iterações)

O SDD **não é cascata engessada (*Waterfall*)** onde se tenta adivinhar o sistema inteiro de uma vez só no primeiro dia. Ele é **iterativo e incremental por fatia ou contexto delimitado (*Bounded Context*)**:

1. Define-se a `Constitution` inicial uma vez na raiz do projeto;
2. Roda-se o ciclo `Specify → Plan → Tasks → Analyze → Implement` para a **Especificação 001** e valida-se tudo funcionando;
3. Repete-se o mesmo ciclo enxuto para a **Especificação 002**, **003**, **004**... construindo o sistema tijolo por tijolo sobre uma base sólida;
4. Se uma nova necessidade arquitetural surgir na frente (como na `Spec 007`, que adicionou o `api-gateway` e o `notification-service`), faz-se uma **emenda formal controlada na Constituição** (`v1.0.0` $\rightarrow$ `v1.1.0` registrada no `ADR-007`) e segue-se o ciclo normalmente, sem perder governança.

### As 7 Voltas do Ciclo SDD Executadas no TCC
| Iteração | Especificação | Foco da Volta no Ciclo SDD |
|---|---|---|
| **0** | `Constitution v1.0.0` | Governança inicial do monorepo e preservação da linha de base pré-SpecKit |
| **1** | `Spec 001` | Identidade, autenticação JWT, RBAC e instrumentadores (`iam-service`) |
| **2** | `Spec 002` | Cadastros mestres multi-filial e modelo da planilha `AN-NR-MAN-1001` (`equipment-service`) |
| **3** | `Spec 003` | Painel de vencimentos, monitor de prazos, *Saga* e validação técnica (`scheduling-service`) |
| **4** | `Spec 004` | Camada Anticorrupção e *polling* sobre o simulador *Metrika* (`integration-service`) |
| **5** | `Spec 005` | Observabilidade distribuída ponta a ponta com OpenTelemetry + Grafana LGTM |
| **6** | `Spec 006` | *Hardening* de produção (Flyway, *Transactional Outbox*, `.DLT`, ShedLock, SQL sem `N+1`, CI) |
| **7** | `Spec 007` (+ `v1.1.0`) | `api-gateway`, `notification-service` (SMTP/Webhook), importador `.xlsx` e fechamento do fluxo |

---

## 5. Resumo Comparativo: Por que esse Ciclo Faz Diferença?

| Aspecto | *Vibe Coding* (IA sem método) | Ágil Convencional (sem contratos prévios) | Ciclo de Vida SDD |
|---|---|---|---|
| **Onde a regra nasce** | Em *prompts* soltos que somem no chat | Em cartões breves e direto no código | Na `Constitution`, `spec.md` e contratos versionados |
| **Quando o erro aparece** | Tarde, quando um serviço falha ao chamar outro | No meio da programação ou em revisão de *PR* | **Antes do código**, nas fases `specify`, `plan` e `analyze` |
| **Papel dos testes** | Quase sempre feitos depois (ou esquecidos) | Varia conforme a pressa da equipe | Obrigatórios antes do código via `tasks.md` (TDD) |
| **Resultado em sistemas distribuídos** | Rápido no dia 1, alto retrabalho na semana 2 | Retrabalho frequente de integração entre módulos | Mais cuidado no início, **zero retrabalho arquitetural** depois |

---

## 6. Visão Crítica: Quando Usar (e Quando Não Usar) o Ciclo SDD?

Para responder com maturidade em uma banca avaliadora:
- **Onde o ciclo SDD brilha (cenário do TCC):** sistemas corporativos distribuídos, microsserviços, integrações assíncronas (Kafka/APIs externas), ambientes regulados/auditáveis (ISO 9001 / ISO 17025) e equipes que usam agentes de IA mas não podem correr risco de "alucinação arquitetural" ou perda de contratos.
- **Onde o ciclo SDD pode ser pesado demais:** protótipos rápidos descartáveis (*provas de conceito* de poucas horas), scripts simples de uso único ou pequenos ajustes visuais de baixíssimo risco, nos quais passar por 6 etapas formais geraria burocracia desnecessária.
