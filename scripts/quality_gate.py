#!/usr/bin/env python3
"""
Porte de qualité du coffre Philo — un seul commande, tous les garde-fous.

Jusqu'ici les garde-fous se lançaient à la main, un par un, et rien n'empêchait de
pousser avec un lien cassé ou un INDEX périmé. Ce script les enchaîne dans un ordre
fixe et sort en code ≠ 0 dès qu'un seul échoue : c'est le point d'entrée unique,
en local comme en intégration continue (`.github/workflows/quality.yml`).

Portes (toutes doivent être au vert) :
  1. verify_links.py                 0 lien cassé, 0 fuite wiki/
  2. verify_links.py --bidirectional  0 retour hub → penseur manquant
  3. depth_metrics.py                0 fiche sous son seuil de profondeur
  4. citation_check.py               0 erreur ET 0 avertissement
  5. artifact_check.py               0 artefact (caractère non latin, mot soudé…)
  6. build_index.py --check          INDEX.md à jour

Puis, en information (ne fait PAS échouer la porte) :
  7. coverage_report.py              couverture structurelle du coffre

Usage :
  python3 scripts/quality_gate.py [--verbose]

Code de sortie : 0 si toutes les portes passent, 1 sinon.
"""
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")

# Même périmètre que `verify_links.py` (racines du coffre + INDEX.md).
RACINES = ["01_Antiquite", "02_Moyen_Age", "03_Renaissance", "04_Modernite", "05_XIXe_Siecle",
            "06_Xxe_Siecle", "07_Contemporain", "A_Grege_Traditions", "B_Disciplines",
            "C_Philosophes", "D_Oeuvres", "E_Concepts", "F_Auteurs_Contemporains"]
LIEN = re.compile(r"\[\[(.*?)\]\]")


def run(script, args=()):
    """Lance un script du coffre et rend (code, sortie)."""
    proc = subprocess.run(
        [sys.executable, os.path.join(SCRIPTS, script), *args],
        cwd=ROOT, capture_output=True, text=True,
    )
    return proc.returncode, proc.stdout + proc.stderr


def number(text, pattern, default=None):
    """Premier entier trouvé dans `text` pour `pattern` (None si absent)."""
    m = re.search(pattern, text)
    return int(m.group(1)) if m else default


def porte_liens(out):
    if "LIENS CASSÉS : AUCUN" not in out:
        return False, "lien(s) cassé(s)"
    if "FUITES wiki/ : AUCUNE" not in out:
        return False, "fuite wiki/"
    return True, "0 cassé / 0 fuite"


def porte_bidirectionnel(out):
    if "OK ✓" in out.split("BIDIRECTIONNALITÉ")[-1]:
        return True, "0 retour manquant"
    n = number(out, r"(\d+)\s+manquante")
    return False, f"{n if n is not None else '?'} retour(s) manquant(s)"


def porte_profondeur(out):
    n = number(out, r"TOTAL sous seuil:\s*(\d+)")
    if n is None:
        return False, "sortie illisible"
    return (n == 0), f"{n} sous seuil"


def porte_citations(out):
    err = number(out, r"Erreurs\s*:\s*(\d+)", 0)
    warn = number(out, r"Avertissements\s*:\s*(\d+)", 0)
    if err:
        return False, f"{err} erreur(s)"
    if warn:
        return False, f"{warn} avertissement(s)"
    return True, "0 erreur / 0 avertissement"


def porte_artefacts(out):
    n = number(out, r"Erreurs\s*:\s*(\d+)")
    if n is None:
        return False, "sortie illisible"
    return (n == 0), f"{n} erreur(s)"


def porte_index(out):
    if "est à jour" in out:
        return True, "à jour"
    return False, "périmé — lancer build_index.py"


def porte_collation(out):
    """Citations collationnées : le texte doit se retrouver mot à mot dans la source versionnée,
    à la page annoncée. Ne contrôle que les fiches déclarées dans `.collation/SOURCES.json`."""
    if "Aucune fiche déclarée" in out:
        return True, "aucune fiche déclarée"
    # Plusieurs fiches peuvent être contrôlées : on additionne tous les résumés,
    # sans quoi le premier (« 0 introuvable ») masquerait l'échec du second.
    somme = lambda motif: sum(int(x) for x in re.findall(motif, out))
    conforme = somme(r"(\d+) conforme")
    introuv = somme(r"(\d+) introuvable")
    fausses = somme(r"(\d+) page\(s\) fausse")
    if introuv or fausses or "✗" in out:
        return False, f"{introuv} introuvable(s) / {fausses} page(s) fausse(s)"
    return True, f"{conforme} citation(s) conforme(s)"


def porte_couverture(out):
    """Information : ne fait pas échouer la porte."""
    m = re.search(r"Couverture œuvre\s*↔\s*penseur\s*:\s*(\d+)/(\d+)\s*\((\d+)\s*%\)", out)
    if not m:
        return "non mesurée"
    return f"{m.group(1)}/{m.group(2)} ({m.group(3)} %)"


