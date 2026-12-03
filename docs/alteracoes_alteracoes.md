# Histórico de Alterações — `main.tex`

Documento destinado ao registro detalhado de todas as modificações realizadas no arquivo `main.tex` (e arquivos correlatos, quando aplicável) do Trabalho de Conclusão de Curso (TCC).

---

## Registro de Alterações

### [2026-12-03] — Lote 1: Padronização da Capa (Página 1), Folha de Rosto (Página 2) e Folha de Aprovação (Página 3)

#### 1. Arquivos Modificados
- `main.tex` (linhas 102–167)
- `pre_textuais/folha_aprovacao.tex` (linha 11 — incluído pelo `main.tex` para gerar a Página 3)

#### 2. Resumo das Solicitações Atendidas
1. **Página 1 (Capa) — Inclusão do cabeçalho institucional antes dos nomes dos alunos:**
   - Atualizado o metadado `\instituicao` em `main.tex` para:
     ```latex
     \instituicao{%
     	FACULDADE SENAI FATESG\\
     	CURSO SUPERIOR DE BACHARELADO EM ENGENHARIA DE SOFTWARE%
     }
     ```
   - Redefinido o comando `\imprimircapa` em `main.tex` para exibir o cabeçalho em duas linhas centralizadas no topo da página, com espaçamento vertical (`\vspace*{1.5cm}`) antes dos nomes dos integrantes.
2. **Página 1 (Capa) — Remoção do negrito do título:**
   - Na redefinição de `\imprimircapa` em `main.tex`, removido o comando `\bfseries` da impressão do título (`\ABNTEXchapterfont\Large\imprimirtitulo`).
3. **Página 1 (Capa) — Todos os elementos em caixa alta (maiúsculo):**
   - Convertidos `\titulo` e `\autor` em `main.tex` para letras maiúsculas (preservando a acentuação da língua portuguesa).
   - Aplicado `\MakeUppercase{\imprimirlocal}` em `\imprimircapa` para exibir `GOIÂNIA` em maiúsculo na capa.
4. **Página 2 (Folha de Rosto) — Remoção da identificação da instituição:**
   - Redefinido o comando `\folhaderostocontent` em `main.tex` omitindo a linha `\imprimirinstituicao` que exibia *"Faculdade SENAI Fatesg / Curso de Bacharelado em Engenharia de Software"* entre o preâmbulo e o orientador.
5. **Página 2 (Folha de Rosto) — Remoção do negrito do título e padronização em maiúsculo:**
   - Removido `\bfseries` de `\imprimirtitulo` em `\folhaderostocontent`.
   - Mantidos os nomes dos alunos, o título/subtítulo e o local (`GOIÂNIA` via `\MakeUppercase{\imprimirlocal}`) em maiúsculo, preservando o preâmbulo e a linha `Orientador: Prof. Ramyres Aquino` em caixa normal.
6. **Página 3 (Folha de Aprovação) — Nomes dos integrantes e título/subtítulo em maiúsculo:**
   - Refletido automaticamente via macros `\imprimirautor` e `\imprimirtitulo` definidos em `main.tex`, mantendo `Goiânia`, o preâmbulo e os dados/assinaturas da banca avaliadora inalterados em `pre_textuais/folha_aprovacao.tex`.
7. **Página 3 (Folha de Aprovação) — Remoção do negrito do título:**
   - Removido o comando `\bfseries` da linha 11 de `pre_textuais/folha_aprovacao.tex` (`\ABNTEXchapterfont\Large\imprimirtitulo`).

#### 3. Verificação
- Documento recompilado com `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (código de saída `0`, 49 páginas geradas em `main.pdf`) e conferência visual realizada nas páginas 1, 2 e 3.

---

### [2026-12-03] — Lote 2: Definição do Tamanho `18pt` nos Títulos

#### 1. Arquivos Modificados
- `main.tex` (linhas 120–149)
- `pre_textuais/folha_aprovacao.tex` (linha 11)

#### 2. Resumo das Alterações Aplicadas
1. **Tamanho global dos títulos principais (`18pt` com entrelinha `21.6pt`):**
   - Adicionado em `main.tex`:
     ```latex
     \renewcommand{\ABNTEXchapterfontsize}{\fontsize{18pt}{21.6pt}\selectfont}
     ```
   - Essa redefinição aplica automaticamente `18pt` aos títulos de `RESUMO`, `ABSTRACT`, `LISTA DE FIGURAS`, `LISTA DE QUADROS`, `LISTA DE TABELAS`, `LISTA DE ABREVIATURAS E SIGLAS`, `SUMÁRIO`, todos os títulos de capítulos (`1` a `4`), `REFERÊNCIAS BIBLIOGRÁFICAS` e `APÊNDICES`.
2. **Título do trabalho nas Páginas 1, 2 e 3 em `18pt`:**
   - Substituído `\Large` por `\ABNTEXchapterfontsize` (`18pt`) na impressão de `\imprimirtitulo` em `\imprimircapa` (`main.tex`), `\folhaderostocontent` (`main.tex`) e na Folha de Aprovação (`pre_textuais/folha_aprovacao.tex`).

#### 3. Verificação
- Documento recompilado em duas passagens com `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (código de saída `0`, 48 páginas geradas em `main.pdf`, sumário e listas sincronizados) e validado visualmente.

