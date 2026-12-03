# Gestão do Projeto — ProjectLibre (linha de base × realizado)

Cronograma do TCC preparado para **medir o andamento** no ProjectLibre: plano corrigido, recursos atribuídos, linha de base salva e progresso real registrado.

**Período do projeto: 29/07/2026 (criação do repositório no GitHub) a 03/12/2026 (documento e sistema finalizados).** Data de status: 03/12/2026, com todas as tarefas 100% concluídas.

> A pasta original `projectLibre/` (TCC.pod / TCC.xml / PLANEJAMENTO_CRONOGRAMA.md) **não foi alterada**.

## Arquivos

| Arquivo | Conteúdo |
|---|---|
| `TCC_acompanhamento.xml` | **Use este.** Plano + linha de base + início/término reais + % concluída |
| `TCC_planejado.xml` | Só o plano com linha de base (0% concluído) — plano B, ver abaixo |
| `relatorio/relatorio_gestao_projeto.pdf` | **Documento completo de gestão** (EAP, Gantt, marcos, recursos, linha de base × realizado, riscos, GitHub). Recompilar: `python gantt.py && python tabelas.py && latexmk -pdf relatorio_gestao_projeto.tex` |
| `gerar_cronograma.py` | Gera os dois XML a partir de `projectLibre/TCC.xml`. Edite as tabelas `TAREFAS` e `REAL` e rode `python gerar_cronograma.py` |

## Como abrir

1. ProjectLibre → **Arquivo → Abrir** → `TCC_acompanhamento.xml`.
2. **Arquivo → Salvar como** → escolha o tipo **ProjectLibre (.pod)** e o nome `TCC_acompanhamento.pod` (sem espaço no início).
3. **Exibir → Gantt de acompanhamento**: devem aparecer duas barras por tarefa (cinza = linha de base, colorida = real).
4. Os marcos (2.3, 3.2, 4.4, 6.3) não têm recurso, então o ProjectLibre não recebe o progresso deles: marque **% concluída = 100** neles à mão.

> ⚠️ **Não use Ctrl+S com o XML aberto.** O ProjectLibre tenta sobrescrever o XML gravando um `_tmpN.xml` e renomeando; dentro do OneDrive a renomeação falha, o XML original é apagado e sobra só o `_tmp`. Se acontecer, rode `python gerar_cronograma.py` de novo.
>
> O importador do ProjectLibre ignora *% concluída* e *Início/Término real* da tarefa: o progresso só é lido como **trabalho real por dia** nas atribuições (TimephasedData). Por isso o script gera esses dados.

