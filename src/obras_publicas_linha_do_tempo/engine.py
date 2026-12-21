"""Motor de linha do tempo e sinais explicáveis sobre obras públicas.

Entrada: marcos estruturados em esquema compatível com as bases públicas
ObrasGov.br, TransfereGov e PNCP (ver docs/fontes-e-metodo.md). Saída:
cronologia por obra e uma fila de sinais para revisão humana — cada sinal
com regra, evidência, fundamento e explicações legítimas possíveis.
Sinal não é acusação: obra "parada" no dado pode estar ativa no canteiro.
Só CNPJ de órgão/executora e agregados; nenhum dado pessoal.
"""
import json
from datetime import date, datetime
from pathlib import Path

_RULES = json.loads((Path(__file__).parent / "rules.json").read_text(encoding="utf-8"))
LIM = _RULES["limiares"]
REGRAS = {r["id"]: r for r in _RULES["regras"]}

# Aliases aceitos na normalização (bronze -> prata). As bases públicas usam
# nomes variados para o mesmo conceito; o esquema conformado é o da esquerda.
ALIASES = {
    "id": ("id", "idObra", "codigoObra", "id_obra"),
    "nome": ("nome", "nomeObra", "descricao", "objeto"),
    "orgao_cnpj": ("orgao_cnpj", "orgaoCnpj", "cnpjOrgao", "cnpj_orgao"),
    "orgao": ("orgao", "orgaoNome", "nomeOrgao"),
    "executora_cnpj": ("executora_cnpj", "executoraCnpj", "cnpjExecutora",
                       "cnpjContratada", "fornecedorCnpj"),
    "executora": ("executora", "executoraNome", "nomeExecutora", "contratada"),
    "municipio": ("municipio", "municipioNome", "nomeMunicipio"),
    "uf": ("uf", "ufSigla", "siglaUf"),
    "codigo_ibge": ("codigo_ibge", "codigoIbge", "codigoMunicipioIbge"),
    "status": ("status", "situacao", "situacaoObra", "statusObra"),
    "instrumento": ("instrumento", "tipoInstrumento", "numeroInstrumento",
                    "numeroConvenio", "numeroContrato"),
    "numero_controle_pncp": ("numero_controle_pncp", "numeroControlePNCP"),
    "valor_inicial": ("valor_inicial", "valorInicial", "valorPactuado",
                      "valor_pactuado", "valorGlobal"),
    "valor_atual": ("valor_atual", "valorAtual", "valorTotalAtual"),
    "valor_repassado": ("valor_repassado", "valorRepassado", "totalRepassado"),
    "valor_executado_financeiro": ("valor_executado_financeiro",
                                   "valorExecutadoFinanceiro", "valorExecutado"),
    "percentual_fisico": ("percentual_fisico", "percentualFisico",
                          "percentualExecucaoFisica", "execucaoFisica"),
    "data_pactuacao": ("data_pactuacao", "dataPactuacao", "dataAssinatura"),
    "data_inicio": ("data_inicio", "dataInicio", "dataInicioObra"),
    "data_prevista_original": ("data_prevista_original", "dataPrevistaOriginal",
                               "dataTerminoOriginal"),
    "data_prevista_atual": ("data_prevista_atual", "dataPrevistaAtual",
                            "dataPrevistaConclusao", "dataTerminoAtual"),
    "data_conclusao": ("data_conclusao", "dataConclusao", "dataEntrega"),
    "ultima_atualizacao": ("ultima_atualizacao", "ultimaAtualizacao",
                           "dataUltimaAtualizacao"),
}
TIPOS_MARCO_EVOLUCAO = {"execucao", "medicao", "repasse", "inicio", "retomada"}
STATUS_CONCLUIDA = {"concluida", "concluído", "concluido", "entregue", "finalizada"}


def _data(valor):
    if not valor:
        return None
    try:
        return datetime.fromisoformat(str(valor).replace("Z", "+00:00")).date()
    except ValueError:
        try:
            return date.fromisoformat(str(valor)[:10])
        except ValueError:
            return None


def _num(valor):
    if valor is None or valor == "":
        return None
    try:
        return float(str(valor).replace(".", "").replace(",", ".")
                     if isinstance(valor, str) and "," in valor else valor)
    except (TypeError, ValueError):
        return None


def _primeiro(raw, chaves):
    for chave in chaves:
        if raw.get(chave) not in (None, ""):
            return raw[chave]
    return None