---

### [2026-12-03] — Lote 3: Tamanho Padrão nos Nomes dos Integrantes e Padronização de `Goiânia-GO`

#### 1. Arquivos Modificados
- `main.tex` (linhas 110, 128, 134, 143 e 162)
- `pre_textuais/folha_aprovacao.tex` (linha 7)

#### 2. Resumo das Alterações Aplicadas
1. **Nomes dos integrantes no tamanho padrão (`12pt` / `\normalsize`):**
   - Substituído `\large` por `\normalsize` em `\imprimirautor` na Capa (`\imprimircapa` em `main.tex`), na Folha de Rosto (`\folhaderostocontent` em `main.tex`) e na Folha de Aprovação (`pre_textuais/folha_aprovacao.tex`).
2. **Padronização do local para `"Goiânia-GO"` sem caixa alta:**
   - Atualizado `\local{Goiânia-GO}` em `main.tex`.
   - Removido `\MakeUppercase` sobre `\imprimirlocal` na Capa (Página 1) e na Folha de Rosto (Página 2), padronizando a grafia exata `Goiânia-GO` nas páginas 1, 2 e 3.

#### 3. Verificação
- Documento recompilado com `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (código de saída `0`, 48 páginas em `main.pdf`) e validado visualmente nas páginas 1, 2 e 3.

---

### [2026-12-03] — Lote 4: Fonte `12pt` em `Goiânia-GO` / `2026` e Posicionamento do Cabeçalho no Topo da Página 1

#### 1. Arquivos Modificados
- `main.tex` (linhas 123–166)
- `pre_textuais/folha_aprovacao.tex` (linhas 30–32)

#### 2. Resumo das Alterações Aplicadas
1. **Local (`Goiânia-GO`) e ano (`2026`) em fonte `12pt` (`\normalsize`):**
   - Substituído `\large` (`14pt`) por `\normalsize` (`12pt`) na impressão de `\imprimirlocal` e `\imprimirdata` na Capa (`\imprimircapa` em `main.tex`), na Folha de Rosto (`\folhaderostocontent` em `main.tex`) e na Folha de Aprovação (`pre_textuais/folha_aprovacao.tex`).
2. **Cabeçalho institucional posicionado no início da Página 1 (Capa):**
   - Substituído `\center` por `\centering` (eliminando espaçamento vertical adicional de lista) e adicionado `\vspace*{-1.8cm}` antes de `\imprimirinstituicao` em `\imprimircapa` (`main.tex`), posicionando o cabeçalho na faixa superior da página (~`1,25cm`–`1,5cm` da borda superior).

#### 3. Verificação
- Documento recompilado com `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (código de saída `0`, 48 páginas em `main.pdf`) e validado visualmente nas páginas 1, 2 e 3.

---

### [2026-12-03] — Lote 5: Ajustes no Resumo/Abstract e Caixa Alta nas Listas de Figuras, Quadros e Tabelas

#### 1. Arquivos Modificados
- `pre_textuais/resumo_abstract.tex` (linhas 6–22)
- `main.tex` (linhas 91–94)

#### 2. Resumo das Alterações Aplicadas
1. **Resumo (Página 4) — Remoção de trecho metodológico/arquitetural detalhado:**
   - Removido de `pre_textuais/resumo_abstract.tex` o período *"Adotando Design Science Research combinada a um estudo de caso comparativo frente à linha de base pré-SpecKit do repositório, o sistema foi estruturado em sete módulos Java 21 / Spring Boot 3.2 – cinco microsserviços orientados a eventos via Apache Kafka com bancos PostgreSQL isolados, um API Gateway reativo e uma biblioteca técnica comum – incorporando Transactional Outbox, polling resiliente sobre o simulador Metrika, notificações SMTP/Webhook, importação da planilha industrial AN-NR-MAN-1001 (1.223 instrumentos) e observabilidade OpenTelemetry com Grafana LGTM."*
