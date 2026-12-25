#!/usr/bin/env python3
"""collation.py — collationner des citations, et **le prouver**.

Deux sous-commandes, une seule dépendance (bibliothèque standard) :

    python3 scripts/collation.py dump  --page "<titre>" --out .collation/<nom>.txt
    python3 scripts/collation.py check --fiche C_Philosophes/X.md [--source ...]…

`dump` enregistre le texte **rendu** d'une page Wikisource (donc le contenu transclus par
`<pages …/>`), avec un repère `@@PAGE n@@` à chaque ancre de page imprimée. Le fichier est ensuite
versionnable : la collation devient reproductible hors ligne, sur le disque.

`check` relit une fiche, extrait chaque bloc `> « … »`, et vérifie **mot à mot** que le texte se
trouve dans une des sources, puis que la page citée (`p. 77`, `p. 250-260`) est bien celle du
passage. Code de sortie 1 si une citation manque ou si la page ne correspond pas.

Pourquoi ce script existe (2026-12-01) — deux échecs réels :

1. **`insource:` ne trouve pas un texte transclus.** Une page de chapitre Wikisource ne contient
   que `<pages index="…" from=… to=…/>` ; son wikitexte est vide. Chercher
   `insource:"rends mon billet"` dans l'espace principal renvoie **0 hit**, alors que le texte
   existe — dans l'espace `Page:` (namespace 104). Un « 0 résultat » n'est donc **pas** une
   preuve d'absence : `srnamespace=104` donne 2 hits sur la même requête.
2. **« collationné » écrit sans collation.** Une fiche peut être juste et malhonnête : les
   citations étaient exactes, la vérification n'avait pas eu lieu. Une règle dans `AGENTS.md` ne
   suffit pas — il faut un contrôle mécanique, exécutable et reproductible.

Usage typique (la chaîne complète, vérifiée le 2026-12-01) :

    python3 scripts/collation.py dump \
        --page "Les Frères Karamazov (trad. Henri Mongault)/V/04" \
        --out .collation/karamazov_mongault_t1_V-04.txt
    python3 scripts/collation.py check --fiche C_Philosophes/Fiodor_Dostoievski.md

Normalisation appliquée des deux côtés : espaces insécables, apostrophes typographiques,
guillemets, espaces avant `; : ! ?`, appels de note `[12]`. Dans une citation, `[…]` et `…`
valent joker (`--no-ellipsis` pour l'interdire).
"""
import argparse
import html
import json
import os
import re
import subprocess
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DEFAULT_SOURCES = os.path.join(ROOT, ".collation")
UA = "vault-philo-collation/1.0 (vérification de citations ; contact local)"

QUOTE_LINE = re.compile(r"^>\s*[«\"]")
PAGE_IN_SOURCE = re.compile(r"@@PAGE\s+(\d+)\s*@@")
PAGE_CLAIM = re.compile(r"\bp\.\s*(\d+)(?:\s*[-–]\s*(\d+))?")