def normalize(raw):
    """Bronze (registro da fonte) -> prata (esquema fechado, só PJ/órgão).

    Campo fora do esquema — inclusive qualquer dado pessoal que a fonte
    publique — é descartado aqui, na origem.
    """
    obra = {campo: _primeiro(raw, chaves) for campo, chaves in ALIASES.items()}
    for campo in ("valor_inicial", "valor_atual", "valor_repassado",
                  "valor_executado_financeiro", "percentual_fisico"):
        obra[campo] = _num(obra[campo])
    for campo in ("data_pactuacao", "data_inicio", "data_prevista_original",
                  "data_prevista_atual", "data_conclusao", "ultima_atualizacao"):
        d = _data(obra[campo])
        obra[campo] = d.isoformat() if d else None
    if obra["nome"]:
        obra["nome"] = str(obra["nome"])[:300]
    if obra["status"]:
        obra["status"] = str(obra["status"]).strip().lower()
    marcos = []
    for m in raw.get("marcos") or []:
        d = _data(m.get("data") or m.get("dataMarco"))
        if not d:
            continue
        marcos.append({
            "data": d.isoformat(),
            "tipo": str(m.get("tipo") or m.get("tipoMarco") or "registro").lower(),
            "titulo": str(m.get("titulo") or m.get("descricao") or "")[:200],
            "valor": _num(m.get("valor")),
            "dias_aditivo": _num(m.get("dias_aditivo") or m.get("diasAditivo")),
            "percentual_fisico": _num(m.get("percentual_fisico")
                                      or m.get("percentualFisico")),
            "fonte": str(m.get("fonte") or "")[:80] or None,
        })
    obra["marcos"] = sorted(marcos, key=lambda m: m["data"])
    return obra


def concluida(obra):
    return obra.get("status") in STATUS_CONCLUIDA or bool(obra.get("data_conclusao"))


def linha_do_tempo(obra):
    """Cronologia da obra: marcos registrados + datas estruturais do cadastro."""
    eventos = [dict(m) for m in obra.get("marcos", [])]
    estruturais = [
        ("data_pactuacao", "pactuacao", "Pactuação/assinatura do instrumento"),
        ("data_inicio", "inicio", "Início registrado da obra"),
        ("data_prevista_original", "previsao", "Conclusão prevista (original)"),
        ("data_prevista_atual", "previsao", "Conclusão prevista (atual)"),
        ("data_conclusao", "conclusao", "Conclusão/entrega registrada"),
    ]
    existentes = {(e["data"], e["tipo"]) for e in eventos}
    for campo, tipo, titulo in estruturais:
        if obra.get(campo) and (obra[campo], tipo) not in existentes:
            eventos.append({"data": obra[campo], "tipo": tipo, "titulo": titulo,
                            "valor": None, "dias_aditivo": None,
                            "percentual_fisico": None, "fonte": "cadastro"})
    return sorted(eventos, key=lambda e: e["data"])


def _sinal(regra_id, obra, evidencia):
    regra = REGRAS[regra_id]
    return {"regra": regra_id, "titulo": regra["titulo"],
            "severidade": regra["severidade"], "fundamento": regra["fundamento"],
            "explicacoes_legitimas": regra["explicacoes_legitimas"],
            "evidencia": evidencia,
            "obra_id": obra.get("id"), "obra": obra.get("nome"),
            "municipio": obra.get("municipio"), "uf": obra.get("uf"),
            "orgao_cnpj": obra.get("orgao_cnpj"),
            "executora_cnpj": obra.get("executora_cnpj")}


