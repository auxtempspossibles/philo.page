#!/usr/bin/env python3
"""
Porte stricte de contribution (PR / fiches créées ou modifiées) — coffre Philo.

Contrairement aux garde-fous globaux qui valident tout le corpus existant (429+ fiches),
ce script impose le standard complet sur toute fiche créée ou substantiellement modifiée :
  1. Schéma obligatoire selon le type (Penseur, Œuvre, Concept, Discipline, Tradition)
  2. Section `## Sources` avec >= 2 URLs HTTPS distinctes dont >= 1 domaine autoritaire
     (Wikipedia seule refusée)
  3. Pied de vérification daté (`*Fact-check : AAAA-MM-JJ ...*`)
  4. Maillage interne minimal (>= 3 wikilinks `[[...]]` dont >= 1 hub)
  5. Citations en bloc (`>`) avec locus précis ou statut explicite ; interdiction
     d'annoncer « collationné » sans entrée vérifiée dans `.collation/SOURCES.json`
  6. Propreté éditoriale publique : aucun encart de gestion interne du coffre
     (`Note d'œuvre`, `Note de concept`, `pas de duplication`, `vivent dans ...`),
     aucune section `## À compléter`, aucun titre `## Hubs` (anglicisme interne à remplacer
     par `## Voir aussi`), aucun libellé de lien brut (`[../C_Philosophes/...]`)
  7. Option `--check-urls` : vérification HTTP des URLs (bloque 404/410/DNS inexistant,
     avertit sur 403/429/timeout anti-bot)

Exemption intelligente en mode `--changed` :
  Si une fiche existante (`M`) ne reçoit qu'un simple lien retour bidirectionnel (< 10 lignes
  ajoutées, uniquement des lignes de lien `[[...]]` sans prose ni citation), elle n'est pas
  bloquée rétroactivement pour l'absence d'une section `## Sources`. La même exemption couvre :
  - l'édition de titre / la suppression de liens (une fiche existante dont l'édition ne touche
    que des titres `#…` et des lignes de wikilinks `[[...]]`, < 10 lignes ajoutées) ;
  - le **maillage inline pur** (ex. via `scripts/suggest_links.py`) : chaque ligne modifiée
    ne fait qu'envelopper des mots existants en wikilinks `[[cible|mot]]`, avec un texte
    visible rigoureusement identique avant et après, sans toucher aux citations (`>`), URLs
    ni mentions de collation.
  Dès qu'une ligne de prose, une citation (`>`), une URL ou une affirmation de collation est
  modifiée, ajoutée ou retirée, la fiche est contrôlée en entier. Toute fiche créée (`A`) ou
  substantiellement modifiée passe 100 % des contrôles.

Dossiers classés (les cinq types) :
  Penseur    : C_Philosophes/ , F_Auteurs_Contemporains/
  Œuvre      : D_Oeuvres/
  Concept    : E_Concepts/
  Discipline : B_Disciplines/            (plancher : ## Sources + ## Voir aussi)
  Tradition  : A_Grege_Traditions/       (plancher : ## Sources + ## Voir aussi)

Ne sont pas des fiches (classify_fiche() renvoie None, aucun contrôle) : `_TEMPLATE.md` et
`README.md` (gabarits et documentation de dossier), ainsi que les **hubs** `periode.md` —
synthèses de période qui agrègent les fiches d'un dossier (contexte, courants, figures,
`## Voir aussi`) et ne portent ni `## Sources` ni pied `*Fact-check*` par construction.

Mode corpus et baseline versionnée (`--all`) :
  `--all` contrôle **toutes** les fiches classées du coffre (les cinq types, un seul
  passage de `check_fiche_full()`) et compare le résultat à la baseline versionnée
  `scripts/baseline_fiches.txt` (une ligne par fiche connue non conforme : chemin relatif
  trié, sans compteur, en-tête commenté et daté). Trois catégories en sortie :
    - **nouvelles erreurs** — fiche absente de la baseline et en erreur → code de sortie 1 ;
    - **erreurs connues** — fiche présente dans la baseline → signalées, non bloquantes ;
    - **fiches à retirer** — fiche de la baseline devenue conforme (ou disparue du coffre),
      listées pour être retirées du fichier : c'est le drainage.
  La baseline ne doit que rétrécir : on n'y ajoute jamais une ligne pour faire taire une
  nouvelle erreur.
  `--write-baseline` réécrit le fichier depuis l'état courant (maintenance uniquement :
  la réécriture se relit en revue comme n'importe quel diff versionné).

Usage :
  python3 scripts/pr_check.py --changed [--base origin/main] [--check-urls]
  python3 scripts/pr_check.py --all [--check-urls] [--baseline <fichier>]
  python3 scripts/pr_check.py --all --write-baseline
  python3 scripts/pr_check.py C_Philosophes/Ma_Fiche.md [--check-urls]
  python3 scripts/pr_check.py B_Disciplines/Ethique/Ethique.md [--check-urls]

Code de sortie : 0 si OK, 1 si au moins une erreur (en mode `--all` : au moins une
nouvelle erreur hors baseline).
"""
import argparse
import json
import os
import re
import socket
import subprocess
import sys
import urllib.error
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)
SOURCES_MANIFEST = os.path.join(ROOT, ".collation", "SOURCES.json")
BASELINE_PATH = os.path.join(ROOT, "scripts", "baseline_fiches.txt")
BASELINE_REL = "scripts/baseline_fiches.txt"