# ----------------------------------------------------------------------------- normalisation
def norm(s, keep_ellipsis=True):
    """Ramène un texte à une forme comparable (casse, espaces, ponctuation typographique)."""
    s = s.replace("\u00a0", " ").replace("\u202f", " ")
    s = s.replace("\u2019", "'").replace("\u2018", "'").replace("\u02bc", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    s = s.replace("\u00ab", '"').replace("\u00bb", '"')
    s = s.replace("\u2014", "-").replace("\u2013", "-")
    s = s.replace("\u2026", "...")
    s = re.sub(r"\[\d+\]", "", s)                 # appels de note du fac-similé
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s+([;:!?,])", r"\1", s)         # « Dieu ; » → « Dieu; »
    s = re.sub(r'"\s+', '"', s)
    s = re.sub(r'\s+"', '"', s)
    s = re.sub(r"\s*\.\.\.\s*", " ... " if keep_ellipsis else " ", s)
    return s.strip().lower()


def matches(needle, haystack, allow_ellipsis=True):
    """Cherche `needle` dans `haystack`, en tolérant les coupures (…) qui séparent des fragments."""
    if not allow_ellipsis or "..." not in needle:
        return haystack.find(needle)
    parts = [p.strip() for p in needle.split("...") if p.strip()]
    pos, start = 0, None
    for part in parts:
        j = haystack.find(part, pos)
        if j < 0:
            return -1
        if start is None:
            start = j
        pos = j + len(part)
    return -1 if start is None else start


# ----------------------------------------------------------------------------- sources
def load_source(path):
    raw = open(path, encoding="utf-8").read()
    pages, cur = [], None
    chunks = []          # (page, texte)
    for part in PAGE_IN_SOURCE.split(raw):
        pass
    # découpage : @@PAGE n@@ sépare les pages
    pieces = PAGE_IN_SOURCE.split(raw)
    # pieces = [avant, n1, texte1, n2, texte2, ...]
    if len(pieces) > 1:
        chunks.append((None, pieces[0]))
        for i in range(1, len(pieces), 2):
            chunks.append((pieces[i], pieces[i + 1] if i + 1 < len(pieces) else ""))
    else:
        chunks.append((None, raw))
    return [(p, norm(t)) for p, t in chunks]


def sources_from_manifest(fiche):
    """Sources déclarées pour cette fiche dans .collation/SOURCES.json (ou None)."""
    chemin = os.path.join(DEFAULT_SOURCES, "SOURCES.json")
    if not os.path.exists(chemin):
        return None
    data = json.load(open(chemin, encoding="utf-8"))
    rel = os.path.relpath(os.path.abspath(fiche), ROOT).replace(os.sep, "/")
    entrees = data.get("fiches", {}).get(rel)
    if not entrees:
        return None
    return [os.path.join(ROOT, e) for e in entrees]


def fiches_declarees():
    """[(fiche relative, [sources absolues])] — ce que la porte de qualité doit contrôler."""
    chemin = os.path.join(DEFAULT_SOURCES, "SOURCES.json")
    if not os.path.exists(chemin):
        return []
    data = json.load(open(chemin, encoding="utf-8"))
    return [(fiche, [os.path.join(ROOT, e) for e in srcs])
            for fiche, srcs in data.get("fiches", {}).items()]


def sources_from_dir(directory):
    if not os.path.isdir(directory):
        return []
    return [os.path.join(directory, f) for f in sorted(os.listdir(directory))
            if f.endswith(".txt")]


# ----------------------------------------------------------------------------- fiche
def quotes_of(fiche_text):
    """Extrait les blocs de citation : (texte, revendication) — la revendication court jusqu'au
    prochain bloc de citation ou la fin de la section."""
    lines = fiche_text.splitlines()
    starts = [i for i, l in enumerate(lines) if QUOTE_LINE.match(l)]
    out = []
    for k, i in enumerate(starts):
        end = starts[k + 1] if k + 1 < len(starts) else len(lines)
        block = "\n".join(lines[i:end])
        body = re.sub(r"^>\s*", "", lines[i])
        body = body.lstrip("«\"")
        if "»" in body:
            quote, claim = body.split("»", 1)
        elif '"' in body[1:]:
            j = body.index('"', 1)
            quote, claim = body[1:j], body[j + 1:]
        else:                                   # citation non fermée sur la ligne : bloc entier
            quote, claim = body, ""
        claim += "\n" + "\n".join(lines[i + 1:end])
        out.append((quote.strip(), claim))
    return out


# ----------------------------------------------------------------------------- dump
def dump(page, out, lang="fr"):
    params = {"action": "parse", "page": page, "prop": "text",
              "format": "json", "formatversion": "2"}
    url = f"https://{lang}.wikisource.org/w/api.php?" + urllib.parse.urlencode(params)
    res = subprocess.run(["curl", "-sS", "--max-time", "60", "-A", UA, url],
                         capture_output=True, text=True)
    if res.returncode != 0 or not res.stdout.strip():
        sys.exit(f"Échec de la requête : {res.stderr.strip()[:200]}")
    try:
        data = json.loads(res.stdout)
    except json.JSONDecodeError:
        sys.exit(f"Réponse non JSON ({len(res.stdout)} o) : {res.stdout[:200]}")
    if "error" in data:
        sys.exit(f"API : {data['error'].get('info')}")
    text = data["parse"]["text"]
    text = re.sub(r"<script.*?</script>", " ", text, flags=re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
    text = re.sub(r'<span class="pagenum ws-pagenum" id="(\d+)"[^>]*>\s*</span></span>',
                  lambda m: f"\n@@PAGE {m.group(1)}@@\n", text)
    text = re.sub(r"<span class=\"pagenum[^>]*>(\d+)</span>", lambda m: f"\n@@PAGE {m.group(1)}@@\n", text)
    # variante it./de.wikisource (ProofreadPage) : l'ancre porte le FOLIO IMPRIMÉ dans id="pagN"
    # (le numéro de scan est dans data-pagenum). Ex. : it.wikisource, Bruno, Dialoghi metafisici 1925.
    text = re.sub(r'<span class="numeropagina ws-noexport noprint" id="pag(\d+)"[^>]*>.*?</span></span></span>',
                  lambda m: f"\n@@PAGE {m.group(1)}@@\n", text, flags=re.S)
    text = html.unescape(re.sub(r"<[^>]+>", "", text))
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    entete = (
        f"# source : https://{lang}.wikisource.org/wiki/{urllib.parse.quote(page.replace(' ', '_'))}\n"
        f"# page Wikisource : {page}\n"
        f"# obtenu par scripts/collation.py dump ; les repères @@PAGE n@@ donnent la page imprimée\n"
        f"# de l'édition transcrite, telle que l'ancre <span class=\"pagenum\" id=\"n\"> la porte.\n"
    )
    open(out, "w", encoding="utf-8").write(entete + text)
    n = len(PAGE_IN_SOURCE.findall(text))
    print(f"{out} — {len(text)} o, {n} repères de page")


# ----------------------------------------------------------------------------- check
def check(fiche, sources, allow_ellipsis=True, verbose=False):
    fiche_text = open(fiche, encoding="utf-8").read()
    quotes = quotes_of(fiche_text)
    if not quotes:
        print(f"{fiche} — aucune citation en bloc (« > … »), rien à contrôler")
        return 0
    loaded = []
    for s in sources:
        if not os.path.exists(s):
            sys.exit(f"source absente : {s}")
        loaded.append((s, load_source(s)))
    print(f"{os.path.basename(fiche)} — {len(quotes)} citation(s), {len(loaded)} source(s)")
    ok = echecs = pages_fausses = sans_page = 0
    for i, (quote, claim) in enumerate(quotes, 1):
        nq = norm(quote, allow_ellipsis)
        found = None
        for name, chunks in loaded:
            for page, text in chunks:
                pos = matches(nq, text, allow_ellipsis)
                if pos >= 0:
                    found = (name, page, pos)
                    break
            if found:
                break
        if not found:
            echecs += 1
            print(f"  ✗ #{i} INTROUVABLE : « {quote[:70]}… »")
            continue
        name, page, _ = found
        m = PAGE_CLAIM.search(claim)
        if not m:
            sans_page += 1
            print(f"  ! #{i} trouvée (source p. {page}) mais AUCUNE page citée dans la fiche")
            continue
        lo = int(m.group(1))
        hi = int(m.group(2)) if m.group(2) else lo
        if page is None:
            print(f"  ! #{i} trouvée, mais la source ne porte aucun repère de page")
            continue
        if lo <= int(page) <= hi:
            ok += 1
            if verbose:
                print(f"  ✓ #{i} p. {page} — « {quote[:60]}… »")
        else:
            pages_fausses += 1
            print(f"  ✗ #{i} PAGE FAUSSE : citée p. {m.group(1)}"
                  + (f"-{m.group(2)}" if m.group(2) else "")
                  + f", trouvée p. {page} — « {quote[:60]}… »")
    print(f"\n  {ok} conforme(s) · {echecs} introuvable(s) · {pages_fausses} page(s) fausse(s)"
          f" · {sans_page} sans page citée")
    if echecs or pages_fausses:
        return 1
    return 0


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0],
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("dump", help="enregistrer le texte rendu d'une page Wikisource")
    d.add_argument("--page", required=True, help="titre exact de la page (sans le préfixe https)")
    d.add_argument("--out", required=True, help="fichier de sortie (.collation/…)")
    d.add_argument("--lang", default="fr", help="code de langue Wikisource (défaut : fr)")

    c = sub.add_parser("check", help="contrôler les citations d'une fiche")
    c.add_argument("--fiche", required=True)
    c.add_argument("--source", action="append", default=[],
                   help="fichier source (répétable) ; par défaut, tout .collation/*.txt")
    c.add_argument("--no-ellipsis", action="store_true", help="refuser les coupures « … »")
    c.add_argument("--verbose", action="store_true")

    g = sub.add_parser("check-all", help="contrôler toutes les fiches du manifeste (porte de qualité)")
    g.add_argument("--no-ellipsis", action="store_true")

    a = ap.parse_args(argv)
    if a.cmd == "dump":
        dump(a.page, a.out, a.lang)
        return 0
    if a.cmd == "check-all":
        fiches = fiches_declarees()
        if not fiches:
            print("Aucune fiche déclarée dans .collation/SOURCES.json — rien à contrôler")
            return 0
        code = 0
        for fiche, srcs in fiches:
            absent = [s for s in srcs if not os.path.exists(s)]
            if absent:
                print(f"✗ {fiche} — source(s) absente(s) : {', '.join(absent)}")
                code = 1
                continue
            code |= check(os.path.join(ROOT, fiche), srcs,
                          allow_ellipsis=not a.no_ellipsis)
            print()
        return code
    sources = a.source or sources_from_manifest(a.fiche) or sources_from_dir(DEFAULT_SOURCES)
    if not sources:
        sys.exit("aucune source : passer --source, ou remplir .collation/ par `dump`")
    return check(a.fiche, sources, allow_ellipsis=not a.no_ellipsis, verbose=a.verbose)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
