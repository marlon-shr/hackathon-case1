"""CLI für Betreiber: Bundles registrieren und Plattform prüfen.

  python -m kb.cli add <id> <pfad> [--team T] [--description D]
  python -m kb.cli remove <id>
  python -m kb.cli list
  python -m kb.cli search "<anfrage>" [--persona P] [--bundles a,b]
  python -m kb.cli open <bundle:id>  [--persona P] [--bundles a,b]
"""
from __future__ import annotations

import argparse
import sys
import time

from . import registry, session, tools


def main(argv=None):
    ap = argparse.ArgumentParser(prog="kb")
    sub = ap.add_subparsers(dest="cmd", required=True)
    a = sub.add_parser("add"); a.add_argument("id"); a.add_argument("path")
    a.add_argument("--team", default=""); a.add_argument("--description", default="")
    r = sub.add_parser("remove"); r.add_argument("id")
    sub.add_parser("list")
    for name in ("search", "open", "links"):
        x = sub.add_parser(name); x.add_argument("arg")
        x.add_argument("--persona"); x.add_argument("--bundles", help="kommagetrennt, Standard: alle")
    args = ap.parse_args(argv)

    try:
        if args.cmd == "add":
            e = registry.add_to_registry(args.id, args.path, args.team, args.description)
            p = registry.get_platform()
            b = p.bundles[args.id]
            print(f"Registriert: {e['id']} -> {e['path']} ({b.size} Konzepte, Stand {b.freshness})")
            for w in b.warnings[:10]:
                print("  Warnung:", w)
        elif args.cmd == "remove":
            print("Entfernt." if registry.remove_from_registry(args.id) else "Nicht registriert.")
        elif args.cmd == "list":
            p = registry.get_platform()
            for b in p.bundles.values():
                i = b.info()
                print(f"{i['id']:<28} {i['concepts']:>4} Konzepte  Stand {i['updated']}  {i['team']}")
                print(f"{'':<28} {i['description'][:110]}")
            print(f"\n{len(p.bundles)} Bundles, {sum(b.size for b in p.bundles.values())} Konzepte.")
            for err in p.errors:
                print("FEHLER:", err)
        else:
            p = registry.get_platform()
            if args.persona:
                session.start(args.persona)
                session.set_selected(args.bundles.split(",") if args.bundles else list(p.bundles))
            t = time.perf_counter()
            fn = {"search": tools.search, "open": tools.open_concept, "links": tools.follow_links}[args.cmd]
            print(fn(args.arg))
            print(f"\n({(time.perf_counter() - t) * 1000:.0f} ms)", file=sys.stderr)
    except (ValueError, OSError) as e:
        print("Fehler:", e, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
