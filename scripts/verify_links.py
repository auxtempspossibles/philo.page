#!/usr/bin/env python3
"""
Vérificateur de liens pour la base Philo.

Gère les DEUX conventions de liens utilisées dans le dépôt :
  1) wiki-racine   : [[C_Philosophes/Platon|Platon]]   -> résolu depuis la racine du dépôt
  2) chemin relatif : [[../../E_Concepts/X/X|X]]       -> résolu depuis le fichier source

Contrôles :
  - liens cassés ([...] dont la cible n'existe pas)
  - fuites `wiki/` (hors arborescence)
  - bidirectionnalité des HUBS (option --bidirectional) :
    tout lien vers un hub (C_Philosophes, B_Disciplines, E_Concepts, D_Oeuvres, 0X_/periode)
    doit avoir sa réciproque. L'asymétrie entre penseurs n'est PAS signalée (règle du projet).

Usage:
  python3 scripts/verify_links.py [--bidirectional] [chemins ou dossiers...]
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOTS = ["01_Antiquite","02_Moyen_Age","03_Renaissance","04_Modernite","05_XIXe_Siecle",
         "06_Xxe_Siecle","07_Contemporain","A_Grege_Traditions","B_Disciplines",
         "C_Philosophes","D_Oeuvres","E_Concepts","F_Auteurs_Contemporains"]

# Dossiers considérés comme des HUBS : leurs liens doivent être réciproques.
HUB_DIRS = ("C_Philosophes", "B_Disciplines", "E_Concepts", "D_Oeuvres")
# Fiches penseurs : l'asymétrie entre penseurs est assumée (règle du projet).
# F_Auteurs_Contemporains contient des fiches penseurs, pas des hubs.
THINKER_DIRS = ("C_Philosophes", "F_Auteurs_Contemporains")
# Fiches de période (ex. 04_Modernite/periode.md) : hubs au même titre.
PERIOD_RE = re.compile(r'^0\d_[^/]+/periode$')
# Fichiers de documentation racine également vérifiés (l'index en priorité) :
# ils portent des liens vers le coffre, donc ils doivent être valides.
DOCS_VERIFIES = ["INDEX.md"]


def link_targets(text):
    """Extrait les cibles [[...]] (ignore le libellé après |, tolère \\| et chemins relatifs)."""
    out = []
    for m in re.finditer(r'\[\[(.*?)\]\]', text):
        inner = m.group(1)
        path = inner.split('|')[0].strip().rstrip('\\').strip()
        if path.startswith(("http://", "https://")) or not path:
            continue
        out.append(path)
    return out


def resolves(path, from_dir):
    """Teste résolution wiki-racine PUIS chemin relatif. Renvoie le chemin réel (.md) ou None."""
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


def is_hub(rel):
    """rel = chemin relatif d'un fichier .md. Renvoie True si c'est une fiche-hub."""
    parts = rel.replace(os.sep, "/").split("/")
    if parts[0] in HUB_DIRS:
        return True
    stem = rel[:-3] if rel.endswith(".md") else rel
    return bool(PERIOD_RE.match(stem.replace(os.sep, "/")))


def collect_md(paths):
    files = []
    for p in paths:
        p = p if os.path.isabs(p) else os.path.join(ROOT, p)
        if os.path.isdir(p):
            for r, _, fs in os.walk(p):
                if ".git" in r:
                    continue
                files += [os.path.join(r, f) for f in fs
                          if f.endswith(".md") and f != "_TEMPLATE.md"]
        elif os.path.isfile(p):
            files.append(p)
    return sorted(set(files))


def build_graph(files):
    """Renvoie (arêtes, cassés, fuites, total). arêtes = {(source, cible): [chemins bruts]}"""
    edges, broken, leaks, total = {}, [], [], 0
    for f in files:
        rel_src = os.path.relpath(f, ROOT)
        text = open(f, encoding="utf-8").read()
        for path in link_targets(text):
            total += 1
            if "wiki/" in path:
                leaks.append((rel_src, path))
            rel_dst = resolves(path, os.path.dirname(f))
            if rel_dst is None:
                broken.append((rel_src, path))
                continue
            edges.setdefault((rel_src, rel_dst), []).append(path)
    return edges, broken, leaks, total


def check_bidirectional(edges, scope):
    """
    Retour réciproque OBLIGATOIRE uniquement quand la CIBLE est une FICHE PENSEUR
    de C_Philosophes et que la SOURCE n'est pas une fiche penseur
    (C_Philosophes/... ou F_Auteurs_Contemporains/...) :
      - discipline  -> penseur   [Phase 2 : retour exigé]
      - oeuvre      -> penseur   [Phase 3 : retour exigé]
      - periode     -> penseur   [Phase 1]
    Non exigé (règles du projet) :
      - penseur <-> penseur      : asymétrie assumée (décision 2026-09-11)
      - ... -> E_Concepts / B_Disciplines depuis « Voir aussi » : références unidirectionnelles
    On ne rapporte que les manques dont la SOURCE est dans `scope`.
    """
    missing = []
    for (src, dst) in edges:
        if src not in scope or any(src.startswith(d + os.sep) for d in THINKER_DIRS):
            continue
        if not dst.startswith("C_Philosophes" + os.sep):
            continue
        if (dst, src) not in edges:
            missing.append((src, dst))
    return missing


def main(args):
    do_bidi = "--bidirectional" in args
    targets = [a for a in args if not a.startswith("--")] or ROOTS
    files = collect_md(targets) + collect_md(DOCS_VERIFIES)
    edges, broken, leaks, total = build_graph(files)

    print(f"Fichiers analysés : {len(files)}")
    print(f"Liens [[...]]     : {total}")

    print(f"\nLIENS CASSÉS : {'AUCUN ✓' if not broken else ''}")
    for f, p in broken:
        print(f"  {f} -> {p}")

    print(f"\nFUITES wiki/ : {'AUCUNE ✓' if not leaks else ''}")
    for f, p in leaks:
        print(f"  {f} -> {p}")

    ok = not (broken or leaks)
    if do_bidi:
        # Le GRAPHE doit couvrir tout le dépôt (sinon les réciproques hors périmètre
        # passeraient pour absentes) ; seul le RAPPORT est restreint au périmètre analysé.
        all_files = collect_md(ROOTS) + collect_md(DOCS_VERIFIES)
        full_edges, _, _, _ = build_graph(all_files)
        # La documentation racine (INDEX.md) est un catalogue : elle pointe vers
        # le coffre sans reciprocité — elle est donc hors du périmètre de la
        # bidirectionnalité.
        docs = {os.path.relpath(os.path.join(ROOT, d), ROOT) for d in DOCS_VERIFIES}
        scope = {os.path.relpath(f, ROOT) for f in files} - docs
        missing = check_bidirectional(full_edges, scope)
        print(f"\nBIDIRECTIONNALITÉ (hubs, périmètre analysé) : "
              f"{'OK ✓' if not missing else f'{len(missing)} manquante(s)'}")
        for src, dst in missing[:60]:
            print(f"  {src}  ->  {dst}")
        if len(missing) > 60:
            print(f"  … et {len(missing) - 60} autre(s)")
        ok = ok and not missing

    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
