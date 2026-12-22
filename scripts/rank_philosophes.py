#!/usr/bin/env python3
"""File d'attente du protocole « un philosophe à la fois » (cf. PLAN.md).

Classe les fiches de `C_Philosophes/` par **centralité réelle** dans le vault :
nombre de fiches distinctes qui citent le penseur par un lien `[[...]]`.
Croisé avec la taille de la fiche (lignes), cela donne les fiches les plus
centrales et les plus sous-dimensionnées — donc l'ordre de creusement.

La résolution des cibles est identique à celle de `verify_links.py` (lien
wiki-racine `[[C_Philosophes/X|X]]` OU chemin relatif), pour que le comptage
corresponde exactement au graphe que le vérificateur contrôle.

Usage :
  python3 scripts/rank_philosophes.py                 # 25 premières fiches
  python3 scripts/rank_philosophes.py --top 40
  python3 scripts/rank_philosophes.py --max-lines 90  # candidats prioritaire
  python3 scripts/rank_philosophes.py --all
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOTS = ["01_Antiquite", "02_Moyen_Age", "03_Renaissance", "04_Modernite",
         "05_XIXe_Siecle", "06_Xxe_Siecle", "07_Contemporain",
         "A_Grege_Traditions", "B_Disciplines", "C_Philosophes",
         "D_Oeuvres", "E_Concepts", "F_Auteurs_Contemporains"]
SKIP_DIRS = {".git", "node_modules", "__pycache__", "site"}
PHILO_DIR = "C_Philosophes"
LINK_RE = re.compile(r"\[\[(.*?)\]\]")


def fiches():
    """Noms des fiches penseurs, sans le dossier ni l'extension."""
    return sorted(os.path.splitext(f)[0] for f in os.listdir(os.path.join(ROOT, PHILO_DIR))
                  if f.endswith(".md") and not f.startswith("_"))


def md_files():
    for base in ROOTS:
        for r, dirs, files in os.walk(os.path.join(ROOT, base)):
            dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
            for f in sorted(files):
                if f.endswith(".md") and f != "_TEMPLATE.md":
                    yield os.path.join(r, f)


def resolves(path, from_dir):
    """Résout une cible de lien comme verify_links.py. Renvoie le chemin réel ou None."""
    candidates = []
    if not path.startswith((".", "/")):
        candidates.append(os.path.join(ROOT, path))
    candidates.append(os.path.normpath(os.path.join(from_dir, path)))
    for c in candidates:
        if os.path.isfile(c):
            return os.path.relpath(c, ROOT)
        if os.path.isfile(c + ".md"):
            return os.path.relpath(c + ".md", ROOT)
    return None


def targets(text):
    for m in LINK_RE.finditer(text):
        path = m.group(1).split("|")[0].strip().rstrip("\\").strip()
        if path and not path.startswith(("http://", "https://")):
            yield path


def lines_of(name):
    with open(os.path.join(ROOT, PHILO_DIR, name + ".md"), encoding="utf-8") as fh:
        return sum(1 for _ in fh)


def compute_rows():
    """Renvoie (lignes triées, noms connus) — utilisé par main() et next_task.py."""
    known = set(fiches())
    inbound = {n: set() for n in known}

    for f in md_files():
        src = os.path.relpath(f, ROOT)
        src_name = os.path.splitext(os.path.basename(f))[0]
        if src.startswith(PHILO_DIR + os.sep):
            # une fiche penseur ne se compte pas elle-même
            self_name = src_name
        else:
            self_name = None
        with open(f, encoding="utf-8") as fh:
            text = fh.read()
        for path in set(targets(text)):
            rel = resolves(path, os.path.dirname(f))
            if not rel or not rel.startswith(PHILO_DIR + os.sep):
                continue
            name = os.path.splitext(os.path.basename(rel))[0]
            if name in known and name != self_name:
                inbound[name].add(src)

    rows = [(len(inbound[n]), lines_of(n), n) for n in known]
    rows.sort(key=lambda r: (-r[0], r[1], r[2]))
    return rows, known


def main(args):
    top = None if "--all" in args else 25
    max_lines = None
    for i, a in enumerate(args):
        if a == "--top" and i + 1 < len(args):
            top = int(args[i + 1])
        if a == "--max-lines" and i + 1 < len(args):
            max_lines = int(args[i + 1])

    rows, known = compute_rows()
    if max_lines is not None:
        rows = [r for r in rows if r[1] <= max_lines]
    if top is not None:
        rows = rows[:top]

    print(f"{'renvois':>7} {'lignes':>6}  fiche")
    for cites, ln, name in rows:
        print(f"{cites:>7} {ln:>6}  {name}")
    print(f"\n{len(known)} fiches penseurs analysées ; "
          f"tri = centralité décroissante, puis fiche la plus courte.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
