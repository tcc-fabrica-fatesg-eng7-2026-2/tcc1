# Fluxograma — Software de Registro e Gestão de Calibração

*Especificação funcional em evolução | Cadastro, planejamento, certificados PDF, conferência automática e rastreabilidade*

## Fluxograma

```mermaid
flowchart TB
    %% Linha 1 — Cadastro, gestão e certificados
    subgraph L1[" "]
        direction LR
        N1["<b>1. CADASTRO DO INSTRUMENTO</b><br/><b>Identificação e localização:</b> TAG atual e anterior; cor da etiqueta; instrumento; área; localização; equipamento; descrição.<br/><b>Características:</b> faixa e faixa de uso; unidade; criticidade; PCC / PPRO / Norma / Controle; equipamento crítico Sim/Não."]
        N2["<b>2. GESTÃO DA CALIBRAÇÃO</b><br/>Data da calibração e próxima calibração; periodicidade em dias; anual/semestral; erro máximo aceitável; status de aprovação; correção; observações."]
        N3["<b>3. RASTREABILIDADE</b><br/>Certificado anterior e atual; número SAP; número do plano; empresa contratada; responsável pela validação; histórico de alterações e calibrações."]
        N4["<b>4. ARQUIVO DE CERTIFICADOS PDF</b><br/>Pasta/repositório dentro do software para anexar, armazenar, localizar e abrir os certificados PDF vinculados ao instrumento e à respectiva calibração."]
        N5["<b>5. LEITURA E EXTRAÇÃO DO PDF</b><br/>Software lê o PDF — texto/OCR quando digitalizado — e extrai os campos identificáveis para conferência com o cadastro e os dados da calibração."]
        N1 --> N2 --> N3 --> N4 --> N5
    end

    %% Linha 2 — Conferência e decisão
    subgraph L2[" "]
        direction LR
        N6["<b>6. COMPARAÇÃO AUTOMÁTICA PDF × SISTEMA</b><br/><b>Conferir todos os campos aplicáveis:</b><br/>• Identificação e localização: TAG, instrumento, área, localização, equipamento e descrição.<br/>• Características: faixa, faixa de uso, unidade e demais características técnicas.<br/>• Gestão: datas, periodicidade e informações de controle da calibração.<br/>• Rastreabilidade: número do certificado, empresa/laboratório, identificação do serviço e vínculos.<br/>• Resultados: erro encontrado, erro máximo aceitável, correção e demais resultados registrados no certificado."]
        N7["<b>7. RESULTADO DA CONFERÊNCIA</b><br/><b>Para cada campo:</b> correspondente / divergente / não localizado / não aplicável.<br/>Gerar relatório de conferência com valor cadastrado, valor lido no PDF e indicação da diferença."]
        N8["<b>8. DECISÃO DO RESPONSÁVEL</b><br/>Responsável analisa as divergências, confirma os dados extraídos e decide se o certificado pode seguir para validação/aprovação."]
        N9["<b>9. APROVAÇÃO OU PENDÊNCIA</b><br/>Sem divergências: seguir para aprovação.<br/>Com divergências: bloquear aprovação automática e abrir pendência para correção ou justificativa documentada."]
        N6 --> N7 --> N8 --> N9
    end

    %% Linha 3 — Módulos de apoio
    subgraph L3[" "]
        direction LR
        TD["<b>TRATAMENTO DE DIVERGÊNCIAS</b><br/>Exibir campo divergente e evidência no PDF; permitir correção do cadastro, substituição do PDF ou justificativa/aceite autorizado; registrar usuário, data, motivo e histórico. Não sobrescrever o original sem trilha de auditoria."]
        CH["<b>CONSULTA E HISTÓRICO</b><br/>Ficha do instrumento; certificados anexados; calibrações anteriores; alterações; responsável pela validação; status e histórico de pendências."]
        PP["<b>PAINEL DE PERIODICIDADE</b><br/>Filtrar anual/semestral; mês e ano; contar vencimentos; listar instrumentos e respectivas áreas; status em dia, a vencer, vencido ou em calibração."]
    end

    %% Ligações entre as linhas
    N5 -.-> N6
    N6 --> TD
    N7 --> CH
    N9 --> PP

    %% Estilos — cores aproximadas do original
    classDef azul fill:#D9E8F5,stroke:#4A6076,color:#1B2A3A
    classDef verde fill:#E2EFD9,stroke:#4A6076,color:#1B2A3A
    classDef amarelo fill:#FFF2CC,stroke:#4A6076,color:#1B2A3A
    classDef salmao fill:#FCE4D6,stroke:#4A6076,color:#1B2A3A
    classDef cinza fill:#F2F6FA,stroke:#4A6076,color:#1B2A3A
    class N1,N2,N3,N8 azul
    class N4,N5,N9 verde
    class N6,N7 amarelo
    class TD salmao
    class CH,PP cinza
    style L1 fill:none,stroke:none
    style L2 fill:none,stroke:none
    style L3 fill:none,stroke:none
```

> **Nota:** no original não há seta desenhada entre a etapa 5 e a etapa 6; a ligação `5 -.-> 6` (tracejada) foi incluída para indicar a continuidade lógica do fluxo.

## Regras importantes para o desenvolvimento

1. A comparação deve considerar todos os campos que constam nas seções de identificação/localização, características, gestão, rastreabilidade e controle da calibração, conforme aplicáveis ao tipo de instrumento.
2. O sistema deve diferenciar divergência real de variação de escrita/formatação (ex.: espaços, separadores decimais, unidades equivalentes), sem alterar silenciosamente os dados.
3. PDF digitalizado exige OCR; campos não reconhecidos devem aparecer como "não localizado" para conferência manual — nunca presumir que estão corretos.
4. A aprovação final permanece sob responsabilidade de pessoa autorizada. A automação apoia a conferência, mas não substitui a análise técnica do certificado.

---

*Documento de requisitos — versão atualizada conforme informações fornecidas pelo usuário.*
