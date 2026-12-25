#!/usr/bin/env python3
"""context_pack.py — dossier de contexte ciblé pour travailler UNE fiche du coffre.

Lecture seule. Rassemble en une sortie compacte :
  - la fiche cible (ou son chemin seul avec --no-content) ;
  - le gabarit de son type ;
  - ses liens sortants et entrants (graphe vérifié par verify_links.py) ;
  - ses entrées `.collation/SOURCES.json` (et présence des fichiers versionnés) ;
  - les métriques de profondeur et de couverture œuvre ↔ penseur ;
  - les erreurs de la porte stricte `pr_check.py` ;
  - l'issue GitHub `agent-ready` correspondante, si `gh` est disponible ;
  - les commandes de validation à lancer.

Usage :
  python3 scripts/context_pack.py C_Philosophes/Thomas_Hobbes.md
  python3 scripts/context_pack.py Thomas_Hobbes --no-github
  python3 scripts/context_pack.py C_Philosophes/Thomas_Hobbes.md --no-content --no-template

Code de sortie : 0 si la fiche est trouvée, 2 sinon.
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
import depth_metrics  # noqa: E402
import duplicate_check  # noqa: E402
import pr_check  # noqa: E402
import verify_links  # noqa: E402

GITHUB_REPO = "auxtempspossibles/philo.page"
TEMPLATES = {
    "thinker": "C_Philosophes/_TEMPLATE.md",
    "work": "D_Oeuvres/_TEMPLATE.md",
    "concept": "E_Concepts/_TEMPLATE.md",
    "discipline": "B_Disciplines/_TEMPLATE.md",
    "tradition": "A_Grege_Traditions/_TEMPLATE.md",
}
TYPE_LABELS = {
    "thinker": "Penseur",
    "work": "Œuvre",
    "concept": "Concept",
    "discipline": "Discipline",
    "tradition": "Tradition",
}


def _vault_md_files():
    for base in verify_links.ROOTS:
        basep = os.path.join(ROOT, base)
        if not os.path.isdir(basep):
            continue
        for dp, dirs, names in os.walk(basep):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for name in names:
                if name.endswith(".md"):
                    yield os.path.relpath(os.path.join(dp, name), ROOT).replace(os.sep, "/")


def _inside_root(path):
    abs_path = os.path.abspath(path)
    rel = os.path.relpath(abs_path, ROOT)
    if rel == os.pardir or rel.startswith(os.pardir + os.sep):
        return None
    if not os.path.isfile(abs_path):
        return None
    return rel.replace(os.sep, "/")


def resolve_target(raw):
    """Résout un chemin relatif, absolu ou un nom de fiche seul, avec un message clair."""
    raw = raw.strip()
    if not raw:
        return None, "cible vide"

    candidates = []
    if os.path.isabs(raw):
        candidates.append(raw)
    else:
        candidates.append(os.path.join(ROOT, raw))
        candidates.append(os.path.abspath(raw))
        if not raw.endswith(".md"):
            candidates.append(os.path.join(ROOT, raw + ".md"))
    for cand in candidates:
        rel = _inside_root(cand)
        if rel:
            return rel, None

    if "/" not in raw and "\\" not in raw:
        stem = raw[:-3] if raw.endswith(".md") else raw
        matches = []
        for rel in _vault_md_files():
            basename = rel.rsplit("/", 1)[-1]
            if basename in (raw, stem + ".md") or basename[:-3] == stem:
                matches.append(rel)
        if len(matches) == 1:
            return matches[0], None
        if len(matches) > 1:
            exemples = ", ".join(matches[:8])
            return None, f"nom ambigu ({len(matches)} fiches) : {exemples}"
    return None, f"fiche introuvable : {raw}"


def _last_commit(rel):
    try:
        proc = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", rel],
            cwd=ROOT, capture_output=True, text=True, timeout=4,
        )
    except (OSError, subprocess.TimeoutExpired):
        return None
    if proc.returncode != 0:
        return None
    value = proc.stdout.strip()
    return value or None


def _github_issues(rel):
    """Issues agent-ready ouvertes dont le titre porte le chemin exact de la fiche."""
    if not shutil.which("gh"):
        return [], "gh absent"
    try:
        proc = subprocess.run(
            ["gh", "issue", "list", "--repo", GITHUB_REPO, "--label", "agent-ready",
             "--state", "open", "--limit", "200", "--json", "number,title,url"],
            cwd=ROOT, capture_output=True, text=True, timeout=8,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        return [], f"gh indisponible ({exc})"
    if proc.returncode != 0:
        first = (proc.stderr or proc.stdout).strip().splitlines()
        return [], "gh en erreur" + (f" : {first[0][:100]}" if first else "")
    try:
        issues = json.loads(proc.stdout or "[]")
    except json.JSONDecodeError:
        return [], "réponse gh illisible"
    matches = []
    for issue in issues:
        title = issue.get("title", "")
        for m in re.finditer(r"\(([^()]+\.md)\)", title):
            if m.group(1).strip() == rel:
                matches.append(issue)
                break
    return matches, None


def _graph(rel):
    files = verify_links.collect_md(verify_links.ROOTS)
    edges, _, _, _ = verify_links.build_graph(files)
    outgoing, incoming = set(), set()
    for src, dst in edges:
        src = src.replace(os.sep, "/")
        dst = dst.replace(os.sep, "/")
        if src == rel:
            outgoing.add(dst)
        if dst == rel:
            incoming.add(src)
    return sorted(outgoing), sorted(incoming)


def _collation_entries(rel):
    manifest_path = os.path.join(ROOT, ".collation", "SOURCES.json")
    try:
        with open(manifest_path, encoding="utf-8") as fh:
            manifest = json.load(fh)
    except (OSError, json.JSONDecodeError):
        return []
    paths = manifest.get("fiches", {}).get(rel, [])
    editions = manifest.get("editions", {})
    return [
        {
            "path": path,
            "exists": os.path.isfile(os.path.join(ROOT, path)),
            "edition": editions.get(path, ""),
        }
        for path in paths
    ]


def _depth_row(rel):
    depth_metrics.ROOT = ROOT
    for row in depth_metrics.analyze():
        if row["path"].replace(os.sep, "/") == rel:
            return row
    return None


def _coverage_info(rel):
    info = coverage_authors.analyze()
    key = rel[:-3] if rel.endswith(".md") else rel
    if key not in info["pens"]:
        return None
    cards = sorted({
        card.split("/", 1)[1]
        for card, thinkers in info["by_card"].items()
        if key in thinkers
    })
    return {
        "declared": key in info["declared"],
        "linked": key in info["linked"],
        "cards": cards,
    }


def _format_list(items, max_links):
    if not items:
        return "  (aucun)"
    if max_links > 0 and len(items) > max_links:
        shown, hidden = items[:max_links], len(items) - max_links
    else:
        shown, hidden = items, 0
    lines = [f"  - {item}" for item in shown]
    if hidden:
        lines.append(f"  … et {hidden} autre(s)")
    return "\n".join(lines)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Dossier de contexte ciblé pour une fiche du coffre Philo.")
    ap.add_argument("target", help="Chemin (relatif ou absolu) ou nom de fiche")
    ap.add_argument("--no-content", action="store_true", help="Ne pas afficher le texte de la fiche")
    ap.add_argument("--no-template", action="store_true", help="Ne pas afficher le gabarit")
    ap.add_argument("--no-github", action="store_true", help="Ne pas interroger GitHub via gh")
    ap.add_argument("--max-links", type=int, default=25,
                    help="Liens entrants/sortants affichés au maximum (0 = tous ; défaut : 25)")
    args = ap.parse_args(argv)

    rel, error = resolve_target(args.target)
    if error:
        print(f"✗ {error}", file=sys.stderr)
        return 2

    full = os.path.join(ROOT, rel)
    text = open(full, encoding="utf-8").read()
    kind = pr_check.classify_fiche(rel)
    kind_label = TYPE_LABELS.get(kind, "non classée (gabarit, hub ou doc)")
    template = TEMPLATES.get(kind)
    lines = len(text.splitlines())
    words = len(re.findall(r"\S+", text))

    print(f"# Contexte — {rel}\n")
    print(f"Type           : {kind_label}")
    print(f"Lignes / mots  : {lines} / {words}")
    print(f"Dernier commit : {_last_commit(rel) or 'inconnu'}")
    print(f"Gabarit        : {template or 'aucun'}")
    doublons = duplicate_check.same_type_duplicates(rel)
    if doublons:
        print(f"⚠️  Doublon     : titre partagé avec {', '.join(doublons)} — fusionner avant de travailler")
    else:
        print("Doublon        : aucun")

    if args.no_github:
        print("Issue GitHub   : recherche désactivée (--no-github)")
    else:
        issues, gh_error = _github_issues(rel)
        if gh_error:
            print(f"Issue GitHub   : {gh_error}")
        elif issues:
            details = " ; ".join(
                f"#{i['number']} — {i['title']} ({i['url']})" for i in issues
            )
            print(f"Issue GitHub   : {details}")
        else:
            print("Issue GitHub   : aucune issue ouverte agent-ready correspondante")
    print()

    if not args.no_content:
        print("## Fiche\n")
        print(text.rstrip())
        print()

    if template and not args.no_template:
        template_path = os.path.join(ROOT, template)
        if os.path.isfile(template_path):
            print(f"## Gabarit — {template}\n")
            print(open(template_path, encoding="utf-8").read().rstrip())
            print()

    outgoing, incoming = _graph(rel)
    print("## Graphe\n")
    print(f"Sortants ({len(outgoing)}) :")
    print(_format_list(outgoing, args.max_links))
    print(f"Entrants ({len(incoming)}) :")
    print(_format_list(incoming, args.max_links))
    print()

    entries = _collation_entries(rel)
    print("## Collation\n")
    if not entries:
        print("Aucune entrée dans `.collation/SOURCES.json`.")
    else:
        for entry in entries:
            status = "présent" if entry["exists"] else "ABSENT"
            suffix = f" — {entry['edition']}" if entry["edition"] else ""
            print(f"- `{entry['path']}` [{status}]{suffix}")
    print()

    print("## Métriques\n")
    depth_row = _depth_row(rel)
    if depth_row:
        print(
            f"Profondeur : {depth_row['lines']} l. / seuil {depth_row['target']} "
            f"(cité {depth_row['cited']}, manque {depth_row['gap']})"
        )
    elif rel.startswith(("C_Philosophes/", "D_Oeuvres/", "E_Concepts/")):
        print("Profondeur : au-dessus du seuil (dossier couvert par depth_metrics.py)")
    else:
        print("Profondeur : dossier non couvert par depth_metrics.py")
    coverage = _coverage_info(rel)
    if coverage is None:
        print("Couverture œuvre ↔ penseur : non applicable (fiche non penseur)")
    elif coverage["declared"]:
        print("Couverture œuvre ↔ penseur : déclaré auteur d'au moins une fiche d'œuvre")
    elif coverage["linked"]:
        cards = ", ".join(coverage["cards"])
        print(f"Couverture œuvre ↔ penseur : lié par simple mention (non déclaré auteur) — {cards}")
    else:
        print("Couverture œuvre ↔ penseur : aucune œuvre liée")
    print()

    print("## Porte stricte (pr_check)\n")
    if not kind:
        print("Non applicable (fiche non classée : gabarit, hub ou doc).")
    else:
        errors, warnings = pr_check.check_fiche_full(
            rel, check_urls=False, collated_fiches=pr_check.load_collation_manifest(),
            url_cache={},
        )
        if errors:
            print(f"{len(errors)} erreur(s) :")
            for target, lineno, message in errors:
                loc = f"{target}:{lineno}" if lineno else target
                print(f"  - {loc} — {message}")
        else:
            print("OK — aucune erreur.")
        if warnings:
            print(f"{len(warnings)} avertissement(s) :")
            for target, lineno, message in warnings:
                loc = f"{target}:{lineno}" if lineno else target
                print(f"  - {loc} — {message}")
    print()

    print("## Commandes utiles\n")
    print(f"python3 scripts/source_check.py {rel}")
    print(f"python3 scripts/pr_check.py {rel} --check-urls")
    print(f"python3 scripts/suggest_links.py {rel} --diff")
    print("python3 scripts/quality_gate.py --changed --check-urls")
    return 0


if __name__ == "__main__":
    sys.exit(main())
