# Guia Rápido para Memorizar os 64 Termos do TCC

Explicações diretas, visuais e fáceis de gravar na mente para leitura e apresentação.

---

## 1. Metodologia SDD, Engenharia de Software e Pesquisa

**1. Specification-Driven Development (SDD):** É a metodologia em que a **planta da obra vem obrigatoriamente antes do tijolo**: primeiro escreve-se e aprova-se a especificação completa das regras e contratos do sistema; só depois o código e os testes são construídos seguindo fielmente esse documento, sem espaço para improviso.

**2. Vibe Coding:** É o hábito de programar pedindo código para a IA no improviso, apenas conversando solto no chat (*"cria aí uma API de agendamento"*), indo "no sentimento" (*vibe*) sem regras arquiteturais fixas. Parece rápido no primeiro dia, mas em sistemas grandes vira uma colcha de retalhos cheia de conflitos e retrabalho.

**3. Single Source of Truth (Fonte Única de Verdade):** É combinar **um único lugar oficial** onde mora a regra verdadeira do projeto (no SDD, a pasta `specs/`). Se o código faz algo diferente do que está na especificação, não há discussão: o código está errado ou o documento precisa ser atualizado oficialmente antes.

**4. Constitution e Constitution Check:** A **Constitution** é a "lei maior" do projeto com regras inegociáveis (segurança, bancos separados, padrão de erros, testes obrigatórios); já o **Constitution Check** é a "fiscalização de obra" feita em todo plano técnico para provar que nenhuma dessas leis foi quebrada antes de programar.

**5. Scope Guard (Guardião de Escopo):** É o "freio" que impede pular etapas — por exemplo, travar o agente de IA para que ele não saia alterando código Java enquanto a equipe ainda está apenas definindo regras ou especificações.

**6. Design by Contract (DbC) e Contract-First:** É a regra do "combinado não sai caro": antes de programar, desenha-se o contrato oficial da API (*OpenAPI* e *JSON Schema*) dizendo exatamente o que entra, o que sai e quais erros existem. Assim, *backend* e futuro *frontend* se encaixam sem surpresas.

**7. Shift-Left Verification (Verificação Antecipada):** Imagine a linha do tempo do projeto da esquerda (início/requisitos) para a direita (entrega final). *Shift-Left* é puxar a caça aos erros para o começo: consertar uma falha num texto leva 2 minutos; consertar a mesma falha depois de programar 5 microsserviços leva semanas.

**8. Human-in-the-Loop (Humano no Circuito):** Significa que a IA trabalha como copiloto, nunca no piloto automático sozinho: em toda virada de etapa existe uma "catraca humana" onde os engenheiros revisam, corrigem e aprovam o que foi gerado.

**9. Given / When / Then (Dado / Quando / Então):** É uma fórmula de três passos para escrever regras sem dupla interpretação: **Dado** um cenário inicial $\rightarrow$ **Quando** uma ação acontece $\rightarrow$ **Então** este resultado exato deve ocorrer. Vira quase automaticamente um teste de software.

**10. Requisito Funcional (`FR`) e Critério de Sucesso (`SC`):** O **Requisito Funcional (`FR`)** diz *o que o sistema tem obrigação de fazer* (ex.: bloquear conta inativada); já o **Critério de Sucesso (`SC`)** é a *régua mensurável* que prova que aquilo deu certo de verdade.

**11. Caso de Borda (*Edge Case*):** É pensar nas situações extremas ou raras onde os sistemas costumam quebrar — como *"e se tentarem inativar o último administrador?"* ou *"e se subirem uma planilha com linhas repetidas?"*.

**12. Test-Driven Development (TDD) e *Red–Green–Refactor*:** É escrever o teste automatizado **antes** do código em três passos curtos: **Red** (cria o teste e vê ele falhar no vermelho), **Green** (faz o código mínimo para passar no verde) e **Refactor** (limpa e melhora o código mantendo tudo verde).

