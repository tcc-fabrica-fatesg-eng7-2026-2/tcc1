# Guia Rápido para Memorizar as Ferramentas Utilizadas no TCC

Explicações diretas, visuais e fáceis de gravar na mente sobre cada tecnologia usada no projeto.

---

## 1. Metodologia SDD, Inteligência Artificial e Contratos

**1. GitHub Spec Kit (`specify-cli`):** É o "trilho metodológico" criado pelo GitHub que organiza o SDD em etapas obrigatórias (`constitution` $\rightarrow$ `specify` $\rightarrow$ `plan` $\rightarrow$ `tasks` $\rightarrow$ `analyze` $\rightarrow$ `implement`), impedindo que o time ou a IA pulem direto para o código no improviso.

**2. Antigravity CLI (`agy`):** É o agente de engenharia no terminal que se conecta nativamente às 9 *skills* do Spec Kit, lendo arquivos, rodando comandos e escrevendo especificações, testes e código sob supervisão direta dos desenvolvedores.

**3. Modelos Gemini (LLMs):** São o "cérebro de IA generativa" acoplado ao Antigravity que acelerou a escrita de especificações, contratos e suítes de teste — sempre passando pela aprovação humana (*human-in-the-loop*) em cada etapa.

**4. OpenAPI 3.1:** É o "manual oficial de rotas" (em YAML) onde desenhamos todos os endereços `/api/v1/...`, entradas e respostas HTTP **antes** de programar, deixando o *backend* pronto para o futuro *frontend* encaixar de primeira.

**5. JSON Schema (e RFC 9457):** O **JSON Schema** funciona como um "molde rígido" que garante que nenhuma mensagem entre no Kafka fora do formato combinado, enquanto a **RFC 9457** padroniza qualquer erro HTTP num envelope JSON limpo e igual para todos os serviços.

---

## 2. Linguagem, Construção e Frameworks do Backend

**6. Java 21 (LTS):** É a versão moderna de suporte longo da linguagem Java usada para programar todos os 7 módulos do `fabrica-backend`, trazendo código fortemente tipado, seguro e recursos atuais como *records*.

**7. Apache Maven 3.9:** É o "maestro de montagem" do projeto Java: amarrou os 7 módulos independentes num único repositório (*monorepo*), garantindo as mesmas versões de bibliotecas e rodando todos os 72 testes juntos com um só comando (`mvn test`).

**8. Spring Boot 3.2.0:** É a "espinha dorsal" dos 5 microsserviços de negócio (`iam`, `equipment`, `scheduling`, `integration` e `notification`), entregando pronto o servidor web, acesso ao banco, validações e envio de e-mail sem precisar reinventar a roda.

**9. Spring Security + JWT:** É o "segurança com crachá digital" do sistema: gera um *token* assinado (JWT) no login e confere em cada chamada quem é o usuário, qual é o cargo dele (`ADMINISTRADOR` ou `INSTRUMENTADOR`) e a qual filial ele pertence.

**10. Spring Cloud Gateway (WebFlux / Netty):** É a "portaria única de alta velocidade" (`api-gateway` na porta `8080`): recebe todas as chamadas externas num só endereço, valida o crachá JWT, controla excesso de requisições e encaminha para o microsserviço certo lá dentro.

**11. Apache POI (`poi-ooxml`):** É o "leitor nativo de Excel" para Java que permitiu ler diretamente as abas da planilha industrial `AN-NR-MAN-1001` (`.xlsx`) e importar os **1.223 instrumentos reais** para o banco em segundos, sem digitação manual.

---

## 3. Banco de Dados, Controle de Tabelas e Mensageria

**12. PostgreSQL 16:** É o banco de dados relacional robusto onde moram os dados oficiais do sistema, dividido em **5 bancos totalmente isolados** (`iam_db`, `equipment_db`, `scheduling_db`, `integration_db` e `notification_db`) para nenhum serviço invadir a tabela do outro.

**13. Flyway:** Funciona como um "Git para o banco de dados": lê scripts SQL numerados (`V1__init.sql`...) e cria ou atualiza todas as tabelas automaticamente assim que o serviço liga, mantendo todos os ambientes idênticos.

