# Documentos Auxiliares — Estudo de Caso SDD (TCC & Fábrica de Software)

Esta pasta reúne os registros primários, decisões arquiteturais, métricas e relatos de uso da metodologia **Specification-Driven Development (SDD)** com a ferramenta **GitHub Spec Kit (`specify`)** durante o desenvolvimento do projeto integrado **TCC + Fábrica de Software** (*Desenvolvimento de Aplicação para Gestão de Certificados de Calibração: Avaliação do Uso de SDD em Soluções Industriais* — SENAI Fatesg).

## Estrutura dos Artefatos

| Arquivo / Pasta | Finalidade no TCC |
|---|---|
| [01-diario-de-bordo-sdd.md](01-diario-de-bordo-sdd.md) | Cronologia das sessões de trabalho, comandos executados, entregas e aprendizados. |
| [02-uso-ferramenta-speckit.md](02-uso-ferramenta-speckit.md) | Análise técnica da ferramenta GitHub Spec Kit (`specify`), instalação, integração com Antigravity, estrutura gerada, ganhos e limitações. |
| [03-registro-decisoes-adrs/](03-registro-decisoes-adrs/) | *Architectural Decision Records* (ADRs) documentando o contexto, alternativas avaliadas, decisão tomada e consequências. |
| [04-metricas-consumo-e-qualidade.md](04-metricas-consumo-e-qualidade.md) | Tabela empírica de esforço, volume de artefatos, consumo de tokens/turnos, ambiguidades resolvidas antes do código, cobertura de testes e retrabalho. |
| [05-comparativo-antes-vs-sdd.md](05-comparativo-antes-vs-sdd.md) | Comparação estruturada entre o desenvolvimento inicial pré-SpecKit (`iam-service`, `equipment-service` e rascunho de `scheduling-service`) e o ciclo guiado por SpecKit. |

## Protocolo de Atualização

A cada etapa concluída no repositório `fabrica-backend` (`constitution`, `specify`, `clarify`, `plan`, `tasks`, `analyze`, `implement`), a equipe deve:

1. Registrar a sessão no **Diário de Bordo** (`01-diario-de-bordo-sdd.md`).
2. Atualizar as observações sobre a ferramenta em `02-uso-ferramenta-speckit.md` caso surjam novos comportamentos, ajustes ou limitações.
3. Criar um novo **ADR** em `03-registro-decisoes-adrs/` sempre que houver decisão arquitetural ou de escopo relevante.
4. Preencher uma nova linha em `04-metricas-consumo-e-qualidade.md` com os dados da etapa (incluindo, quando aplicável, o consumo de tokens reportado pelo painel/CLI do agente).
5. Versionar as alterações via commit semântico neste repositório (`tcc1`).

## Repositórios Relacionados

- **Backend principal (objeto SDD):** `fabrica-backend` (`https://github.com/tcc-fabrica-fatesg-eng7-2026-2/fabrica-backend`)
- **Mock do sistema da terceirizada (Metrika):** `system-api-mock` (`https://github.com/tcc-fabrica-fatesg-eng7-2026-2/system-api-mock`)
- **Coleta/mapeamento das telas legadas:** `crowler-telas` (`https://github.com/tcc-fabrica-fatesg-eng7-2026-2/crowler-telas`)
- **Monografia e documentos auxiliares (este repositório):** `tcc1` (`https://github.com/tcc-fabrica-fatesg-eng7-2026-2/tcc1`)
