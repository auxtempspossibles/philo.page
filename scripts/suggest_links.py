#!/usr/bin/env python3
"""Détecteur de mentions non liées dans la prose du coffre Philo (lecture seule).

Indexe les titres (et variantes courtes non ambiguës) de toutes les fiches du
coffre dans un trie de mots en O(mots du texte), puis repère la première
occurrence non liée dans la prose courante de chaque fiche (modèle Wikipédia
« première occurrence pertinente »).

Exclut automatiquement :
  - les liens existants ([[...]] et [texte](url)), titres, citations (>),
    blocs de code, URLs et pieds de page ;
  - les sections non narratives (Citations marquantes, Sources, Références,
    Liens avec d'autres philosophes, Voir aussi) ;
  - les auto-liens et les termes ambigus (homonymies signalées via --collisions).

Distingue deux statuts :
  - NOUVEAU : la fiche cible n'est liée nulle part dans le fichier source ;
  - INLINE  : la cible est déjà liée ailleurs (ex. en bas de page), mais pas
              encore dans la prose courante.

Usage :
  python3 scripts/suggest_links.py                            # synthèse sur tout le coffre
  python3 scripts/suggest_links.py C_Philosophes/Platon.md    # détail pour une ou plusieurs fiches
  python3 scripts/suggest_links.py --target C_Philosophes/Plotin.md  # rétro-maillage vers une cible
  python3 scripts/suggest_links.py C_Philosophes/Platon.md --diff    # prévisualiser le patch unifié
  python3 scripts/suggest_links.py C_Philosophes/Platon.md -i        # validation interactive lien par lien
  python3 scripts/suggest_links.py C_Philosophes/Platon.md --apply   # appliquer les suggestions sûres
  python3 scripts/suggest_links.py --only-new                 # uniquement les liens absents partout
  python3 scripts/suggest_links.py --types penseurs,oeuvres   # filtrer par catégorie de cible
  python3 scripts/suggest_links.py --include-common           # inclure les concepts-mots courants
  python3 scripts/suggest_links.py --collisions               # lister les homonymies de l'index
  python3 scripts/suggest_links.py --json                     # sortie JSON
"""

from __future__ import annotations

import argparse
import collections
import dataclasses
import difflib
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
if SCRIPTS not in sys.path:
    sys.path.insert(0, SCRIPTS)

ROOTS = [
    "01_Antiquite",
    "02_Moyen_Age",
    "03_Renaissance",
    "04_Modernite",
    "05_XIXe_Siecle",
    "06_Xxe_Siecle",
    "07_Contemporain",
    "A_Grege_Traditions",
    "B_Disciplines",
    "C_Philosophes",
    "D_Oeuvres",
    "E_Concepts",
    "F_Auteurs_Contemporains",
]

THINKER_ROOTS = {"C_Philosophes", "F_Auteurs_Contemporains"}

# Sections exclues de la détection en prose (citations primaires, sources, listes de liens).
EXCLUDED_H2_RE = re.compile(
    r"^##\s+(?:"
    r"Sources(?:\s|$)|"
    r"Références(?:\s|$)|"
    r"Citations\s+marquantes(?:\s|$)|"
    r"Liens\s+avec\s+d['’]autres\s+philosophes(?:\s|$)|"
    r"Voir\s+aussi(?:\s|$)|"
    r"À\s+compléter(?:\s|$)"
    r")",
    re.IGNORECASE,
)

WORKS_TABLE_H2_RE = re.compile(
    r"^##\s+Œuvres\s+(?:majeures|principales)\b",
    re.IGNORECASE,
)

FOOTER_LINE_RE = re.compile(
    r"^\*(?:Créée|Enrichie|Fact-check|Source\s+de\s+première\s+ébau[a-z]+|"
    r"Mise\s+à\s+jour|Dernière\s+mise\s+à\s+jour)\b",
    re.IGNORECASE,
)

WIKILINK_RE = re.compile(r"\[\[(.*?)\]\]")
MDLINK_RE = re.compile(r"(?<!\!)\[[^\]]*\]\(([^)]*)\)")
INLINE_CODE_RE = re.compile(r"`[^`]*`")
URL_RE = re.compile(r"https?://\S+")
HTML_TAG_RE = re.compile(r"<[^>]+>")
ITALIC_RE = re.compile(r"(?<!\*)\*(?!\*)([^*\n]+?)(?<!\*)\*(?!\*)")

# Tokenizer de mots (garde les traits d'union internes : Jean-Paul, Merleau-Ponty, post-vérité).
TOKEN_RE = re.compile(
    r"[0-9A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+(?:-[0-9A-Za-zÀ-ÖØ-öø-ÿŒœÆæ]+)*"
)

# Séparateur autorisé entre deux tokens consécutifs d'un même terme multi-mots.
ALLOWED_GAP_RE = re.compile(r"^(?:\s+|['’]\s*|\s*-\s*)$")

# Particules indiquant un toponyme ou prédicat médiéval/antique (« d'Hippone », « de Milet »)
# dont le dernier mot ne doit pas être extrait seul comme nom de famille.
PLACE_PREPOSITIONS = {"de", "du", "des", "d", "von", "van", "della", "da", "di"}

# Noms courts de penseurs qui coïncident avec des mots courants (anglais ou français)
# ou prénoms trop ambigus pour être indexés seuls sans prénom.
STOP_SURNAMES = {
    "more",      # anglais « more » (Thomas More)
    "said",      # anglais « said » (Edward Said)
    "bruno",     # prénom de Bruno Latour vs Giordano Bruno
    "simon",     # prénom courant
    "alain",     # prénom courant (hors nom complet)
    "james",     # prénom courant (William James)
    "mill",      # parfois mot anglais
    "marc",      # prénom
    "paul",      # prénom
    "jean",      # prénom
    "pierre",    # prénom
    "thomas",    # prénom
    "charles",   # prénom
    "louis",     # prénom
    "henri",     # prénom
    "martin",    # prénom
    "david",     # prénom
    "john",      # prénom
    "gilles",    # prénom
    "michel",    # prénom
    "guy",       # prénom
    "han",       # dynastie Han (Han Fei)
    "fei",       # trop court
}

