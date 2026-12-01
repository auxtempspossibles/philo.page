#!/usr/bin/env python3
"""
Rapport de couverture structurelle du coffre Philo.

Le coffre est sain côté « santé » (verify_links.py, depth_metrics.py) mais
couvert de trous côté « connective » : des fiches existent sans être atteignables,
des œuvres sont annoncées sans exister, des penseurs n'ont aucune œuvre liée.
Ce script rend ces mesures reproductibles — c'est l'instrument qui a servi à
piloter les séries P (profondeur) et Q (structure).

Mesures :
  1. Couverture œuvre ↔ penseur  : fiches de penseur ayant ≥ 1 œuvre liée
  2. Couverture concept ↔ œuvre  : concepts reliés à ≥ 1 œuvre
  3. Index des périodes           : penseurs sans lien entrant depuis une page de période
  4. Forces faibles               : fiches à ≤ 2 liens entrants, par catégorie
  5. Orphelins                    : fiches à 0 lien entrant
  6. Densité                      : fichiers par racine et par sous-période

Usage :
  python3 scripts/coverage_report.py [--json] [--strict] [--top N]

Options :
  --json      sortie au format JSON (pour comparer deux états successifs)
  --strict    code de sortie 1 si une dette dépasse le budget ci-dessous
  --top N     nombre de fiches citées par section (défaut 12)

Budget de référence (série R, voir PLAN.md §17) :
  penseurs sans œuvre liée     ≤ 104   (116 avant R3)
  concepts sans œuvre liée     ≤ 0     (28 avant R4)
  penseurs invisibles (index)  ≤ 2     (les deux figures japonaises, indexées
                                        dans leur propre tradition)
  orphelins (0 lien entrant)   ≤ 0
"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from verify_links import ROOT, ROOTS  # noqa: E402

WIKI = re.compile(r"\[\[(.*?)\]\]")
MDLINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")

BUDGET = {
    "penseurs_sans_oeuvre": 104,
    "concepts_sans_oeuvre": 0,
    "penseurs_invisibles": 2,
    "orphelins": 0,
}

# Racines du coffre, hors documentation (PLAN/TODO/GOAL/README) et hors wiki/.
# INDEX.md est un catalogue : ses liens ne doivent pas compter comme des
# liens de fond (le graphe mesuré est le graphe du contenu, pas de la table
# des matières).
DOCS = ("PLAN.md", "TODO.md", "GOAL.md", "README.md", "VERIFICATION_TODO.md",
        "INDEX.md")
SKIP_DIRS = (".git", "notes", "wiki", "scripts", ".worktrees", "node_modules", "site")


def collect():
    """Tous les fichiers du coffre (hors documentation racine), en relatif sans .md."""
    out = {}
    for dp, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for n in names:
            if not n.endswith(".md") or n == "_TEMPLATE.md":
                continue
            rel = os.path.relpath(os.path.join(dp, n), ROOT)
            if rel in DOCS:
                continue
            out[rel[:-3].replace(os.sep, "/")] = open(os.path.join(dp, n), encoding="utf-8").read()
    return out


def edges_of(content):
    """Toutes les arêtes (source, cible) résolues, wiki + markdown."""
    edges = []
    for rel, text in content.items():
        here = os.path.dirname(rel)
        cands = [m.group(1).split("|")[0].strip().rstrip("\\").strip() for m in WIKI.finditer(text)]
        cands += [m.group(2).strip() for m in MDLINK.finditer(text)]
        for c in cands:
            if not c or c.startswith(("http://", "https://", "#")):
                continue
            for cand in (c, os.path.normpath(os.path.join(here, c))):
                if cand in content:
                    edges.append((rel, cand))
                    break
    return edges


def categorie(rel):
    if rel.startswith("C_Philosophes/"):
        return "penseur"
    if rel.startswith("F_Auteurs_Contemporains/"):
        return "auteur"
    if rel.startswith("A_Grege_Traditions/") and rel.count("/") == 2 and not rel.endswith("/periode"):
        return "penseur"
    if rel.startswith("D_Oeuvres/"):
        return "oeuvre"
    if rel.startswith("E_Concepts/"):
        return "concept"
    if rel.startswith("B_Disciplines/"):
        return "discipline"
    return "periode"


def main(args):
    as_json = "--json" in args
    strict = "--strict" in args
    top = 12
    if "--top" in args:
        top = int(args[args.index("--top") + 1])

    content = collect()
    edges = edges_of(content)
    inbound = collections.Counter(dst for _, dst in edges)
    srcs = collections.defaultdict(set)
    for src, dst in edges:
        srcs[dst].add(src)

    penseurs = [f for f in content if categorie(f) in ("penseur", "auteur")]
    oeuvres = [f for f in content if categorie(f) == "oeuvre"]
    concepts = [f for f in content if categorie(f) == "concept"]

    def lie_oeuvre(f):
        return any(s.startswith("D_Oeuvres/") for s in srcs[f])

    p_avec_oeuvre = [f for f in penseurs if lie_oeuvre(f)]
    p_sans_oeuvre = [f for f in penseurs if not lie_oeuvre(f)]
    c_avec_oeuvre = [f for f in concepts if lie_oeuvre(f)]
    c_sans_oeuvre = [f for f in concepts if not lie_oeuvre(f)]

    pages_periode = [f for f in content if categorie(f) == "periode"]
    invisibles = [f for f in penseurs
                  if not any(s in pages_periode for s in srcs[f])]

    faibles = collections.defaultdict(list)
    orphelins = collections.defaultdict(list)
    for f in content:
        c = categorie(f)
        if c == "periode":
            continue
        if inbound[f] == 0:
            orphelins[c].append(f)
        elif inbound[f] <= 2:
            faibles[c].append((f, inbound[f]))

    densite = collections.Counter(f.split("/")[0] for f in content)
    sous_periodes = collections.Counter()
    for f in content:
        parts = f.split("/")
        if parts[0][0].isdigit() and len(parts) > 2:
            sous_periodes["/".join(parts[:2])] += 1

    rapport = {
        "fichiers": len(content),
        "liens": len(edges),
        "penseurs": len(penseurs),
        "oeuvres": len(oeuvres),
        "concepts": len(concepts),
        "couverture": {
            "penseurs_avec_oeuvre": len(p_avec_oeuvre),
            "penseurs_sans_oeuvre": len(p_sans_oeuvre),
            "concepts_avec_oeuvre": len(c_avec_oeuvre),
            "concepts_sans_oeuvre": len(c_sans_oeuvre),
            "penseurs_invisibles": len(invisibles),
            "orphelins": sum(len(v) for v in orphelins.values()),
        },
        "sans_oeuvre": {
            "penseurs": sorted(p_sans_oeuvre),
            "concepts": sorted(c_sans_oeuvre),
        },
        "invisibles": sorted(invisibles),
        "faibles": {k: sorted(v) for k, v in faibles.items()},
        "orphelins": {k: sorted(v) for k, v in orphelins.items()},
        "densite": dict(sorted(densite.items())),
        "sous_periodes": dict(sorted(sous_periodes.items())),
    }

    if as_json:
        print(json.dumps(rapport, ensure_ascii=False, indent=2))
    else:
        c = rapport["couverture"]
        print("═" * 66)
        print("COUVERTURE STRUCTURELLE — coffre Philo")
        print("═" * 66)
        print(f"Fichiers analysés : {rapport['fichiers']}   ·   liens : {rapport['liens']}")
        print(f"Penseurs {rapport['penseurs']}   ·   œuvres {rapport['oeuvres']}"
              f"   ·   concepts {rapport['concepts']}")
        print()
        print(f"1. Couverture œuvre ↔ penseur : {c['penseurs_avec_oeuvre']}/{rapport['penseurs']}"
              f"  ({100 * c['penseurs_avec_oeuvre'] // max(1, rapport['penseurs'])} %)"
              f"   sans œuvre : {c['penseurs_sans_oeuvre']}")
        print(f"2. Couverture concept ↔ œuvre : {c['concepts_avec_oeuvre']}/{rapport['concepts']}"
              f"  ({100 * c['concepts_avec_oeuvre'] // max(1, rapport['concepts'])} %)"
              f"   sans œuvre : {c['concepts_sans_oeuvre']}")
        print(f"3. Penseurs invisibles (index) : {c['penseurs_invisibles']}")
        for f in rapport["invisibles"][:top]:
            print(f"     - {f}")
        print(f"4. Forces faibles (≤ 2 liens entrants) : "
              f"{sum(len(v) for v in rapport['faibles'].values())}")
        for cat, lst in sorted(rapport["faibles"].items()):
            print(f"   {cat} : {len(lst)}")
            for f, n in lst[:top]:
                print(f"     - {f} ({n})")
        print(f"5. Orphelins (0 lien entrant) : {c['orphelins']}")
        for cat, lst in sorted(rapport["orphelins"].items()):
            for f in lst[:top]:
                print(f"     - {f}")
        print("6. Densité par racine :")
        for k, v in rapport["densite"].items():
            print(f"     {k:28} {v:3}")
        print("   Sous-périodes :")
        for k, v in rapport["sous_periodes"].items():
            print(f"     {k:28} {v:3}")

    if strict:
        c = rapport["couverture"]
        depassements = [
            (k, c[k], BUDGET[k]) for k in BUDGET if c[k] > BUDGET[k]
        ]
        if depassements:
            print("\nBUDGET DÉPASSÉ :")
            for k, v, b in depassements:
                print(f"  {k} : {v} > {b}")
            return 1
        print("\nBUDGET RESPECTÉ ✓")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