THINKER_DIRS = ("C_Philosophes/", "F_Auteurs_Contemporains/")
WORK_DIR = "D_Oeuvres/"
CONCEPT_DIR = "E_Concepts/"
DISCIPLINE_DIR = "B_Disciplines/"
TRADITION_DIR = "A_Grege_Traditions/"

# Dossiers mis sous contrôle par la PR #85 (types `tradition`/`discipline`) : c'est la
# campagne de drainage ouverte, dont la progression est affichée à part du reste du corpus
# (dette historique C_/D_/E_/F_, antérieure à cette mise sous contrôle et hors campagne).
CAMPAIGN_DIRS = (TRADITION_DIR, DISCIPLINE_DIR)
CAMPAIGN_LABEL = "B_/A_"

# Fichiers qui ne sont pas des fiches de contenu : gabarits, docs de dossier et
# hubs de période (`A_Grege_Traditions/<Tradition>/periode.md`) — ces derniers
# agrègent les fiches d'un dossier (contexte, courants, figures fichées,
# `## Voir aussi`) et ne portent ni `## Sources` ni pied daté : les contrôler
# comme des fiches produirait des erreurs de forme sur des documents de synthèse.
NON_FICHE_BASENAMES = ("_TEMPLATE.md", "README.md", "periode.md")

# Domaines de référence autoritaires (primaires + secondaires académiques reconnus)
AUTHORITATIVE_DOMAINS = (
    "plato.stanford.edu",
    "iep.utm.edu",
    "perseus.tufts.edu",
    "archive.org",
    "gallica.bnf.fr",
    "wikisource.org",
    "remacle.org",
    "britannica.com",
    "persee.fr",
    "cairn.info",
    "bnf.fr",
    "wikidata.org",
    "doi.org",
    "philpapers.org",
    "jstor.org",
    "oxfordreference.com",
    "loebclassics.com",
    "topostext.org",
    "gutenberg.org",
    "classiques.uqac.ca",
    "classiques.uqam.ca",
    "universalis.fr",
    "cnrtl.fr",
    "marxists.org",
    "nietzschesource.org",
    "kant.korpora.org",
    "spinozaweb.org",
    "humeonline.org",
    "cambridge.org",
    "oup.com",
    "academic.oup.com",
)

HUB_PREFIXES = (
    "01_Antiquite/", "02_Moyen_Age/", "03_Renaissance/", "04_Modernite/",
    "05_XIXe_Siecle/", "06_Xxe_Siecle/", "07_Contemporain/",
    "A_Grege_Traditions/", "B_Disciplines/", "D_Oeuvres/", "E_Concepts/",
)

URL_RE = re.compile(r"https://[^\s)>\]\"']+")
WIKILINK_RE = re.compile(r"\[\[([^\]|]+)(?:\\?\|[^\]]*)?\]\]")
FACT_CHECK_RE = re.compile(r"\*Fact-check\s*:\s*\d{4}-\d{2}-\d{2}", re.IGNORECASE)
AUTHOR_LINK_RE = re.compile(
    r"Auteur\s*:\s*.*\[\[(?:C_Philosophes|F_Auteurs_Contemporains|A_Grege_Traditions)/",
    re.IGNORECASE,
)

CITATION_STATUS_RE = re.compile(
    r"(?:attesté|collationné|\(attribué|\(paraphrase\)|\(source non vérifiée|"
    r"\(traduit|\(formule)",
    re.IGNORECASE,
)
CITATION_LOCUS_RE = re.compile(
    r"(?:\b\d{3,4}[a-e]\b|§\s*\d|\bfr\.\s*\d|\bfrag\.\s*\d|\bDK\s*\d|"
    r"\blivre\s+[IVX\d]|\bchapitre\s+[IVX\d]|\bch\.\s*[IVX\d]|\bpartie\s+[IVX\d]|"
    r"\bp\.\s*\d|\bt\.\s*[IVX\d]|\bLettre\s+[IVX\d]|\bAphorisme\s+\d|"
    r"\bProp\.\s*\d|\bThèse\s+[IVX\d]|\b[IVX]+,\s*\d+)",
    re.IGNORECASE,
)
COLLATION_CLAIM_RE = re.compile(r"(?<!non\s)(?<!pas\s)\bcollationn[ée]e?s?\b", re.IGNORECASE)

