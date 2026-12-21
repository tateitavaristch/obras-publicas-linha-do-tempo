"""CLI: analisar um snapshot de obras e abrir a linha do tempo de uma obra.

O snapshot é um JSON datado com fonte e janela declaradas (bronze); a
normalização para o esquema conformado acontece na leitura (prata) e a
fila de sinais / linha do tempo é o produto (ouro). Roda offline.
"""
import argparse
import json
import sys
from datetime import date

from .engine import analyze_obras, linha_do_tempo, normalize, resumo
from .report import render_fila, render_obra


def _carregar(caminho):
    with open(caminho, encoding="utf-8") as f:
        snap = json.load(f)
    obras = [normalize(o) for o in snap.get("obras", [])]
    return snap, obras


def _referencia(snap, informada):
    if informada:
        return date.fromisoformat(informada)
    if snap.get("coletado_em"):
        return date.fromisoformat(str(snap["coletado_em"])[:10])
    return date.today()


def _meta(snap, referencia):
    return (f"Fonte: {snap.get('fonte', 'não declarada')} · janela "
            f"{snap.get('janela', '—')} · coletado em "
            f"{snap.get('coletado_em', '—')} · data de referência dos "
            f"sinais: {referencia.isoformat()}.")


def main(argv=None):
    p = argparse.ArgumentParser(prog="obras-publicas-linha-do-tempo")
    sub = p.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("analisar", help="gera a fila de sinais do snapshot")
    a.add_argument("snapshot")
    a.add_argument("--formato", choices=["md", "json"], default="md")
    a.add_argument("--referencia", help="data AAAA-MM-DD (padrão: coleta do snapshot)")
    a.add_argument("--uf", help="filtra o recorte por UF, ex.: GO")
    o = sub.add_parser("obra", help="linha do tempo e sinais de uma obra")
    o.add_argument("snapshot")
    o.add_argument("--id", required=True)
    o.add_argument("--formato", choices=["md", "json"], default="md")
    o.add_argument("--referencia", help="data AAAA-MM-DD (padrão: coleta do snapshot)")
    args = p.parse_args(argv)

    snap, obras = _carregar(args.snapshot)
    referencia = _referencia(snap, args.referencia)
    if args.cmd == "analisar":
        if args.uf:
            obras = [x for x in obras if (x.get("uf") or "").upper() == args.uf.upper()]
        sinais = analyze_obras(obras, referencia)
        if args.formato == "json":
            print(json.dumps({"referencia": referencia.isoformat(),
                              "resumo": resumo(obras, sinais), "sinais": sinais},
                             ensure_ascii=False, indent=1))
        else:
            print(render_fila(obras, sinais, _meta(snap, referencia)))
        return 0

    obra = next((x for x in obras if str(x.get("id")) == str(args.id)), None)
    if obra is None:
        print(f"obra não encontrada no snapshot: {args.id}", file=sys.stderr)
        return 2
    sinais = [s for s in analyze_obras([obra], referencia)]
    if args.formato == "json":
        print(json.dumps({"referencia": referencia.isoformat(), "obra": obra,
                          "linha_do_tempo": linha_do_tempo(obra),
                          "sinais": sinais}, ensure_ascii=False, indent=1))
    else:
        print(render_obra(obra, sinais, _meta(snap, referencia)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