**Plano B** — se a barra de linha de base não aparecer (o importador do ProjectLibre às vezes ignora baselines do XML):
abra `TCC_planejado.xml` → **Projeto → Linha de base → Salvar linha de base** → depois digite as datas reais e % da tabela "Realizado" abaixo (coluna *% concluída*, e *Início real*/*Término real* em *Informações da tarefa → Avançado*).

## O que foi corrigido no plano (passo 1)

| Problema no arquivo original | Correção |
|---|---|
| Projeto começava em 29/06, mas o repositório foi criado em **29/07** | 1.1 com "Não iniciar antes de" **29/07**; reuniões (3.3) a partir de 03/08 |
| Tarefas sem antecessora (3.2, 3.3, 4.1, 6.1) caíam no início do projeto | Restrição **"Não iniciar antes de"** com as datas do `PLANEJAMENTO_CRONOGRAMA.md` |
| Com o início em 29/07, a pesquisa (2.1 + 2.2 = 45 dias) não cabia até a entrega do Plano de Pesquisa em 04/09 | 2.1 com **13 dias** (03/08–19/08) e 2.2 com **12 dias** (20/08–04/09) |
| 5.2 dependia de 4.5 e 5.1, impossível começar em 05/11 como planejado | 5.2 depende de **4.4 (Mock entregue)** + início em 05/11 |
| 5.3 dependia de 5.2 (que terminava depois do início de 5.3) | 5.3 depende de **5.1** |
| Não havia tarefa para o frontend | Nova tarefa **5.4 Desenvolvimento do frontend (React/TypeScript)**, após 4.4, a partir de 05/11. Fase 5 renomeada para "Desenvolvimento do Sistema (backend e frontend)" |
| 6.2 e o marco final iam até 04/12 | 6.2 com **6 dias** (26/11–03/12); marco final 6.3 depende de 4.5, 5.3, 5.4 e 6.2 → **03/12** |

Calendário: seg–sex, 8 h/dia. **Feriados não foram cadastrados** (07/09, 12/10, 02/11, 20/11) — se o professor cobrar, inclua em *Ferramentas → Alterar calendário de trabalho*.

## Recursos atribuídos (passo 2)

Conforme a divisão informada pelo grupo:

- **José Carlos**: criação do repositório e toda a configuração do SDD (Spec-Kit).
- **Lucas**: levantamento de requisitos do sistema de calibração.
- **Daniel**: frontend e backend.
- **Pedro**: documentação e monografia, junto com Lucas e José.

| Tarefas | Recursos (unidades) |
|---|---|
| 1.1 Repositório no GitHub | José 100% |
| 1.2 Reunião com a chefia, 4.2 Decisão do Mock | 4 alunos (50% / 25%) |
| 2.1 Pesquisa e requisitos (VIM, ISO) | Lucas 100%, Pedro 25% |
| 2.2 Plano de Pesquisa | Lucas, Pedro, José 50% |
| 3.1 Estudo de TDD / Spec-Kit | José 100%, Daniel 50% |
| 3.3 Reuniões semanais | 4 alunos + Profª Ramyres 5% (~2 h/semana) |
| 4.1 Integração com a prestadora | Lucas 50%, Daniel 50% |
| 4.3–4.5 Mock | Daniel 100% |
| 5.1 Microsserviços | Daniel 100%, José 50% |
| 5.2 Batimento com TDD / Spec-Kit | José 100%, Daniel 25% |
| 5.3 Docker | Daniel 50%, José 25% |
| 5.4 Frontend | Daniel 100% |
| 6.1 Monografia | Pedro, Lucas, José 50% |
| 6.2 Revisão final | 4 alunos 50% + Profª Ramyres 10% |

Os percentuais de dedicação são estimativas; ajustem na tabela `TAREFAS` se quiserem. Não foram cadastrados custos (taxa/hora); se o professor pedir valor agregado, preencham *Taxa padrão* na planilha de recursos.

## Realizado na data de status 03/12 (passos 3–4)

Tarefas não listadas: **executadas conforme o plano (100%)**.

| Tarefa | Linha de base | Real | Fonte |
|---|---|---|---|
| 1.1 Repositório | 29/07 | 29/07 | criação do repositório no GitHub |
| 5.1 Microsserviços | 19/10 – 20/11 | 19/10 – **30/11** | Spec 007 concluída em 30/11 (diário de bordo) |
| 5.2 Batimento TDD/SpecKit | 05/11 – 25/11 | 05/11 – **30/11** | TDD das specs 001–007 em 29–30/11 |
| 5.3 Docker | 23/11 – 30/11 | 23/11 – 30/11 | teste ao vivo dos containers em 30/11 |
| 5.4 Frontend | 05/11 – 27/11 | 05/11 – **01/12** | merge das specs 001–005 no `fabrica-frontend` em 01/12 |
| 6.1 Monografia | 08/10 – 25/11 | **03/08** – **03/12** | 1º commit LaTeX em 02/08; finalizada em 03/12 |
| 6.2 Revisão final | 26/11 – 03/12 | **02/12** – 03/12 | revisão do professor em 02/12 + ajustes em 03/12 |
| 6.3 Entrega final | 03/12 | 03/12 | documento e sistema finalizados |
| 6.4 Apresentação à banca | 09/12 | 09/12 (agendada) | marco futuro, 0% |

**Premissa a conferir:** início real do frontend (05/11 é o planejado; o GitHub só registra os commits de 01/12).

No arquivo de acompanhamento, cada tarefa recebe "Não iniciar antes de" = início real, e as dependências que o realizado contrariou (ex.: monografia iniciada antes do modelo oficial) são omitidas. Sem isso o ProjectLibre empurrava a monografia para depois de 07/10 e a revisão final ia parar em 2027.

## Medições para o relatório (passo 5)

- **Gantt de acompanhamento** — planejado × realizado. Destaques:
  - 5.1 terminou 6 dias úteis depois do planejado e 5.2, 3 dias depois (adoção do SpecKit em 29/11, ADR-001).
  - O frontend (5.4) terminou 2 dias úteis depois.
  - A monografia começou bem antes (03/08) e terminou 6 dias úteis depois, porque a escrita acompanhou o desenvolvimento.
  - Mesmo assim, **o projeto terminou na data da linha de base (03/12)**, porque a revisão final (6.2) foi comprimida.
- **Variação de término** (inserir coluna) — dias de atraso por tarefa.
- **Caminho crítico** (*Exibir → Gantt*, barras vermelhas) — 6.1 → 6.2 → 6.3.
- **Uso de recursos / Histograma** — carga por pessoa (Daniel concentra a fase 4 e o desenvolvimento; José, o SDD).
- **Diagrama de rede** e **EAP (WBS)** — estrutura e dependências.