# Concepts d'un seul mot qui sont aussi des noms communs très fréquents en français :
# classés en confiance « moyenne » (affichés seulement avec --include-common)
# afin de garder la sortie par défaut propre et directement exploitable.
COMMON_FRENCH_CONCEPTS = {
    "alignement",
    "bien",
    "communs",
    "connaissance",
    "conscience",
    "correspondance",
    "differend",
    "duree",
    "espace",
    "etre",
    "forme",
    "histoire",
    "idee",
    "joie",
    "justice",
    "langage",
    "liberte",
    "matiere",
    "memoire",
    "methode",
    "mort",
    "musique",
    "mystere",
    "nature",
    "neant",
    "observation",
    "pouvoir",
    "progres",
    "raison",
    "responsabilite",
    "reve",
    "savoir",
    "surveillance",
    "symbole",
    "temps",
    "tolerance",
    "travail",
    "verite",
}

LEADING_ARTICLE_RE = re.compile(r"^(?:l['’]|la\s+|le\s+|les\s+|du\s+|des\s+)", re.IGNORECASE)


def normalize_token(text: str) -> str:
    """Normalise un mot : minuscules, sans diacritiques, ligatures dépliées."""
    text = text.replace("Œ", "Oe").replace("œ", "oe").replace("Æ", "Ae").replace("æ", "ae")
    nfd = unicodedata.normalize("NFD", text)
    stripped = "".join(ch for ch in nfd if unicodedata.category(ch) != "Mn")
    return stripped.lower()


def tokenize(text: str) -> list[tuple[int, int, str, str]]:
    """Renvoie [(start, end, raw, norm), ...] pour chaque token du texte."""
    out = []
    for m in TOKEN_RE.finditer(text):
        raw = m.group(0)
        out.append((m.start(), m.end(), raw, normalize_token(raw)))
    return out


def term_tokens(phrase: str) -> tuple[str, ...]:
    """Convertit une expression en tuple de tokens normalisés."""
    return tuple(norm for _, _, _, norm in tokenize(phrase))


