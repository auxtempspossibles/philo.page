#!/usr/bin/env python3
"""coverage_authors.py — couverture œuvre ↔ penseur **au sens strict**.

`coverage_report.py` compte un penseur « couvert » dès qu'**une fiche d'œuvre le lie** — or une
fiche lie aussi les penseurs qu'elle **mentionne** (la réciproque est exigée par
`verify_links --bidirectional`). Ce script sépare les deux : il compte un penseur couvert
seulement si une fiche d'œuvre le **déclare auteur**.

Un penseur est « déclaré auteur » d'une fiche si :
  * la fiche porte une ligne `Auteur(s)` (wiki ou markdown) qui le nomme — le cas échéant parmi
    plusieurs co-auteurs (Encyclopédie, Capital…) ;
  * à défaut, l'en-tête `La fiche de l'auteur vit dans …` désigne sa fiche (deux fiches seulement).

Usage :
  python3 scripts/coverage_authors.py [--json] [--full]
    --json   sortie machine (pour diff deux états)
    --full   lister tous les penseurs couverts, pas seulement les faux positifs

Code de sortie : toujours 0 (instrument de mesure, pas garde-fou).
"""
import argparse
import json
import os
import re
from collections import defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WIKI = re.compile(r"\[\[(.*?)\]\]")
MD = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")

# Documentation racine et archives : leurs liens ne sont pas des liens de fond.
DOCS = {"PLAN.md", "TODO.md", "GOAL.md", "README.md", "VERIFICATION.md", "VERIFICATION_TODO.md",
        "INDEX.md", "NOW.md", "JOURNAL.md", "AGENTS.md", "PUBLICATION.md", "A5_PLAN.md", "A6_PLAN.md"}
SKIP_DIRS = (".git", "notes", "wiki", "scripts", ".worktrees", "node_modules", "PLAN", "copilot",
             "strategie", ".obsidian", "site")


def collect():
    out = {}
    for dp, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for n in names:
            if not n.endswith(".md") or n == "_TEMPLATE.md":
                continue
            rel = os.path.relpath(os.path.join(dp, n), ROOT)
            if rel in DOCS or rel.startswith("PLAN" + os.sep):
                continue
            out[rel[:-3].replace(os.sep, "/")] = open(os.path.join(dp, n), encoding="utf-8").read()
    return out


def targets(text):
    out = [m.group(1).split("|")[0].strip().rstrip("\\").strip() for m in WIKI.finditer(text)]
    out += [m.group(2).strip() for m in MD.finditer(text)]
    return [t for t in out if t and not t.startswith(("http", "#", "file:"))]


def is_thinker(rel):
    if rel.startswith(("C_Philosophes/", "F_Auteurs_Contemporains/")):
        return True
    return rel.startswith("A_Grege_Traditions/") and rel.count("/") == 2 and not rel.endswith("/periode")


def resolve(path, here, content):
    for cand in (path, os.path.normpath(os.path.join(here, path))):
        if cand.endswith(".md"):
            cand = cand[:-3]
        if cand in content:
            return cand
    return None


def analyze():
    """Calcule les deux couvertures et les ensembles nécessaires aux autres scripts."""
    content = collect()
    here_of = {key: os.path.dirname(key) for key in content}
    pens = {fiche for fiche in content if is_thinker(fiche)}

    linked, declared = set(), set()
    by_card = defaultdict(set)
    for card, text in content.items():
        if not card.startswith("D_Oeuvres/"):
            continue
        here = here_of[card]
        for t in targets(text):
            r = resolve(t, here, content)
            if r and is_thinker(r):
                linked.add(r)
                by_card[card].add(r)
        # 1) le **champ** « Auteur(s) : » (début de ligne, après citation/puce/gras optionnels)
        field = re.compile(r"^\s*>?\s*-?\s*\**\s*Auteurs?\s*\**\s*[:·→\-]\s*(.*)$")
        hit = False
        for line in text.split("\n"):
            m = field.match(line)
            if not m:
                continue
            hit = True
            for t in targets(m.group(1)):
                r = resolve(t, here, content)
                if r and is_thinker(r):
                    declared.add(r)
            break
        # 2) à défaut, l'en-tête « La fiche de l'auteur vit dans … » nomme l'auteur de l'œuvre
        if not hit:
            m = re.search(r"fiche de l['’]auteur vit dans[^\n]*", text)
            if m:
                for t in targets(m.group(0)):
                    r = resolve(t, here, content)
                    if r and is_thinker(r):
                        declared.add(r)

    return {
        "content": content,
        "pens": pens,
        "linked": linked,
        "declared": declared,
        "by_card": by_card,
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    ap.add_argument("--full", action="store_true")
    a = ap.parse_args()

    result = analyze()
    content = result["content"]
    pens = result["pens"]
    linked = result["linked"]
    declared = result["declared"]
    by_card = result["by_card"]
    false_pos = sorted(linked - declared)
    total, strict = len(pens), len(declared)
    data = {
        "penseurs": total,
        "couverture_porte": len(linked),
        "couverture_stricte": strict,
        "comptes_a_tort": [f.split("/", 1)[1] for f in false_pos],
    }
    if a.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
        return
    print("=" * 66)
    print("COUVERTURE ŒUVRE ↔ PENSEUR — deux compteurs")
    print("=" * 66)
    print(f"  Penseurs du coffre ................ {total}")
    # même convention que coverage_report.py : division ENTIÈRE (57 %, pas 58 %) — deux instruments
    # qui divergent d'un point sur la même mesure sont exactement le défaut que ce script traque.
    print(f"  Porté par coverage_report.py ...... {len(linked)} "
          f"({100 * len(linked) // max(1, total)} %)  « lié par ≥ 1 fiche d'œuvre »")
    print(f"  Au sens strict (déclaré auteur) ... {strict} "
          f"({100 * strict // max(1, total)} %)  « auteur d'une fiche d'œuvre »")
    print(f"  Écart — comptés sur simple mention  {len(false_pos)}")
    for f in false_pos:
        cards = sorted(c.split("/")[1] for c, s in by_card.items() if f in s)
        print(f"     - {f.split('/', 1)[1]:<26} ← {', '.join(cards)}")
    if a.full:
        print("\n  Déclarés auteurs :")
        for f in sorted(declared):
            print("     *", f.split("/", 1)[1])


if __name__ == "__main__":
    main()
