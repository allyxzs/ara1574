import argparse, json, sys
from .core import analyze, chart_svg, demo_items
from .server import serve

TITLES = {"en": "ARA 1574 — Immigration Document Planner (demo, 2026-12-18)",
          "pt": "ARA 1574 — Planejador de Documentos de Imigração (demo, 2026-12-18)",
          "es": "ARA 1574 — Planificador de Documentos de Inmigración (demo, 2026-12-18)"}

def show(summary, lang="en"):
    print(TITLES.get(lang, TITLES["en"]))
    for it in summary["items"]:
        print(f"- {it['name']} · {it['kind']} · level {it['level']}/5 · {it['status']} · evidence {it['evidence']}")
    print(f"{summary['count']} records · readiness {summary['readiness_pct']}% · "
          f"urgent open {summary['urgent_count']} · avg level {summary['avg_level']}")

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1574 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1574")
    ap.add_argument("cmd", nargs="?", default="demo", choices=["demo", "plan", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a_ = ap.parse_args(argv)
    if a_.cmd == "demo":
        show(analyze(demo_items()), a_.lang); return 0
    if a_.cmd == "plan":
        if not a_.arg:
            print("usage: ara1574 plan exemplo/documents.json", file=sys.stderr); return 2
        with open(a_.arg, encoding="utf-8") as f:
            data = json.load(f)
        show(analyze(data["items"]), a_.lang); return 0
    if a_.cmd == "grafico":
        out = a_.arg or "assets/grafico.svg"
        with open(out, "w", encoding="utf-8") as f:
            f.write(chart_svg(demo_items()))
        print("wrote", out); return 0
    if a_.cmd == "serve":
        serve(); return 0
    return 2
