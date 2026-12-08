#!/usr/bin/env python3
"""Génère INDEX.md — la table des matières du coffre.

Usage :
    python3 scripts/build_index.py            # écrit INDEX.md à la racine
    python3 scripts/build_index.py --check    # vérifie que INDEX.md est à jour
    python3 scripts/build_index.py --stdout   # affiche sans écrire

Le script est sans dépendance externe. Il n'invente rien : il lit les fiches,
extrait leur titre et leur première phrase descriptive, et reconstruit les
groupes (périodes, traditions, disciplines) à partir des tables des pages de
période, qui sont la source de vérité du classement.
"""
import collections
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PERIODES = ["01_Antiquite", "02_Moyen_Age", "03_Renaissance", "04_Modernite",
            "05_XIXe_Siecle", "06_Xxe_Siecle", "07_Contemporain"]
TRADITIONS = ["A_Grege_Traditions/Africaine", "A_Grege_Traditions/Chinoise",
              "A_Grege_Traditions/Hebraique", "A_Grege_Traditions/Indienne",
              "A_Grege_Traditions/Islamique", "A_Grege_Traditions/Japonaise",
              "A_Grege_Traditions/Moyen_Orientale",
              "A_Grege_Traditions/Prescolombienne"]
DISCIPLINES = ["B_Disciplines/Epistemologie", "B_Disciplines/Esthetique",
               "B_Disciplines/Ethique", "B_Disciplines/Existentialisme",
               "B_Disciplines/Litterature", "B_Disciplines/Logique",
               "B_Disciplines/Metaphysique", "B_Disciplines/Ontologie",
               "B_Disciplines/Phenomenologie",
               "B_Disciplines/Philosophie_Politique",
               "B_Disciplines/Philosophie_de_lEsprit"]
TITRES_PERIODE = {
    "01_Antiquite": "Antiquité",
    "02_Moyen_Age": "Moyen Âge",
    "03_Renaissance": "Renaissance",
    "04_Modernite": "Modernité",
    "05_XIXe_Siecle": "XIXᵉ siècle",
    "06_Xxe_Siecle": "XXᵉ siècle",
    "07_Contemporain": "XXIᵉ siècle — contemporain",
}
TITRES_TRADITION = {
    "A_Grege_Traditions/Africaine": "Philosophie africaine",
    "A_Grege_Traditions/Chinoise": "Philosophie chinoise",
    "A_Grege_Traditions/Hebraique": "Philosophie hébraïque",
    "A_Grege_Traditions/Indienne": "Philosophie indienne",
    "A_Grege_Traditions/Islamique": "Philosophie islamique",
    "A_Grege_Traditions/Japonaise": "Philosophie japonaise",
    "A_Grege_Traditions/Moyen_Orientale": "Philosophie du Moyen-Orient",
    "A_Grege_Traditions/Prescolombienne": "Philosophie précolombienne",
}
WIKI = re.compile(r"\[\[(.*?)\]\]")
MDLINK = re.compile(r"\[([^\]]*)\]\(([^)]+)\)")
H1 = re.compile(r"^#\s+(.+)$", re.M)


def fiche(rel):
    """Lit une fiche et renvoie (titre, résumé)."""
    p = os.path.join(ROOT, rel + ".md")
    if not os.path.exists(p):
        return None, None
    text = open(p, encoding="utf-8").read()
    m = H1.search(text)
    titre = m.group(1).strip() if m else rel.split("/")[-1]
    # Priorité au repère biographique : 135 fiches penseurs portent une ligne
    # « - **Naissance :** … ». C'est un résumé stable, alors que la première
    # phrase de prose change dès qu'une section est déplacée ou réinjectée
    # (cas de la fusion de 2026-10 : l'index s'est retrouvé à décrire des
    # notes de bas de fiche).
    for ligne in text.splitlines():
        s = ligne.strip()
        if re.match(r"^-\s+\*\*Naissance", s):
            return titre, re.sub(r"\*+", "", s[2:])[:110]
    resume = ""
    for ligne in text.splitlines():
        s = ligne.strip()
        # « Auteur : [[…]] » est normatif, pas un résumé de fiche.
        if not s or s.startswith(("#", ">", "|", "-", "*", "---")) or re.match(r"^Auteurs?\s*:", s):
            continue
        if re.match(r"^\d+[.)]\s", s):
            continue
        resume = re.sub(r"\*+", "", s)
        break
    # Le résumé d 'index ne doit pas porter une citation sans source : on retire
    # les guillemets et la référence qui suit la citation.
    resume = re.sub(r"«\s*([^»]{0,60})[^»]*»\s*(\([^)]*\))?", r"\1…", resume)
    resume = resume.replace("«", "").replace("»", "")
    if not resume:
        for ligne in text.splitlines():
            s = ligne.strip()
            if s.startswith("- ") and "**" in s:
                resume = re.sub(r"\*+", "", s[2:])[:110]
                break
    return titre, resume[:110]


