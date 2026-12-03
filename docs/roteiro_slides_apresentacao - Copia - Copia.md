# Roteiro de Slides para a Apresentação do TCC

## BLOCO 3 — DEMONSTRAÇÃO / HANDS-ON (5 min · 2 slides)

> **Workflow CORE escolhido:** **o ciclo de vida de uma calibração, do vencimento ao certificado aprovado.** É o fluxo que responde à dor do Slide 2, passa por todos os 5 microsserviços, pelo Kafka, pela terceirizada simulada (Metrika) e termina com prova na observabilidade.

### Slide 10
**#Page**
10 — Demonstração: Do Vencimento ao Certificado Aprovado

**#Texto**
- **Roteiro ao vivo (workflow CORE):**
  1. **Login** como ADMINISTRADOR no `api-gateway` (:8080) → recebe o JWT
  2. **Importar** a planilha `AN-NR-MAN-1001` (`.xlsx`) → instrumentos cadastrados
  3. **Rodar o monitor de prazos** → painel mostra o instrumento em `PROXIMO_VENCIMENTO`
  4. **Agendamento** enviado à terceirizada (*Metrika*) via Kafka + Outbox
  5. **Polling** coleta o certificado PDF
  6. **Validação técnica: APROVADO** → próxima data avança
  7. **Alerta** chega no Mailpit (e-mail)
- **Plano B:** vídeo gravado do mesmo fluxo, caso a rede ou o Docker falhem

**#Imagem**
Fluxograma em 7 passos numerados, da esquerda para a direita, com ícones: cadeado (login) → planilha (importação) → relógio (monitor) → calendário (agendamento) → nuvem "Metrika" com setas circulares (polling) → PDF com selo verde "APROVADO" → envelope (Mailpit). Pode ser usada como apoio a **Figura 3 do TCC** (fluxo distribuído da Saga de calibração).

---

### Slide 11
**#Page**
11 — Demonstração: Provando que Funcionou (Observabilidade)

**#Texto**
- No **Grafana**, buscar o `trace_id` da operação demonstrada:
  - **1 único `trace_id` encadeando 11 *spans*:** HTTP → Kafka → integration-service → Metrika → Kafka → Saga
- **Loki:** 100% dos logs são `ERROR` reais · **zero senhas ou *tokens* vazados**
- **Prometheus:** métricas RED (taxa, erros, tempo) + contadores de negócio `fabrica.*`
- **Mensagem para a banca:** dá para enxergar **onde, quando e por que** cada passo aconteceu

**#Imagem**
Print da tela do Grafana (Tempo) mostrando a cascata ("waterfall") de 11 spans coloridos de um mesmo trace. Alternativa: usar a **Figura 4 do TCC** (pipeline OpenTelemetry → OTel Collector → Tempo / Prometheus / Loki → Grafana).

---

## BLOCO 4 — CUSTOS, RESULTADOS, CONCLUSÃO E PROJETO FUTURO (2 min · 2 slides)

### Slide 12
**#Page**
12 — Custos e Resultados

**#Texto**
- **Custos:**
  - **Ferramentas:** stack 100% *open source* (Java, Spring, PostgreSQL, Kafka, Grafana, Docker, Spec Kit)
  - **Infraestrutura:** tudo local via Docker Compose + simulador da terceirizada (sem ambiente pago)
  - **Esforço com IA:** cerca de **30 turnos de interação** em **2 dias** (29–30/11) para as 7 specs
  - **Tokens:** *[PREENCHER com o total do painel/billing, se for apresentado]*
- **Resultados (7 especificações):**

| 112 requisitos | 41 casos de borda | 186 tarefas | 46 ambiguidades resolvidas antes do código | **0 retrabalho arquitetural** | **72/72 testes** |
|---|---|---|---|---|---|

- Repositório: de 2 serviços parciais para **7 módulos** e **20.705 linhas** de código Java

**#Imagem**
Seis "cards" de números grandes (estilo painel/KPI) em duas linhas de três: 112 · 41 · 186 · 46 · **0** (em verde, destacado) · 72/72 (com check verde). Acima, uma faixa fina com ícones de "open source" e Docker indicando custo de infraestrutura zero.

---

### Slide 13
**#Page**
13 — Conclusão e Projeto Futuro

**#Texto**
- **Resposta à pergunta de pesquisa:** o SDD **reduziu ambiguidades e eliminou o retrabalho arquitetural** neste caso
  - Os erros foram achados ao confrontar a spec com a realidade (planilha e Metrika), não no meio do código
- **Objetivos:** 5 atendidos · 1 parcial (avaliação restrita ao *backend*)
- **Limites (ameaças à validade):** estudo de caso único · terceirizada simulada · sem SAP real
- **Próximos passos:**
  - Construir o ***frontend*** usando os contratos OpenAPI já prontos
  - Validar com os **instrumentistas** reais
  - Ampliar a discussão sobre SDD com modelos de linguagem

**#Imagem**
Ilustração de uma ponte em construção: o lado esquerdo já concluído com o rótulo "Backend (pronto)" e o lado direito em andaimes com o rótulo "Frontend (próxima etapa)". Embaixo da ponte, um pequeno selo verde "SDD: 0 retrabalho".

---

## AGRADECIMENTOS

### Slide 14
**#Page**
14 — Agradecimentos

**#Texto**
- **Obrigado!**
- Ao orientador **Prof. Ramyres Aquino**
- À **Faculdade SENAI Fatesg** e ao curso de Engenharia de Software
- Às nossas famílias e a todos que apoiaram o projeto
- **Perguntas?**
- Daniel · José Carlos · Lucas · Pedro

**#Imagem**
Fundo igual ao da capa (azul-escuro e branco), com o logotipo da Faculdade SENAI Fatesg centralizado e, abaixo, a palavra "Obrigado!" em destaque. Opcional: um QR Code no canto inferior direito apontando para o repositório do projeto.
