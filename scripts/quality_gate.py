#!/usr/bin/env python3
"""
Porte de qualité du coffre Philo — une seule commande, tous les garde-fous.

C'est le point d'entrée unique, en local comme en intégration continue
(`.github/workflows/quality.yml`). Sort en code 0 si tout passe, 1 sinon.

Étage 1 — Porte globale (toutes les fiches et docs) :
  1. verify_links.py                 0 lien wikilink cassé, 0 fuite wiki/
  2. verify_links.py --bidirectional 0 retour hub → penseur manquant
  3. depth_metrics.py                0 fiche sous son seuil de profondeur
  4. citation_check.py               0 erreur ET 0 avertissement
  5. artifact_check.py               0 artefact (caractère non latin, mot soudé…)
  6. build_index.py --check          INDEX.md à jour
  7. casse des liens                 compatibilité macOS / Linux (sans sortir de ROOT)
  8. collation.py check-all          citations collationnées conformes (.collation/)
  9. hygiene_check.py                liens Markdown docs racine, nommage ASCII, 0 fuite
 10. duplicate_check.py             0 doublon de titre H1 entre fiches du même type

Étage 2 — Porte stricte PR (activée avec `--changed`) :
 11. pr_check.py --changed           schéma, >= 2 sources HTTPS dont >= 1 autoritaire,
                                     maillage minimal, statuts de citations, vivacité HTTP
                                     (si `--check-urls`)

Information — mode corpus et baseline (jamais bloquant) :
     pr_check.py --all              toutes les fiches classées (les cinq types) comparées à
                                     `scripts/baseline_fiches.txt` : nouvelles erreurs hors
                                     baseline (bloquantes pour `--all`, affichées ici en INFO),
                                     erreurs connues signalées, fiches devenues conformes à
                                     retirer du fichier (drainage).

Usage :
  python3 scripts/quality_gate.py [--verbose]
  python3 scripts/quality_gate.py --changed [--base origin/main] [--check-urls] [--verbose]
"""
import argparse
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")

RACINES = [
    "01_Antiquite", "02_Moyen_Age", "03_Renaissance", "04_Modernite", "05_XIXe_Siecle",
    "06_Xxe_Siecle", "07_Contemporain", "A_Grege_Traditions", "B_Disciplines",
    "C_Philosophes", "D_Oeuvres", "E_Concepts", "F_Auteurs_Contemporains",
]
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
    if "Aucune fiche déclarée" in out:
        return True, "aucune fiche déclarée"
    somme = lambda motif: sum(int(x) for x in re.findall(motif, out))
    conforme = somme(r"(\d+) conforme")
    introuv = somme(r"(\d+) introuvable")
    fausses = somme(r"(\d+) page\(s\) fausse")
    if introuv or fausses or "✗" in out:
        return False, f"{introuv} introuvable(s) / {fausses} page(s) fausse(s)"
    return True, f"{conforme} citation(s) conforme(s)"


def porte_hygiene(out):
    n = number(out, r"Erreurs\s*:\s*(\d+)")
    if n is None:
        return False, "sortie illisible"
    return (n == 0), "0 lien doc cassé / 0 fuite" if n == 0 else f"{n} erreur(s)"


def porte_doublons(out):
    n = number(out, r"Erreurs\s*:\s*(\d+)")
    if n is None:
        return False, "sortie illisible"
    if n:
        return False, f"{n} doublon(s) de titre"
    return True, "0 doublon de titre"


def porte_pr(out):
    checked = number(out, r"Fiches contrôlées\s*:\s*(\d+)", 0)
    err = number(out, r"Erreurs\s*:\s*(\d+)", 0)
    warn = number(out, r"Avertissements\s*:\s*(\d+)", 0)
    if err:
        return False, f"{err} erreur(s) sur {checked} fiche(s)"
    suffix = f", {warn} avert." if warn else ""
    return True, f"{checked} fiche(s) conforme(s){suffix}"


def porte_couverture(out):
    m = re.search(r"Couverture œuvre\s*↔\s*penseur\s*:\s*(\d+)/(\d+)\s*\((\d+)\s*%\)", out)
    if not m:
        return "non mesurée"
    return f"{m.group(1)}/{m.group(2)} ({m.group(3)} %)"


def porte_couverture_stricte(out):
    tot = number(out, r"Penseurs du coffre[^0-9]*(\d+)")
    m = re.search(r"Au sens strict[^0-9]*(\d+)\s*\((\d+)\s*%\)", out)
    if not m:
        return "non mesurée"
    if tot:
        return f"{m.group(1)}/{tot} ({m.group(2)} %)"
    return f"{m.group(1)} ({m.group(2)} %)"


def ecart_de_casse(abs_path):
    """Renvoie (attendu, réel) si un composant relatif à ROOT ne correspond pas
    exactement au nom réellement écrit sur disque, sinon None.

    Part toujours de ROOT (et jamais de '/') pour rester compatible avec les
    environnements sandboxés où les répertoires parents ne sont pas listables.
    """
    try:
        rel = os.path.relpath(os.path.abspath(abs_path), ROOT)
    except ValueError:
        return None
    if rel.startswith(".."):
        return None
    cur = ROOT
    for part in rel.split(os.sep):
        if not part or part == ".":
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


