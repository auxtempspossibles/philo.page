#!/usr/bin/env python3
"""
Contrôle des citations du coffre Philo.

Règle du projet : aucune citation inventée. Toute phrase attribuée à un auteur
doit avoir une source visible ; tout énoncé qui n'est pas une citation littérale
doit être signalé comme paraphrase. Ce script vérifie cette discipline
mécaniquement, sur toutes les fiches.

Contrôles :
  1. Bloc de citation sans attribution   (erreur)
       un bloc de « ## Citations marquantes » (lignes consécutives commençant
       par « > ») qui ne porte ni source (— …) ni mention « (paraphrase) »
  2. Source vide                           (erreur)
       un bloc dont la dernière ligne se termine par « — » sans rien derrière
  3. Citation en prose sans attribution    (avertissement)
       un passage entre guillemets « … » d'au moins 80 caractères, hors des
       sections de citations, de sources et de repères
  4. URL non-HTTPS ou malformée            (avertissement / erreur)
  5. Fiche sans section « Citations marquantes » (information)

Usage :
  python3 scripts/citation_check.py [--top N] [--verbose]

Code de sortie : 1 si au moins une erreur, 0 sinon (les avertissements ne font
pas échouer le contrôle).
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKIP_DIRS = (".git", "notes", "wiki", "scripts", ".worktrees", "node_modules",
             "copilot", ".copilot", "PLAN", "site")
# Documentation de méthode, hors contenu vérifiable : NOW.md/JOURNAL.md à la
# racine et le dossier PLAN/ (archives de sections, « une § = un fichier »
# depuis 2026-11-24). Une citation en prose dans une archive de plan n'est pas
# une dette de fond ; cf. le commentaire symétrique dans artifact_check.py.
DOCS = ("PLAN.md", "TODO.md", "GOAL.md", "README.md", "VERIFICATION_TODO.md",
        "NOW.md", "JOURNAL.md", "VERIFICATION.md", "AGENTS.md", "CONTRIBUTING.md")

# Sections où une citation en prose est légitime (référence, traduction, repère).
SECTIONS_CITE = ("Citations marquantes", "Sources et traductions", "Repères de lecture")
URL = re.compile(r"\]\(([^)]+)\)")
QUOTE = re.compile(r"«([^»]{80,})»")
# Une citation en prose est « attribuée » si la ligne porte :
#   - une mention de paraphrase (voir MARQUEURS) ;
#   - une source après le guillemet fermant : « … » — *source* ou « … » (source) ;
#   - une référence entre parenthèses qui suit le guillemet et contient un nom
#     propre ou un repère de localisation (fr. 30, § 12, livre III, p. 45…).
MARQUEURS = ("(paraphrase)", "(attribué", "(attribuée", "(source non vérifiée",
             "(formule", "(traduit")
SOURCE_APRES_GUILLEMET = re.compile(
    r"\s*[*_]*\s*(?:[—–-]\s*\S|\([^)]*\))")
REPERE = re.compile(
    r"(?:\bfr\.|\bfrag\.|§|\blivre|\bchapitre|\btome|\bthèse|\bdissertation|"
    r"\bEntretien|\b[pP]\.\s*\d|\btrad\.|\béd\.|\bconférence|\bdiscours)")
NOM_PROPRE = re.compile(r"[A-ZÉÀÂÇÎÔÛ]")


def _attribution_avant(prefixe):
    """Vrai si la phrase qui précède la citation porte déjà sa source : titre
    d'œuvre en italique, parenthèse avec repère (chapitre, §, p., éd., trad.)
    ou nom propre, mention de paraphrase. C'est le style dominant du coffre
    (« *Le Mythe de Sisyphe*, ch. I — « … » »)."""
    phrase = prefixe
    if any(m in phrase for m in MARQUEURS):
        return True
    if re.search(r"\*[^*]{3,}\*", phrase):
        return True
    for mp in re.finditer(r"\(([^)]*)\)", phrase):
        interieur = mp.group(1)
        if REPERE.search(interieur):
            return True
        if len(interieur) >= 6 and NOM_PROPRE.search(interieur):
            return True
    return False


def attribue(ligne, debut_quote, fin_quote):
    """Vrai si la citation porte une source ou une mention de paraphrase,
    avant (même phrase) ou après (même ligne) le guillemet fermant."""
    if any(m in ligne for m in MARQUEURS):
        return True
    suite = ligne[fin_quote:]
    m = re.match(r"\s*[*_]*\s*(.*)", suite)
    if m:
        reste = m.group(1)
        if reste.startswith(("—", "–", "-")):
            if len(reste.strip()) > 2:
                return True
        mp = re.match(r"\s*\(([^)]*)\)", reste)
        if mp:
            interieur = mp.group(1)
            if REPERE.search(interieur):
                return True
            if len(interieur) >= 6 and NOM_PROPRE.search(interieur):
                return True
    return _attribution_avant(ligne[:debut_quote])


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
    top = 20
    if "--top" in args:
        top = int(args[args.index("--top") + 1])
    verbose = "--verbose" in args

    content = collect()
    erreurs, avertissements, sans_section = [], [], []

    for rel, text in sorted(content.items()):
        lines = text.splitlines()
        section = None
        i = 0
        while i < len(lines):
            line = lines[i]
            if line.startswith("## "):
                section = line[3:].strip()
                i += 1
                continue
            # bloc de citation : lignes consécutives commençant par « > »
            if line.startswith(">"):
                debut = i + 1
                bloc = []
                while i < len(lines) and lines[i].startswith(">"):
                    bloc.append(lines[i])
                    i += 1
                if section == "Citations marquantes":
                    corps = "\n".join(bloc)
                    marqueurs = ("(paraphrase)", "(attribué", "(attribuée",
                                 "(source non vérifiée", "(formule", "(traduit")
                    if ("—" not in corps and "–" not in corps
                            and not any(m in corps for m in marqueurs)):
                        erreurs.append((rel, debut, "bloc de citation sans attribution ni paraphrase",
                                        bloc[0].strip()[:90]))
                    elif bloc[-1].rstrip().endswith(("—", "–")):
                        erreurs.append((rel, debut, "source vide après le tiret", bloc[-1].strip()[:90]))
                continue
            # citation en prose
            if section not in SECTIONS_CITE:
                for m in QUOTE.finditer(line):
                    if not attribue(line, m.start(), m.end()):
                        avertissements.append((rel, i + 1, "citation en prose sans attribution",
                                               m.group(1)[:80].replace("\n", " ") + "…"))
            # URL
            for m in URL.finditer(line):
                u = m.group(1).strip()
                if not u.startswith(("http://", "https://")):
                    continue
                if " " in u:
                    erreurs.append((rel, i + 1, "URL malformée (espace)", u[:90]))
                elif u.startswith("http://"):
                    avertissements.append((rel, i + 1, "URL en http:// (non chiffré)", u[:90]))
                elif u.endswith("."):
                    erreurs.append((rel, i + 1, "URL terminée par un point", u[:90]))
            i += 1
        if "## Citations marquantes" not in text:
            sans_section.append(rel)

    print("═" * 66)
    print("CONTRÔLE DES CITATIONS")
    print("═" * 66)
    print(f"Fiches analysées : {len(content)}")
    print(f"Erreurs : {len(erreurs)}   ·   Avertissements : {len(avertissements)}"
          f"   ·   Fiches sans section « Citations marquantes » : {len(sans_section)}")
    if erreurs:
        print("\nERREURS :")
        for rel, i, msg, frag in erreurs[:top]:
            print(f"  {rel}:{i}  {msg}")
            print(f"      {frag}")
        if len(erreurs) > top:
            print(f"  … et {len(erreurs) - top} autre(s)")
    if avertissements:
        print("\nAVERTISSEMENTS :")
        for rel, i, msg, frag in avertissements[:top]:
            print(f"  {rel}:{i}  {msg}")
            print(f"      {frag}")
        if len(avertissements) > top:
            print(f"  … et {len(avertissements) - top} autre(s)")
    if verbose and sans_section:
        print("\nFICHES SANS SECTION DE CITATIONS :")
        for rel in sans_section[:top]:
            print(f"  {rel}")
        if len(sans_section) > top:
            print(f"  … et {len(sans_section) - top} autre(s)")
    if not erreurs and not avertissements:
        print("\nOK ✓ — aucune citation douteuse")
    return 1 if erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