# Propreté éditoriale publique (zéro « cuisine interne » sur les fiches créées/modifiées)
INTERNAL_CALLOUT_RE = re.compile(
    r"^>\s*(?:\*\*(?:Note|Fiche)\s+(?:de\s+|d['’])(?:concept|œuvre|oeuvre|discipline|période|courant|tradition)\*\*"
    r"|.*(?:pas\s+de\s+duplication"
    r"|(?:vivent|vit)\s+dans\s+[^\n]*(?:C_Philosophes|D_Oeuvres|E_Concepts|B_Disciplines|A_Grege_Traditions)"
    r"|Convention\s+du\s+projet"
    r"|Convention\s*:\s*tout\s+penseur\s+déjà\s+fiché))",
    re.IGNORECASE,
)
INTERNAL_TODO_HEADING_RE = re.compile(r"^##\s+À\s+compléter\b", re.IGNORECASE)
INTERNAL_HUBS_HEADING_RE = re.compile(r"^##\s+Hubs\b", re.IGNORECASE)
RAW_FOLDER_LINK_LABEL_RE = re.compile(
    r"(?<!\[)\[(`?(?:\.\./)+(?:0[1-7]_|[A-F]_)?[^\]\n]+|`?(?:0[1-7]_|[A-F]_)[A-Za-z_]+/[^\]\n]*)\]\("
)

UA = "philo-page-quality-gate/1.0 (+https://github.com/auxtempspossibles/philo.page)"


def normalize_url(u):
    return u.rstrip(".,;:)")


def host_matches(host, domain):
    host = host.lower().split(":")[0]
    return host == domain or host.endswith("." + domain)


def is_authoritative(url):
    try:
        host = urllib.parse.urlparse(url).netloc.lower()
    except ValueError:
        return False
    return any(host_matches(host, d) for d in AUTHORITATIVE_DOMAINS)


def is_wikipedia(url):
    try:
        host = urllib.parse.urlparse(url).netloc.lower()
    except ValueError:
        return False
    return host_matches(host, "wikipedia.org")


def load_collation_manifest():
    if not os.path.isfile(SOURCES_MANIFEST):
        return set()
    try:
        data = json.load(open(SOURCES_MANIFEST, encoding="utf-8"))
        return set(data.get("fiches", {}).keys())
    except (OSError, json.JSONDecodeError):
        return set()


def classify_fiche(rel):
    rel = rel.replace(os.sep, "/")
    if not rel.endswith(".md") or os.path.basename(rel) in NON_FICHE_BASENAMES:
        return None
    if rel.startswith(THINKER_DIRS):
        return "thinker"
    if rel.startswith(WORK_DIR):
        return "work"
    if rel.startswith(CONCEPT_DIR):
        return "concept"
    if rel.startswith(DISCIPLINE_DIR):
        return "discipline"
    if rel.startswith(TRADITION_DIR):
        return "tradition"
    return None


def iter_corpus_fiches():
    """Toutes les fiches classées du coffre (les cinq types), chemins relatifs triés.

    Renvoie (fiches, écartés) où `écartés` compte les fichiers Markdown de ces dossiers
    qui ne sont pas des fiches (`_TEMPLATE.md`, `README.md`, hubs `periode.md`) : c'est la
    même règle de classement que partout ailleurs (`classify_fiche()`), aucun contrôle
    n'est dupliqué ni élargi ici.
    """
    fiches, ecartes = [], 0
    for root in (TRADITION_DIR, DISCIPLINE_DIR) + THINKER_DIRS + (WORK_DIR, CONCEPT_DIR):
        base = os.path.join(ROOT, root)
        if not os.path.isdir(base):
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames.sort()
            for name in sorted(filenames):
                rel = os.path.relpath(os.path.join(dirpath, name), ROOT).replace(os.sep, "/")
                if classify_fiche(rel):
                    fiches.append(rel)
                elif name.endswith(".md"):
                    ecartes += 1
    return sorted(fiches), ecartes


def load_baseline(path=BASELINE_PATH):
    """Lit la baseline (un chemin relatif par ligne, `#` = commentaire).

    Renvoie None si le fichier est absent : l'appelant doit alors considérer que rien
    n'est connu (toute erreur est nouvelle), jamais que tout est acquitté.
    """
    if not os.path.isfile(path):
        return None
    fiches = set()
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            fiches.add(line.replace(os.sep, "/"))
    return fiches