PORTES_GLOBALES = [
    ("Liens (cassés / fuites wiki/)", ("verify_links.py", ()), porte_liens),
    ("Retours hub → penseur", ("verify_links.py", ("--bidirectional",)), porte_bidirectionnel),
    ("Profondeur des fiches", ("depth_metrics.py", ()), porte_profondeur),
    ("Citations", ("citation_check.py", ()), porte_citations),
    ("Artefacts de texte", ("artifact_check.py", ()), porte_artefacts),
    ("Index (INDEX.md)", ("build_index.py", ("--check",)), porte_index),
    ("Casse des liens (macOS ≠ Linux)", None, porte_casse),
    ("Collation des citations", ("collation.py", ("check-all",)), porte_collation),
    ("Hygiène (docs, nommage, fuites)", ("hygiene_check.py", ()), porte_hygiene),
    ("Doublons de titres (fiches)", ("duplicate_check.py", ()), porte_doublons),
]

def porte_conformite_baseline(out):
    """Information (jamais bloquante) : conformité du corpus mesurée contre la baseline.

    La ligne demandée porte sur la campagne en cours (B_/A_, les deux dossiers mis sous
    contrôle par la PR #85) ; le reste de la baseline est la dette historique du corpus,
    rappelée entre parenthèses pour ne rien masquer.
    """
    camp = re.search(
        r"Campagne\s+\S+\s*:\s*(\d+)\s*fiches,\s*(\d+)\s*encore en erreur,\s*(\d+)\s*à retirer,"
        r"\s*(\d+)\s*erreur\(s\)", out)
    global_ = re.search(
        r"Baseline\s*:\s*(\d+)\s*fiches,\s*(\d+)\s*encore en erreur,\s*(\d+)\s*à retirer", out)
    nouvelles = number(out, r"Nouvelles erreurs\s*:\s*(\d+)")
    if not camp or not global_ or nouvelles is None:
        return "non mesurée"
    camp_total, camp_erreur, camp_retirer, camp_nb_err = (int(x) for x in camp.groups())
    total, en_erreur, a_retirer = (int(x) for x in global_.groups())
    texte = f"{nouvelles} nouvelle(s) erreur(s), {camp_total} fiche(s) connue(s)"
    texte += f" ({camp_erreur} en erreur, {camp_retirer} à retirer"
    texte += f" ; corpus {total} fiches, {en_erreur} en erreur, {a_retirer} à retirer)"
    return texte


INFORMATIONS = [
    ("Couverture maillage (liens)", ("coverage_report.py", ()), porte_couverture),
    ("Couverture stricte (auteurs)", ("coverage_authors.py", ()), porte_couverture_stricte),
    ("Conformité B_/A_ (baseline)", ("pr_check.py", ("--all",)), porte_conformite_baseline),
]


def main(argv):
    ap = argparse.ArgumentParser(description="Porte de qualité du coffre Philo.")
    ap.add_argument("--verbose", action="store_true", help="Afficher le détail de chaque script")
    ap.add_argument("--changed", action="store_true",
                    help="Activer la porte stricte PR sur les fiches créées/modifiées")
    ap.add_argument("--base", default=None,
                    help="Référence git de base pour --changed (ex. origin/main)")
    ap.add_argument("--check-urls", action="store_true",
                    help="Vérifier en HTTP les URLs des fiches contrôlées par --changed")
    args = ap.parse_args(argv)

    portes = list(PORTES_GLOBALES)
    if args.changed:
        pr_args = ["--changed"]
        if args.base:
            pr_args += ["--base", args.base]
        if args.check_urls:
            pr_args.append("--check-urls")
        portes.append(("Porte stricte PR (schéma & sources)", ("pr_check.py", tuple(pr_args)), porte_pr))

    echecs = []

    print("=" * 78)
    print("PORTE DE QUALITÉ — coffre Philo")
    print("=" * 78)

    for nom, tache, verificateur in portes:
        if tache is None:
            code, out = 0, ""
        else:
            script, sargs = tache
            code, out = run(script, sargs)
        ok, mesure = verificateur(out)
        if code != 0 and ok:
            ok, mesure = False, f"code de retour {code}"
        marque = "OK  " if ok else "ÉCHEC"
        print(f"  [{marque}] {nom:38s} {mesure}")
        if not ok:
            echecs.append(nom)
            if not args.verbose and out.strip():
                for l in out.splitlines()[:25]:
                    print(f"         | {l}")
        if args.verbose:
            for l in out.splitlines():
                print(f"         | {l}")

    print("-" * 78)
    for nom, (script, sargs), verificateur in INFORMATIONS:
        _, out = run(script, sargs)
        print(f"  [INFO] {nom:38s} {verificateur(out)}")
    print("-" * 78)

    if echecs:
        print(f"✗ PORTE FERMÉE — {len(echecs)} contrôle(s) en échec : {', '.join(echecs)}")
        print("  Aucun push ni merge ne doit être fait tant que la porte est fermée.")
        return 1

    print(f"✓ PORTE OUVERTE — tous les garde-fous ({len(portes)}/{len(portes)}) sont au vert.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