def strip_markdown_inline(text: str) -> str:
    text = WIKILINK_RE.sub(lambda m: m.group(1).split("|")[-1], text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("*", "").replace("`", "")
    return re.sub(r"\s+", " ", text).strip()


def read_h1(abs_path: str, rel_slug: str) -> str:
    with open(abs_path, encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("# "):
                return strip_markdown_inline(line[2:].strip())
    return os.path.basename(rel_slug).replace("_", " ")


def category_of(rel_path: str) -> str | None:
    """Classe une fiche en : penseurs, oeuvres, concepts, disciplines, periodes, traditions."""
    parts = rel_path.split("/")
    root = parts[0]
    base = os.path.basename(rel_path)
    if root in THINKER_ROOTS:
        return "penseurs"
    if root == "A_Grege_Traditions":
        return "traditions" if base == "periode.md" else "penseurs"
    if root == "D_Oeuvres":
        return "oeuvres"
    if root == "E_Concepts":
        return "concepts"
    if root == "B_Disciplines":
        return "disciplines"
    if re.match(r"^0\d_", root):
        return "periodes"
    return None


@dataclasses.dataclass(frozen=True)
class TargetEntry:
    slug: str            # ex. C_Philosophes/Platon
    rel_path: str        # ex. C_Philosophes/Platon.md
    category: str        # penseurs | oeuvres | concepts | disciplines | periodes | traditions
    title: str           # titre H1 nettoyé


@dataclasses.dataclass(frozen=True)
class TermRule:
    tokens: tuple[str, ...]
    target: TargetEntry
    confidence: str      # "haute" | "moyenne"
    require_cap: bool    # exige une majuscule au 1er token dans le texte
    require_italic: bool # exige d'apparaître en italique (*...*) dans le texte


@dataclasses.dataclass
class Suggestion:
    source_path: str
    line_no: int
    start: int
    end: int
    matched_text: str
    target_slug: str
    target_title: str
    target_category: str
    status: str          # "NOUVEAU" | "INLINE"
    confidence: str      # "haute" | "moyenne"
    wikilink: str
    context: str
    needs_hub_return: bool = False


def extract_term_candidates(entry: TargetEntry) -> list[TermRule]:
    """Dérive les formes de surface à indexer pour une fiche donnée."""
    rules: list[TermRule] = []
    seen: set[tuple[tuple[str, ...], bool]] = set()

    def add(
        phrase: str,
        *,
        confidence: str = "haute",
        require_cap: bool = False,
        require_italic: bool = False,
    ) -> None:
        toks = term_tokens(phrase)
        if not toks:
            return
        # Éviter les tokens trop courts (<= 2 lettres) seuls
        if len(toks) == 1 and len(toks[0]) <= 2:
            return
        key = (toks, require_italic)
        if key in seen:
            return
        seen.add(key)
        rules.append(
            TermRule(
                tokens=toks,
                target=entry,
                confidence=confidence,
                require_cap=require_cap,
                require_italic=require_italic,
            )
        )

    title = entry.title
    cat = entry.category
    stem = os.path.basename(entry.slug)

    if cat == "penseurs":
        # Retirer parenthèses finales (ex. « Confucius (Kong Fuzi) », « Edward S. Herman (1925–2017) »)
        paren_matches = re.findall(r"\(([^)]+)\)", title)
        clean_name = re.sub(r"\s*\([^)]*\)", "", title).strip()
        clean_name = re.sub(r"\s*[—–]\s*.*$", "", clean_name).strip()

        # Forme complète (toujours haute confiance, majuscule requise)
        add(clean_name, confidence="haute", require_cap=True)

        # Alias explicites courts entre parenthèses (ex. « Ibn Rushd », « Ibn Sina », « Lao Tseu », « Kong Fuzi »)
        for p in paren_matches:
            # Ignorer les parenthèses contenant des dates, virgules multiples ou citations
            if re.search(r"\d|«|»|dit\b|baron\b|s\.", p):
                continue
            for part in p.split(","):
                cand = part.strip()
                # Ignorer les idéogrammes purs ou alias trop longs
                if not cand or not re.search(r"[A-Za-zÀ-ÖØ-öø-ÿ]", cand):
                    continue
                ctoks = term_tokens(cand)
                if 1 <= len(ctoks) <= 3 and ctoks[0] not in STOP_SURNAMES:
                    if not (len(ctoks) == 1 and ctoks[0] in STOP_SURNAMES):
                        # Éviter « Le Bouddha » -> aussi « Bouddha »
                        add(cand, confidence="haute", require_cap=True)
                        no_art = LEADING_ARTICLE_RE.sub("", cand).strip()
                        if no_art != cand:
                            add(no_art, confidence="haute", require_cap=True)

        # Nom court issu du nom de fichier (ex. Bergson.md, Parmenide.md, D_Alembert.md, Saint_Simon.md)
        stem_human = stem.replace("_", " ")
        stem_toks = term_tokens(stem_human)
        if stem_toks:
            if len(stem_toks) == 1:
                if stem_toks[0] not in STOP_SURNAMES:
                    add(stem_human, confidence="haute", require_cap=True)
            elif len(stem_toks) == 2 and stem_toks[0] in ("d", "de", "du", "al", "ibn", "saint"):
                # ex. d'Alembert, Saint-Simon, Ibn Khaldoun, Al-Ghazali
                add(stem_human, confidence="haute", require_cap=True)

        # Nom de famille (dernier token) pour « Prénom Nom » sans préposition de lieu
        name_toks = term_tokens(clean_name)
        if len(name_toks) >= 2:
            has_place_prep = any(t in PLACE_PREPOSITIONS for t in name_toks[1:-1])
            last = name_toks[-1]
            if not has_place_prep and last not in STOP_SURNAMES and len(last) >= 4:
                # Ne pas extraire le dernier mot de « Han Fei » / « Laozi » / noms composés non occidentaux courts
                if name_toks[0] not in ("ibn", "al", "abu", "han", "lao", "zhuang", "wang", "mo"):
                    add(last, confidence="haute", require_cap=True)
            elif has_place_prep:
                # Cas « Parménide d'Élée », « Héraclite d'Éphèse », « Thalès de Milet » :
                # le premier token est déjà souvent le stem, sinon pour « Michel de Montaigne » / « Simone de Beauvoir »
                # le nom de famille est après « de » uniquement si le stem correspond ou si « Simone de Beauvoir »
                if name_toks[0] == stem_toks[0] and name_toks[0] not in STOP_SURNAMES and len(name_toks[0]) >= 4:
                    add(name_toks[0], confidence="haute", require_cap=True)

    elif cat == "oeuvres":
        # Retirer parenthèses (date, titre original, auteur) et suffixe « — Auteur »
        clean = re.sub(r"\s*[—–]\s*.*$", "", title).strip()
        clean = re.sub(r"\s*\([^)]*\)", "", clean).strip()
        clean = clean.replace("«", "").replace("»", "").strip()
        if not clean or normalize_token(clean) == "fragments":
            return rules

        toks = term_tokens(clean)
        no_art = LEADING_ARTICLE_RE.sub("", clean).strip()
        no_art_toks = term_tokens(no_art)

        # Un titre court d'un seul mot de contenu (ex. « La Métaphysique », « L'Éthique »,
        # « La Politique », « Le Prince », « La République », « Les Pensées », « De l'âme »)
        # coïncide avec des syntagmes courants en français : exiger l'italique (*...*).
        is_short_ambiguous = (
            len(no_art_toks) <= 1
            or (len(toks) <= 3 and toks[0] in ("de", "du", "des", "sur") and len(no_art_toks) <= 2)
        )

        if is_short_ambiguous:
            add(clean, confidence="haute", require_cap=False, require_italic=True)
            if no_art != clean and no_art_toks:
                add(no_art, confidence="haute", require_cap=True, require_italic=True)
        else:
            # Titre multi-mots distinctif (ex. « Critique de la Raison pure », « Être et temps ») :
            # accepté en italique OU avec majuscule (évite « dans l'espace public » en minuscules).
            add(clean, confidence="haute", require_cap=True, require_italic=False)
            add(clean, confidence="haute", require_cap=False, require_italic=True)
            if no_art != clean and len(no_art_toks) >= 2:
                add(no_art, confidence="haute", require_cap=True, require_italic=False)
                add(no_art, confidence="haute", require_cap=False, require_italic=True)

    elif cat == "disciplines":
        clean = re.sub(r"\s*\(discipline\)\s*$", "", title, flags=re.IGNORECASE).strip()
        no_art = LEADING_ARTICLE_RE.sub("", clean).strip()
        if no_art:
            add(no_art, confidence="haute", require_cap=False)

    elif cat == "concepts":
        clean = re.sub(r"\s*\(concept\)\s*$", "", title, flags=re.IGNORECASE).strip()
        clean = clean.replace("_", " ").strip()
        no_art = LEADING_ARTICLE_RE.sub("", clean).strip()
        if not no_art:
            return rules
        toks = term_tokens(no_art)
        if len(toks) == 1 and toks[0] in COMMON_FRENCH_CONCEPTS:
            add(no_art, confidence="moyenne", require_cap=False)
        else:
            add(no_art, confidence="haute", require_cap=False)

    return rules


class LinkIndex:
    """Index de termes en trie de mots : O(mots du texte) à la recherche."""

    def __init__(self) -> None:
        self.entries_by_slug: dict[str, TargetEntry] = {}
        self.lower_slug_map: dict[str, str] = {}
        # trie[token] -> {"_rules": [TermRule, ...], next_token: ...}
        self.trie: dict = {}
        self.collisions: dict[tuple[str, ...], list[TargetEntry]] = {}
        self._outgoing_cache: dict[str, set[str]] = {}
        self._root: str = ROOT

    def build(self, root: str) -> None:
        self._root = root
        raw_rules_by_key: dict[tuple[tuple[str, ...], bool], list[TermRule]] = collections.defaultdict(list)

        for folder in ROOTS:
            abs_dir = os.path.join(root, folder)
            if not os.path.isdir(abs_dir):
                continue
            for dp, _, fs in os.walk(abs_dir):
                if ".git" in dp:
                    continue
                for f in sorted(fs):
                    if not f.endswith(".md") or f == "_TEMPLATE.md":
                        continue
                    abs_path = os.path.join(dp, f)
                    rel_path = os.path.relpath(abs_path, root).replace(os.sep, "/")
                    slug = rel_path[:-3]
                    cat = category_of(rel_path)
                    if not cat:
                        continue
                    title = read_h1(abs_path, slug)
                    entry = TargetEntry(slug=slug, rel_path=rel_path, category=cat, title=title)
                    self.entries_by_slug[slug] = entry
                    self.lower_slug_map[slug.lower()] = slug

                    for rule in extract_term_candidates(entry):
                        raw_rules_by_key[(rule.tokens, rule.require_italic)].append(rule)

        # Résolution des collisions sur une même clé (tokens, require_italic)
        for (toks, req_it), rules in raw_rules_by_key.items():
            # Dédupliquer par slug cible
            by_slug: dict[str, TermRule] = {}
            for r in rules:
                by_slug.setdefault(r.target.slug, r)
            unique_rules = list(by_slug.values())

            if len(unique_rules) == 1:
                self._insert(unique_rules[0])
                continue

            # Collision entre une œuvre et un concept/penseur :
            # on résout par le contexte typographique (italique -> œuvre, romain -> concept/penseur).
            cats = {r.target.category for r in unique_rules}
            oeuvres = [r for r in unique_rules if r.target.category == "oeuvres"]
            non_oeuvres = [r for r in unique_rules if r.target.category != "oeuvres"]
            if len(oeuvres) == 1 and len(non_oeuvres) == 1 and not req_it:
                o_rule = dataclasses.replace(oeuvres[0], require_italic=True)
                self._insert(o_rule)
                self._insert(non_oeuvres[0])
                continue

            # Vraie homonymie (ex. 2 Huxley, 2 Stiegler, Ethique discipline vs concept) :
            # on ne devine pas, on l'enregistre dans self.collisions.
            self.collisions[toks] = [r.target for r in unique_rules]

    def _insert(self, rule: TermRule) -> None:
        node = self.trie
        for tok in rule.tokens:
            node = node.setdefault(tok, {})
        node.setdefault("_rules", []).append(rule)

    def resolve_wikilink(self, raw_target: str, from_rel_path: str) -> str | None:
        """Résout une cible [[...]] en slug canonique du coffre (compatible verify_links.py)."""
        target = raw_target.split("#", 1)[0].strip().rstrip("\\").strip()
        if not target or target.startswith(("http://", "https://")):
            return None
        if target.endswith(".md"):
            target = target[:-3]
        target = target.rstrip("/")

        candidates = []
        if not target.startswith((".", "/")):
            candidates.append(target)
        from_dir = os.path.dirname(from_rel_path)
        rel_norm = os.path.normpath(os.path.join(from_dir, target)).replace(os.sep, "/")
        candidates.append(rel_norm)

        for cand in candidates:
            if cand in self.entries_by_slug:
                return cand
            ci = self.lower_slug_map.get(cand.lower())
            if ci:
                return ci
            nested = f"{cand}/{os.path.basename(cand)}"
            if nested in self.entries_by_slug:
                return nested
            nested_ci = self.lower_slug_map.get(nested.lower())
            if nested_ci:
                return nested_ci
        return None

    def outgoing_slugs_of(self, slug: str) -> set[str]:
        """Retourne l'ensemble des slugs liés par `slug` (mis en cache à la demande)."""
        cached = self._outgoing_cache.get(slug)
        if cached is not None:
            return cached
        entry = self.entries_by_slug.get(slug)
        if not entry:
            self._outgoing_cache[slug] = set()
            return set()
        abs_p = os.path.join(self._root, entry.rel_path)
        try:
            with open(abs_p, encoding="utf-8") as fh:
                text = fh.read()
        except OSError:
            self._outgoing_cache[slug] = set()
            return set()
        linked, _ = extract_all_linked_slugs(text, entry.rel_path, self)
        self._outgoing_cache[slug] = linked
        return linked

    def requires_hub_return(self, source_slug: str, target_slug: str, status: str) -> bool:
        """True si ajouter ce lien exigerait un lien retour selon verify_links.py --bidirectional."""
        if status != "NOUVEAU":
            return False
        source_root = source_slug.split("/", 1)[0]
        if source_root in THINKER_ROOTS:
            return False
        if not target_slug.startswith("C_Philosophes/"):
            return False
        return source_slug not in self.outgoing_slugs_of(target_slug)


def masked_spans(line: str) -> list[tuple[int, int]]:
    """Renvoie les intervalles [start, end) à ne jamais modifier dans une ligne Markdown."""
    spans: list[tuple[int, int]] = []
    for regex in (WIKILINK_RE, MDLINK_RE, INLINE_CODE_RE, URL_RE, HTML_TAG_RE):
        for m in regex.finditer(line):
            spans.append((m.start(), m.end()))
    return spans


def italic_spans(line: str) -> list[tuple[int, int]]:
    """Renvoie les intervalles [start, end) du texte en italique (*...*)."""
    return [(m.start(1), m.end(1)) for m in ITALIC_RE.finditer(line)]


def overlaps_any(start: int, end: int, spans: list[tuple[int, int]]) -> bool:
    for s, e in spans:
        if start < e and end > s:
            return True
    return False


def matches_italic_title(line: str, start: int, end: int, spans: list[tuple[int, int]]) -> bool:
    """Vérifie que [start, end) constitue le titre d'un span italique (pas un sous-morceau
    d'un titre plus long comme « *Introduction à la métaphysique* »)."""
    for s, e in spans:
        if start >= s and end <= e:
            before = line[s:start].strip()
            after = line[end:e].strip()
            before_ok = (not before) or bool(re.fullmatch(r"(?:l['’]|la|le|les|du|des)", before, re.IGNORECASE))
            after_ok = (not after) or bool(re.fullmatch(r"[,.;:!?]+", after))
            if before_ok and after_ok:
                return True
    return False


def extract_all_linked_slugs(text: str, rel_path: str, index: LinkIndex) -> tuple[set[str], set[str]]:
    """Renvoie (liens_partout_dans_la_fiche, liens_dans_la_prose_courante)."""
    all_linked: set[str] = set()
    prose_linked: set[str] = set()

    in_code = False
    in_excluded_section = False

    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if stripped.startswith("## "):
            in_excluded_section = bool(EXCLUDED_H2_RE.match(stripped))

        for m in WIKILINK_RE.finditer(line):
            raw_target = m.group(1).split("|", 1)[0].strip().rstrip("\\").strip()
            slug = index.resolve_wikilink(raw_target, rel_path)
            if slug:
                all_linked.add(slug)
                if not in_excluded_section and not stripped.startswith((">", "#")):
                    prose_linked.add(slug)

        for m in MDLINK_RE.finditer(line):
            href = m.group(1).strip()
            if href and not href.startswith(("http://", "https://", "mailto:", "#")):
                slug = index.resolve_wikilink(href, rel_path)
                if slug:
                    all_linked.add(slug)
                    if not in_excluded_section and not stripped.startswith((">", "#")):
                        prose_linked.add(slug)

    return all_linked, prose_linked


def format_context(line: str, start: int, end: int, radius: int = 38) -> str:
    left = max(0, start - radius)
    right = min(len(line), end + radius)
    prefix = "…" if left > 0 else ""
    suffix = "…" if right < len(line) else ""
    snippet = f"{line[left:start]}[{line[start:end]}]{line[end:right]}"
    return prefix + re.sub(r"\s+", " ", snippet).strip() + suffix


def scan_file(
    abs_path: str,
    rel_path: str,
    index: LinkIndex,
    *,
    allowed_types: set[str],
    include_common: bool,
    only_new: bool,
    filter_targets: set[str] | None = None,
) -> list[Suggestion]:
    """Scanne une fiche et renvoie la première suggestion pertinente par cible."""
    with open(abs_path, encoding="utf-8") as fh:
        text = fh.read()

    source_slug = rel_path[:-3]
    all_linked, prose_linked = extract_all_linked_slugs(text, rel_path, index)
    suggested_slugs: set[str] = set()
    suggestions: list[Suggestion] = []

    in_code = False
    in_excluded_section = False
    in_works_table_section = False

    for line_no, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if stripped.startswith("## "):
            in_excluded_section = bool(EXCLUDED_H2_RE.match(stripped))
            in_works_table_section = bool(WORKS_TABLE_H2_RE.match(stripped))
            continue
        if in_excluded_section:
            continue
        if not stripped or stripped.startswith(("#", ">", "---")) or FOOTER_LINE_RE.match(stripped):
            continue

        is_table_line = stripped.startswith("|")
        # Dans « ## Œuvres majeures », la 1re colonne du tableau contient les titres
        # d'œuvres de l'auteur (ex. « | Parménide | ») : ne pas y suggérer un penseur.
        first_col_end = -1
        if in_works_table_section and is_table_line:
            p1 = line.find("|")
            p2 = line.find("|", p1 + 1) if p1 != -1 else -1
            if p2 != -1:
                first_col_end = p2

        masks = masked_spans(line)
        italics = italic_spans(line)
        toks = tokenize(line)
        n = len(toks)
        i = 0

        while i < n:
            t_start, t_end, _, t_norm = toks[i]
            if overlaps_any(t_start, t_end, masks):
                i += 1
                continue

            node = index.trie.get(t_norm)
            if node is None:
                i += 1
                continue

            # Descente dans le trie pour trouver le match le plus long valide
            best_match: tuple[int, TermRule] | None = None
            j = i
            curr = node

            while True:
                m_start = toks[i][0]
                m_end = toks[j][1]
                rules: list[TermRule] | None = curr.get("_rules")
                if rules and not overlaps_any(m_start, m_end, masks):
                    is_it_title = matches_italic_title(line, m_start, m_end, italics)
                    # Pour les titres avec article initial (« L'Espace public »), vérifier
                    # aussi la majuscule du premier mot significatif afin d'éviter « L'espace public ».
                    first_raw = toks[i][2]
                    if toks[i][3] in ("l", "la", "le", "les", "du", "des") and j > i:
                        is_cap = toks[i + 1][2][0].isupper()
                    else:
                        is_cap = first_raw[0].isupper()

                    # Préférer la règle italique si on est sur un titre en italique, sinon la règle standard
                    chosen: TermRule | None = None
                    for r in rules:
                        if r.require_italic and not is_it_title:
                            continue
                        if r.require_cap and not is_cap:
                            continue
                        if not r.require_italic and is_it_title and any(
                            other.require_italic for other in rules
                        ):
                            continue
                        chosen = r
                        break

                    if chosen is not None:
                        best_match = (j, chosen)

                # Avancer au token suivant si l'écart intermédiaire est propre (espace / apostrophe / tiret)
                if j + 1 >= n:
                    break
                gap = line[toks[j][1] : toks[j + 1][0]]
                if not ALLOWED_GAP_RE.match(gap):
                    break
                next_norm = toks[j + 1][3]
                if next_norm not in curr:
                    break
                j += 1
                curr = curr[next_norm]

            if best_match is None:
                i += 1
                continue

            end_idx, rule = best_match
            target = rule.target
            m_start = toks[i][0]
            m_end = toks[end_idx][1]
            i = end_idx + 1  # consommer le match le plus long

            # Filtres éditoriaux
            if target.slug == source_slug:
                continue
            if first_col_end != -1 and m_end <= first_col_end and target.category == "penseurs":
                continue
            if target.slug in prose_linked or target.slug in suggested_slugs:
                continue
            if target.category not in allowed_types:
                continue
            if not include_common and rule.confidence != "haute":
                continue
            if filter_targets is not None and target.slug not in filter_targets:
                continue

            status = "INLINE" if target.slug in all_linked else "NOUVEAU"
            if only_new and status != "NOUVEAU":
                continue

            matched_raw = line[m_start:m_end]
            pipe = r"\|" if is_table_line else "|"
            needs_return = index.requires_hub_return(source_slug, target.slug, status)
            suggested_slugs.add(target.slug)
            suggestions.append(
                Suggestion(
                    source_path=rel_path,
                    line_no=line_no,
                    start=m_start,
                    end=m_end,
                    matched_text=matched_raw,
                    target_slug=target.slug,
                    target_title=target.title,
                    target_category=target.category,
                    status=status,
                    confidence=rule.confidence,
                    wikilink=f"[[{target.slug}{pipe}{matched_raw}]]",
                    context=format_context(line, m_start, m_end),
                    needs_hub_return=needs_return,
                )
            )

    return suggestions


def apply_suggestions_to_text(original: str, accepted: list[Suggestion]) -> str:
    """Applique une liste de suggestions validées sans déplacer les offsets (droite → gauche)."""
    if not accepted:
        return original
    by_line: dict[int, list[Suggestion]] = collections.defaultdict(list)
    for s in accepted:
        by_line[s.line_no].append(s)

    lines = original.splitlines(keepends=True)
    for line_no, sugs in by_line.items():
        idx = line_no - 1
        if idx < 0 or idx >= len(lines):
            continue
        line = lines[idx]
        # Remplacer de droite à gauche pour préserver les indices sur la même ligne
        for s in sorted(sugs, key=lambda x: x.start, reverse=True):
            if line[s.start : s.end] == s.matched_text:
                line = line[: s.start] + s.wikilink + line[s.end :]
        lines[idx] = line
    return "".join(lines)


def render_unified_diff(rel_path: str, before: str, after: str) -> str:
    return "".join(
        difflib.unified_diff(
            before.splitlines(keepends=True),
            after.splitlines(keepends=True),
            fromfile=f"a/{rel_path}",
            tofile=f"b/{rel_path}",
        )
    )


def run_interactive(
    by_source: dict[str, list[Suggestion]],
    abs_by_rel: dict[str, str],
) -> tuple[int, int]:
    """Validation interactive lien par lien. Renvoie (nb_fichiers_modifiés, nb_liens_appliqués)."""
    files_changed = 0
    links_applied = 0
    quit_all = False

    for rel_p in sorted(by_source):
        if quit_all:
            break
        sugs = by_source[rel_p]
        accepted: list[Suggestion] = []
        accept_rest_of_file = False

        print(f"\n=== {rel_p} ({len(sugs)} suggestion(s)) ===")
        for idx, s in enumerate(sugs, start=1):
            if accept_rest_of_file:
                if not s.needs_hub_return:
                    accepted.append(s)
                continue

            warn = "  ⚠ retour hub→penseur requis" if s.needs_hub_return else ""
            print(f"  [{idx}/{len(sugs)}] L{s.line_no} [{s.status}|{s.target_category[:4]}] {s.wikilink}{warn}")
            print(f"          {s.context}")
            while True:
                try:
                    ans = input("  Appliquer ? [o]ui / [n]on / [t]out sûr sur cette fiche / [s]auter fiche / [q]uitter : ").strip().lower()
                except EOFError:
                    ans = "q"
                if ans in ("o", "oui", "y", "yes"):
                    accepted.append(s)
                    break
                if ans in ("", "n", "non", "no"):
                    break
                if ans in ("t", "tout"):
                    if not s.needs_hub_return:
                        accepted.append(s)
                    else:
                        print("          (ignoré par « tout » car retour hub→penseur requis)")
                    accept_rest_of_file = True
                    break
                if ans in ("s", "sauter"):
                    accepted.clear()
                    accept_rest_of_file = False
                    break
                if ans in ("q", "quitter"):
                    quit_all = True
                    break
            if quit_all or ans in ("s", "sauter"):
                break

        if accepted:
            abs_p = abs_by_rel[rel_p]
            with open(abs_p, encoding="utf-8") as fh:
                before = fh.read()
            after = apply_suggestions_to_text(before, accepted)
            if after != before:
                with open(abs_p, "w", encoding="utf-8") as fh:
                    fh.write(after)
                files_changed += 1
                links_applied += len(accepted)
                print(f"  ✓ {len(accepted)} lien(s) écrit(s) dans {rel_p}")

    return files_changed, links_applied


def collect_markdown_files(paths: list[str]) -> list[tuple[str, str]]:
    """Renvoie [(abs_path, rel_path), ...] pour les chemins donnés ou tout le coffre."""
    raw_targets = paths or ROOTS
    seen: set[str] = set()
    out: list[tuple[str, str]] = []
    for p in raw_targets:
        abs_p = p if os.path.isabs(p) else os.path.join(ROOT, p)
        if os.path.isdir(abs_p):
            for dp, _, fs in os.walk(abs_p):
                if ".git" in dp:
                    continue
                for f in sorted(fs):
                    if f.endswith(".md") and f != "_TEMPLATE.md":
                        full = os.path.join(dp, f)
                        rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
                        if rel not in seen:
                            seen.add(rel)
                            out.append((full, rel))
        elif os.path.isfile(abs_p):
            rel = os.path.relpath(abs_p, ROOT).replace(os.sep, "/")
            if rel not in seen:
                seen.add(rel)
                out.append((abs_p, rel))
        else:
            print(f"Avertissement : chemin introuvable ignoré : {p}", file=sys.stderr)
    return sorted(out, key=lambda x: x[1])


def normalize_target_arg(arg: str, index: LinkIndex) -> str | None:
    slug = arg.replace(os.sep, "/").strip().rstrip("/")
    if slug.endswith(".md"):
        slug = slug[:-3]
    if slug in index.entries_by_slug:
        return slug
    return index.lower_slug_map.get(slug.lower())


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Détecte les mentions non liées dans la prose du coffre Philo (lecture seule)."
    )
    parser.add_argument(
        "paths",
        nargs="*",
        help="Fiches ou dossiers à analyser (défaut : tout le coffre).",
    )
    parser.add_argument(
        "--target",
        action="append",
        default=[],
        help="Mode rétro-maillage : ne montrer que les mentions vers cette fiche cible (répétable).",
    )
    parser.add_argument(
        "--types",
        default="penseurs,oeuvres,disciplines,concepts",
        help="Catégories de cibles à détecter, séparées par virgule (défaut : penseurs,oeuvres,disciplines,concepts).",
    )
    parser.add_argument(
        "--only-new",
        action="store_true",
        help="Ne garder que les liens absents de TOUTE la fiche (ignorer les INLINE déjà liés en bas).",
    )
    parser.add_argument(
        "--include-common",
        action="store_true",
        help="Inclure les concepts d'un mot commun en français (vérité, justice, être, temps…).",
    )
    parser.add_argument(
        "--collisions",
        action="store_true",
        help="Afficher les homonymies/doublons détectés lors de la construction de l'index.",
    )
    parser.add_argument(
        "--top",
        type=int,
        default=25,
        help="Nombre de fiches affichées en mode synthèse globale (défaut : 25).",
    )
    parser.add_argument(
        "--diff",
        action="store_true",
        help="Prévisualiser les modifications au format diff unifié (sans rien écrire).",
    )
    parser.add_argument(
        "-i",
        "--interactive",
        action="store_true",
        help="Validation interactive lien par lien avant écriture.",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Appliquer les suggestions sûres directement sur disque (exige des chemins ou --target).",
    )
    parser.add_argument(
        "--all-files",
        action="store_true",
        help="Autorise --apply sur l'ensemble du coffre sans chemin explicite.",
    )
    parser.add_argument(
        "--include-hub-returns",
        action="store_true",
        help="Inclure dans --diff/--apply les liens hub→penseur exigeant aussi un lien retour.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Sortie structurée en JSON.",
    )
    return parser.parse_args(argv)


def _classify_collisions(index: "LinkIndex") -> tuple[dict, dict]:
    """Sépare les vraies homonymies des doublons probables.

    Deux homonymes sont deux entités distinctes (Aldous Huxley vs Julian Huxley) :
    leurs titres H1 diffèrent. Un doublon probable est la MÊME entité fichée deux
    fois (même titre H1 normalisé, ex. C_Philosophes/Stiegler et
    F_Auteurs_Contemporains/Bernard_Stiegler le 2026-10-15) : à fusionner, jamais
    à écarter silencieusement.
    """
    import duplicate_check

    homonymies: dict = {}
    doublons: dict = {}
    for toks, targets in index.collisions.items():
        titres = {duplicate_check.normalize_title(t.title) for t in targets}
        if len(titres) == 1:
            doublons[toks] = targets
        else:
            homonymies[toks] = targets
    return homonymies, doublons


def main(argv: list[str]) -> int:
    args = parse_args(argv)
    if sum(bool(x) for x in (args.diff, args.interactive, args.apply)) > 1:
        print("Erreur : choisir un seul mode parmi --diff, --interactive et --apply.", file=sys.stderr)
        return 2
    if args.apply and not args.paths and not args.target and not args.all_files:
        print(
            "Erreur : --apply exige des fiches/dossiers explicites ou --target "
            "(ou --all-files pour tout le coffre).",
            file=sys.stderr,
        )
        return 2

    allowed_types = {t.strip().lower() for t in args.types.split(",") if t.strip()}

    index = LinkIndex()
    index.build(ROOT)

    if args.collisions:
        homonymies, doublons = _classify_collisions(index)
        if args.json:
            payload = {
                "homonymies": {
                    " ".join(toks): [
                        {"slug": e.slug, "category": e.category, "title": e.title}
                        for e in targets
                    ]
                    for toks, targets in sorted(homonymies.items())
                },
                "doublons": {
                    " ".join(toks): [
                        {"slug": e.slug, "category": e.category, "title": e.title}
                        for e in targets
                    ]
                    for toks, targets in sorted(doublons.items())
                },
            }
            print(json.dumps(payload, ensure_ascii=False, indent=2))
            return 0
        print(f"Homonymies (personnes/notions distinctes) : {len(homonymies)}")
        for toks, targets in sorted(homonymies.items()):
            joined = " ".join(toks)
            desc = ", ".join(f"{e.slug} ({e.category})" for e in targets)
            print(f"  - « {joined} » → {desc}")
        if doublons:
            print(f"\nDoublons probables (même titre H1 — à fusionner) : {len(doublons)}")
            for toks, targets in sorted(doublons.items()):
                joined = " ".join(toks)
                desc = ", ".join(f"{e.slug} ({e.category})" for e in targets)
                print(f"  - « {joined} » → {desc}  ⚠ contenu identique : fusionner, ne pas écarter")
            print("  → vérifier avec : python3 scripts/duplicate_check.py")
        return 0

    filter_targets: set[str] | None = None
    if args.target:
        filter_targets = set()
        for raw_t in args.target:
            resolved = normalize_target_arg(raw_t, index)
            if not resolved:
                print(f"Erreur : fiche cible introuvable dans l'index : {raw_t}", file=sys.stderr)
                return 2
            filter_targets.add(resolved)

    files = collect_markdown_files(args.paths)
    abs_by_rel = {rel_p: abs_p for abs_p, rel_p in files}
    all_suggestions: list[Suggestion] = []
    by_source: dict[str, list[Suggestion]] = collections.defaultdict(list)

    for abs_p, rel_p in files:
        sugs = scan_file(
            abs_p,
            rel_p,
            index,
            allowed_types=allowed_types,
            include_common=args.include_common,
            only_new=args.only_new,
            filter_targets=filter_targets,
        )
        if sugs:
            by_source[rel_p] = sugs
            all_suggestions.extend(sugs)

    if args.interactive:
        if not by_source:
            print("Aucune mention non liée détectée dans le périmètre demandé.")
            return 0
        files_changed, links_applied = run_interactive(by_source, abs_by_rel)
        print(f"\nTerminé : {links_applied} lien(s) appliqué(s) dans {files_changed} fichier(s).")
        if files_changed:
            print("Pensez à vérifier la porte de qualité : python3 scripts/quality_gate.py")
        return 0

    if args.diff or args.apply:
        skipped_hub_returns = 0
        files_changed = 0
        links_applied = 0
        for rel_p in sorted(by_source):
            sugs = by_source[rel_p]
            if not args.include_hub_returns:
                eligible = [s for s in sugs if not s.needs_hub_return]
                skipped_hub_returns += len(sugs) - len(eligible)
            else:
                eligible = sugs
            if not eligible:
                continue
            abs_p = abs_by_rel[rel_p]
            with open(abs_p, encoding="utf-8") as fh:
                before = fh.read()
            after = apply_suggestions_to_text(before, eligible)
            if after == before:
                continue
            files_changed += 1
            links_applied += len(eligible)
            if args.diff:
                sys.stdout.write(render_unified_diff(rel_p, before, after))
            else:
                with open(abs_p, "w", encoding="utf-8") as fh:
                    fh.write(after)
                print(f"  ✓ {len(eligible):2d} lien(s) appliqué(s) dans {rel_p}")

        if args.diff:
            if files_changed == 0:
                print("Aucun changement sûr à prévisualiser.", file=sys.stderr)
            else:
                note = (
                    f" ({skipped_hub_returns} lien(s) hub→penseur ignoré(s) faute de retour ; "
                    "--include-hub-returns pour les inclure)"
                    if skipped_hub_returns
                    else ""
                )
                print(
                    f"# Résumé --diff : {links_applied} lien(s) sur {files_changed} fichier(s){note}",
                    file=sys.stderr,
                )
        else:
            print(f"\nTerminé : {links_applied} lien(s) appliqué(s) dans {files_changed} fichier(s).")
            if skipped_hub_returns:
                print(
                    f"Note : {skipped_hub_returns} lien(s) hub→penseur ignoré(s) pour préserver la "
                    "bidirectionnalité (--include-hub-returns pour les inclure)."
                )
            if files_changed:
                print("Vérifiez ensuite : python3 scripts/quality_gate.py")
        return 0

    if args.json:
        print(
            json.dumps(
                {
                    "files_scanned": len(files),
                    "files_with_suggestions": len(by_source),
                    "total_suggestions": len(all_suggestions),
                    "new_links": sum(1 for s in all_suggestions if s.status == "NOUVEAU"),
                    "inline_links": sum(1 for s in all_suggestions if s.status == "INLINE"),
                    "needs_hub_return": sum(1 for s in all_suggestions if s.needs_hub_return),
                    "collisions_skipped": len(index.collisions),
                    "suggestions": [dataclasses.asdict(s) for s in all_suggestions],
                },
                ensure_ascii=False,
                indent=2,
            )
        )
        return 0

    new_count = sum(1 for s in all_suggestions if s.status == "NOUVEAU")
    inline_count = sum(1 for s in all_suggestions if s.status == "INLINE")
    hub_return_count = sum(1 for s in all_suggestions if s.needs_hub_return)

    # Mode détaillé si l'utilisateur vise des fichiers précis ou un rétro-maillage (--target)
    detailed = bool(args.paths and all(os.path.isfile(p if os.path.isabs(p) else os.path.join(ROOT, p)) for p in args.paths)) or bool(filter_targets)

    if detailed:
        for rel_p in sorted(by_source):
            sugs = by_source[rel_p]
            print(f"\n=== {rel_p} ({len(sugs)} suggestion(s)) ===")
            for s in sugs:
                tag = f"[{s.status:<7}|{s.target_category[:4]}]"
                warn = "  ⚠ retour hub→penseur requis" if s.needs_hub_return else ""
                print(f"  L{s.line_no:<4} {tag} {s.wikilink}{warn}")
                print(f"        {s.context}")
        if not by_source:
            print("Aucune mention non liée détectée dans le périmètre demandé.")
    else:
        # Mode synthèse globale
        by_cat = collections.Counter(s.target_category for s in all_suggestions)
        print(f"Fiches analysées          : {len(files)}")
        print(f"Fiches avec suggestions   : {len(by_source)}")
        print(f"Suggestions totales       : {len(all_suggestions)} ({new_count} NOUVEAU, {inline_count} INLINE)")
        print(f"  dont sûres directes     : {len(all_suggestions) - hub_return_count} ({hub_return_count} hub→penseur exigent un retour)")
        print(
            "Par catégorie cible       : "
            + ", ".join(f"{k}={v}" for k, v in by_cat.most_common())
        )
        print(f"Homonymies écartées       : {len(index.collisions)} (voir --collisions)")

        ranked = sorted(by_source.items(), key=lambda kv: (-len(kv[1]), kv[0]))
        if ranked:
            print(f"\nTop {min(args.top, len(ranked))} fiches avec le plus de mentions non liées en prose :")
            for rel_p, sugs in ranked[: args.top]:
                n_new = sum(1 for s in sugs if s.status == "NOUVEAU")
                n_inl = len(sugs) - n_new
                print(f"  {len(sugs):3d} ({n_new:2d} nouv. / {n_inl:2d} inline)  {rel_p}")

        print("\nAstuce : passez une fiche + --diff pour prévisualiser, -i pour valider lien par lien,")
        print("         ou --target <fiche> pour le rétro-maillage vers une nouvelle fiche.")

    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