**13. Architectural Decision Record (ADR):** É uma "ata curta de decisão" guardada no repositório explicando **por que** a equipe escolheu o caminho A em vez do B (ex.: por que usar *polling* em vez de *webhook*). Evita que o motivo das escolhas se perca no tempo.

**14. Brownfield (vs. Greenfield):** Pense em terrenos de construção: *Greenfield* ("campo verde") é começar um software do zero absoluto numa pasta vazia; já *Brownfield* ("terreno já ocupado") é evoluir um projeto que já tem código antigo rodando, arrumando a casa sem demolir o que aproveita.

**15. Linha de Base (*Baseline*) e *Work in Progress* (WIP):** A **Baseline** é a "foto do antes" congelada para comparar cientificamente o antes e o depois da metodologia; já **WIP** ("trabalho pela metade") é código deixado inacabado no meio do caminho, sem testes nem fechamento.

**16. Design Science Research (DSR), Estudo de Caso e Ameaças à Validade:** A **DSR** é o método científico da Engenharia que produz ciência construindo e testando um artefato real; o **Estudo de Caso** mede esse uso na prática; e as **Ameaças à Validade** apontam com transparência os limites do estudo antes de generalizar.

---

## 2. Arquitetura de Software, DDD e Microsserviços

**17. Domain-Driven Design (DDD):** É a filosofia de organizar o código espelhando fielmente como o negócio real da fábrica funciona, colocando as regras do domínio (metrologia e calibração) no coração da arquitetura.

**18. Bounded Context (Contexto Delimitado) e Linguagem Ubíqua:** **Bounded Context** é dividir um sistema grande em "departamentos independentes" com fronteiras claras (Usuários, Equipamentos, Agendamentos); **Linguagem Ubíqua** é usar exatamente os mesmos nomes da fábrica (`TAG`, `Certificado`, `Periodicidade`) dentro do código, sem traduções confusas.

**19. Camada Anticorrupção — ACL (*Anti-Corruption Layer*):** Funciona como um **adaptador e escudo** na fronteira com sistemas de terceiros (como o *Metrika*): ela traduz os formatos externos para o nosso padrão e impede que defeitos ou mudanças de fora "contaminem" o interior do nosso sistema.

**20. Microsserviços e Baixo Acoplamento:** Em vez de um bloco único gigante (*monólito*) onde um erro derruba tudo, **microsserviços** dividem o sistema em pequenos programas independentes; **baixo acoplamento** significa que um serviço depende o mínimo possível da vida interna do outro.

**21. Database-per-Service (Um Banco por Serviço):** Regra de ouro dos microsserviços: cada serviço tem seu **próprio cofre exclusivo** (seu próprio banco PostgreSQL). Nenhum serviço pode invadir ou consultar direto as tabelas do banco do vizinho.

**22. Monorepo Multi-Módulo:** É guardar todos os microsserviços independentes dentro de **um único repositório Git**, separados em pastas organizadas. Eles rodam separados, mas podem ser compilados e testados todos juntos com um único comando.

**23. API Gateway:** É a **"portaria única" do prédio** (porta `8080`): o cliente externo ou *frontend* não precisa decorar o endereço de 5 serviços internos — ele bate apenas na portaria, que confere o crachá (JWT) e encaminha para a sala certa.

**24. Serviço *Stateless* e Serviço *Downstream*:** **Stateless** ("sem estado") é um serviço que não prende sessão de usuário na própria memória RAM; já **Downstream** ("rio abaixo") é qualquer microsserviço interno que recebe a chamada repassada pelo *API Gateway*.

**25. Programação Reativa (Não Bloqueante):** É o modelo do "garçom ágil": em vez de anotar o pedido de uma mesa e ficar parado na porta da cozinha esperando o prato sair, o sistema anota e já atende centenas de outras conexões enquanto aguarda a resposta voltar.

**26. Proxy Autenticado:** É um "intermediário de confiança": quando o usuário pede o PDF do certificado, nosso servidor vai até o sistema externo usando a senha secreta da integração, busca o arquivo e entrega ao usuário sem nunca expor essa credencial externa.

