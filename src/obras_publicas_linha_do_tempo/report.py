"""Relatórios em Markdown: fila de sinais e linha do tempo por obra."""
from .engine import linha_do_tempo, resumo

AVISO = ("> **Sinal não é acusação.** Cada item abaixo é um padrão no registro "
         "público que merece leitura do processo original, com explicações "
         "legítimas possíveis listadas. Obra \"parada\" no dado pode estar "
         "ativa no canteiro com registro atrasado — confira a data da "
         "última atualização na fonte antes de concluir qualquer coisa.")


def _brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def render_fila(obras, sinais, meta=""):
    r = resumo(obras, sinais)
    linhas = ["# Obras públicas — fila de revisão humana", "", AVISO, ""]
    if meta:
        linhas += [meta, ""]
    linhas += [
        f"**{r['total_obras']} obra(s)** no recorte, **{r['total_sinais']} "
        f"sinal(is)** em {r['obras_com_sinal']} obra(s); valor inicial somado "
        f"de {_brl(r['valor_inicial_total'])}.", "",
        "- Por status: " + ", ".join(f"{k}: {v}" for k, v in
                                     sorted(r["por_status"].items())),
        "- Por UF: " + ", ".join(f"{k}: {v}" for k, v in
                                 sorted(r["por_uf"].items())),
        "- Por regra: " + (", ".join(f"{k}: {v}" for k, v in
                                     sorted(r["por_regra"].items())) or "nenhum sinal"),
        ""]
    for s in sinais:
        linhas += [f"## [{s['severidade']}] {s['titulo']}", "",
                   f"- **Evidência:** {s['evidencia']}",
                   f"- **Obra:** `{s['obra_id']}` · órgão CNPJ "
                   f"{s['orgao_cnpj'] or '—'} · executora CNPJ "
                   f"{s['executora_cnpj'] or '—'}",
                   f"- **Fundamento:** {s['fundamento']}",
                   "- **Explicações legítimas possíveis:**"]
        linhas += [f"  - {e}" for e in s["explicacoes_legitimas"]]
        linhas.append("")
    if not sinais:
        linhas += ["Nenhum sinal neste recorte, com os limiares vigentes.", ""]
    return "\n".join(linhas)


def render_obra(obra, sinais_da_obra, meta=""):
    local = "/".join(x for x in (obra.get("municipio"), obra.get("uf")) if x)
    linhas = [f"# {obra.get('nome') or obra.get('id')}", "", AVISO, ""]
    if meta:
        linhas += [meta, ""]
    linhas += [
        f"- **Local:** {local or '—'}"
        + (f" (IBGE {obra['codigo_ibge']})" if obra.get("codigo_ibge") else ""),
        f"- **Órgão:** {obra.get('orgao') or '—'} (CNPJ {obra.get('orgao_cnpj') or '—'})",
        f"- **Executora:** {obra.get('executora') or '—'} "
        f"(CNPJ {obra.get('executora_cnpj') or '—'})",
        f"- **Status registrado:** {obra.get('status') or 'não informado'}"
        + (f" · última atualização em {obra['ultima_atualizacao']}"
           if obra.get("ultima_atualizacao") else ""),
        f"- **Instrumento:** {obra.get('instrumento') or '—'}"
        + (f" · PNCP {obra['numero_controle_pncp']}"
           if obra.get("numero_controle_pncp") else ""),
        f"- **Valor inicial:** {_brl(obra['valor_inicial']) if obra.get('valor_inicial') else '—'}"
        f" · **atual:** {_brl(obra['valor_atual']) if obra.get('valor_atual') else '—'}"
        f" · **repassado:** {_brl(obra['valor_repassado']) if obra.get('valor_repassado') else '—'}",
        f"- **Execução física registrada:** "
        f"{obra['percentual_fisico'] if obra.get('percentual_fisico') is not None else '—'}%",
        "", "## Linha do tempo", "",
        "| Data | Tipo | Marco | Valor | Físico | Fonte |",
        "|---|---|---|---|---|---|"]
    for e in linha_do_tempo(obra):
        valor = _brl(e["valor"]) if e.get("valor") else "—"
        if e.get("dias_aditivo"):
            valor = f"+{e['dias_aditivo']:.0f} dias" + \
                (f" · {valor}" if e.get("valor") else "")
        fisico = f"{e['percentual_fisico']:.0f}%" \
            if e.get("percentual_fisico") is not None else "—"
        titulo = (e.get("titulo") or "").replace("|", "/")
        linhas.append(f"| {e['data']} | {e['tipo']} | {titulo} | {valor} | "
                      f"{fisico} | {e.get('fonte') or '—'} |")
    linhas += ["", "## Sinais para revisão humana", ""]
    if not sinais_da_obra:
        linhas.append("Nenhum sinal nesta obra, com os limiares vigentes.")
    for s in sinais_da_obra:
        linhas += [f"### [{s['severidade']}] {s['titulo']}", "",
                   f"- **Evidência:** {s['evidencia']}",
                   f"- **Fundamento:** {s['fundamento']}",
                   "- **Explicações legítimas possíveis:**"]
        linhas += [f"  - {e}" for e in s["explicacoes_legitimas"]]
        linhas.append("")
    return "\n".join(linhas)