def lister(dossier):
    """Fiches d'un dossier : les .md qu'il contient, plus celles de ses
    sous-dossiers (une fiche par sous-dossier, convention D_Oeuvres/E_Concepts)."""
    out = []
    d = os.path.join(ROOT, dossier)
    if not os.path.isdir(d):
        return out
    for n in sorted(os.listdir(d)):
        p = os.path.join(d, n)
        if os.path.isdir(p):
            for f in sorted(os.listdir(p)):
                if f.endswith(".md") and f != "_TEMPLATE.md":
                    out.append(f"{dossier}/{n}/{f[:-3]}")
            continue
        if n.endswith(".md") and n != "_TEMPLATE.md":
            out.append(f"{dossier}/{n[:-3]}")
    return out


def fichier_courant(sous_dossier):
    """Le .md qui porte le courant : periode.md s'il existe, sinon le fichier
    du même nom que le dossier."""
    if os.path.exists(os.path.join(ROOT, sous_dossier, "periode.md")):
        return f"{sous_dossier}/periode"
    nom = sous_dossier.split("/")[-1]
    if os.path.exists(os.path.join(ROOT, sous_dossier, nom + ".md")):
        return f"{sous_dossier}/{nom}"
    return f"{sous_dossier}/periode"


def sous_dossiers(dossier):
    """Sous-dossiers d'un dossier (les courants d'une période)."""
    d = os.path.join(ROOT, dossier)
    if not os.path.isdir(d):
        return []
    return [f"{dossier}/{n}" for n in sorted(os.listdir(d))
            if os.path.isdir(os.path.join(d, n))]


def liens_de(rel):
    """Cibles (relatives à la racine) liées depuis une fiche."""
    p = os.path.join(ROOT, rel + ".md")
    if not os.path.exists(p):
        return set()
    text = open(p, encoding="utf-8").read()
    here = os.path.dirname(rel)
    cibles = set()
    for m in WIKI.finditer(text):
        c = m.group(1).split("|")[0].strip().rstrip("\\")
        if c:
            cibles.add(os.path.normpath(os.path.join(here, c)))
    for m in MDLINK.finditer(text):
        c = m.group(2).strip()
        if c and not c.startswith(("http://", "https://", "#")):
            cibles.add(os.path.normpath(os.path.join(here, c)))
    return sorted(cibles)


def groupe_par_pages(racines, fichiers):
    """Classe les fichiers selon les liens des pages de période / tradition."""
    groupes = collections.defaultdict(list)
    ranges = set(fichiers)
    for racine in racines:
        pages = [f"{racine}/periode"] + [fichier_courant(c) for c in sous_dossiers(racine)]
        vus = set()
        for page in pages:
            if page.endswith("/periode") and page in vus:
                continue
            vus.add(page)
            for cible in liens_de(page):
                if cible in ranges and cible not in groupes[racine]:
                    groupes[racine].append(cible)
        groupes[racine] = sorted(groupes[racine])
    for f in fichiers:
        if not any(f in v for v in groupes.values()):
            groupes["__partout__"].append(f)
    groupes["__partout__"] = sorted(groupes["__partout__"])
    return groupes


def lien(rel, libelle):
    return f"[[{rel}|{libelle}]]"


