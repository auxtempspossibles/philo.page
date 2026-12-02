#!/usr/bin/env python3
"""
Détection des artefacts de génération dans le coffre Philo.

Les fiches de ce dépôt sont rédigées en français ; les fragments non latins qui
n'appartiennent pas à une liste blanche sont des restes de génération
défectueuse (caractères CJK, cyrilliques, coréens), tout comme les jointures
« mot.mot » ou « mot-Mot », les astérisques impairs et les tableaux à nombre
de colonnes variable. Ce script automatise la recherche de ces défauts.

Contrôles :
  1. Fragments CJK / cyrilliques / coréens hors liste blanche   (erreur)
  2. Jointure « mot.Mot » (point collé)                         (erreur)
  3. Jointure « mot-Mot » après un mot-outil français          (erreur)
  4. Astérisques impairs sur une ligne                          (erreur)
  5. Ligne de tableau dont le nombre de colonnes diffère       (erreur)

Liste blanche : les termes japonais et chinois employés à bon escient dans les
fiches de tradition (Confucius, Watsuji, Dōgen, le symbolisme). Elle se complète
lorsqu 'un terme légitime est signalé à tort.

Usage :
  python3 scripts/artifact_check.py [--top N] [--verbose]

Code de sortie : 1 si au moins une erreur, 0 sinon.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = (".git", "notes", "wiki", "scripts", ".worktrees", "node_modules",
             "copilot", ".copilot", "PLAN", "site")
# Documentation de méthode (hors contenu du coffre) : son méta-texte *parle*
# des garde-fous (cite « hmm », « ??? », des attributions) et n'est pas une
# fiche. Depuis la restructuration « lecture par section » (2026-11-24) :
# NOW.md à la racine + le dossier PLAN/ (une § = un fichier) sont exclus, comme
# depth_metrics exclut déjà DOCS_ROOT. Les archives PLAN/NN_*.md ne sont pas
# du contenu vérifiable : elles décrivent le travail, pas la philosophie.
DOCS = ("PLAN.md", "TODO.md", "GOAL.md", "README.md", "VERIFICATION_TODO.md",
        "NOW.md", "JOURNAL.md", "VERIFICATION.md", "AGENTS.md", "CONTRIBUTING.md")

# Termes non latins employés à bon escient (fiches de tradition, symbolisme).
ALLOW = {
    "仁", "礼", "君子", "道", "無為", "法", "人間", "風土", "孝", "正名", "術", "勢",
    "法家", "樸", "坐禅", "只管打坐", "物の哀れ", "和辻哲郎", "道元禅師", "『", "』", "場所",
}

NON_LATIN = re.compile(r"[\u3000-\u9fff\uac00-\ud7af\u0400-\u04ff]+")
POINT_COLLE = re.compile(r"(?<=[a-zà-ÿ]{3})\.[A-Z][a-zà-ÿ]{2,}")
TRAIT_COLLE = re.compile(r"\b([a-zà-ÿ]{2,})-[A-Z][a-zà-ÿ]{2,}")
OUTILS = re.compile(r"^(des|le|la|les|du|de|entre|sous|hors|et|ou)$")

# Tics de génération : marqueurs de texte inachevé, absents de toute prose
# française legitimate (les titres et les citations en anglais sont, eux, acceptés).
TICS = re.compile(r"\b(hmm|ahem|lorem|dolor sit|placeholder|loremipsum)\b|\?\?\?")


def collect():
    out = {}
    for dp, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS and not d.startswith(".")]
        for n in names:
            if not n.endswith(".md") or n == "_TEMPLATE.md":
                continue
            rel = os.path.relpath(os.path.join(dp, n), ROOT)
            if rel in DOCS:
                continue
            out[rel.replace(os.sep, "/")] = open(os.path.join(dp, n), encoding="utf-8").read()
    return out


def main(args):
    top = 30
    if "--top" in args:
        top = int(args[args.index("--top") + 1])
    verbose = "--verbose" in args

    content = collect()
    erreurs = []

    for rel, text in sorted(content.items()):
        lines = text.splitlines()
        section = None
        if text.count("**") % 2 == 1:
            erreurs.append((rel, 0, "astérisques impairs dans le fichier",
                            "gras jamais refermé"))
        entete = None
        for i, line in enumerate(lines, 1):
            if line.startswith("## "):
                section = line[3:].strip()
            for m in NON_LATIN.finditer(line):
                if m.group(0) not in ALLOW:
                    erreurs.append((rel, i, "fragment non latin", m.group(0)))
            for m in TICS.finditer(line):
                erreurs.append((rel, i, "tic de génération", m.group(0)))
            for m in POINT_COLLE.finditer(line):
                erreurs.append((rel, i, "jointure point collé", m.group(0)))
            for m in TRAIT_COLLE.finditer(line):
                if not OUTILS.match(m.group(1)):
                    continue
                # un nom propre composé (Fontenay-le-Pardon) n'est pas une jointure
                avant = re.sub(r"[*_()\[\]]", " ", line[:m.start(1)]).split()[-2:]
                if any(mot[:1].isupper() for mot in avant):
                    continue
                erreurs.append((rel, i, "jointure trait d'union", m.group(0)))
            if line.startswith("|"):
                nu = re.sub(r"\[\[.*?\]\]", "X", line)
                cellules = len(re.split(r"(?<!\\)\|", nu.strip().strip("|")))
                if set(line.strip()) <= set("|- :"):
                    continue
                if entete is None:
                    entete = cellules
                elif cellules != entete:
                    erreurs.append((rel, i, f"tableau à {cellules} colonnes (en-tête {entete})",
                                    line.strip()[:80]))
            else:
                entete = None

    print("═" * 66)
    print("CONTRÔLE DES ARTEFACTS")
    print("═" * 66)
    print(f"Fiches analysées : {len(content)}")
    print(f"Erreurs : {len(erreurs)}")
    if erreurs:
        print()
        for rel, i, msg, frag in erreurs[:top]:
            print(f"  {rel}:{i}  {msg}")
            print(f"      {frag}")
        if len(erreurs) > top:
            print(f"  … et {len(erreurs) - top} autre(s)")
    else:
        print("\nOK ✓ — aucun artefact détecté")
    if verbose:
        print(f"\nListe blanche ({len(ALLOW)} termes) : {', '.join(sorted(ALLOW))}")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