---

## 3. Mensageria Assíncrona, Consistência e Resiliência

**27. Event-Driven Architecture (EDA — Arquitetura Orientada a Eventos):** Em vez de um serviço telefonar para outro e ficar travado esperando na linha, ele publica um aviso num mural central (Kafka) dizendo *"aconteceu tal coisa!"* e segue trabalhando; quem tiver interesse lê o aviso e reage no seu ritmo.

**28. CQRS e Projeções (*Snapshots*):** **CQRS** separa o caminho de *gravar dados* do caminho otimizado para *ler rápido*. Como um serviço não pode ler o banco do outro, ele escuta os eventos do Kafka e guarda um resumo local de leitura (**projeção / *snapshot***) para fazer buscas instantâneas.

**29. Guarda Temporal de Obsolescência (`updatedAt`):** Na rede, uma mensagem antiga atrasada pode chegar depois de uma mais nova. A guarda temporal olha a data/hora do evento: se for mais velho do que o dado já salvo, ele é ignorado para não voltar o cadastro no tempo.

**30. Padrão *Saga* e Ações Compensatórias:** Quando um processo atravessa vários serviços em sequência (agendar $\rightarrow$ chamar terceirizada $\rightarrow$ coletar PDF $\rightarrow$ validar), a **Saga** coordena essa corrente de eventos. Se algo falha no meio, dispara-se uma **ação compensatória** para desfazer ou corrigir o status sem deixar pontas soltas.

**31. Dual-Write (Problema da Escrita Dupla):** É a armadilha de tentar salvar no banco SQL e avisar o Kafka como duas ações soltas: se a rede cair bem no meio das duas, o banco fica atualizado, mas o Kafka nunca recebe o aviso — deixando o resto do sistema desatualizado em silêncio.

**32. Transactional Outbox e *Relay*:** É a vacina contra o *Dual-Write*. O serviço grava o dado de negócio e o aviso juntos na **mesma transação do banco** (numa tabela `outbox_events`, a "caixa de saída"). Segundos depois, um carteiro interno (*relay*) lê essa caixa e entrega no Kafka até confirmar — garantindo **zero perda de eventos**.

**33. Transação ACID:** É o pacto de segurança "tudo ou nada" do banco relacional: ou todas as gravações daquele pacote entram perfeitas e permanentes juntas, ou tudo é cancelado como se nada tivesse ocorrido — nunca fica pela metade.

**34. Idempotência e `Idempotency-Key`:** **Idempotência** significa que enviar o mesmo comando 1 vez ou 5 vezes seguidas por falha de internet produz **exatamente o mesmo resultado**, sem duplicar nada. A **`Idempotency-Key`** é o "protocolo único" do pedido para o servidor reconhecer repetições.

**35. Upsert (*Update + Insert*):** É o comando inteligente de "cria ou atualiza": ao importar a planilha de instrumentos, se a `TAG` ainda não existe no banco, ele cadastra (*Insert*); se já existe, só atualiza os dados novos (*Update*), sem criar cópias duplicadas.

**36. Dead Letter Queue (DLQ) / Dead Letter Topic (`.DLT`):** Funciona como a "sala de encomendas com problema" dos Correios: quando uma mensagem do Kafka está corrompida e falha várias vezes, ela é movida para um tópico de quarentena (`.DLT`) para não travar a fila principal nem sumir sem rastro.

**37. Polling vs. Webhook:** No **Webhook**, o sistema externo te liga avisando *"o certificado ficou pronto!"*; já no **Polling**, como o sistema externo não avisa sozinho, o nosso robô vai lá periodicamente perguntar *"já saiu certificado novo?"*.

**38. Backoff (Espera Progressiva):** Se um servidor externo está instável, tentar de novo 100 vezes no mesmo segundo só piora tudo. O *backoff* espera um tempo crescente entre tentativas (ex.: 1s, 2s, 4s), dando fôlego para o outro lado se recuperar.