def construire():
    L = []
    A = L.append

    penseurs = lister("C_Philosophes")
    auteurs = lister("F_Auteurs_Contemporains")
    oeuvres = lister("D_Oeuvres")
    concepts = lister("E_Concepts")

    A("# Index du coffre")
    A("")
    A("> **Table des matières** — le point d'entrée unique du coffre : 7 périodes, 8 traditions,")
    A(f"> {len(DISCIPLINES)} disciplines, {len(penseurs) + len(auteurs)} fiches de penseur, {len(oeuvres)} œuvres et {len(concepts)} concepts.")
    A("> Ce fichier est **généré** par `scripts/build_index.py` : ne pas l 'éditer à la main,")
    A("> mais relancer le script après toute création de fiche.")
    A("")
    A("| Compteur | Valeur |")
    A("|---|---|")
    A(f"| Fiches de penseur (`C_Philosophes/`) | {len(penseurs)} |")
    A(f"| Auteurs contemporains (`F_Auteurs_Contemporains/`) | {len(auteurs)} |")
    A(f"| Œuvres (`D_Oeuvres/`) | {len(oeuvres)} |")
    A(f"| Concepts (`E_Concepts/`) | {len(concepts)} |")
    A("")
    A("## Navigation rapide")
    A("")
    A("| Racine | Contenu |")
    A("|---|---|")
    for p in PERIODES:
        A(f"| `{p}/` | {TITRES_PERIODE[p]} — {lien(p + '/periode', 'page de période')} |")
    for t in TRADITIONS:
        A(f"| `{t}/` | {TITRES_TRADITION[t]} — {lien(t + '/periode', 'page de tradition')} |")
    for d in DISCIPLINES:
        A(f"| `{d}/` | {d.split('/')[-1].replace('_', ' ')} — {lien(d + '/' + d.split('/')[-1], 'fiche')} |")
    A(f"| `C_Philosophes/` | {len(penseurs)} fiches de penseur |")
    A(f"| `F_Auteurs_Contemporains/` | {len(auteurs)} auteurs contemporains |")
    A(f"| `D_Oeuvres/` | {len(oeuvres)} œuvres |")
    A(f"| `E_Concepts/` | {len(concepts)} concepts |")
    A("")

    # --- périodes ---
    A("## Les sept périodes")
    A("")
    groupe_p = groupe_par_pages(PERIODES, penseurs + auteurs)
    for p in PERIODES:
        A(f"### {TITRES_PERIODE[p]} — `{p}/`")
        A("")
        courants = sous_dossiers(p)
        if courants:
            A("Courants : " + " · ".join(lien(fichier_courant(c), c.split("/")[-1].replace("_", " "))
                                       for c in courants))
        A("")
        fiche_liste = groupe_p.get(p, [])
        for f in fiche_liste:
            titre, resume = fiche(f)
            A(f"- {lien(f, titre)} — {resume}")
        autres = groupe_p.get("__partout__", [])
        if p == PERIODES[-1] and autres:
            A("")
            A("Fiches de penseur sans rattachement explicite à une page de période :")
            A("")
            for f in autres:
                titre, resume = fiche(f)
                A(f"- {lien(f, titre)} — {resume}")
        A("")

    # --- traditions ---
    A("## Les huit traditions")
    A("")
    for t in TRADITIONS:
        A(f"### {TITRES_TRADITION[t]} — `{t}/`")
        A("")
        figures = [f for f in lister(t) if not f.endswith("/periode")]
        for f in figures:
            titre, resume = fiche(f)
            A(f"- {lien(f, titre)} — {resume}")
        A("")

    # --- disciplines ---
    A("## Les onze disciplines")
    A("")
    for d in DISCIPLINES:
        nom = d.split("/")[-1]
        A(f"### {nom.replace('_', ' ')} — `{d}/`")
        A("")
        A(f"{lien(d + '/' + nom, 'fiche de la discipline')}")
        A("")

    # --- penseurs ---
    A("## Les fiches de penseur")
    A("")
    A(f"{len(penseurs)} fiches, classées alphabétiquement.")
    A("")
    for f in sorted(penseurs, key=lambda x: x.split("/")[-1]):
        titre, resume = fiche(f)
        A(f"- {lien(f, titre)} — {resume}")
    A("")

    # --- auteurs contemporains ---
    if auteurs:
        A("## Les auteurs contemporains")
        A("")
        for f in sorted(auteurs, key=lambda x: x.split("/")[-1]):
            titre, resume = fiche(f)
            A(f"- {lien(f, titre)} — {resume}")
        A("")

    # --- œuvres ---
    A("## Les œuvres")
    A("")
    A(f"{len(oeuvres)} fiches d'œuvres, classées alphabétiquement.")
    A("")
    for f in sorted(oeuvres, key=lambda x: x.split("/")[-1]):
        titre, resume = fiche(f)
        A(f"- {lien(f, titre)} — {resume}")
    A("")

    # --- concepts ---
    A("## Les concepts")
    A("")
    A(f"{len(concepts)} fiches de concepts, classées alphabétiquement.")
    A("")
    for f in sorted(concepts, key=lambda x: x.split("/")[-1]):
        titre, resume = fiche(f)
        A(f"- {lien(f, titre)} — {resume}")
    A("")

    A("---")
    A("")
    A("*Index généré par `scripts/build_index.py` — toute modification de ce fichier doit passer par le script.*")
    A("")
    return "\n".join(L)


def main(argv):
    texte = construire()
    cible = os.path.join(ROOT, "INDEX.md")
    if "--stdout" in argv:
        print(texte)
        return 0
    if "--check" in argv:
        actuel = open(cible, encoding="utf-8").read() if os.path.exists(cible) else ""
        if actuel == texte:
            print("INDEX.md est à jour ✓")
            return 0
        print("INDEX.md est PÉRIMÉ — relancez : python3 scripts/build_index.py")
        return 1
    with open(cible, "w", encoding="utf-8") as f:
        f.write(texte)
    print(f"INDEX.md écrit : {len(texte.splitlines())} lignes")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
