# Obras Públicas Linha do Tempo — obras federais explicadas com dados

Linha do tempo pública de obras federais brasileiras a partir de marcos
estruturados das bases abertas — pactuação, repasses, medições, aditivos,
execução física e financeira — com **sinais explicáveis** de paralisação
aparente, atraso, aditivos relevantes e descolamento entre dinheiro e
entrega. A saída é uma **fila de revisão humana**, nunca uma acusação:
obra "parada" no dado pode estar ativa no canteiro com registro atrasado,
e cada sinal lista as **explicações legítimas possíveis** antes de
qualquer conclusão.

> **English summary:** Public timeline of Brazilian federal works from
> open-data milestones (ObrasGov.br / TransfereGov / PNCP-compatible
> schema) — funding, disbursements, physical vs. financial execution and
> contract amendments per work, plus seven explainable signals
> (apparent standstill, schedule delay, large time/value amendments,
> financial execution ahead of physical progress, near-full disbursement
> with low delivery, incomplete records). Each signal carries evidence,
> basis and plausible legitimate explanations. Signals for human review
> only, no verdicts; public bodies and companies (CNPJ) and aggregates
> only, no personal data. Pure Python standard library, offline.
> MIT license.

## O contexto: a obra da cidade, espalhada em três sistemas

Uma obra federal — a escola, a creche, a ponte do município — nasce num
instrumento (convênio ou contrato de repasse no **TransfereGov**), é
acompanhada como obra no **ObrasGov.br** e, quando há contratação, aparece
também no **PNCP**. Nenhum dos três, sozinho, conta a história inteira:
o repasse está num, o percentual físico em outro, o aditivo num terceiro.
Para o controle social local, a pergunta é simples — *o dinheiro saiu, a
obra andou, quando entrega?* — e a resposta exige cruzar as bases por
chaves conformadas (CNPJ do órgão e da executora, código IBGE do
município, número do instrumento), o mesmo método que o **GovHub**
(Ipea + UnB) aplica dentro do governo com arquitetura Medallion (bronze,
prata, ouro). Este repositório aplica o método em miniatura, do lado de
fora, só com o que qualquer cidadão acessa: snapshot datado com fonte e
janela declaradas (bronze), normalização para esquema fechado (prata) e
linha do tempo + fila de sinais (ouro).

## O que a ferramenta faz

1. **Lê um snapshot** JSON de obras com marcos estruturados
   (`pactuacao`, `inicio`, `repasse`, `medicao`, `execucao`, `aditivo`,
   `paralisacao`, `retomada`, `conclusao`), aceitando os nomes de campo
   usuais das bases públicas e descartando qualquer campo fora do
   esquema — só órgão e executora (CNPJ), município/UF, valores, datas e
   percentuais. Nenhum dado pessoal entra, mesmo se a fonte publicar.
2. **Monta a cronologia por obra**, fundindo os marcos registrados com as
   datas estruturais do cadastro (pactuação, início, previsões,
   conclusão), sempre com a data da última atualização em destaque.
3. **Aplica 7 regras versionadas** (`rules.json`), cada uma com
   fundamento e explicações legítimas:

| Regra | Padrão sinalizado |
|---|---|
| `paralisacao-aparente` | obra não concluída sem marco de evolução há 180+ dias |
| `atraso-cronograma` | conclusão prevista vencida, ou físico 30+ pontos abaixo do prazo decorrido |
| `aditivo-prazo-relevante` | prorrogações somando 50%+ do prazo original ou 180+ dias |
| `aditivo-valor-relevante` | aditivos somando 25%+ do valor inicial (referência: art. 125 da Lei 14.133/2021) |
| `financeiro-descolado-do-fisico` | execução financeira 20+ pontos à frente da física |
| `repasse-alto-execucao-baixa` | 80%+ do pactuado repassado com físico abaixo de 50% |
| `qualidade-do-registro` | faltam campos mínimos de acompanhamento (datas, valor, físico, CNPJs, local) |

4. **Entrega** a fila de sinais do recorte (com agregados por status, UF
   e regra) ou a página de uma obra com sua linha do tempo, em Markdown
   ou JSON, ordenada por severidade.

## Glossário curto

- **ObrasGov.br** — cadastro e acompanhamento das obras públicas
  federais; fonte do percentual físico e da situação da obra.
- **TransfereGov** — transferências federais (convênios e contratos de
  repasse); fonte do valor pactuado e dos repasses ao executor local.
- **PNCP** — Portal Nacional de Contratações Públicas (Lei
  14.133/2021); onde o contrato da obra aparece quando há contratação.
- **Marco** — evento datado da vida da obra: pactuação, repasse,
  medição, aditivo, paralisação, retomada, conclusão.