2. **Resumo (Página 4) — Separação das `Palavras-chave` por vírgula:**
   - Alterado o separador entre os termos de ponto (`.`) para vírgula (`,`):
     `Specification-Driven Development, Calibração de instrumentos, Arquitetura de microsserviços, Apache Kafka, Engenharia de Software.`
3. **Abstract (Página 5) — Alinhamento integral com o Resumo:**
   - Removido o período equivalente em inglês (*"Following Design Science Research combined with a comparative case study against the repository's pre-SpecKit baseline, the system was built as seven Java 21 / Spring Boot 3.2 modules ... OpenTelemetry observability with the Grafana LGTM stack."*) e alterado o separador de `Keywords` de ponto (`.`) para vírgula (`,`):
     `Specification-Driven Development, Instrument calibration, Microservices architecture, Apache Kafka, Software Engineering.`
4. **Lista de Figuras (Página 6) — Rótulos em caixa alta (`FIGURA 1`, `FIGURA 2`...):**
   - Adicionado `\renewcommand{\cftfigurename}{FIGURA\space}` em `main.tex`.
5. **Lista de Quadros (Página 7) — Rótulos em caixa alta (`QUADRO 1`, `QUADRO 2`...):**
   - Atualizado `\renewcommand{\cftquadroname}{QUADRO\space}` em `main.tex`.
6. **Lista de Tabelas (Página 8) — Rótulos em caixa alta (`TABELA 1`, `TABELA 2`...):**
   - Adicionado `\renewcommand{\cfttablename}{TABELA\space}` em `main.tex`.

#### 3. Verificação
- Documento recompilado com `pdflatex -interaction=nonstopmode -halt-on-error main.tex` (código de saída `0`, 48 páginas em `main.pdf`) e conferência visual realizada nas páginas 4, 5, 6, 7 e 8.

---

### [2026-12-03] — Lote 6: Criação do Guia de Resumos e Objetivos das Referências Bibliográficas

#### 1. Arquivos Criados
- `docs/resumo_referencias_bibliograficas.md`

#### 2. Resumo do Conteúdo Gerado
- Documentadas todas as **23 referências bibliográficas** efetivamente citadas na monografia (`main.bbl` / seção *Referências Bibliográficas* do `main.pdf`), na mesma ordem alfabética impressa.
- Para cada referência foram registrados:
  - Referência completa no padrão ABNT e respectiva chave BibTeX (`referencias.bib`);
  - **Resumo** do conteúdo da obra, artigo, norma técnica ou documentação oficial;
  - **Objetivo no TCC** (qual conceito, decisão arquitetural, regra metrológica ou método científico a obra fundamenta);
  - **Onde é citada** (capítulos e seções exatos do texto).
- Incluída também uma nota final identificando as 2 normas ABNT auxiliares de editoração presentes em `referencias.bib` (`NBR 14724:2011` e `NBR 10520:2023`).


---

### [2026-12-03] — Lote 7: Criação do Guia de Explicação Simples das Ferramentas Utilizadas

#### 1. Arquivos Criados
- `docs/explicacao_ferramentas_utilizadas.md`

#### 2. Resumo do Conteúdo Gerado
- Criado guia em linguagem simples e direta (*"O que é"* e *"Para que serviu no TCC"*) cobrindo todas as ferramentas, bibliotecas e tecnologias utilizadas na monografia, organizadas em 6 categorias:
  1. **Metodologia SDD, Inteligência Artificial e Contratos:** GitHub Spec Kit (`specify-cli`), `uv`, Antigravity CLI (`agy`), Modelos Gemini (LLMs), OpenAPI 3.1 e JSON Schema / RFC 9457.
  2. **Linguagem, Construção e Frameworks do Backend:** Java 21 (LTS), Apache Maven 3.9, Spring Boot 3.2.0, Spring Security + JWT, Spring Cloud Gateway e Apache POI (`poi-ooxml`).
  3. **Banco de Dados, Controle de Tabelas e Mensageria:** PostgreSQL 16, Flyway, ShedLock e Apache Kafka 3.7 (modo KRaft).
  4. **Simuladores do Ambiente Industrial:** Simulador *Metrika* (`system-api-mock` em Python 3.11 + FastAPI + SQLite) e Mailpit.
  5. **Observabilidade e Monitoramento:** OpenTelemetry (OTLP) + Micrometer + Logback, Grafana Tempo, Prometheus, Grafana Loki e Grafana.
  6. **Testes Automatizados, Infraestrutura, Versionamento e Escrita:** JUnit 5, H2 Database + `@EmbeddedKafka`, Docker / Docker Compose, Git / GitHub / GitHub Actions e LaTeX + `abnTeX2` + TikZ (e ProjectLibre).