def _brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def analyze_obras(obras, referencia):
    """Aplica as regras versionadas; referencia é a data 'de hoje' do recorte."""
    sinais = []
    for obra in obras:
        nome = obra.get("nome") or obra.get("id") or "(sem nome)"
        local = "/".join(x for x in (obra.get("municipio"), obra.get("uf")) if x)
        rotulo = f"{nome} ({local})" if local else nome
        fisico = obra.get("percentual_fisico")
        marcos = obra.get("marcos", [])
        evolucao = [m for m in marcos if m["tipo"] in TIPOS_MARCO_EVOLUCAO]

        if not concluida(obra):
            ultima = max((_data(m["data"]) for m in evolucao), default=None) \
                or _data(obra.get("data_inicio"))
            if ultima and (referencia - ultima).days >= LIM["paralisacao_dias_sem_evolucao"] \
                    and (fisico is None or fisico < 95):
                sinais.append(_sinal("paralisacao-aparente", obra,
                    f"{rotulo} — última evolução registrada em {ultima.isoformat()} "
                    f"({(referencia - ultima).days} dias até {referencia.isoformat()}), "
                    f"execução física de {f'{fisico:g}%' if fisico is not None else '—'}, "
                    f"status '{obra.get('status') or 'não informado'}'."))

            prevista = _data(obra.get("data_prevista_atual"))
            inicio = _data(obra.get("data_inicio"))
            if prevista and referencia > prevista:
                sinais.append(_sinal("atraso-cronograma", obra,
                    f"{rotulo} — conclusão prevista para {prevista.isoformat()}, "
                    f"{(referencia - prevista).days} dias vencida na referência, "
                    f"sem conclusão registrada (físico: "
                    f"{f'{fisico:g}%' if fisico is not None else '—'})."))
            elif prevista and inicio and fisico is not None and prevista > inicio:
                decorrido = (referencia - inicio).days / (prevista - inicio).days * 100
                if 0 <= decorrido <= 100 and decorrido - fisico >= \
                        LIM["atraso_diferenca_percentual_pontos"]:
                    sinais.append(_sinal("atraso-cronograma", obra,
                        f"{rotulo} — {decorrido:.0f}% do prazo decorrido "
                        f"({inicio.isoformat()} a {prevista.isoformat()}) com "
                        f"execução física de {fisico:.0f}%."))

        aditivos = [m for m in marcos if m["tipo"] == "aditivo"]
        dias = sum(m["dias_aditivo"] or 0 for m in aditivos)
        ini, prev_orig = _data(obra.get("data_inicio")), \
            _data(obra.get("data_prevista_original"))
        prazo_original = (prev_orig - ini).days if ini and prev_orig else None
        if dias and (dias >= LIM["aditivo_prazo_dias"] or
                     (prazo_original and dias >=
                      LIM["aditivo_prazo_percentual_original"] / 100 * prazo_original)):
            pct = f", {dias / prazo_original:.0%} do prazo original" if prazo_original else ""
            sinais.append(_sinal("aditivo-prazo-relevante", obra,
                f"{rotulo} — {len(aditivos)} aditivo(s) somando {dias:.0f} dias "
                f"de prorrogação{pct}."))

        valor_aditivos = sum(m["valor"] or 0 for m in aditivos)
        if valor_aditivos and obra.get("valor_inicial"):
            pct = valor_aditivos / obra["valor_inicial"] * 100
            if pct >= LIM["aditivo_valor_percentual_inicial"]:
                sinais.append(_sinal("aditivo-valor-relevante", obra,
                    f"{rotulo} — aditivos somam {_brl(valor_aditivos)}, {pct:.0f}% "
                    f"do valor inicial de {_brl(obra['valor_inicial'])}."))

        base = obra.get("valor_atual") or obra.get("valor_inicial")
        if fisico is not None and obra.get("valor_executado_financeiro") and base:
            financeiro = obra["valor_executado_financeiro"] / base * 100
            if financeiro - fisico >= LIM["descolamento_financeiro_fisico_pontos"]:
                sinais.append(_sinal("financeiro-descolado-do-fisico", obra,
                    f"{rotulo} — execução financeira de {financeiro:.0f}% "
                    f"({_brl(obra['valor_executado_financeiro'])} de {_brl(base)}) "
                    f"contra {fisico:.0f}% de execução física."))

        if obra.get("valor_repassado") and obra.get("valor_inicial") \
                and fisico is not None:
            repasse = obra["valor_repassado"] / obra["valor_inicial"] * 100
            if repasse >= LIM["repasse_percentual_alto"] \
                    and fisico < LIM["execucao_fisica_baixa_percentual"]:
                sinais.append(_sinal("repasse-alto-execucao-baixa", obra,
                    f"{rotulo} — repassados {_brl(obra['valor_repassado'])} "
                    f"({repasse:.0f}% do pactuado) com execução física de "
                    f"{fisico:g}%."))

        faltantes = [rot for campo, rot in (
            ("data_inicio", "data de início"),
            ("data_prevista_atual", "conclusão prevista"),
            ("valor_inicial", "valor inicial"),
            ("percentual_fisico", "percentual físico"),
            ("orgao_cnpj", "CNPJ do órgão"),
            ("executora_cnpj", "CNPJ da executora"),
            ("municipio", "município"), ("uf", "UF")) if obra.get(campo) in (None, "")]
        if faltantes:
            sinais.append(_sinal("qualidade-do-registro", obra,
                f"{rotulo} — faltam: {', '.join(faltantes)}."))

    ordem = {"alta": 0, "media": 1, "baixa": 2}
    return sorted(sinais, key=lambda s: (ordem[s["severidade"]], s["regra"],
                                         str(s["obra_id"])))


def resumo(obras, sinais):
    """Agregados do recorte (só contagens e somas, sem ranking de culpados)."""
    por_status, por_uf, por_regra = {}, {}, {}
    for obra in obras:
        por_status[obra.get("status") or "não informado"] = \
            por_status.get(obra.get("status") or "não informado", 0) + 1
        por_uf[obra.get("uf") or "—"] = por_uf.get(obra.get("uf") or "—", 0) + 1
    for sinal in sinais:
        por_regra[sinal["regra"]] = por_regra.get(sinal["regra"], 0) + 1
    return {"total_obras": len(obras), "total_sinais": len(sinais),
            "obras_com_sinal": len({s["obra_id"] for s in sinais}),
            "valor_inicial_total": sum(o["valor_inicial"] or 0 for o in obras),
            "por_status": por_status, "por_uf": por_uf, "por_regra": por_regra}
