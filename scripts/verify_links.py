#!/usr/bin/env python3
"""
Vérificateur de liens pour la base Philo.
Gère les DEUX conventions de liens utilisées dans le dépôt :
  1) wiki-racine  : [[C_Philosophes/Platon|Platon]]        -> résolu depuis la racine du dépôt
  2) chemin relatif : [[../../E_Concepts/X/X|X]]          -> résolu depuis le fichier source
Usage: python3 scripts/verify_links.py [chemins ou dossiers...]
Sans argument : vérifie tout le dépôt (dossiers 0X_, A_-F_ et C_Philosophes).
"""
import os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ROOTS = ["01_Antiquite","02_Moyen_Age","03_Renaissance","04_Modernite","05_XIXe_Siecle",
         "06_Xxe_Siecle","07_Contemporain","A_Grege_Traditions","B_Disciplines",
         "C_Philosophes","D_Oeuvres","E_Concepts","F_Auteurs_Contemporains"]

def link_targets(text):
    """Extrait les cibles [[...]] (ignore le libellé après |, tolère \\| et chemins relatifs)."""
    out = []
    for m in re.finditer(r'\[\[(.*?)\]\]', text):
        inner = m.group(1)
        path = inner.split('|')[0].strip().rstrip('\\').strip()
        # ignore les liens externes / fichiers non-md de note
        if path.startswith(("http://","https://")) or not path:
            continue
        out.append(path)
    return out

def resolves(path, from_dir):
    """Teste résolution wiki-racine PUIS chemin relatif. Renvoie le chemin trouvé ou None."""
    candidates = []
    # 1) wiki-racine (chemin donné tel quel depuis la racine)
    if not path.startswith((".","/")):
        candidates.append(os.path.join(ROOT, path))
    # 2) chemin relatif au fichier source
    candidates.append(os.path.normpath(os.path.join(from_dir, path)))
    for c in candidates:
        if os.path.isfile(c) or os.path.isfile(c + ".md"):
            return c
    return None

def collect_md(paths):
    files = []
    for p in paths:
        p = p if os.path.isabs(p) else os.path.join(ROOT, p)
        if os.path.isdir(p):
            for r, _, fs in os.walk(p):
                files += [os.path.join(r, f) for f in fs
                          if f.endswith(".md") and f != "_TEMPLATE.md"]
        elif os.path.isfile(p):
            files.append(p)
    return sorted(set(files))

def main(args):
    targets = args if args else ROOTS
    files = collect_md(targets)
    broken, leaks, total = [], [], 0
    for f in files:
        text = open(f, encoding="utf-8").read()
        for path in link_targets(text):
            total += 1
            if "wiki/" in path:
                leaks.append((f, path))
            if resolves(path, os.path.dirname(f)) is None:
                broken.append((os.path.relpath(f, ROOT), path))
    print(f"Fichiers analysés : {len(files)}")
    print(f"Liens [[...]]     : {total}")
    print(f"\nLIENS CASSÉS : {'AUCUN ✓' if not broken else ''}")
    for f, p in broken:
        print(f"  {f} -> {p}")
    print(f"\nFUITES wiki/ : {'AUCUNE ✓' if not leaks else ''}")
    for f, p in leaks:
        print(f"  {f} -> {p}")
    return 1 if (broken or leaks) else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