**14. ShedLock:** É um "cadeado compartilhado no banco" para rotinas automáticas: se houver mais de uma cópia do mesmo serviço ligada, ele garante que o monitor de vencimentos ou o robô de certificados rode em apenas uma delas por vez, sem duplicar trabalho.

**15. Apache Kafka 3.7 (Modo KRaft):** É a "rodovia central de eventos" que conecta os microsserviços sem acoplamento direto: um serviço publica o que aconteceu e segue sua vida, enquanto os outros consomem no seu tempo (já na versão moderna *KRaft*, que dispensa o antigo ZooKeeper).

---

## 4. Simuladores do Ambiente Industrial

**16. Simulador *Metrika* (`system-api-mock` — Python + FastAPI + SQLite):** É um "clone fiel de laboratório" feito em Python a partir das telas reais da empresa terceirizada de calibração, permitindo testar de verdade abertura de ordens, cancelamentos, *polling* e download de PDF sem tocar no sistema produtivo externo.

**17. Mailpit:** Funciona como uma "caixa de e-mail de mentira com tela web": captura localmente todos os alertas de calibração disparados pelo `notification-service` para provarmos que os e-mails saem certinhos, sem correr risco de enviar mensagens reais para fora.

---

## 5. Observabilidade e Monitoramento (Pilha OTel + Grafana LGTM)

**18. OpenTelemetry (OTLP) + Micrometer + Logback:** São os "sensores internos" instalados nos serviços Java: carimbam cada operação com um código único de rastreio (`trace_id`), escondem senhas nos logs com `***` e enviam tudo para o coletor central (*OTel Collector*).

**19. Grafana Tempo:** É o "arquivo de rastreamento de viagens": guarda o caminho completo que uma requisição percorreu passando pelo Gateway, pelo Kafka e pelo *Metrika*, mostrando quanto tempo gastou em cada parada.

**20. Prometheus:** É o "relógio de batimentos cardíacos" do sistema: armazena números ao longo do tempo (quantas chamadas entraram por segundo, quantas deram erro, tempo de resposta e contadores de calibrações).

**21. Grafana Loki:** É a "central enxuta de falhas": concentra num único lugar apenas os logs de erro real (`ERROR` e `CRITICAL`) de todos os microsserviços, facilitando achar a causa de um problema sem garimpar milhões de linhas inúteis.

**22. Grafana:** É o "painel de comando visual" no navegador que junta Tempo, Prometheus e Loki na mesma tela — permitindo clicar num pico de erro no gráfico e já cair direto no log e no rastro exato daquela requisição.

---

## 6. Testes Automatizados, Infraestrutura, Versionamento e Escrita

**23. JUnit 5:** É o "juiz automatizado" do código Java que executa os **72 testes** criados no ciclo TDD, aprovando ou reprovando na hora se alguma regra metrológica ou de segurança for quebrada.

**24. H2 Database e `@EmbeddedKafka`:** São "versões de bolso na memória RAM" do banco SQL e do Kafka usadas durante o `mvn test`, permitindo rodar toda a bateria de 72 testes em cerca de 2 minutos em qualquer máquina, mesmo sem Docker aberto.

**25. Docker e Docker Compose:** O **Docker** empacota cada serviço numa "caixa fechada padronizada" (contêiner), e o **Docker Compose** sobe a fábrica inteira de uma vez só (5 bancos Postgres, Kafka, *Metrika*, Mailpit, observabilidade e microsserviços) com um único comando.

**26. Git, GitHub e GitHub Actions:** O **Git/GitHub** guarda a linha do tempo auditável do projeto (separando o antes do SDD e as 7 *branches* das especificações), enquanto o **GitHub Actions** é o robô na nuvem que roda os testes Java e compila o PDF do TCC automaticamente a cada envio.

**27. LaTeX + `abnTeX2` + TikZ (e ProjectLibre):** O **LaTeX** com **`abnTeX2`** diagrama a monografia automaticamente nas normas da ABNT, o **TikZ** desenha as figuras de arquitetura direto via código com nitidez perfeita, e o **ProjectLibre** estruturou o cronograma de etapas do TCC.
