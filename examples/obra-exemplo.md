# Escola municipal de 12 salas (fictícia)

> **Sinal não é acusação.** Cada item abaixo é um padrão no registro público que merece leitura do processo original, com explicações legítimas possíveis listadas. Obra "parada" no dado pode estar ativa no canteiro com registro atrasado — confira a data da última atualização na fonte antes de concluir qualquer coisa.

Fonte: SNAPSHOT SINTÉTICO de demonstração (obras, municípios, órgãos, executoras e CNPJs fictícios), no esquema conformado compatível com ObrasGov.br / TransfereGov / PNCP descrito em docs/fontes-e-metodo.md. Nenhum dado real. · janela ['2024-01-01', '2026-12-21'] · coletado em 2026-12-21 · data de referência dos sinais: 2026-12-21.

- **Local:** Município Exemplo Alfa/GO (IBGE 0000001)
- **Órgão:** Fundo Nacional Exemplo (fictício) (CNPJ 00.000.001/0001-00)
- **Executora:** Construtora Exemplo Alfa LTDA (fictícia) (CNPJ 00.000.101/0001-00)
- **Status registrado:** em execução · última atualização em 2025-11-10
- **Instrumento:** convênio fictício 001/2024
- **Valor inicial:** R$ 8.000.000,00 · **atual:** R$ 10.400.000,00 · **repassado:** R$ 7.200.000,00
- **Execução física registrada:** 42.0%

## Linha do tempo

| Data | Tipo | Marco | Valor | Físico | Fonte |
|---|---|---|---|---|---|
| 2024-01-15 | pactuacao | Convênio assinado | — | — | sintético |
| 2024-03-01 | inicio | Ordem de serviço e início | — | — | sintético |
| 2024-09-30 | medicao | Medição 4 aprovada | — | 25% | sintético |
| 2025-02-10 | aditivo | Aditivo 1: prazo e valor | +180 dias · R$ 1.200.000,00 | — | sintético |
| 2025-03-01 | previsao | Conclusão prevista (original) | — | — | cadastro |
| 2025-08-20 | aditivo | Aditivo 2: prazo e valor | +185 dias · R$ 1.200.000,00 | — | sintético |
| 2025-11-10 | medicao | Medição 9 aprovada | — | 42% | sintético |
| 2026-06-01 | previsao | Conclusão prevista (atual) | — | — | cadastro |

## Sinais para revisão humana

### [alta] Atraso de cronograma: prazo vencido ou ritmo muito abaixo do tempo decorrido

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — conclusão prevista para 2026-06-01, 203 dias vencida na referência, sem conclusão registrada (físico: 42%).
- **Fundamento:** Data prevista de conclusão já vencida sem conclusão registrada, ou percentual físico pelo menos 30 pontos abaixo do percentual do prazo já decorrido entre início e conclusão prevista atual.
- **Explicações legítimas possíveis:**
  - Cronograma físico-financeiro naturalmente concentrado no fim (curva S): o avanço percentual não é linear no tempo.
  - Aditivo de prazo aprovado e ainda não refletido na data prevista da base.
  - Intercorrências legítimas: clima, solo, interferências de concessionárias, greves.
  - Percentual físico desatualizado em relação ao canteiro real.

### [alta] Paralisação aparente: longo período sem evolução registrada

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — última evolução registrada em 2025-11-10 (406 dias até 2026-12-21), execução física de 42%, status 'em execução'.
- **Fundamento:** Obra não concluída sem marco de execução, medição ou repasse há 180 dias ou mais na data de referência. O ObrasGov.br e o TransfereGov registram a evolução declarada; ausência de registro prolongada é o padrão clássico de obra parada no dado — que pode ou não estar parada no canteiro.
- **Explicações legítimas possíveis:**
  - Registro atrasado: a obra avançou, mas a medição ainda não foi lançada na base pública.
  - Paralisação formal e justificada (chuva, embargo, desapropriação, redesenho de projeto) aguardando retomada.
  - Suspensão contratual registrada em outro sistema e ainda não refletida na base consultada.
  - Fase de licenciamento ou de entrega de equipamentos sem avanço físico mensurável.

### [media] Aditivos de prazo relevantes em relação ao prazo original

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — 2 aditivo(s) somando 365 dias de prorrogação, 100% do prazo original.
- **Fundamento:** Soma dos aditivos de prazo igual ou superior a 50% do prazo original, ou a 180 dias. Aditivo é instrumento legal (Lei nº 14.133/2021, art. 124); o sinal é a magnitude acumulada, que muda a natureza do cronograma pactuado.
- **Explicações legítimas possíveis:**
  - Atrasos causados pela própria administração (projeto, licenças, repasses) geram prorrogação devida ao contratado.
  - Eventos imprevisíveis ou força maior documentados no processo.
  - Ampliação de escopo pactuada que exige mais tempo de execução.
  - Prazo original subestimado no planejamento, corrigido de forma transparente.

### [media] Aditivos de valor relevantes em relação ao valor inicial

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — aditivos somam R$ 2.400.000,00, 30% do valor inicial de R$ 8.000.000,00.
- **Fundamento:** Soma dos aditivos de valor igual ou superior a 25% do valor inicial — referência do limite geral de acréscimo do art. 125 da Lei nº 14.133/2021 (50% em reforma de edifício ou equipamento). O sinal pede leitura do objeto dos aditivos, não presume irregularidade.
- **Explicações legítimas possíveis:**
  - Reforma com condições ocultas descobertas durante a execução (limite legal maior).
  - Ampliação de escopo de interesse público devidamente justificada e precificada.
  - Reajuste ou reequilíbrio econômico-financeiro registrado como aditivo.
  - Erro ou omissão de projeto corrigido por aditivo, com custo menor que rescindir e relicitar.

### [media] Execução financeira muito à frente da execução física

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — execução financeira de 62% (R$ 6.500.000,00 de R$ 10.400.000,00) contra 42% de execução física.
- **Fundamento:** Percentual financeiro executado pelo menos 20 pontos acima do percentual físico. Pagamento adiantado em relação à entrega é o descolamento que a fiscalização de medições existe para evitar — ou para explicar.
- **Explicações legítimas possíveis:**
  - Aquisição antecipada de materiais e equipamentos caros, pagos e estocados antes da instalação.
  - Medição física conservadora ou defasada em relação ao financeiro já liquidado.
  - Cronograma de desembolso concentrado nas etapas iniciais (terraplenagem, fundações).
  - Diferença de critério entre as bases: financeiro do instrumento versus físico da obra.

### [media] Repasse quase integral com execução física baixa

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — repassados R$ 7.200.000,00 (90% do pactuado) com execução física de 42%.
- **Fundamento:** Repasses acumulados de 80% ou mais do valor pactuado com execução física abaixo de 50%. Em transferências, o dinheiro federal já saiu; a entrega correspondente ainda não aparece no registro.
- **Explicações legítimas possíveis:**
  - Repasse em parcela única por desenho do programa, com execução programada para depois.
  - Recurso aplicado enquanto aguarda licitação local do executor.
  - Execução física subregistrada no sistema de acompanhamento.
  - Contrapartida e etapas locais executadas fora do instrumento federal.

