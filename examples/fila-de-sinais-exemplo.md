# Obras públicas — fila de revisão humana

> **Sinal não é acusação.** Cada item abaixo é um padrão no registro público que merece leitura do processo original, com explicações legítimas possíveis listadas. Obra "parada" no dado pode estar ativa no canteiro com registro atrasado — confira a data da última atualização na fonte antes de concluir qualquer coisa.

Fonte: SNAPSHOT SINTÉTICO de demonstração (obras, municípios, órgãos, executoras e CNPJs fictícios), no esquema conformado compatível com ObrasGov.br / TransfereGov / PNCP descrito em docs/fontes-e-metodo.md. Nenhum dado real. · janela ['2024-01-01', '2026-12-21'] · coletado em 2026-12-21 · data de referência dos sinais: 2026-12-21.

**6 obra(s)** no recorte, **10 sinal(is)** em 4 obra(s); valor inicial somado de R$ 42.200.000,00.

- Por status: concluida: 1, em execução: 4, pactuada: 1
- Por UF: BA: 1, CE: 1, GO: 2, MG: 2
- Por regra: aditivo-prazo-relevante: 1, aditivo-valor-relevante: 1, atraso-cronograma: 2, financeiro-descolado-do-fisico: 2, paralisacao-aparente: 1, qualidade-do-registro: 1, repasse-alto-execucao-baixa: 2

## [alta] Atraso de cronograma: prazo vencido ou ritmo muito abaixo do tempo decorrido

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — conclusão prevista para 2026-06-01, 203 dias vencida na referência, sem conclusão registrada (físico: 42%).
- **Obra:** `OBRA-SINT-001` · órgão CNPJ 00.000.001/0001-00 · executora CNPJ 00.000.101/0001-00
- **Fundamento:** Data prevista de conclusão já vencida sem conclusão registrada, ou percentual físico pelo menos 30 pontos abaixo do percentual do prazo já decorrido entre início e conclusão prevista atual.
- **Explicações legítimas possíveis:**
  - Cronograma físico-financeiro naturalmente concentrado no fim (curva S): o avanço percentual não é linear no tempo.
  - Aditivo de prazo aprovado e ainda não refletido na data prevista da base.
  - Intercorrências legítimas: clima, solo, interferências de concessionárias, greves.
  - Percentual físico desatualizado em relação ao canteiro real.

## [alta] Atraso de cronograma: prazo vencido ou ritmo muito abaixo do tempo decorrido

- **Evidência:** Creche de educação infantil (fictícia) (Município Exemplo Delta/BA) — 74% do prazo decorrido (2025-07-01 a 2027-06-30) com execução física de 25%.
- **Obra:** `OBRA-SINT-004` · órgão CNPJ 00.000.001/0001-00 · executora CNPJ 00.000.104/0001-00
- **Fundamento:** Data prevista de conclusão já vencida sem conclusão registrada, ou percentual físico pelo menos 30 pontos abaixo do percentual do prazo já decorrido entre início e conclusão prevista atual.
- **Explicações legítimas possíveis:**
  - Cronograma físico-financeiro naturalmente concentrado no fim (curva S): o avanço percentual não é linear no tempo.
  - Aditivo de prazo aprovado e ainda não refletido na data prevista da base.
  - Intercorrências legítimas: clima, solo, interferências de concessionárias, greves.
  - Percentual físico desatualizado em relação ao canteiro real.

## [alta] Paralisação aparente: longo período sem evolução registrada

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — última evolução registrada em 2025-11-10 (406 dias até 2026-12-21), execução física de 42%, status 'em execução'.
- **Obra:** `OBRA-SINT-001` · órgão CNPJ 00.000.001/0001-00 · executora CNPJ 00.000.101/0001-00
- **Fundamento:** Obra não concluída sem marco de execução, medição ou repasse há 180 dias ou mais na data de referência. O ObrasGov.br e o TransfereGov registram a evolução declarada; ausência de registro prolongada é o padrão clássico de obra parada no dado — que pode ou não estar parada no canteiro.
- **Explicações legítimas possíveis:**
  - Registro atrasado: a obra avançou, mas a medição ainda não foi lançada na base pública.
  - Paralisação formal e justificada (chuva, embargo, desapropriação, redesenho de projeto) aguardando retomada.
  - Suspensão contratual registrada em outro sistema e ainda não refletida na base consultada.
  - Fase de licenciamento ou de entrega de equipamentos sem avanço físico mensurável.

## [media] Aditivos de prazo relevantes em relação ao prazo original

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — 2 aditivo(s) somando 365 dias de prorrogação, 100% do prazo original.
- **Obra:** `OBRA-SINT-001` · órgão CNPJ 00.000.001/0001-00 · executora CNPJ 00.000.101/0001-00
- **Fundamento:** Soma dos aditivos de prazo igual ou superior a 50% do prazo original, ou a 180 dias. Aditivo é instrumento legal (Lei nº 14.133/2021, art. 124); o sinal é a magnitude acumulada, que muda a natureza do cronograma pactuado.
- **Explicações legítimas possíveis:**
  - Atrasos causados pela própria administração (projeto, licenças, repasses) geram prorrogação devida ao contratado.
  - Eventos imprevisíveis ou força maior documentados no processo.
  - Ampliação de escopo pactuada que exige mais tempo de execução.
  - Prazo original subestimado no planejamento, corrigido de forma transparente.

