# Relato Técnico de Utilização do GitHub Spec Kit (`specify`)

Este documento consolida os aspectos técnicos, operacionais e críticos observados durante a adoção da ferramenta **GitHub Spec Kit** no projeto `fabrica-backend`, visando embasar a avaliação da metodologia SDD no TCC.

---

## 1. Ambiente e Versão Utilizada

| Componente | Versão / Detalhe |
|---|---|
| Ferramenta SDD | GitHub Spec Kit (`specify-cli` versão `1.4.6.dev0`) |
| Gerenciador Python/CLI | `uv` / `uvx` (`/home/jose/.local/bin/specify`) |
| Agente / Harness Integrado | Antigravity CLI (`--integration agy`) |
| Sistema Operacional | Linux (Ubuntu — kernel `7.0.0-43-generic`) |
| Tipo de Scripts | Bash (`--script sh`) |
| Repositório Alvo | `fabrica-backend` (branch `sdd/speckit-setup`, criada a partir da `main` em `ab0d54f`) |

---

## 2. Processo de Inicialização e Comandos Executados

### 2.1 Verificação de pré-requisitos
```bash
specify check
```
O comando validou o ambiente e detectou a disponibilidade do **Antigravity** e **Gemini CLI**.

### 2.2 Incidente de descoberta da chave de integração
Na primeira tentativa de inicialização não interativa:
```bash
specify init --here --integration antigravity --script sh --force --non-interactive
```
A CLI retornou:
> `Error: Integration init failed: Unknown integration 'antigravity' (not found in catalog)`

Ao tentar listar integrações com `specify integration list`, a CLI retornou erro exigindo que o diretório já fosse um projeto Spec Kit (`.specify/`). A verificação direta do pacote instalado (`specify_cli/integrations/`) revelou que a chave canônica da integração Antigravity é **`agy`**.

### 2.3 Inicialização bem-sucedida
```bash
specify init --here --integration agy --script sh --force --non-interactive
```
O uso de `--here --force --non-interactive` permitiu inicializar o SpecKit em um repositório **brownfield** (já contendo `iam-service` e `equipment-service`) sem sobrescrever nenhum arquivo de código Java existente.

---

## 3. Anatomia dos Artefatos Gerados pelo SpecKit

A inicialização criou duas árvores principais na raiz do `fabrica-backend`:

### 3.1 Infraestrutura SDD (`.specify/`)
- `.specify/memory/constitution.md` — Constituição do projeto (princípios arquiteturais, restrições de stack e governança).
- `.specify/templates/` — Templates oficiais de `constitution-template.md`, `spec-template.md`, `plan-template.md`, `tasks-template.md` e `checklist-template.md`.
- `.specify/scripts/bash/` — Scripts utilitários de automação (`resolve-template.sh`, `create-new-feature.sh`, `setup-plan.sh`, `setup-tasks.sh`, `check-prerequisites.sh`, `markdown_sections.py`).
- `.specify/workflows/speckit/workflow.yml` — Definição do fluxo padrão de fases SDD.
- `.specify/integration.json` e `.specify/init-options.json` — Metadados de configuração da integração `agy`.

### 3.2 Skills de Integração com o Agente (`.agents/skills/`)
Foram instaladas 9 skills seguindo o layout nativo do Antigravity (`.agents/skills/speckit-<fase>/SKILL.md`):
1. `speckit-constitution` — Criação/emenda governada da constituição (com *Scope Guard* proibindo alterações de código durante governança).
2. `speckit-specify` — Redação de especificação funcional agnóstica de tecnologia (histórias priorizadas P1/P2/P3, cenários Given/When/Then, requisitos FR-NNN e critérios mensuráveis SC-NNN).
3. `speckit-clarify` — Identificação estruturada de ambiguidades antes do planejamento.
4. `speckit-plan` — Planejamento técnico (`plan.md`, `research.md`, `data-model.md`, `contracts/`, `quickstart.md`) com *Constitution Check* obrigatório.
5. `speckit-tasks` — Quebra em tarefas rastreáveis (`T001`, `[P]`, `[US1]`) ordenadas por dependência e fatias independentes.
6. `speckit-checklist` — Geração de checklists de qualidade de requisitos.
7. `speckit-analyze` — Análise cruzada de consistência entre `spec.md`, `plan.md`, `tasks.md` e `constitution.md`.
8. `speckit-implement` — Execução controlada das tarefas com validação por checkpoints.
9. `speckit-converge` — Convergência e reconciliação de artefatos.

---

## 4. Fluxo de Execução da Fase 1 (`speckit-constitution`)

Seguindo estritamente o protocolo da skill `.agents/skills/speckit-constitution/SKILL.md`:
1. Verificação de hooks de extensão (`.specify/extensions.yml` ausente — comportamento esperado).
2. Execução do resolvedor de template oficial:
   ```bash
   .specify/scripts/bash/resolve-template.sh constitution-template --json
   ```
3. Preenchimento dos placeholders com os 7 princípios ratificados (`v1.0.0`, data `2026-11-29`), respeitando o *Scope Guard* (nenhum código Java ou arquivo de build alterado durante a fase de constituição).
4. Inclusão do *Sync Impact Report* em comentário HTML no topo do arquivo para revisão humana antes de merge.

---

## 5. Observações Preliminares para o TCC (Pontos Fortes e Limitações)

### Pontos Fortes Observados
- **Separação rigorosa entre governança, especificação e implementação:** o *Scope Guard* em `speckit-constitution` impede que o agente "pule" direto para o código antes de fixar regras arquiteturais.
- **Compatibilidade com projetos brownfield:** `--here --force` integrou o SpecKit sobre um repositório Java existente sem conflitar com diretórios de código.
- **Padronização de critérios testáveis:** os templates forçam critérios Given/When/Then, priorização P1/P2/P3 e *Constitution Check* em todo plano técnico.

### Limitações / Fricções Observadas
- **Ergonomia da CLI em modo não interativo:** divergência entre o nome exibido em `specify check` (`Antigravity`) e o ID aceito por `--integration` (`agy`), e impossibilidade de rodar `specify integration list` antes do `init`.
- **Arquitetura multi-serviço:** o template padrão de `plan.md` assume por padrão um repositório monolítico simples (`src/` ou `backend/` + `frontend/`), exigindo adaptação explícita da equipe para projetos multi-módulo Maven com 4 microserviços e mensageria Kafka (resolvida via Abordagem A: 1 Constitution global + 4 Specs numeradas por Bounded Context).
- **Segurança da pasta `.agents/`:** a própria CLI alerta sobre revisar o versionamento de `.agents/` caso algum agente armazene credenciais locais; no nosso caso, `.agents/skills/` contém apenas definições estáticas de skills sem segredos.
