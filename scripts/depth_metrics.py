#!/usr/bin/env python3
"""depth_metrics.py — couverture de profondeur.

Usage : python3 scripts/depth_metrics.py [--top N] [--zone ...] [--all]
Sortie : fiches sous leur seuil, triées par citations décroissantes.

Seuils (PLAN.md §9.1) :
  - thinker : cible 80 si cité >= 8, sinon 50
  - work    : cible 70 si cité >= 3, sinon 55
  - concept : cible 45 si cité >= 8, sinon 30

Exit 0 si aucun sous seuil, 1 sinon.
"""
import argparse
import glob
import os
import re
from collections import Counter

ROOT = os.getcwd()
LINK_RE = re.compile(r"\[\[([^\]|]+)(?:\\?\|[^\]]*)?\]\]")


def collect(folder):
    files = []
    for root, _, names in os.walk(os.path.join(ROOT, folder)):
        for name in names:
            if name.endswith("_TEMPLATE.md") or name == "README.md":
                continue
            if name.endswith(".md"):
                files.append(os.path.relpath(os.path.join(root, name), ROOT))
    return sorted(files)


# Documentation racine : catalogues et listes de contrôle. Leurs liens vers le
# coffre ne comptent PAS comme des citations de fond (un index ne rend pas une
# fiche plus profonde).
DOCS_ROOT = ("PLAN.md", "TODO.md", "GOAL.md", "README.md", "VERIFICATION_TODO.md",
             "INDEX.md", "AGENTS.md", "CONTRIBUTING.md", "VERIFICATION.md",
             "NOW.md", "JOURNAL.md")


def inbound_counts():
    cnt = Counter()
    for root, dirs, names in os.walk(ROOT):
        # Les copies de travail (`.worktrees/`) et les dossiers techniques ne
        # sont pas des citations de fond : ils dupliquent le coffre.
        dirs[:] = [d for d in dirs if not d.startswith(".")]
        for name in names:
            if not name.endswith(".md"):
                continue
            path = os.path.join(root, name)
            if name.endswith("_TEMPLATE.md"):
                continue
            if root == ROOT and name in DOCS_ROOT:
                continue
            try:
                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()
            except OSError:
                continue
            for match in LINK_RE.finditer(text):
                target = match.group(1).strip().replace("\\", "")
                if target.endswith(".md"):
                    target = target[:-3]
                if target.startswith("http"):
                    continue
                cnt[target] += 1
    return cnt


def wc(path):
    with open(os.path.join(ROOT, path), "r", encoding="utf-8") as f:
        return sum(1 for _ in f)


def analyze():
    counts = inbound_counts()
    kinds = [
        ("thinker", "C_Philosophes"),
        ("work", "D_Oeuvres"),
        ("concept", "E_Concepts"),
    ]
    rows = []
    for kind, folder in kinds:
        for path in collect(folder):
            lines = wc(path)
            key = path[:-3] if path.endswith(".md") else path
            cited = counts.get(key, 0)
            if kind == "thinker":
                target = 80 if cited >= 8 else 50
            elif kind == "work":
                target = 70 if cited >= 3 else 55
            else:
                target = 45 if cited >= 8 else 30
            if lines < target:
                rows.append({
                    "kind": kind,
                    "path": path,
                    "lines": lines,
                    "target": target,
                    "cited": cited,
                    "gap": target - lines,
                })
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--top", type=int, default=20)
    parser.add_argument("--zone", choices=("thinker", "work", "concept", "all"), default="all")
    parser.add_argument("--all", action="store_true")
    args = parser.parse_args()

    rows = analyze()
    by_kind = {"thinker": [], "work": [], "concept": []}
    for row in rows:
        by_kind[row["kind"]].append(row)

    selected_kinds = [args.zone] if args.zone != "all" else ["thinker", "work", "concept"]
    total = 0
    for kind in selected_kinds:
        items = sorted(by_kind[kind], key=lambda r: (-r["cited"], -r["lines"], r["path"]))
        shown = items if args.all else items[:args.top]
        print(f"\n== {kind.upper()} ({len(items)} sous seuil) ==")
        if not shown:
            print("   (rien sous seuil)")
            continue
        for row in shown:
            print(f"  {row['lines']:3}->{row['target']:3}  cité {row['cited']:3}  "
                f"{row['gap']:2}l  {row['path']}")
            total += 1
    print(f"\nTOTAL sous seuil: {len(rows)} (affichés: {total})")
    return 1 if rows else 0


if __name__ == "__main__":
    raise SystemExit(main())
