#!/usr/bin/env python3
"""
Contrôle d'unicité des titres du coffre Philo — doublons de fiches.

Deux fiches classées du MÊME TYPE ne doivent pas porter le même titre H1
(normalisé : sans accents, sans markdown, ponctuation retirée) : c'est le
schéma d'un doublon créé par un lot multi-fiches qui n'a pas vérifié
l'existence préalable de la fiche (cas Stiegler, 2026-10-15 → fusionné le
2026-12-23).

Contrôles :
  1. Deux fiches classées du même type avec le même titre H1 normalisé  (erreur)
  2. Deux fiches classées de types différents avec le même titre H1   (avertissement)

Ne sont pas des fiches (écartées) : `_TEMPLATE.md`, `README.md`, `periode.md`.
Les homonymies légitimes (deux personnes distinctes, ex. Aldous Huxley et
Julian Huxley) ont des titres H1 différents : elles ne sont pas signalées.

Usage :
  python3 scripts/duplicate_check.py
  python3 scripts/duplicate_check.py --json

Code de sortie : 1 si au moins une erreur, 0 sinon.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import sys
import unicodedata

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

THINKER_DIRS = ("C_Philosophes/", "F_Auteurs_Contemporains/")
WORK_DIR = "D_Oeuvres/"
CONCEPT_DIR = "E_Concepts/"
DISCIPLINE_DIR = "B_Disciplines/"
TRADITION_DIR = "A_Grege_Traditions/"
CLASSIFIED_DIRS = (THINKER_DIRS[0], THINKER_DIRS[1], WORK_DIR, CONCEPT_DIR, DISCIPLINE_DIR, TRADITION_DIR)
NON_FICHE_BASENAMES = ("_TEMPLATE.md", "README.md", "periode.md")

TYPE_LABELS = {
    "thinker": "penseur",
    "work": "œuvre",
    "concept": "concept",
    "discipline": "discipline",
    "tradition": "tradition",
}

_CACHE: dict[str, dict] | None = None


def classify_fiche(rel: str) -> str | None:
    """Même classement que `pr_check.py` : thinker, work, concept, discipline, tradition."""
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


def iter_corpus_fiches() -> list[str]:
    """Toutes les fiches classées du coffre (chemins relatifs triés)."""
    fiches = []
    for root in CLASSIFIED_DIRS:
        base = os.path.join(ROOT, root)
        if not os.path.isdir(base):
            continue
        for dirpath, dirnames, filenames in os.walk(base):
            dirnames.sort()
            for name in sorted(filenames):
                rel = os.path.relpath(os.path.join(dirpath, name), ROOT).replace(os.sep, "/")
                if classify_fiche(rel):
                    fiches.append(rel)
    return sorted(fiches)


def read_h1(rel: str) -> str:
    """Titre H1 brut (première ligne commençant par `# `), chaîne vide si absent."""
    path = os.path.join(ROOT, rel)
    try:
        with open(path, encoding="utf-8") as fh:
            for line in fh:
                if line.startswith("# "):
                    return line[2:].strip()
    except OSError:
        return ""
    return ""


def normalize_title(text: str) -> str:
    """Forme canonique d'un titre H1 pour comparaison (accents, markdown, ponctuation retirés)."""
    text = re.sub(r"\[\[(?:[^\]|]*\|)?([^\]]*)\]\]", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = text.replace("*", "").replace("`", "")
    text = text.replace("œ", "oe").replace("Œ", "Oe").replace("æ", "ae").replace("Æ", "Ae")
    text = unicodedata.normalize("NFKD", text)
    text = "".join(ch for ch in text if not unicodedata.combining(ch))
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", " ", text).strip()
    return text


def _build_index() -> dict[str, dict]:
    """Index des titres normalisés → [(rel, kind, titre brut)] + doublons de même type."""
    by_title: dict[str, list[tuple[str, str, str]]] = {}
    for rel in iter_corpus_fiches():
        kind = classify_fiche(rel)
        raw = read_h1(rel)
        key = normalize_title(raw)
        if not key:
            continue
        by_title.setdefault(key, []).append((rel, kind, raw))
    same_type = {}
    cross_type = {}
    for key, rows in by_title.items():
        if len(rows) < 2:
            continue
        par_kind: dict[str, list[tuple[str, str, str]]] = {}
        for row in rows:
            par_kind.setdefault(row[1], []).append(row)
        for kind, group in par_kind.items():
            if len(group) > 1:
                same_type[key] = {"kind": kind, "entries": group}
        if len(par_kind) > 1 and key not in same_type:
            cross_type[key] = {"entries": rows}
    return {"same_type": same_type, "cross_type": cross_type, "by_title": by_title}


def refresh_cache() -> dict[str, dict]:
    """Reconstruit l'index (utile après création/suppression de fichier dans le même processus)."""
    global _CACHE
    _CACHE = _build_index()
    return _CACHE


def _index() -> dict[str, dict]:
    global _CACHE
    if _CACHE is None:
        _CACHE = _build_index()
    return _CACHE


def same_type_duplicates(rel: str) -> list[str]:
    """Autres fiches du même type portant le même titre H1 normalisé (hors `rel`)."""
    rel = rel.replace(os.sep, "/")
    raw = read_h1(rel)
    key = normalize_title(raw)
    if not key:
        return []
    kind = classify_fiche(rel)
    others = []
    for other, other_kind, _ in _index()["by_title"].get(key, []):
        if other == rel:
            continue
        if other_kind == kind:
            others.append(other)
    return sorted(others)


def same_title_matches(rel: str) -> list[tuple[str, str]]:
    """Toutes les autres fiches (tous types confondus) portant le même titre H1 normalisé."""
    rel = rel.replace(os.sep, "/")
    key = normalize_title(read_h1(rel))
    if not key:
        return []
    return sorted(
        (other, other_kind)
        for other, other_kind, _ in _index()["by_title"].get(key, [])
        if other != rel
    )


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Contrôle d'unicité des titres H1 du coffre (doublons de fiches).")
    ap.add_argument("--json", action="store_true", help="Sortie structurée en JSON")
    args = ap.parse_args(argv)

    index = _index()
    same = index["same_type"]
    cross = index["cross_type"]
    nb_fiches = len(iter_corpus_fiches())

    if args.json:
        payload = {
            "fiches": nb_fiches,
            "errors": len(same),
            "warnings": len(cross),
            "duplicates": {
                key: {
                    "kind": info["kind"],
                    "entries": [rel for rel, _, _ in info["entries"]],
                }
                for key, info in sorted(same.items())
            },
            "cross_type": {
                key: [rel for rel, _, _ in info["entries"]]
                for key, info in sorted(cross.items())
            },
        }
        print(json.dumps(payload, ensure_ascii=False, indent=2))
        return 1 if same else 0

    print("═" * 66)
    print("CONTRÔLE D'UNICITÉ DES TITRES (DOUBLONS DE FICHES)")
    print("═" * 66)
    print(f"Fiches contrôlées : {nb_fiches}")
    print(f"Erreurs : {len(same)}  ·  Avertissements : {len(cross)}")

    if same:
        print("\nDOUBLONS DE MÊME TYPE (bloquant) :")
        for key, info in sorted(same.items()):
            entries = info["entries"]
            raw = entries[0][2]
            rels = "  ==  ".join(rel for rel, _, _ in entries)
            print(f"  « {raw} » [{TYPE_LABELS.get(info['kind'], info['kind'])}] : {rels}")
            print("    → fusionner le contenu dans une seule fiche, migrer les liens, supprimer le doublon")
    if cross:
        print("\nMÊME TITRE ENTRE TYPES DIFFÉRENTS (avertissement) :")
        for key, info in sorted(cross.items()):
            entries = info["entries"]
            raw = entries[0][2]
            desc = "  |  ".join(f"{rel} ({TYPE_LABELS.get(kind, kind)})" for rel, kind, _ in entries)
            print(f"  « {raw} » : {desc}")

    if same:
        print(f"\n✗ {len(same)} doublon(s) de titre entre fiches du même type")
        return 1
    print("\nOK ✓ — aucun doublon de titre entre fiches classées")
    return 0


if __name__ == "__main__":
    sys.exit(main())
