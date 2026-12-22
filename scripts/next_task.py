#!/usr/bin/env python3
"""next_task.py — file de tâches agrégée pour choisir la prochaine fiche à traiter.

Croise les signaux déjà produits par le coffre :
  - centralité et taille (`scripts/rank_philosophes.py`) ;
  - œuvre déclarée ou simple mention (`scripts/coverage_authors.py`) ;
  - erreurs de la porte stricte (`scripts/pr_check.py`) ;
  - dette connue (`scripts/baseline_fiches.txt`) ;
  - issues GitHub ouvertes `agent-ready` (si `gh` est disponible).

La file porte sur les fiches de `C_Philosophes/` (périmètre de rank_philosophes.py) et
ne modifie rien. Tri par défaut : issue ouverte, puis fiche sans œuvre déclarée, puis
centralité décroissante, longueur croissante, erreurs décroissantes.

Usage :
  python3 scripts/next_task.py                    # 10 premières cibles
  python3 scripts/next_task.py --top 20
  python3 scripts/next_task.py --max-lines 100    # fiches courtes seulement
  python3 scripts/next_task.py --all --no-github
  python3 scripts/next_task.py --json

Code de sortie : 0 (instrument de lecture).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

import coverage_authors  # noqa: E402
import pr_check  # noqa: E402
import rank_philosophes  # noqa: E402

GITHUB_REPO = "auxtempspossibles/philo.page"


def _open_issues():
    if not shutil.which("gh"):
        return {}, "gh absent"
    try:
        proc = subprocess.run(
            ["gh", "issue", "list", "--repo", GITHUB_REPO, "--label", "agent-ready",
             "--state", "open", "--limit", "200", "--json", "number,title,url"],
            cwd=ROOT, capture_output=True, text=True, timeout=8,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return {}, f"gh indisponible ({exc})"
    if proc.returncode != 0:
        first = (proc.stderr or proc.stdout).strip().splitlines()
        return {}, "gh en erreur" + (f" : {first[0][:100]}" if first else "")
    try:
        issues = json.loads(proc.stdout or "[]")
    except json.JSONDecodeError:
        return {}, "réponse gh illisible"
    by_path = {}
    for issue in issues:
        title = issue.get("title", "")
        for m in re.finditer(r"\(([^()]+\.md)\)", title):
            by_path.setdefault(m.group(1).strip(), []).append(issue)
    return by_path, None


def compute_candidates(no_github=False, max_lines=None):
    rows, _ = rank_philosophes.compute_rows()
    if max_lines is not None:
        rows = [row for row in rows if row[1] <= max_lines]

    coverage = coverage_authors.analyze()
    declared = coverage["declared"]
    linked = coverage["linked"]
    collated = pr_check.load_collation_manifest()
    baseline = pr_check.load_baseline() or set()
    if no_github:
        issue_map, issue_error = {}, None
    else:
        issue_map, issue_error = _open_issues()

    candidates = []
    for cited, lines, name in rows:
        rel = f"C_Philosophes/{name}.md"
        key = rel[:-3]
        errors, _ = pr_check.check_fiche_full(
            rel, check_urls=False, collated_fiches=collated, url_cache={},
        )
        candidates.append({
            "rel": rel,
            "name": name,
            "cited": cited,
            "lines": lines,
            "errors": len(errors),
            "has_work": key in declared,
            "mentioned_only": key in linked and key not in declared,
            "baseline": rel in baseline,
            "issues": issue_map.get(rel, []),
        })

    candidates.sort(key=lambda r: (
        0 if r["issues"] else 1,
        0 if not r["has_work"] else 1,
        -r["cited"],
        r["lines"],
        -r["errors"],
        r["name"],
    ))
    return candidates, issue_error


def _reasons(candidate):
    reasons = []
    if candidate["issues"]:
        reasons.append("issue ouverte")
    if not candidate["has_work"]:
        reasons.append("cité par mention seulement" if candidate["mentioned_only"]
                       else "sans œuvre déclarée")
    if candidate["baseline"]:
        reasons.append("dette baseline")
    if candidate["errors"]:
        reasons.append(f"{candidate['errors']} erreur(s) pr_check")
    return reasons or ["conforme"]


def main(argv=None):
    ap = argparse.ArgumentParser(description="File de tâches agrégée pour les fiches penseurs.")
    ap.add_argument("--top", type=int, default=10, help="Nombre de cibles affichées (défaut : 10)")
    ap.add_argument("--all", action="store_true", help="Afficher toutes les cibles")
    ap.add_argument("--max-lines", type=int, default=None, help="Limiter aux fiches de N lignes ou moins")
    ap.add_argument("--no-github", action="store_true", help="Ne pas interroger les issues GitHub")
    ap.add_argument("--json", action="store_true", help="Sortie machine")
    args = ap.parse_args(argv)

    candidates, issue_error = compute_candidates(
        no_github=args.no_github, max_lines=args.max_lines,
    )
    shown = candidates if args.all else candidates[:max(0, args.top)]
    with_issue = sum(1 for c in candidates if c["issues"])

    if args.json:
        print(json.dumps({
            "total": len(candidates),
            "avec_issue": with_issue,
            "issue_error": issue_error,
            "candidates": shown,
        }, ensure_ascii=False, indent=2))
        return 0

    print("═" * 78)
    print("FILE DE TÂCHES — prochaines fiches penseurs à traiter")
    print("═" * 78)
    print(f"Candidates : {len(candidates)}  ·  avec issue agent-ready ouverte : {with_issue}")
    if issue_error:
        print(f"Note : issues GitHub non chargées ({issue_error}).")
    print()
    print(f"{'#':>3} {'issue':>7} {'renvois':>7} {'lignes':>6} {'err.':>4} {'œuvre':<7} fiche")
    for index, candidate in enumerate(shown, 1):
        issue = ",".join(f"#{item['number']}" for item in candidate["issues"]) or "-"
        if candidate["has_work"]:
            work = "oui"
        elif candidate["mentioned_only"]:
            work = "mention"
        else:
            work = "non"
        print(
            f"{index:>3} {issue:>7} {candidate['cited']:>7} {candidate['lines']:>6} "
            f"{candidate['errors']:>4} {work:<7} {candidate['rel']}"
        )
        print("    ↳ " + " · ".join(_reasons(candidate)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