## [media] Aditivos de valor relevantes em relação ao valor inicial

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — aditivos somam R$ 2.400.000,00, 30% do valor inicial de R$ 8.000.000,00.
- **Obra:** `OBRA-SINT-001` · órgão CNPJ 00.000.001/0001-00 · executora CNPJ 00.000.101/0001-00
- **Fundamento:** Soma dos aditivos de valor igual ou superior a 25% do valor inicial — referência do limite geral de acréscimo do art. 125 da Lei nº 14.133/2021 (50% em reforma de edifício ou equipamento). O sinal pede leitura do objeto dos aditivos, não presume irregularidade.
- **Explicações legítimas possíveis:**
  - Reforma com condições ocultas descobertas durante a execução (limite legal maior).
  - Ampliação de escopo de interesse público devidamente justificada e precificada.
  - Reajuste ou reequilíbrio econômico-financeiro registrado como aditivo.
  - Erro ou omissão de projeto corrigido por aditivo, com custo menor que rescindir e relicitar.

## [media] Execução financeira muito à frente da execução física

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — execução financeira de 62% (R$ 6.500.000,00 de R$ 10.400.000,00) contra 42% de execução física.
- **Obra:** `OBRA-SINT-001` · órgão CNPJ 00.000.001/0001-00 · executora CNPJ 00.000.101/0001-00
- **Fundamento:** Percentual financeiro executado pelo menos 20 pontos acima do percentual físico. Pagamento adiantado em relação à entrega é o descolamento que a fiscalização de medições existe para evitar — ou para explicar.
- **Explicações legítimas possíveis:**
  - Aquisição antecipada de materiais e equipamentos caros, pagos e estocados antes da instalação.
  - Medição física conservadora ou defasada em relação ao financeiro já liquidado.
  - Cronograma de desembolso concentrado nas etapas iniciais (terraplenagem, fundações).
  - Diferença de critério entre as bases: financeiro do instrumento versus físico da obra.

## [media] Execução financeira muito à frente da execução física

- **Evidência:** Creche de educação infantil (fictícia) (Município Exemplo Delta/BA) — execução financeira de 70% (R$ 3.500.000,00 de R$ 5.000.000,00) contra 25% de execução física.
- **Obra:** `OBRA-SINT-004` · órgão CNPJ 00.000.001/0001-00 · executora CNPJ 00.000.104/0001-00
- **Fundamento:** Percentual financeiro executado pelo menos 20 pontos acima do percentual físico. Pagamento adiantado em relação à entrega é o descolamento que a fiscalização de medições existe para evitar — ou para explicar.
- **Explicações legítimas possíveis:**
  - Aquisição antecipada de materiais e equipamentos caros, pagos e estocados antes da instalação.
  - Medição física conservadora ou defasada em relação ao financeiro já liquidado.
  - Cronograma de desembolso concentrado nas etapas iniciais (terraplenagem, fundações).
  - Diferença de critério entre as bases: financeiro do instrumento versus físico da obra.

## [media] Repasse quase integral com execução física baixa

- **Evidência:** Escola municipal de 12 salas (fictícia) (Município Exemplo Alfa/GO) — repassados R$ 7.200.000,00 (90% do pactuado) com execução física de 42%.
- **Obra:** `OBRA-SINT-001` · órgão CNPJ 00.000.001/0001-00 · executora CNPJ 00.000.101/0001-00
- **Fundamento:** Repasses acumulados de 80% ou mais do valor pactuado com execução física abaixo de 50%. Em transferências, o dinheiro federal já saiu; a entrega correspondente ainda não aparece no registro.
- **Explicações legítimas possíveis:**
  - Repasse em parcela única por desenho do programa, com execução programada para depois.
  - Recurso aplicado enquanto aguarda licitação local do executor.
  - Execução física subregistrada no sistema de acompanhamento.
  - Contrapartida e etapas locais executadas fora do instrumento federal.

## [media] Repasse quase integral com execução física baixa

- **Evidência:** Rede de esgotamento sanitário (fictícia) (Município Exemplo Zeta/MG) — repassados R$ 9.000.000,00 (90% do pactuado) com execução física de 30%.
- **Obra:** `OBRA-SINT-006` · órgão CNPJ 00.000.004/0001-00 · executora CNPJ 00.000.106/0001-00
- **Fundamento:** Repasses acumulados de 80% ou mais do valor pactuado com execução física abaixo de 50%. Em transferências, o dinheiro federal já saiu; a entrega correspondente ainda não aparece no registro.
- **Explicações legítimas possíveis:**
  - Repasse em parcela única por desenho do programa, com execução programada para depois.
  - Recurso aplicado enquanto aguarda licitação local do executor.
  - Execução física subregistrada no sistema de acompanhamento.
  - Contrapartida e etapas locais executadas fora do instrumento federal.

## [baixa] Registro incompleto para acompanhar a obra

- **Evidência:** Quadra poliesportiva coberta (fictícia) (Município Exemplo Épsilon/CE) — faltam: data de início, conclusão prevista, percentual físico, CNPJ da executora.
- **Obra:** `OBRA-SINT-005` · órgão CNPJ 00.000.002/0001-00 · executora CNPJ —
- **Fundamento:** Faltam campos mínimos de acompanhamento (datas de início ou de conclusão prevista, valor, percentual físico, CNPJ do órgão ou da executora, município/UF). Sem esses campos, nenhum outro sinal é confiável — o problema é do dado, não necessariamente da obra.
- **Explicações legítimas possíveis:**
  - Obra recém-pactuada, ainda em fase de cadastro nas bases.
  - Migração entre sistemas (ObrasGov, TransfereGov, PNCP) com campos ainda não sincronizados.
  - Instrumento antigo cadastrado com padrão anterior de preenchimento.
  - Campo existente na fonte, mas fora do recorte coletado.

