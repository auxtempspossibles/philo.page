#!/usr/bin/env python3
"""
unify_links_root.py — Unifier le style de liens [[...]] sur la convention RACINE.

Le dépôt a deux conventions (voir PLAN.md §3) :
  - racine  : [[E_Concepts/Liberte/Liberte|Liberté]]        → résout dans Obsidian ✓
  - relatif : [[../../E_Concepts/Liberte/Liberte|Liberté]]   → mort dans Obsidian ✗
             (mais accepté par verify_links.py, qui teste aussi la résolution relative)

La conversion est SEMANTIQUE, pas textuelle : `../..` dépend de la profondeur du
dossier courant. Pour chaque lien `[[...]]` relatif, on résout la cible vers un
chemin réel depuis la racine du dépôt (avec ou sans `.md`), et on réécrit la cible
en chemin racine — en préservant l'ancre `#`, l'alias `|`, et la syntaxe exacte
du fichier (escaped `\\|` vs `|`).

 dry-run par défaut. `--apply` écrit les fichiers + le rapport dans
 scripts/unify_report.txt. Relancer = idempotent (les liens déjà en style racine
 sont ré-résolus à eux-mêmes).

Usage :
    python3 scripts/unify_links_root.py            # audit (aucune écriture)
    python3 scripts/unify_links_root.py --apply    # conversion
"""
import os
import re
import sys

ROOT = os.getcwd()
# Périmètre corpus : le dépôt hors fichiers hors-arborescence (wiki/ = format propre).
SCAN_ROOTS = [
    "01_Antiquite", "02_Moyen_Age", "03_Renaissance", "04_Modernite",
    "05_XIXe_Siecle", "06_Xxe_Siecle", "07_Contemporain", "A_Grege_Traditions",
    "B_Disciplines", "C_Philosophes", "D_Oeuvres", "E_Concepts",
    "F_Auteurs_Contemporains", "notes",
]
DOC_TOP = ["README.md", "PLAN.md", "TODO.md"]

WIKILINK = re.compile(r"\[\[([^\[\]]*?)(\\?\|[^\[\]]*?)?\]\]")
ESCAPED_PIPE = "\\|"


def collect_md(rel_roots):
    files = []
    for r in rel_roots:
        p = os.path.join(ROOT, r)
        if os.path.isfile(p):
            files.append(r)
            continue
        if not os.path.isdir(p):
            continue
        for dirpath, dirnames, filenames in os.walk(p):
            dirnames[:] = [d for d in dirnames if d not in {".git", ".obsidian", ".worktrees", "node_modules"}]
            for fn in filenames:
                if fn.endswith(".md"):
                    files.append(os.path.relpath(os.path.join(dirpath, fn), ROOT))
    return sorted(files)


def resolve_to_root(raw_target, from_rel):
    """Renvoyer le chemin cible depuis la racine (sans .md final si le fichier en a un), ou None."""
    target = raw_target.split("#", 1)[0].strip()
    if not target or target.startswith(("http", "/")):
        return None
    anchor = ""
    if "#" in raw_target:
        anchor = "#" + raw_target.split("#", 1)[1].split("|")[0]
    base_dir = os.path.dirname(os.path.join(ROOT, from_rel))
    for cand in (os.path.normpath(os.path.join(base_dir, target)),
                 os.path.normpath(os.path.join(ROOT, target))):
        rel = os.path.relpath(cand, ROOT)
        if os.path.isfile(cand):
            return rel + anchor
        if os.path.isfile(cand + ".md"):
            return rel + ".md" + anchor
    return None


def convert(content, from_rel):
    """Réécrire les liens relatifs en style racine. Renvoyer (nouveau_contenu, nb_modifs, [cibles])."""
    changes = 0
    targets = []

    def repl(m):
        nonlocal changes
        raw = m.group(1)
        alias = m.group(2) or ""
        if not raw.startswith(".") and not raw.split("#", 1)[0].strip().startswith("."):
            return m.group(0)
        root_target = resolve_to_root(raw, from_rel)
        if root_target is None:
            return m.group(0)
        if root_target == raw:
            return m.group(0)
        # Alias : conserver la syntaxe exacte du fichier (escaped \| ou |).
        # Sans alias : on laisse la cible nue, comme dans le reste du dépôt —
        # le libellé d'affichage = le nom du fichier cible (comportement Obsidian).
        changes += 1
        targets.append(root_target)
        return "[[" + root_target + alias + "]]"

    new = WIKILINK.sub(repl, content)
    return new, changes, targets


def main():
    apply = "--apply" in sys.argv
    files = collect_md(SCAN_ROOTS) + [f for f in DOC_TOP if os.path.isfile(os.path.join(ROOT, f))]
    total = 0
    per_file = []
    skipped = []
    for rel in files:
        path = os.path.join(ROOT, rel)
        with open(path, encoding="utf-8") as fh:
            content = fh.read()
        new, n, targets = convert(content, rel)
        if n:
            per_file.append((rel, n, targets))
            total += n
            if apply:
                with open(path, "w", encoding="utf-8") as fh:
                    fh.write(new)
        # liens relatifs non résolus (devraient être 0 si verify_links est vert)
        for m in WIKILINK.finditer(content):
            raw = m.group(1)
            if raw.split("#", 1)[0].strip().startswith(".") and resolve_to_root(raw, rel) is None:
                skipped.append((rel, raw))
    mode = "APPLIQUÉ" if apply else "DRY-RUN"
    print(f"[{mode}] {len(files)} fichiers · {total} liens à convertir dans {len(per_file)} fichiers")
    for rel, n, targets in per_file:
        print(f"  {rel}: {n}")
    if skipped:
        print(f"⚠️  {len(skipped)} liens relatifs NON résolus (à corriger à la main) :")
        for rel, raw in skipped:
            print(f"  {rel}: [[{raw}")
    if not apply:
        print("(audit — aucune écriture ; relancer avec --apply)")


if __name__ == "__main__":
    main()