def ecart_de_casse(abs_path):
    """Renvoie (attendu, réel) si un composant du chemin ne correspond pas
    exactement au nom réellement écrit sur disque, sinon None.

    Sur macOS le système de fichiers est **insensible à la casse** : un lien vers
    `C_Philosophes/Zenon_de_kition` résout vers `Zenon_de_Kition.md` sans broncher,
    et passe tous les garde-fous locaux. Sur Linux — donc en CI — le même lien est
    cassé. Ce contrôle rend l'écart visible partout, sur la machine de travail
    comme sur le runner.
    """
    cur = os.sep
    for part in abs_path.split(os.sep):
        if not part:
            continue
        if not os.path.isdir(cur):
            return None
        entries = os.listdir(cur)
        if part in entries:
            cur = os.path.join(cur, part)
            continue
        variantes = [e for e in entries if e.lower() == part.lower()]
        if variantes:
            return (part, variantes[0])
        return None
    return None


def porte_casse(_sortie=None):
    """Liens résolus sur macOS mais cassés sur un système sensible à la casse."""
    ecarts = []
    for racine in RACINES:
        base = os.path.join(ROOT, racine)
        if not os.path.isdir(base):
            continue
        for r, _, fs in os.walk(base):
            for f in fs:
                if not f.endswith(".md") or f == "_TEMPLATE.md":
                    continue
                p = os.path.join(r, f)
                rel = os.path.relpath(p, ROOT)
                texte = open(p, encoding="utf-8", errors="replace").read()
                for m in LIEN.finditer(texte):
                    tgt = m.group(1).split("|")[0].strip().rstrip("\\").strip()
                    if tgt.startswith(("http://", "https://")) or not tgt:
                        continue
                    cands = []
                    if not tgt.startswith((".", "/")):
                        cands.append(os.path.join(ROOT, tgt))
                    cands.append(os.path.normpath(os.path.join(os.path.dirname(p), tgt)))
                    for c in cands:
                        if os.path.isfile(c):
                            reel = c
                        elif os.path.isfile(c + ".md"):
                            reel = c + ".md"
                        else:
                            continue
                        ecart = ecart_de_casse(reel)
                        if ecart:
                            ecarts.append(f"{rel} -> {tgt} ({ecart[0]} au lieu de {ecart[1]})")
                        break
    if ecarts:
        return False, f"{len(ecarts)} lien(s) à casse incorrecte"
    return True, "casse exacte"


PORTES = [
    ("Liens (cassés / fuites wiki/)", ("verify_links.py", ()), porte_liens),
    ("Retours hub → penseur", ("verify_links.py", ("--bidirectional",)), porte_bidirectionnel),
    ("Profondeur des fiches", ("depth_metrics.py", ()), porte_profondeur),
    ("Citations", ("citation_check.py", ()), porte_citations),
    ("Artefacts de texte", ("artifact_check.py", ()), porte_artefacts),
    ("Index (INDEX.md)", ("build_index.py", ("--check",)), porte_index),
    ("Casse des liens (macOS ≠ Linux)", None, porte_casse),
    ("Collation des citations", ("collation.py", ("check-all",)), porte_collation),
]

INFORMATIONS = [
    ("Couverture structurelle", ("coverage_report.py", ()), porte_couverture),
]


def main(argv):
    verbose = "--verbose" in argv
    echecs = []
    lignes = []

    print("=" * 78)
    print("PORTE DE QUALITÉ — coffre Philo")
    print("=" * 78)

    for nom, tache, verificateur in PORTES:
        if tache is None:
            code, out = 0, ""
        else:
            script, args = tache
            code, out = run(script, args)
        ok, mesure = verificateur(out)
        # Le code de retour du script prime : une porte peut être verte à l'écran
        # alors que le script a rendu 1 (erreur non consignée dans son résumé).
        if code != 0 and ok:
            ok, mesure = False, f"code de retour {code}"
        marque = "OK  " if ok else "ÉCHEC"
        print(f"  [{marque}] {nom:38s} {mesure}")
        lignes.append((nom, ok, mesure, out))
        if not ok:
            echecs.append(nom)
        if verbose:
            for l in out.splitlines():
                print(f"         | {l}")

    print("-" * 78)
    for nom, (script, args), verificateur in INFORMATIONS:
        code, out = run(script, args)
        print(f"  [INFO] {nom:38s} {verificateur(out)}")
    print("-" * 78)

    if echecs:
        print(f"✗ PORTE FERMÉE — {len(echecs)} contrôle(s) en échec : {', '.join(echecs)}")
        print("  Aucun push ne doit être fait tant que la porte est fermée.")
        return 1

    print("✓ PORTE OUVERTE — tous les garde-fous sont au vert.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