**39. Fallback (Plano B de Contingência):** É ter uma resposta segura pronta quando algo falha ou falta — como devolver um aviso organizado `503` se um serviço cair, ou enviar para aprovação manual um instrumento que esteja sem empresa terceirizada padrão.

---

## 4. *Hardening*, Banco de Dados, Segurança e Produção

**40. Hardening (Endurecimento para Produção):** É "blindar" um sistema que já funciona em ambiente de teste para aguentar o tranco real de produção — adicionando controle de tabelas, proteção contra perda de mensagens, segurança de credenciais, performance SQL e travas contra duplicidade.

**41. Fail-Fast (Falha Imediata na Partida):** É configurar o sistema para **se recusar a ligar no primeiro segundo** se faltar alguma senha ou variável obrigatória de produção, em vez de subir com senha fraca padrão e esconder um risco grave.

**42. Problema de Consultas `N+1`:** É uma armadilha clássica de lentidão: o sistema faz **1** busca para listar `N` itens (ex.: 1.223 instrumentos) e, sem perceber, faz mais **1 consulta separada no banco para cada item** (`1 + 1.223` idas ao banco!). Resolve-se trazendo tudo em lote numa tacada só.

**43. Paginação Padronizada (`{data, meta}`):** Em vez de despejar milhares de registros de uma vez na rede, entrega-se a lista fatiada em páginas leves: `data` traz os itens da página atual e `meta` informa o total de registros e páginas.

**44. Índice Único Parcial:** É uma trava inteligente no banco que proíbe repetição **apenas em certa situação** — por exemplo, aceitar vários agendamentos antigos já concluídos no histórico, mas permitir **no máximo 1 agendamento em aberto** por instrumento.

**45. Inativação Lógica (*Soft Delete*) e Bloqueio Referencial (`HTTP 409`):** No **Soft Delete**, nunca se apaga um registro histórico com `DELETE`: apenas marca-se como `inativo`. Já o **Bloqueio Referencial (`409`)** barra a tentativa de inativar um departamento que ainda tenha instrumentos ativos nele.

**46. IAM e RBAC (Controle de Acesso por Papel):** O **IAM** confere a identidade ("quem está tentando entrar?"), enquanto o **RBAC** aplica as permissões do cargo ("é `ADMINISTRADOR` ou `INSTRUMENTADOR`?"), bloqueando acessos fora do perfil.

**47. Access Token vs. Refresh Token (JWT):** O **Access Token** é um crachá digital de curta duração apresentado em cada chamada; quando ele expira, o **Refresh Token** serve como um "vale-renovação" seguro para emitir um crachá novo sem pedir senha de novo ao usuário.

**48. Isolamento Multi-Filial (*Multi-Tenancy*):** Diferentes filiais da indústria usam a mesma plataforma, mas os dados ficam isolados por unidade — cada filial enxerga apenas o seu próprio inventário, como apartamentos separados no mesmo prédio.

**49. Rate Limiting (`HTTP 429`) e CORS:** O **Rate Limiting** é um "radar de velocidade" na entrada da API que barra excesso de chamadas por minuto; já o **CORS** é a regra do navegador que define quais endereços de *frontend* têm autorização para chamar nossa API.

**50. RFC 9457 (*Problem Details*):** É o padrão oficial para erros HTTP: em vez de devolver mensagens soltas ou telas quebradas, qualquer erro sai num JSON padronizado (`status`, `title`, `detail`), deixando o tratamento de falhas previsível.

**51. Contêiner *Non-Root*:** Por segurança, a aplicação dentro do Docker roda com um **usuário comum restrito** (nunca como superusuário `root`), limitando danos caso alguém tente explorar alguma vulnerabilidade.

**52. Integração Contínua (CI) e Sombreamento de Configuração:** A **CI** é o robô do GitHub Actions que compila e roda os 72 testes sozinho a cada atualização; já **Sombreamento de Configuração** é evitar que um arquivo de teste esconda por engano o arquivo real de configuração com o mesmo nome.

---

## 5. Observabilidade e Telemetria Distribuída

