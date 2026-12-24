#!/usr/bin/env python3
"""depth_check.py — mesurer la profondeur éditoriale d'une fiche (cible des agents).

`pr_check.py` vérifie le *plancher* de conformité (>= 2 sources HTTPS dont >= 1 autoritaire,
>= 3 liens internes...) : une fiche qui atteint tout juste ce plancher passe la porte mais
reste mince. Ce script mesure une **cible éditoriale** plus haute, utilisée par l'agent local
pour piloter Merlin et renforcer un lot avant d'ouvrir la PR.

Cible de profondeur (non bloquante en CI, hors `quality_gate.py`) :
  1. >= 5 sources distinctes dans `## Sources` (plancher CI : 2)
  2. >= 2 sources autoritaires (domaines de `pr_check.py`), dont :
       - >= 1 source primaire (Perseus, Wikisource, Gallica, Internet Archive, Remacle,
         ToposText, Loeb, Gutenberg, Classiques UQAC, Marxists, BnF...) ou ligne
         explicitement étiquetée « Source primaire » dans `## Sources` ;
       - >= 1 étude / encyclopédie savante (SEP, IEP, Britannica, Persée, Cairn, DOI,
         PhilPapers, JSTOR, Cambridge/OUP...).
  3. >= 3 blocs de citation `>` dans `## Citations marquantes` avec locus ou statut explicite.
  4. >= 5 liens internes `[[...]]` distincts, dont >= 1 hub et >= 1 lien de maillage
     inter-catégories (penseur -> œuvre/concept ; œuvre/concept/discipline/tradition ->
     penseur).
  5. longueur suffisante selon le type (seuils alignés sur `depth_metrics.py` :
     penseur 80 lignes, œuvre 70, concept 45 ; discipline/tradition 60).

Usage :
  python3 scripts/depth_check.py C_Philosophes/Seneque.md
  python3 scripts/depth_check.py --changed [--base origin/main]
  python3 scripts/depth_check.py fiche1.md fiche2.md --json

Code de sortie : 0 si la cible est atteinte pour toutes les fiches, 1 sinon (2 en cas
d'erreur d'usage ou de fiche introuvable).
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import urllib.parse

HERE = os.path.dirname(os.path.abspath(__file__))
if HERE not in sys.path:
    sys.path.insert(0, HERE)
import pr_check as pc  # noqa: E402  (même dossier scripts/)

# Sources primaires textuelles / éditions numérisées (domaines du coffre).
PRIMARY_DOMAINS = (
    "perseus.tufts.edu",
    "wikisource.org",
    "archive.org",
    "gallica.bnf.fr",
    "remacle.org",
    "gutenberg.org",
    "topostext.org",
    "loebclassics.com",
    "classiques.uqac.ca",
    "classiques.uqam.ca",
    "marxists.org",
    "nietzschesource.org",
    "kant.korpora.org",
    "spinozaweb.org",
    "humeonline.org",
    "bnf.fr",
)

# Cibles éditoriales (le plancher CI reste celui de pr_check.py : 2 sources / 1 autoritaire).
TARGET_SOURCES = 5
TARGET_AUTHORITATIVE = 2
TARGET_PRIMARY = 1
TARGET_SCHOLARLY = 1
TARGET_CITATIONS = 3
TARGET_LINKS = 5

LINE_TARGETS = {
    "thinker": 80,
    "work": 70,
    "concept": 45,
    "discipline": 60,
    "tradition": 60,
}

SOURCE_LABEL_RE = re.compile(r"\bsource\s+primaire\b", re.IGNORECASE)


def _host(url: str) -> str:
    try:
        return urllib.parse.urlparse(url).netloc.lower().split(":")[0]
    except ValueError:
        return ""


def is_primary_domain(url: str) -> bool:
    host = _host(url)
    return any(pc.host_matches(host, d) for d in PRIMARY_DOMAINS)


def is_scholarly(url: str) -> bool:
    """Source autoritaire qui n'est pas une source primaire (SEP, IEP, étude, DOI...)."""
    return pc.is_authoritative(url) and not is_primary_domain(url)


def _source_urls_with_lines(sources_text: str):
    """Renvoie {url: [lignes de source où elle apparaît]}."""
    found = {}
    for line in sources_text.splitlines():
        for raw in pc.URL_RE.findall(line):
            url = pc.normalize_url(raw)
            found.setdefault(url, []).append(line)
    return found