---

### [2026-12-03] — Lote 8: Criação do Guia de Explicação Simples dos Termos Utilizados

#### 1. Arquivos Criados
- `docs/explicacao_termos_utilizados.md`

#### 2. Resumo do Conteúdo Gerado
- Criado glossário prático em linguagem simples (*"Em termos simples"* + *"No contexto do TCC"*) cobrindo os jargões técnicos, conceitos metodológicos, padrões arquiteturais e termos de domínio metrológico empregados na monografia, organizados em 6 categorias:
  1. **Metodologia SDD, Engenharia de Software e Pesquisa:** *Specification-Driven Development (SDD)*, *Vibe Coding*, *Single Source of Truth*, *Constitution* / *Constitution Check*, *Scope Guard*, *Design by Contract (DbC)* / *Contract-First*, *Shift-Left Verification*, *Human-in-the-Loop*, *Given/When/Then*, `FR` / `SC` / *Edge Cases*, *TDD* (*Red–Green–Refactor*), *ADR*, *Brownfield* (vs. *Greenfield*), *Baseline* / *WIP* e *Design Science Research (DSR)* / Estudo de Caso / Ameaças à Validade.
  2. **Arquitetura de Software, DDD e Microsserviços:** *Domain-Driven Design (DDD)*, *Bounded Context*, Linguagem Ubíqua, Camada Anticorrupção (*ACL*), Microsserviços, Baixo Acoplamento, *Database-per-Service*, *Monorepo* Multi-Módulo, *API Gateway*, Serviço *Stateless*, Serviço *Downstream*, Programação Reativa e Proxy Autenticado.
  3. **Mensageria Assíncrona, Consistência e Resiliência:** *Event-Driven Architecture (EDA)*, *CQRS* e Projeções (*Snapshots*), Guarda Temporal de Obsolescência (`updatedAt`), Padrão *Saga* e Ações Compensatórias, *Dual-Write*, *Transactional Outbox* e *Relay*, Transação *ACID*, Idempotência / `Idempotency-Key` / *Upsert*, *Dead Letter Queue (DLQ)* / *Dead Letter Topic (`.DLT`)*, *Polling* vs. *Webhook*, *Backoff* e *Fallback*.
  4. ***Hardening*, Banco de Dados, Segurança e Produção:** *Hardening*, *Fail-Fast*, Problema `N+1`, Paginação `{data, meta}`, Índice Único Parcial, *Soft Delete*, Bloqueio Referencial (`HTTP 409`), *IAM*, *RBAC*, *Access Token* vs. *Refresh Token*, Isolamento Multi-Filial (*Multi-Tenancy*), *Rate Limiting* (`HTTP 429`), *CORS*, *RFC 9457 (Problem Details)*, Contêiner *Non-Root*, Integração Contínua (*CI*) e Sombreamento de Configuração.
  5. **Observabilidade e Telemetria Distribuída:** Observabilidade (vs. Monitoramento), *Traces* / `trace_id` / `span` / `X-Correlation-Id` / `traceparent` (W3C), *Vendor-Neutral* / *OTLP*, Métricas *RED*, *Sampling* / *Tail-Based Sampling*, Contenção de Logs (`ERROR`-only) e Mascaramento de Segredos.
  6. **Metrologia Industrial e Domínio Fabril:** Calibração e Rastreabilidade Metrológica, `TAG` / Faixa Nominal (*Range*) / Faixa de Uso, Erro Máximo Encontrado / Erro Máximo Aceitável / Incerteza de Medição, Validação Técnica Imutável (`APROVADO` vs. `REPROVADO`) / Agendamento Corretivo, Periodicidade / Antecedência Configurável (`DIAS_ANTECEDENCIA_AVISO`), *PCC* / *PPRO* e *ERP* (SAP).


---

### [2026-12-03] — Lote 9: Criação do Guia sobre o Ciclo de Vida do SDD

#### 1. Arquivos Criados
- `docs/ciclo_de_vida_sdd.md`