def write_baseline(path, fiches):
    """Réécrit la baseline : en-tête commenté et daté + fiches non conformes triées."""
    from datetime import date

    head = (
        "# Baseline de conformité — scripts/pr_check.py --all\n"
        "#\n"
        "# Une ligne par fiche connue NON conforme : chemin relatif à la racine du coffre,\n"
        "# trié, sans compteur (les erreurs sont recalculées à chaque exécution).\n"
        f"# État au {date.today().isoformat()} : {len(fiches)} fiche(s) en erreur.\n"
        "#\n"
        "# Rôle : en mode `--all`, une fiche ABSENTE de ce fichier qui porte au moins une\n"
        "# erreur fait échouer la porte (code 1) — garde-fou contre la dérive. Une fiche\n"
        "# PRÉSENTE ici est signalée mais non bloquante (dette connue). Le drainage consiste\n"
        "# à corriger une fiche, puis à RETIRER sa ligne : `--all` liste les fiches devenues\n"
        "# conformes (« à retirer »). Ce fichier ne doit que rétrécir : ne jamais y ajouter\n"
        "# une ligne pour faire taire une nouvelle erreur.\n"
        "#\n"
        "# Campagne ouverte le 2026-12-14 (issue « Qualité : baseline et mode corpus ») :\n"
        "# B_Disciplines/ + A_Grege_Traditions/ — 27 fiches, 138 erreurs, traitées par lots\n"
        "# d'issues séparés. Le reste du fichier est la dette historique C_/D_/E_/F_,\n"
        "# antérieure à la mise sous contrôle de ces deux dossiers, hors de cette campagne.\n"
        "#\n"
        "# Régénération (maintenance, diff à relire en revue) :\n"
        "#   python3 scripts/pr_check.py --all --write-baseline\n"
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(head)
        for rel in sorted(fiches):
            f.write(rel + "\n")


def parse_sections(text):
    """Renvoie (liste des titres H2 en minuscules, dict {titre_h2: contenu})."""
    sections = {}
    order = []
    cur = "_header"
    buf = []
    for line in text.splitlines():
        if line.startswith("## "):
            sections[cur] = "\n".join(buf)
            cur = line[3:].strip()
            order.append(cur)
            buf = []
        else:
            buf.append(line)
    sections[cur] = "\n".join(buf)
    return order, sections


def has_section_prefix(headers, *prefixes):
    low = [h.lower() for h in headers]
    return any(any(h.startswith(p.lower()) for p in prefixes) for h in low)


def get_section_text(sections, *prefixes):
    parts = []
    for k, v in sections.items():
        if any(k.lower().startswith(p.lower()) for p in prefixes):
            parts.append(v)
    return "\n".join(parts)


def check_http_url(url, timeout=12):
    """Retourne ('ok'|'warn'|'error', detail)."""
    req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": UA})
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return "ok", f"HTTP {resp.status}"
    except urllib.error.HTTPError as e:
        if e.code in (405, 403, 501):
            # Certains serveurs (Wikisource, Britannica, Gallica) refusent HEAD mais acceptent GET
            req_get = urllib.request.Request(
                url, method="GET", headers={"User-Agent": UA, "Range": "bytes=0-1023"}
            )
            try:
                with urllib.request.urlopen(req_get, timeout=timeout) as resp:
                    return "ok", f"HTTP {resp.status}"
            except urllib.error.HTTPError as e2:
                if e2.code in (404, 410):
                    return "error", f"HTTP {e2.code} (introuvable)"
                if e2.code in (403, 429, 503):
                    return "warn", f"HTTP {e2.code} (anti-bot / accès restreint)"
                return "warn", f"HTTP {e2.code}"
            except (urllib.error.URLError, socket.timeout, TimeoutError) as e2:
                return "warn", f"réseau/timeout ({e2})"
        if e.code in (404, 410):
            return "error", f"HTTP {e.code} (introuvable)"
        if e.code in (403, 429, 503):
            return "warn", f"HTTP {e.code} (anti-bot / accès restreint)"
        return "warn", f"HTTP {e.code}"
    except urllib.error.URLError as e:
        reason = e.reason
        if isinstance(reason, socket.gaierror):
            return "error", f"domaine inexistant ({reason})"
        return "warn", f"réseau/timeout ({reason})"
    except (socket.timeout, TimeoutError) as e:
        return "warn", f"timeout ({e})"


def check_citations_strict(rel, text, collated_fiches):
    erreurs = []
    lines = text.splitlines()
    section = None
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("## "):
            section = line[3:].strip()
            i += 1
            continue
        if line.startswith(">") and section == "Citations marquantes":
            start = i + 1
            bloc = []
            while i < len(lines) and lines[i].startswith(">"):
                bloc.append(lines[i])
                i += 1
            corps = "\n".join(bloc)
            if not CITATION_STATUS_RE.search(corps) and not CITATION_LOCUS_RE.search(corps):
                erreurs.append((
                    rel, start,
                    "citation sans locus précis (Bekker/Stephanus/§/p./livre) ni statut explicite "
                    "(attesté / collationné / attribué / paraphrase)",
                ))
            continue
        i += 1

    # Anti-mensonge de collation : si la fiche revendique « collationné(e) »,
    # elle doit être déclarée dans .collation/SOURCES.json
    if COLLATION_CLAIM_RE.search(text) and rel not in collated_fiches:
        erreurs.append((
            rel, 0,
            "mention « collationné(e) » sans entrée dans .collation/SOURCES.json "
            "(versionner la source primaire ou retirer l'affirmation)",
        ))
    return erreurs


def check_public_cleanliness(rel, text):
    """Refuse la « cuisine interne » du coffre dans les fiches créées ou modifiées."""
    erreurs = []
    for lineno, line in enumerate(text.splitlines(), 1):
        if INTERNAL_CALLOUT_RE.search(line):
            erreurs.append((
                rel, lineno,
                "encart interne du coffre interdit dans une fiche publique "
                "(supprimer « Note de concept/œuvre », « vivent dans … », « pas de duplication »)",
            ))
        if INTERNAL_TODO_HEADING_RE.search(line):
            erreurs.append((
                rel, lineno,
                "section interne '## À compléter' interdite dans une fiche publique "
                "(consigner les chantiers ouverts sur GitHub Issues)",
            ))
        if INTERNAL_HUBS_HEADING_RE.search(line):
            erreurs.append((
                rel, lineno,
                "titre '## Hubs' interdit dans une fiche publique : "
                "utiliser '## Voir aussi' à la place",
            ))
        for m in RAW_FOLDER_LINK_LABEL_RE.finditer(line):
            label = m.group(1)
            erreurs.append((
                rel, lineno,
                f"libellé de lien brut exposant l'arborescence ({label}) : "
                "utiliser un wikilink avec libellé humain [[Dossier/Fiche|Libellé]]",
            ))
    return erreurs


def check_titre_unique(rel):
    """Refuse un titre H1 déjà porté par une autre fiche classée du même type (doublon).

    Le conflit est cherché dans le corpus sur disque : un doublon créé par un lot
    multi-fiches (cas Stiegler, 2026-10-15) est bloqué dès la PR. Les homonymies
    légitimes (deux personnes distinctes) ont des titres H1 différents et passent.
    """
    import duplicate_check

    conflits = duplicate_check.same_type_duplicates(rel)
    if not conflits:
        return []
    liste = ", ".join(conflits)
    return [(
        rel, 0,
        f"titre déjà porté par une autre fiche du même type : {liste} "
        "— fusionner le contenu et supprimer le doublon (pas deux fiches)",
    )]


def check_fiche_full(rel, check_urls=False, collated_fiches=None, url_cache=None):
    kind = classify_fiche(rel)
    if not kind:
        return [], []
    if collated_fiches is None:
        collated_fiches = load_collation_manifest()
    if url_cache is None:
        url_cache = {}

    full = os.path.join(ROOT, rel)
    text = open(full, encoding="utf-8").read()
    erreurs, warnings = [], []

    # 1. Titre H1
    first_non_empty = next((l.strip() for l in text.splitlines() if l.strip()), "")
    if not first_non_empty.startswith("# "):
        erreurs.append((rel, 1, "titre principal '# ...' manquant en tête de fiche"))
    else:
        erreurs.extend(check_titre_unique(rel))

    # 2. Schéma de sections par type
    headers, sections = parse_sections(text)
    if kind == "thinker":
        reqs = [
            ("Biographie", ("Biographie",)),
            ("Œuvres majeures", ("Œuvres majeures", "Œuvres", "Oeuvres")),
            ("Idées clés", ("Idées clés", "Idées", "Thèses")),
            ("Citations marquantes", ("Citations marquantes",)),
            ("Liens avec d'autres philosophes", ("Liens", "Voir aussi")),
            ("Sources", ("Sources",)),
        ]
    elif kind == "work":
        reqs = [
            ("Contexte et question", ("Contexte",)),
            ("Thèse et idées clés", ("Thèse", "Idées clés")),
            ("Citations marquantes", ("Citations marquantes",)),
            ("Postérité", ("Postérité", "Réception")),
            ("Sources", ("Sources",)),
            ("Voir aussi", ("Voir aussi", "Liens")),
        ]
        if not AUTHOR_LINK_RE.search(text):
            erreurs.append((rel, 0, "ligne normative 'Auteur : [[C_Philosophes/...]]' manquante"))
    elif kind in ("discipline", "tradition"):
        # Plancher réel de ce que ces fiches font déjà : le développement libre
        # (par période pour une discipline, biographie/œuvres/idées pour une
        # tradition) reste hors schéma ; on n'exige que la source et le maillage
        # final, comme pour un concept. Une fiche de tradition nomme souvent sa
        # section de maillage `## Liens avec d'autres philosophes` ou
        # `## Concepts associés` : les trois intitulés sont acceptés.
        reqs = [
            ("Sources", ("Sources",)),
            ("Voir aussi", ("Voir aussi", "Liens", "Concepts associés")),
        ]
    else:  # concept
        reqs = [
            ("Sources", ("Sources",)),
            ("Voir aussi", ("Voir aussi", "Liens")),
        ]

    for label, prefixes in reqs:
        if not has_section_prefix(headers, *prefixes):
            erreurs.append((rel, 0, f"section obligatoire manquante : '## {label}'"))

    # 3. Pied Fact-check daté
    if not FACT_CHECK_RE.search(text):
        erreurs.append((rel, 0, "pied de vérification manquant : '*Fact-check : AAAA-MM-JJ — ...*'"))

    # 4. Sources HTTPS & domaine autoritaire
    sources_text = get_section_text(sections, "Sources")
    source_urls = sorted({normalize_url(u) for u in URL_RE.findall(sources_text)})
    if len(source_urls) < 2:
        erreurs.append((
            rel, 0,
            f"sources insuffisantes dans '## Sources' : {len(source_urls)} URL HTTPS trouvée(s) (minimum 2)",
        ))
    else:
        auth_urls = [u for u in source_urls if is_authoritative(u)]
        if all(is_wikipedia(u) for u in source_urls):
            erreurs.append((rel, 0, "Wikipedia seule refusée : ajouter au moins une source primaire ou académique (SEP, IEP, Perseus, Archive, Gallica, Wikisource, Britannica…)"))
        elif not auth_urls:
            erreurs.append((
                rel, 0,
                "aucune URL de domaine de référence autoritaire dans '## Sources' "
                "(ex. plato.stanford.edu, iep.utm.edu, perseus.tufts.edu, archive.org, gallica.bnf.fr, wikisource.org, britannica.com…)",
            ))

    # 5. Maillage interne minimal
    links = [m.group(1).strip().rstrip("\\").strip() for m in WIKILINK_RE.finditer(text)]
    links = [l for l in links if l and not l.startswith(("http://", "https://"))]
    unique_links = set(links)
    hub_links = [l for l in unique_links if l.startswith(HUB_PREFIXES)]
    if len(unique_links) < 3:
        erreurs.append((rel, 0, f"maillage interne insuffisant : {len(unique_links)} lien(s) [[...]] (minimum 3)"))
    if not hub_links:
        erreurs.append((rel, 0, "aucun lien vers un hub (période, discipline, concept, œuvre ou tradition)"))

    # 6. Citations strictes + cohérence collation
    erreurs.extend(check_citations_strict(rel, text, collated_fiches))

    # 7. Propreté éditoriale publique (zéro cuisine interne)
    erreurs.extend(check_public_cleanliness(rel, text))

    # 8. Vivacité HTTP des URLs (si --check-urls)
    if check_urls:
        all_urls = sorted({normalize_url(u) for u in URL_RE.findall(text)})
        for u in all_urls:
            if u not in url_cache:
                url_cache[u] = check_http_url(u)
            status, detail = url_cache[u]
            if status == "error":
                erreurs.append((rel, 0, f"URL morte ({detail}) : {u}"))
            elif status == "warn":
                warnings.append((rel, 0, f"URL non vérifiable en CI ({detail}) : {u}"))

    return erreurs, warnings


def git_changed_files(base_ref):
    """Retourne une liste de (status, rel_path, added_lines, removed_lines) pour les fiches modifiées/ajoutées.

    Les deux listes de lignes proviennent du même `git diff -U0` ; une fiche créée (`A`) n'a
    pas de suppression à examiner (`removed_lines` vide).
    """
    # Diff contre base_ref (CI PR) ou contre HEAD + untracked (local)
    entries = {}
    if base_ref:
        cmd = ["git", "diff", "--name-status", "--diff-filter=AM", f"{base_ref}...HEAD"]
        proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        if proc.returncode != 0:
            # Fallback : diff direct si merge-base introuvable
            cmd = ["git", "diff", "--name-status", "--diff-filter=AM", base_ref]
            proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
        for line in proc.stdout.splitlines():
            parts = line.split("\t", 1)
            if len(parts) == 2:
                entries[parts[1].strip()] = parts[0].strip()[0]
    else:
        # Local : changements index + working tree + fichiers non suivis
        for cmd in (
            ["git", "diff", "--name-status", "--diff-filter=AM", "HEAD"],
            ["git", "ls-files", "--others", "--exclude-standard"],
        ):
            proc = subprocess.run(cmd, cwd=ROOT, capture_output=True, text=True)
            for line in proc.stdout.splitlines():
                if "\t" in line:
                    st, p = line.split("\t", 1)
                    entries[p.strip()] = st.strip()[0]
                elif line.strip():
                    entries[line.strip()] = "A"

    results = []
    for rel, st in sorted(entries.items()):
        if not classify_fiche(rel):
            continue
        if not os.path.isfile(os.path.join(ROOT, rel)):
            continue
        added, removed = [], []
        if st == "M":
            diff_cmd = ["git", "diff", "-U0", f"{base_ref}...HEAD" if base_ref else "HEAD", "--", rel]
            dproc = subprocess.run(diff_cmd, cwd=ROOT, capture_output=True, text=True)
            for dl in dproc.stdout.splitlines():
                if dl.startswith("+") and not dl.startswith("+++"):
                    added.append(dl[1:])
                elif dl.startswith("-") and not dl.startswith("---"):
                    removed.append(dl[1:])
        results.append((st, rel, added, removed))
    return results


def _strip_wikilinks_to_text(line):
    """Remplace chaque [[cible|libellé]] (ou [[cible\\|libellé]]) par son texte visible."""
    def _repl(m):
        inner = m.group(1)
        parts = re.split(r"\\?\|", inner, maxsplit=1)
        if len(parts) == 2:
            return parts[1]
        return parts[0].split("/")[-1]
    return re.sub(r"\[\[([^\]]+)\]\]", _repl, line)


def is_inline_linking_only_edit(added_lines, removed_lines):
    """Vrai si le diff d'une fiche existante ne fait qu'envelopper du texte existant en wikilinks.

    Garantit qu'aucun mot visible, aucune citation (`>`), aucune URL et aucune mention
    de collation n'ont été ajoutés ou modifiés : seul le maillage interne change (et reste
    contrôlé par l'étage 1 : liens valides, casse exacte, bidirectionnalité, profondeur).
    """
    if not added_lines or len(added_lines) != len(removed_lines):
        return False
    for old, new in zip(removed_lines, added_lines):
        if old == new:
            continue
        if old.lstrip().startswith(">") or new.lstrip().startswith(">"):
            return False
        if URL_RE.search(old) or URL_RE.search(new):
            return False
        if COLLATION_CLAIM_RE.search(old) or COLLATION_CLAIM_RE.search(new):
            return False
        if len(WIKILINK_RE.findall(new)) <= len(WIKILINK_RE.findall(old)):
            return False
        if _strip_wikilinks_to_text(old) != _strip_wikilinks_to_text(new):
            return False
    return True


def is_backlink_only_edit(added_lines, removed_lines=()):
    """Vrai si l'édition sur une fiche existante ne touche que des titres et des lignes de liens.

    Couvre deux modes de contribution du dépôt : ajouter 1–9 lignes de liens retour, et
    éditer/supprimer des titres et des lignes de liens (par exemple la suppression pure du
    bloc `## Hubs`, qui n'ajoute aucune ligne). Chaque ligne non vide, ajoutée comme
    supprimée, doit être un titre (`#…`) ou contenir un wikilink `[[…]]` ; au moins une ligne
    doit changer et les ajouts restent sous le seuil de 10 lignes non vides. Toute prose,
    citation (`>`), URL ou affirmation de collation ajoutée ou retirée annule l'exemption.
    """
    non_empty = [l.strip() for l in added_lines if l.strip()]
    removed_non_empty = [l.strip() for l in removed_lines if l.strip()]
    if not non_empty and not removed_non_empty:
        return False
    if len(non_empty) >= 10:
        return False
    for l in non_empty + removed_non_empty:
        if l.startswith(">"):
            return False
        if URL_RE.search(l):
            return False
        if COLLATION_CLAIM_RE.search(l):
            return False
        if l.startswith("#"):
            continue
        if "[[" not in l:
            return False
    return True


def run_corpus(args, collated_fiches):
    """Mode `--all` : toutes les fiches classées, comparées à la baseline versionnée."""
    baseline_path = args.baseline or BASELINE_PATH
    known = load_baseline(baseline_path)
    baseline_absente = known is None
    if baseline_absente:
        known = set()

    fiches, ecartes = iter_corpus_fiches()
    url_cache = {}
    par_fiche, warnings = {}, []
    for rel in fiches:
        e, w = check_fiche_full(rel, check_urls=args.check_urls,
                                collated_fiches=collated_fiches, url_cache=url_cache)
        par_fiche[rel] = e
        warnings.extend(w)

    if args.write_baseline:
        write_baseline(baseline_path, [rel for rel, e in par_fiche.items() if e])
        print(f"Baseline réécrite : {os.path.relpath(baseline_path, ROOT).replace(os.sep, '/')}"
              f" — {sum(1 for e in par_fiche.values() if e)} fiche(s) non conforme(s).")
        return 0

    en_erreur = {rel: e for rel, e in par_fiche.items() if e}
    nouvelles = {rel: e for rel, e in en_erreur.items() if rel not in known}
    connues = {rel: e for rel, e in en_erreur.items() if rel in known}
    a_retirer = sorted(known - set(en_erreur))
    nb_err_nouvelles = sum(len(e) for e in nouvelles.values())
    nb_err_connues = sum(len(e) for e in connues.values())

    dans_campagne = lambda rel: rel.startswith(CAMPAIGN_DIRS)
    camp_connues = {rel: e for rel, e in connues.items() if dans_campagne(rel)}
    camp_retirer = [rel for rel in a_retirer if dans_campagne(rel)]
    camp_erreurs = sum(len(e) for e in camp_connues.values())

    print("═" * 66)
    print("PORTE CORPUS (TOUTES LES FICHES CLASSÉES — BASELINE)")
    print("═" * 66)
    print(f"Fiches contrôlées : {len(fiches)}  ·  Gabarits / hubs écartés : {ecartes}")
    print(f"Erreurs : {nb_err_nouvelles + nb_err_connues}  ·  Avertissements : {len(warnings)}")
    print(f"Baseline : {len(known)} fiches, {len(connues)} encore en erreur, {len(a_retirer)} à retirer")
    print(f"Campagne {CAMPAIGN_LABEL} : {len([r for r in known if dans_campagne(r)])} fiches,"
          f" {len(camp_connues)} encore en erreur, {len(camp_retirer)} à retirer,"
          f" {camp_erreurs} erreur(s)")
    print(f"Nouvelles erreurs : {nb_err_nouvelles}"
          f"  (fiches absentes de la baseline — bloquant, {len(nouvelles)} fiche(s))")
    print(f"Erreurs connues : {nb_err_connues}"
          f"  (fiches en baseline — non bloquant, {len(connues)} fiche(s))")
    if baseline_absente:
        print("\nAVERTISSEMENT : baseline absente")
        print(f"  {os.path.relpath(baseline_path, ROOT).replace(os.sep, '/')} — toute erreur compte")
        print("  comme nouvelle. Créer le fichier : python3 scripts/pr_check.py --all --write-baseline")

    if nb_err_nouvelles:
        print("\nNOUVELLES ERREURS (hors baseline — bloquant) :")
        for rel in sorted(nouvelles):
            for r, lineno, msg in nouvelles[rel]:
                loc = f"{r}:{lineno}" if lineno else r
                print(f"  {loc}  {msg}")

    if connues:
        print("\nERREURS CONNUES (baseline — non bloquant) :")
        for rel in sorted(connues):
            print(f"  {rel}  {len(connues[rel])} erreur(s)")
        par_type = {}
        for rel, e in connues.items():
            k = classify_fiche(rel) or "?"
            n, m = par_type.get(k, (0, 0))
            par_type[k] = (n + 1, m + len(e))
        print("\nDécompte par type (erreurs connues) :")
        for k in sorted(par_type):
            n, m = par_type[k]
            print(f"  {k:10s} {n} fiche(s) / {m} erreur(s)")

    if a_retirer:
        print(f"\nFICHES DE LA BASELINE À RETIRER de {BASELINE_REL} :")
        for rel in a_retirer:
            if classify_fiche(rel) and os.path.isfile(os.path.join(ROOT, rel)):
                print(f"  {rel}  (devenue conforme ✓)")
            else:
                print(f"  {rel}  (absente du coffre ou hors périmètre : ligne obsolète)")

    if warnings:
        print("\nAVERTISSEMENTS :")
        for rel, lineno, msg in warnings:
            loc = f"{rel}:{lineno}" if lineno else rel
            print(f"  {loc}  {msg}")

    if nb_err_nouvelles:
        print(f"\n✗ CORPUS — {nb_err_nouvelles} nouvelle(s) erreur(s) sur {len(nouvelles)} fiche(s) "
              f"absente(s) de {BASELINE_REL}")
        return 1
    print(f"\nOK ✓ — 0 nouvelle erreur ; {len(connues)} fiche(s) connue(s) non conforme(s) "
          f"en baseline ({nb_err_connues} erreurs signalées, non bloquantes)")
    return 0


def main(argv):
    ap = argparse.ArgumentParser(description="Porte stricte sur les fiches créées ou modifiées (PR).")
    ap.add_argument("files", nargs="*", help=(
        "Fiches précises à vérifier (mode strict complet) — le type est déduit du dossier : "
        "C_/F_ penseur, D_ œuvre, E_ concept, B_ discipline, A_ tradition"))
    ap.add_argument("--changed", action="store_true", help="Vérifier les fiches ajoutées/modifiées dans git")
    ap.add_argument("--base", default=None, help="Référence git de base pour --changed (ex. origin/main)")
    ap.add_argument("--check-urls", action="store_true", help="Tester la vivacité HTTP des URLs (404/DNS bloquant)")
    ap.add_argument("--all", action="store_true", help=(
        "Mode corpus : contrôler toutes les fiches classées des cinq types et les comparer "
        "à la baseline versionnée (nouvelles erreurs bloquantes, erreurs connues signalées)"))
    ap.add_argument("--baseline", default=None,
                    help=f"Fichier de baseline pour --all (défaut : {BASELINE_REL})")
    ap.add_argument("--write-baseline", action="store_true", help=(
        "Réécrire la baseline depuis l'état courant (maintenance : le diff se relit en revue)"))
    args = ap.parse_args(argv)

    if args.all and (args.changed or args.files):
        ap.error("--all ne se combine ni avec --changed ni avec une liste de fiches")
    if args.write_baseline and not args.all:
        ap.error("--write-baseline exige --all")

    collated_fiches = load_collation_manifest()
    if args.all:
        return run_corpus(args, collated_fiches)

    url_cache = {}
    erreurs, warnings = [], []
    checked, skipped_backlink, skipped_non_fiche = 0, 0, 0

    targets = []
    if args.files:
        for f in args.files:
            rel = os.path.relpath(os.path.abspath(f), ROOT).replace(os.sep, "/")
            # Gabarits, README de dossier et hubs `periode.md` : rien à contrôler,
            # et le compteur ne doit pas les faire passer pour des fiches validées.
            if classify_fiche(rel):
                targets.append(("A", rel, [], []))
            else:
                skipped_non_fiche += 1
    elif args.changed:
        targets = git_changed_files(args.base)
    else:
        ap.print_help()
        return 0

    for st, rel, added, removed in targets:
        if st == "M" and (is_backlink_only_edit(added, removed) or is_inline_linking_only_edit(added, removed)):
            skipped_backlink += 1
            continue
        checked += 1
        e, w = check_fiche_full(rel, check_urls=args.check_urls,
                                collated_fiches=collated_fiches, url_cache=url_cache)
        erreurs.extend(e)
        warnings.extend(w)

    print("═" * 66)
    print("PORTE STRICTE CONTRIBUTION (PR / FICHES MODIFIÉES)")
    print("═" * 66)
    print(f"Fiches contrôlées : {checked}  ·  Retours / maillage seul exemptés : {skipped_backlink}"
          f"  ·  Gabarits / hubs écartés : {skipped_non_fiche}")
    print(f"Erreurs : {len(erreurs)}  ·  Avertissements : {len(warnings)}")

    if erreurs:
        print("\nERREURS :")
        for rel, lineno, msg in erreurs:
            loc = f"{rel}:{lineno}" if lineno else rel
            print(f"  {loc}  {msg}")
    if warnings:
        print("\nAVERTISSEMENTS :")
        for rel, lineno, msg in warnings:
            loc = f"{rel}:{lineno}" if lineno else rel
            print(f"  {loc}  {msg}")

    if not erreurs:
        if checked == 0:
            print("\nOK ✓ — aucune fiche de contenu à contrôler "
                  "(gabarit, README de dossier ou hub `periode.md`) ou diff sans fiche")
        else:
            print("\nOK ✓ — toutes les fiches contrôlées respectent le standard complet")
        return 0
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