- **Medição** — aferição periódica do avanço físico que autoriza o
  pagamento correspondente; é o elo entre físico e financeiro.
- **Aditivo** — alteração formal do contrato/instrumento, de prazo
  e/ou valor (arts. 124–125 da Lei 14.133/2021); instrumento legal, cujo
  acúmulo é que merece leitura.
- **Execução física × financeira** — quanto da obra existe no canteiro
  versus quanto já foi pago/liquidado; os dois deveriam andar juntos.
- **Medallion** — bronze (coleta crua datada), prata (normalizado),
  ouro (produto); método do GovHub aplicado aqui em miniatura.

## Exemplo (snapshot sintético)

O snapshot de demonstração é **sintético e declarado**: 6 obras
fictícias (escola, UBS, ponte concluída, creche, quadra e rede de
esgoto), municípios, órgãos, executoras e CNPJs inventados, no esquema
compatível com as bases públicas, referência em 21/12/2026. Serve para
rodar offline e ver o formato — não é dado real nem amostra estatística.

```
PYTHONPATH=src python -m obras_publicas_linha_do_tempo analisar \
  examples/snapshot-sintetico-2026-12-21.json
PYTHONPATH=src python -m obras_publicas_linha_do_tempo obra \
  examples/snapshot-sintetico-2026-12-21.json --id OBRA-SINT-001
```

Resultado: **6 obras, 10 sinais em 4 obras** — a escola fictícia acumula
paralisação aparente, prazo vencido, aditivos de prazo e valor,
financeiro à frente do físico e repasse quase integral; a creche,
atraso de ritmo e descolamento; o saneamento, repasse alto com entrega
baixa; a quadra, registro incompleto. A UBS em ritmo normal e a ponte
concluída não geram sinal. Saídas completas em
[`examples/fila-de-sinais-exemplo.md`](examples/fila-de-sinais-exemplo.md)
e [`examples/obra-exemplo.md`](examples/obra-exemplo.md).

## Como rodar

Requer Python 3.10+, sem dependências, sem rede.

```
PYTHONPATH=src python -m obras_publicas_linha_do_tempo analisar snapshot.json
PYTHONPATH=src python -m obras_publicas_linha_do_tempo analisar snapshot.json --formato json
PYTHONPATH=src python -m obras_publicas_linha_do_tempo analisar snapshot.json --uf GO
PYTHONPATH=src python -m obras_publicas_linha_do_tempo obra snapshot.json --id <id-da-obra>
```

A data de referência dos sinais é a data de coleta declarada no
snapshot (reprodutibilidade); `--referencia AAAA-MM-DD` permite
recalcular "como se fosse" outra data. O formato do snapshot e o
mapeamento de campos das bases públicas estão em
[`docs/fontes-e-metodo.md`](docs/fontes-e-metodo.md).

## Testes

```
PYTHONPATH=src python -m unittest discover -s tests -v
```

17 testes sem rede: um por regra, obra saudável e concluída sem sinal,
aditivo pequeno sem sinal, normalização que descarta dado pessoal,
cronologia ordenada, contagens do snapshot sintético e a CLI nos dois
formatos.

## Limites declarados

- **Sinal não é acusação.** Falso positivo é esperado: registro
  atrasado é a causa mais comum de "paralisação aparente", e cada regra
  lista motivos legítimos. Quem conclui é o humano que lê o processo, o
  relatório de fiscalização e, se for o caso, visita o canteiro.
- **Snapshot sintético nesta versão.** O motor e o esquema estão
  prontos para as bases reais (ObrasGov.br, TransfereGov, PNCP), mas o
  coletor das APIs públicas ainda não está incluído; até lá, nenhum
  número aqui descreve obra real alguma.
- **Limiares de triagem, não limites legais.** 180 dias, 25%, 20 pontos
  etc. são calibragens declaradas em `rules.json`, ainda não validadas
  em amostra conferida manualmente — essa medição de falso positivo é
  a próxima etapa antes de qualquer exposição pública de sinais reais.
- **Percentual físico é o registrado**, com o critério de quem mede;
  bases diferentes podem divergir entre si sem que nenhuma esteja
  "errada".
- **Cruzamento por chave declarada.** Sem o número do instrumento ou o
  número de controle PNCP, obra e contrato não são ligados por
  semelhança de nome — ausência de vínculo não é ausência de contrato.
- Só pessoas jurídicas, órgãos e agregados; nenhum dado pessoal é
  coletado, guardado ou exibido.

## Licença

MIT © 2026 Tatei Tavaristch. Dados (quando reais): bases abertas
federais (Lei de Acesso à Informação e Política de Dados Abertos), com
crédito às fontes em cada snapshot.