#### 2. Resumo do Conteúdo Gerado
- Criado guia didático e completo sobre o ciclo de vida do *Specification-Driven Development* (SDD) operacionalizado com o *GitHub Spec Kit* e o *Antigravity CLI*, estruturado em 6 seções:
  1. **Visão Geral e Fluxo Visual:** lógica central do ciclo (*especificar e validar antes de programar*) e fluxograma Mermaid das etapas, portões humanos e laços iterativos.
  2. **Os 6 Princípios Estruturantes:** *Single Source of Truth*, *Constitution*, separação entre *"O Quê"* e *"Como"*, rastreabilidade `Requisito → Tarefa → Teste`, *Shift-Left Verification* e *Human-in-the-Loop*.
  3. **Passo a Passo Detalhado das Etapas:** explicação prática, regras/travas (*Scope Guard*, *Constitution Check*, cobertura de 100%), artefatos gerados e exemplos reais do TCC para cada estágio (`constitution`, `specify` + `checklist`, `clarify`, `plan`, `tasks`, `analyze` + `converge` e `implement` via TDD *Red–Green–Refactor*).
  4. **Execução Iterativa em Projetos Reais:** como o ciclo rodou incrementalmente nas 7 especificações (`Specs 001` a `007`) e como funcionam emendas controladas à Constituição (`v1.0.0` $\rightarrow$ `v1.1.0`).
  5. **Quadro Comparativo:** diferenças práticas frente ao *Vibe Coding* e ao Ágil convencional sem contratos prévios.
  6. **Visão Crítica:** cenários em que o ciclo SDD gera alto retorno versus cenários simples em que pode representar sobrecarga documental.


---

### [2026-12-03] — Lote 10: Reformulação do Guia `explicacao_termos_utilizados.md` para Formato Direto e Memorável

#### 1. Arquivos Modificados
- `docs/explicacao_termos_utilizados.md`

#### 2. Resumo das Alterações Aplicadas
- Mantidos os **64 termos principais** das 6 categorias da monografia, substituindo o formato anterior de múltiplos subtópicos pelo formato direto **`Termo: explicação`** em parágrafo único.
- Reescritas todas as definições com linguagem fluida, imagens mentais e analogias práticas do dia a dia (ex.: *"planta antes do tijolo"*, *"terreno vazio vs. ocupado"*, *"portaria única"*, *"caixa de saída + carteiro interno"*, *"caixa-preta de avião"*), facilitando a leitura rápida, compreensão imediata e fixação na memória.


---

### [2026-12-03] — Lote 11: Reformulação do Guia `explicacao_ferramentas_utilizadas.md` para Formato Direto e Memorável

#### 1. Arquivos Modificados
- `docs/explicacao_ferramentas_utilizadas.md`

#### 2. Resumo das Alterações Aplicadas
- Reescritas todas as **28 ferramentas e tecnologias** (nas mesmas 6 categorias) seguindo a mesma lógica direta de parágrafo único (`Ferramenta: explicação`), sem subtópicos separados.
- Adotadas imagens mentais simples e conectadas ao uso prático no TCC (ex.: *"trilho metodológico"*, *"maestro de montagem"*, *"portaria única"*, *"Git para o banco de dados"*, *"cadeado compartilhado"*, *"rodovia central de eventos"*, *"versões de bolso na memória RAM"*), facilitando leitura rápida e fixação na mente.


---

### [2026-12-03] — Lote 12: Criação do Roteiro de Slides da Apresentação

#### 1. Arquivos Criados
- `docs/roteiro_slides_apresentacao.md`

#### 2. Resumo do Conteúdo Gerado
- Roteiro com **14 slides** no formato pedido (`#Page`, `#Texto`, `#Imagem`), seguindo a estrutura de tempo definida:
  - **Capa** (Slide 1);
  - **Solução — 3 min** (Slides 2–3): a dor da planilha `AN-NR-MAN-1001` (1.223 instrumentos), o que a plataforma resolve e a dupla motivação (industrial e acadêmica) com a pergunta de pesquisa;
  - **SDD e Aplicação — 5 min** (Slides 4–9): o que é SDD e seu ciclo; ferramentas, modelo de IA e as 9 *skills*; estratégia *brownfield* e Constitution; arquitetura resultante; decisões (ADRs); desafios;
  - **Demonstração / Hands-on — 5 min** (Slides 10–11): **workflow CORE definido como o ciclo de vida de uma calibração, do vencimento ao certificado aprovado** (login → importação da planilha → monitor de prazos → agendamento no Metrika → *polling* do certificado → validação APROVADO → alerta no Mailpit), seguido da prova na observabilidade (1 `trace_id` com 11 *spans* no Grafana);
  - **Custos, Resultados, Conclusão e Projeto Futuro — 2 min** (Slides 12–13);
  - **Agradecimentos** (Slide 14).
- As imagens reaproveitam as Figuras 1 a 4 do TCC onde possível; as demais trazem descrição visual para criação.
- **Pendência sinalizada no slide 12:** o total de *tokens* consumidos não foi registrado em `04-metricas-consumo-e-qualidade.md` (todas as linhas estão como *"preencher do painel"*), então o campo foi deixado como `[PREENCHER]`.