**53. Observabilidade:** Enquanto o monitoramento comum só diz *"deu erro"*, a observabilidade funciona como uma **caixa-preta de avião**: cruza rastros, métricas e logs para mostrar em segundos **onde, quando e por que** uma falha ocorreu no meio de vários microsserviços.

**54. Trace, `trace_id`, `span` e `traceparent`:** Pense no rastreio de uma encomenda: o **Trace** é a viagem completa; o **`trace_id`** é o código único de rastreamento; cada **`span`** é uma parada individual no caminho (Gateway, Kafka, *Metrika*); e o **`traceparent`** é o cabeçalho que passa esse código de um serviço ao outro.

**55. Vendor-Neutral (Neutro de Fornecedor) e Protocolo OTLP:** É enviar todos os sinais de telemetria num protocolo universal aberto (**OTLP** do OpenTelemetry), permitindo trocar ou integrar ferramentas visuais sem precisar reescrever o código dos serviços.

**56. Métricas RED (*Rate, Errors, Duration*):** São os "três batimentos cardíacos" essenciais de qualquer serviço em tempo real: **Rate** (volume de chamadas por segundo), **Errors** (quantas falharam) e **Duration** (velocidade de resposta).

**57. Sampling e *Tail-Based Sampling*:** **Sampling** é guardar só uma porcentagem dos rastros para não lotar o disco em produção; já o **Tail-Based Sampling** ("amostragem no final") espera a chamada terminar para guardar **100% das chamadas lentas ou com erro** e descartar apenas parte das normais.

**58. Contenção de Logs (`ERROR`-only) e Mascaramento de Segredos:** **Contenção `ERROR`-only** envia para o servidor central apenas erros reais (sem lixo informativo), enquanto o **Mascaramento** substitui automaticamente senhas e *tokens* por `***` antes de gravar qualquer log.

---

## 6. Metrologia Industrial e Domínio Fabril

**59. Calibração e Rastreabilidade Metrológica:** **Calibração** é comparar o medidor da fábrica (termômetro, balança, manômetro) com um padrão de referência de laboratório para descobrir o tamanho exato do seu desvio; **Rastreabilidade Metrológica** é manter toda a cadeia histórica de certificados auditável para as normas ISO 9001 e ISO/IEC 17025.

**60. `TAG`, Faixa Nominal (*Range*) e Faixa de Uso:** A **`TAG`** é a "placa/CPF único" colada em cada instrumento na planta; a **Faixa Nominal** é tudo o que o aparelho consegue medir de fábrica (ex.: `-50` a `300 °C`); e a **Faixa de Uso** é a fatia real usada na receita industrial (ex.: `80` a `120 °C`).

**61. Erro Máximo Encontrado, Erro Aceitável e Incerteza de Medição:** No certificado, o **Erro Encontrado** mostra quanto o aparelho desviou nos testes, somado à **Incerteza** científica do laboratório; o técnico compara isso com o **Erro Máximo Aceitável** da fábrica para decidir se o instrumento ainda é seguro para operar.

**62. Validação Técnica Imutável (`APROVADO` vs. `REPROVADO`) e Agendamento Corretivo:** Receber o PDF do laboratório não aprova o aparelho sozinho: o responsável registra um parecer definitivo (**imutável**) — se **`APROVADO`**, avança a próxima calibração; se **`REPROVADO`**, não avança a data e abre um **agendamento corretivo**.

**63. Periodicidade e Antecedência Configurável (`DIAS_ANTECEDENCIA_AVISO`):** **Periodicidade** é o intervalo fixo de recalibração do aparelho (180 ou 365 dias); já a **Antecedência Configurável** define quantos dias antes do vencimento o sistema acende o alerta preventivo para dar tempo de agendar sem atrasar.

**64. PCC, PPRO e ERP (SAP):** **PCC** e **PPRO** classificam pontos críticos da linha de produção onde um erro de medição pode contaminar o alimento ou colocar o consumidor em risco; já o **ERP (SAP)** é o sistema central de gestão da empresa que recebe a trilha final das calibrações concluídas.