def _citation_blocks(text: str):
    """Liste des citations `>` de `## Citations marquantes` : [(ligne, marquée)].

    Une citation par ligne `>` (convention des fiches du coffre, même quand les lignes
    se suivent sans ligne vide) : on compte chaque ligne qui porte un locus ou un statut.
    """
    lines = text.splitlines()
    section = None
    blocks = []
    for line in lines:
        if line.startswith("## "):
            section = line[3:].strip()
            continue
        if line.startswith(">") and section == "Citations marquantes":
            marked = bool(
                pc.CITATION_STATUS_RE.search(line) or pc.CITATION_LOCUS_RE.search(line)
            )
            blocks.append((line, marked))
    return blocks


def analyze(rel: str) -> dict:
    kind = pc.classify_fiche(rel)
    if not kind:
        raise ValueError(f"pas une fiche classée (hors cinq types / gabarit / hub) : {rel}")
    full = os.path.join(pc.ROOT, rel)
    text = open(full, encoding="utf-8").read()
    headers, sections = pc.parse_sections(text)

    sources_text = pc.get_section_text(sections, "Sources")
    urls_by_line = _source_urls_with_lines(sources_text)
    urls = sorted(urls_by_line)
    auth_urls = [u for u in urls if pc.is_authoritative(u)]
    primary_urls = []
    for u in urls:
        labelled = any(SOURCE_LABEL_RE.search(line) for line in urls_by_line[u])
        if is_primary_domain(u) or labelled:
            primary_urls.append(u)
    scholarly_urls = [u for u in urls if is_scholarly(u) and u not in primary_urls]
    wikipedia_urls = [u for u in urls if pc.is_wikipedia(u)]

    blocks = _citation_blocks(text)
    citations_total = len(blocks)
    citations_marked = sum(1 for _, marked in blocks if marked)

    links = [m.group(1).strip().rstrip("\\").strip() for m in pc.WIKILINK_RE.finditer(text)]
    links = [l for l in links if l and not l.startswith(("http://", "https://"))]
    unique_links = sorted(set(links))
    hub_links = [l for l in unique_links if l.startswith(pc.HUB_PREFIXES)]
    thinker_links = [
        l for l in unique_links if l.startswith(("C_Philosophes/", "F_Auteurs_Contemporains/"))
    ]
    work_links = [l for l in unique_links if l.startswith(pc.WORK_DIR)]
    concept_links = [l for l in unique_links if l.startswith(pc.CONCEPT_DIR)]
    if kind == "thinker":
        cross_links = sorted(set(work_links + concept_links))
    else:
        cross_links = thinker_links

    lines = len(text.splitlines())
    line_target = LINE_TARGETS.get(kind, 60)

    items = [
        {
            "key": "sources",
            "label": "sources distinctes",
            "value": len(urls),
            "target": TARGET_SOURCES,
            "note": "plancher CI : 2",
        },
        {
            "key": "authoritative",
            "label": "dont autoritaires",
            "value": len(auth_urls),
            "target": TARGET_AUTHORITATIVE,
            "note": "plancher CI : 1",
        },
        {
            "key": "primary",
            "label": "dont primaires",
            "value": len(primary_urls),
            "target": TARGET_PRIMARY,
            "note": "Perseus/Wikisource/Gallica/Archive... ou ligne « Source primaire »",
        },
        {
            "key": "scholarly",
            "label": "dont études/encycl.",
            "value": len(scholarly_urls),
            "target": TARGET_SCHOLARLY,
            "note": "SEP/IEP/Britannica/Persee/Cairn/DOI/PhilPapers...",
        },
        {
            "key": "citations",
            "label": "citations avec locus",
            "value": citations_marked,
            "target": TARGET_CITATIONS,
            "note": f"{citations_total} ligne(s) > dans Citations marquantes",
        },
        {
            "key": "links",
            "label": "liens internes distincts",
            "value": len(unique_links),
            "target": TARGET_LINKS,
            "note": f"{len(hub_links)} hub(s), {len(cross_links)} autre(s) categorie(s)",
        },
        {
            "key": "lines",
            "label": "lignes",
            "value": lines,
            "target": line_target,
            "note": f"seuil {kind} (depth_metrics.py)",
        },
    ]
    for item in items:
        item["ok"] = item["value"] >= item["target"]
    # Critères de maillage spécifiques : hub + lien inter-catégories.
    structural = [
        {
            "key": "hub",
            "label": "dont >= 1 hub",
            "ok": len(hub_links) >= 1,
            "value": len(hub_links),
            "target": 1,
        },
        {
            "key": "cross",
            "label": "dont >= 1 autre categorie",
            "ok": len(cross_links) >= 1,
            "value": len(cross_links),
            "target": 1,
        },
    ]
    # Cas particulier : aucune source Wikipedia seule.
    wikipedia_only = bool(urls) and len(wikipedia_urls) == len(urls)
    if wikipedia_only:
        items.append({
            "key": "wikipedia",
            "label": "sources Wikipedia seules",
            "value": len(wikipedia_urls),
            "target": 0,
            "note": "interdit (refusee seule)",
            "ok": False,
        })

    failed = [i for i in items if not i["ok"]] + [s for s in structural if not s["ok"]]
    return {
        "fiche": rel,
        "kind": kind,
        "ok": not failed,
        "items": items,
        "structural": structural,
        "urls": {
            "all": urls,
            "authoritative": auth_urls,
            "primary": primary_urls,
            "scholarly": scholarly_urls,
            "wikipedia": wikipedia_urls,
        },
        "citations": {"blocks": citations_total, "marked": citations_marked},
        "links": {
            "unique": len(unique_links),
            "hubs": hub_links,
            "cross": cross_links,
        },
        "lines": lines,
    }


