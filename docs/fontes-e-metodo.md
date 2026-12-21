# Fontes e método

## Fontes públicas previstas

Base legal comum: Lei de Acesso à Informação (Lei nº 12.527/2011) e
Política de Dados Abertos do Poder Executivo federal (Decreto
nº 8.777/2016): dados abertos de livre utilização e cruzamento, com
crédito à fonte. Catálogo nacional: dados.gov.br.

- **ObrasGov.br — Dados Abertos** (`api-publica.obrasgov.gestao.gov.br`):
  obras públicas federais — situação, percentual de execução física,
  datas, localização, órgão e executora. É a fonte primária da
  cronologia e do percentual físico.
- **TransfereGov.br — Dados Abertos**
  (`api-publica.transferegov.gestao.gov.br` e downloads CSV):
  convênios e contratos de repasse — valor pactuado, repasses,
  vigência e aditivos do instrumento que financia a obra.
- **PNCP** (Lei nº 14.133/2021): o contrato de execução quando há
  contratação, ligado pelo número de controle PNCP; aditivos
  contratuais de prazo/valor.
- **IBGE**: código e nome de município/UF para contexto territorial
  (chave conformada `codigo_ibge`).

Nesta versão (0.1.0) **não há coletor**: o repositório entrega o esquema
conformado, o motor de sinais e um snapshot sintético declarado para
rodar offline. O coletor — coleta educada, páginas limitadas, pausa
entre chamadas, User-Agent identificado, snapshot datado com fonte e
janela — é a etapa seguinte, e nenhum sinal sobre obra real deve ser
publicado antes da medição de falso positivo descrita abaixo.

## Esquema do snapshot (bronze → prata)

```json
{
  "coletado_em": "2026-12-21",
  "fonte": "descrição da fonte e do recorte",
  "janela": ["2024-01-01", "2026-12-21"],
  "obras": [ { "...": "campos abaixo" } ]
}
```

Campos conformados por obra (a normalização aceita também os nomes
usuais das bases, ex.: `valorPactuado`, `percentualExecucaoFisica`,
`cnpjExecutora`, `numeroControlePNCP`; campo fora do esquema é
descartado na origem, inclusive qualquer dado pessoal):

| Campo | Significado |
|---|---|
| `id`, `nome` | identificador e descrição da obra |
| `orgao_cnpj`, `orgao` | órgão federal responsável (só PJ) |
| `executora_cnpj`, `executora` | empresa/ente executor (só PJ) |
| `municipio`, `uf`, `codigo_ibge` | localização |
| `status` | situação registrada (ex.: `em execução`, `concluida`) |
| `instrumento`, `numero_controle_pncp` | convênio/contrato de repasse e vínculo PNCP |
| `valor_inicial`, `valor_atual` | pactuado e valor vigente após aditivos |
| `valor_repassado`, `valor_executado_financeiro` | repasses acumulados e financeiro executado |
| `percentual_fisico` | execução física registrada (0–100) |
| `data_pactuacao`, `data_inicio` | assinatura e início |
| `data_prevista_original`, `data_prevista_atual` | conclusão prevista antes/depois dos aditivos |
| `data_conclusao`, `ultima_atualizacao` | entrega e frescor do registro |
| `marcos[]` | eventos datados: `data`, `tipo`, `titulo`, `valor`, `dias_aditivo`, `percentual_fisico`, `fonte` |

Tipos de marco reconhecidos: `pactuacao`, `inicio`, `repasse`,
`medicao`, `execucao`, `aditivo`, `paralisacao`, `retomada`,
`conclusao`, `previsao`, `registro`. Marcos de evolução (para a regra
de paralisação aparente): `inicio`, `repasse`, `medicao`, `execucao`,
`retomada`.

## Método (Medallion em miniatura)

1. **Bronze** — snapshot datado com fonte, janela e natureza
   (real/sintético) declaradas; coleta futura paginada e educada.
2. **Prata** — normalização para o esquema fechado acima, com chaves
   conformadas (CNPJ, código IBGE, número do instrumento/PNCP) — o
   cruzamento declarado do método GovHub, sem matrícula nem CPF.
3. **Ouro** — cronologia por obra e 7 regras versionadas em
   `rules.json`, gerando a fila de sinais com evidência, fundamento e
   explicações legítimas, na data de referência do snapshot.

## Falso positivo

Ainda não medido — declarado como limite. Os limiares (180 dias sem
evolução, 30 pontos de atraso de ritmo, 25% de aditivo de valor, 20
pontos de descolamento, 80%/50% de repasse × entrega) são calibragens
de triagem. Antes de publicar sinais sobre obras reais: coletar um
recorte real datado, conferir manualmente uma amostra de sinais contra
o processo/fiscalização e publicar a taxa de falso alerta por regra,
ajustando os limiares. Causas legítimas esperadas como dominantes:
registro atrasado, paralisação formal justificada e curva S do
cronograma físico-financeiro.

## O que não entra

Dados pessoais (fiscal, responsável, sócios), bases institucionais ou
acesso de cargo, ranking de "piores obras/órgãos/executoras", vínculo
obra↔contrato por semelhança de nome sem chave declarada. Só dados
abertos acessíveis a qualquer cidadão, pessoas jurídicas e agregados.