def _print_human(res: dict) -> None:
    print(f"Fiche : {res['fiche']} ({res['kind']})")
    for item in res["items"]:
        flag = "OK" if item["ok"] else "KO"
        note = f"  ({item['note']})" if item.get("note") else ""
        print(
            f"  [{flag}] {item['label']:<25} {item['value']:>3} / {item['target']:<3}{note}"
        )
    for item in res["structural"]:
        flag = "OK" if item["ok"] else "KO"
        print(f"  [{flag}] {item['label']:<25} {item['value']:>3} / {item['target']:<3}")
    if res["ok"]:
        print("=> CIBLE ATTEINTE")
    else:
        gaps = []
        for item in res["items"] + res["structural"]:
            if not item["ok"]:
                missing = max(1, item["target"] - item["value"]) if item["key"] != "wikipedia" else 1
                gaps.append(f"{item['label']} (+{missing})")
        print("=> CIBLE NON ATTEINTE — renforcer : " + ", ".join(gaps))


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Mesure la cible de profondeur éditoriale d'une fiche.")
    parser.add_argument("paths", nargs="*", help="chemin(s) de fiche(s), relatif(s) au dépôt ou absolu(s)")
    parser.add_argument("--changed", action="store_true", help="fiches modifiées/ajoutées dans git")
    parser.add_argument("--base", default=None, help="référence git pour --changed (ex. origin/main)")
    parser.add_argument("--json", action="store_true", help="sortie JSON")
    args = parser.parse_args(argv)

    fiches = []
    if args.changed:
        changed = pc.git_changed_files(args.base)
        fiches = [rel for _st, rel, _added, _removed in changed]
    for p in args.paths:
        rel = p.replace(os.sep, "/")
        if not pc.classify_fiche(rel):
            abs_p = os.path.abspath(p)
            try:
                candidate = os.path.relpath(abs_p, pc.ROOT).replace(os.sep, "/")
            except ValueError:
                candidate = rel
            if pc.classify_fiche(candidate):
                rel = candidate
        if not os.path.isfile(os.path.join(pc.ROOT, rel)):
            print(f"ERREUR : fiche introuvable : {p}", file=sys.stderr)
            return 2
        fiches.append(rel)

    # dédoublonne en gardant l'ordre
    seen, ordered = set(), []
    for rel in fiches:
        if rel not in seen:
            seen.add(rel)
            ordered.append(rel)
    if not ordered:
        print("Aucune fiche à contrôler (chemin manquant ou diff sans fiche).", file=sys.stderr)
        return 2

    results = []
    exit_code = 0
    for rel in ordered:
        try:
            res = analyze(rel)
        except (ValueError, OSError) as exc:
            print(f"ERREUR : {rel} : {exc}", file=sys.stderr)
            return 2
        results.append(res)
        if not res["ok"]:
            exit_code = 1

    if args.json:
        print(json.dumps(results, ensure_ascii=False, indent=2))
    else:
        for idx, res in enumerate(results):
            if idx:
                print()
            _print_human(res)
        if len(results) > 1:
            passed = sum(1 for r in results if r["ok"])
            print(f"\nTOTAL : {passed}/{len(results)} fiche(s) à la cible de profondeur.")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
