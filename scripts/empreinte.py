#!/usr/bin/env python3
"""empreinte.py — calcul du score d'empreinte philosophique sur 100 (« Empreinte philo.page »).

Implémentation CLI miroir de `site/src/lib/empreinte.ts` : 100 % endogène sur le graphe
du coffre (liens `[[...]]`, mentions textuelles / italiques, concepts, disciplines,
époques traversées, écho indirect à 2 sauts), calibré par famille avec un plafond à 98.

Usage :
  python3 scripts/empreinte.py                         # top 25 penseurs + synthèse par famille
  python3 scripts/empreinte.py --family concepts       # top 25 concepts
  python3 scripts/empreinte.py --family oeuvres --all  # toutes les œuvres
  python3 scripts/empreinte.py --family all --top 30   # toutes fiches confondues
  python3 scripts/empreinte.py --fiche Socrate         # détail complet pour une fiche
  python3 scripts/empreinte.py --json                  # sortie JSON complète (toutes les fiches)
"""
import argparse
import json
import math
import os
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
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
SKIP_DIRS = {".git", "node_modules", "__pycache__", "site"}
LINK_RE = re.compile(r"\[\[([^\]]+)\]\]")
EPOCH_RE = re.compile(r"^(0[1-7]_[^/]+)/")

FAMILY_LABELS = {
    "penseurs": "Penseurs",
    "concepts": "Concepts",
    "oeuvres": "Œuvres",
    "disciplines": "Disciplines",
    "periodes": "Périodes & Courants",
}

AMBIGUOUS_SURNAMES = {
    "alain", "james", "paul", "jean", "pierre", "thomas", "martin", "simon", "david",
    "louis", "henri", "marc", "adam", "john", "karl", "max", "marie", "charles",
    "robert", "george", "william", "richard", "michael", "joseph", "daniel", "peter",
    "grand", "jeune", "ancien", "saint", "maitre", "sage", "noir", "blanc", "vert",
    "ephese", "hippone", "kition", "samos", "milet", "abdere", "elee", "sinope",
    "cyrene", "stagire", "alexandrie", "rome", "paris", "athenes", "padoue", "geneve",
    "rotterdam", "cues", "ramee", "boetie", "tzu", "zi", "ibn", "ben", "abu", "al",
}


def strip_accents(text: str) -> str:
    return "".join(
        ch for ch in unicodedata.normalize("NFD", text)
        if unicodedata.category(ch) != "Mn"
    )


def strip_md_inline(text: str) -> str:
    text = re.sub(
        r"\[\[([^\]|]+?)(?:\\?\|([^\]]+?))?\]\]",
        lambda m: m.group(2) or m.group(1).split("/")[-1],
        text,
    )
    text = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", text)
    text = re.sub(r"[*_`~]", "", text)
    return re.sub(r"\s+", " ", text).strip()


def extract_title(raw: str, slug: str) -> str:
    m = re.search(r"^#\s+(.+)$", raw, re.MULTILINE)
    if m:
        return strip_md_inline(m.group(1))
    return slug.split("/")[-1].replace("_", " ")


def extract_italics(raw: str) -> str:
    without_bold = re.sub(r"\*\*[^*\n]+\*\*", " ", raw)
    spans = re.findall(r"\*([^*\n]{3,100})\*", without_bold)
    return strip_accents(" | ".join(spans))


def norm_log(val: float, max_val: float) -> float:
    if max_val <= 0 or val <= 0:
        return 0.0
    return math.log1p(val) / math.log1p(max_val)


def norm_lin(val: float, max_val: float) -> float:
    if max_val <= 0 or val <= 0:
        return 0.0
    return val / max_val


def round1(val: float) -> float:
    return round(val, 1)


def median(values):
    if not values:
        return 0.0
    s = sorted(values)
    mid = len(s) // 2
    if len(s) % 2 == 0:
        return round1((s[mid - 1] + s[mid]) / 2.0)
    return round1(s[mid])


def category_of(slug: str) -> str:
    root = slug.split("/")[0]
    if root == "C_Philosophes":
        return "philosophes"
    if root == "F_Auteurs_Contemporains":
        return "contemporains"
    if root == "A_Grege_Traditions":
        return "traditions"
    if root == "E_Concepts":
        return "concepts"
    if root == "D_Oeuvres":
        return "oeuvres"
    if root == "B_Disciplines":
        return "disciplines"
    return "periodes"


def is_thinker(slug: str) -> bool:
    cat = category_of(slug)
    if cat in ("philosophes", "contemporains"):
        return True
    if cat == "traditions" and not slug.endswith("/periode"):
        return True
    return False


def family_of(slug: str) -> str:
    if is_thinker(slug):
        return "penseurs"
    cat = category_of(slug)
    if cat in ("concepts", "oeuvres", "disciplines"):
        return cat
    return "periodes"


def extract_epoch(slug: str):
    m = EPOCH_RE.match(slug)
    return m.group(1) if m else None


def build_thinker_regex(slug: str, title: str):
    clean_title = strip_accents(re.split(r"\s*[—–(]", title)[0].strip())
    stem = strip_accents(slug.split("/")[-1].replace("_", " ").strip())
    cands = set()
    if len(clean_title) >= 4:
        cands.add(clean_title)
    if len(stem) >= 4 and stem.lower() not in AMBIGUOUS_SURNAMES:
        cands.add(stem)

    words = [w for w in clean_title.split() if w]
    if len(words) >= 2:
        last = re.sub(r"^(?:d'|l'|de|du)", "", words[-1], flags=re.I)
        if len(last) >= 4 and last.lower() not in AMBIGUOUS_SURNAMES:
            cands.add(last)
        if re.match(r"^(?:d'|de|du)$", words[1], re.I) or words[1].lower().startswith("d'"):
            first = words[0]
            if len(first) >= 6 and first.lower() not in AMBIGUOUS_SURNAMES:
                cands.add(first)

    ordered = sorted((c for c in cands if len(c) >= 4), key=len, reverse=True)
    if not ordered:
        return None
    alt = "|".join(re.escape(c) for c in ordered)
    return re.compile(r"(?<![A-Za-z])(?:" + alt + r")(?![A-Za-z])")


def build_work_italic_regex(title: str):
    clean_title = strip_accents(re.split(r"\s*[—–(]", title)[0].strip())
    cands = set()
    if len(clean_title) >= 5:
        cands.add(clean_title)
    no_art = re.sub(
        r"^(?:La |Le |Les |L'|L’|Du |De la |De l'|De l’|Des |The |On )",
        "",
        clean_title,
        flags=re.I,
    ).strip()
    if len(no_art) >= 6 and no_art[0].isupper():
        cands.add(no_art)

    ordered = sorted(cands, key=len, reverse=True)
    if not ordered:
        return None
    alt = "|".join(re.escape(c) for c in ordered)
    return re.compile(r"(?<![A-Za-z])(?:" + alt + r")(?![A-Za-z])")


def compute_report():
    slugs = []
    raw_by_slug = {}
    title_by_slug = {}
    norm_text = {}
    norm_italics = {}
    lower_to_slug = {}

    for base in ROOTS:
        base_dir = os.path.join(ROOT, base)
        if not os.path.isdir(base_dir):
            continue
        for r, dirs, files in os.walk(base_dir):
            dirs[:] = sorted(d for d in dirs if d not in SKIP_DIRS and not d.startswith("."))
            for f in sorted(files):
                if not f.endswith(".md") or f == "_TEMPLATE.md":
                    continue
                abs_path = os.path.join(r, f)
                rel = os.path.relpath(abs_path, ROOT).replace(os.sep, "/")
                slug = rel[:-3]
                with open(abs_path, encoding="utf-8") as fh:
                    raw = fh.read()
                slugs.append(slug)
                raw_by_slug[slug] = raw
                title_by_slug[slug] = extract_title(raw, slug)
                norm_text[slug] = strip_accents(raw)
                norm_italics[slug] = extract_italics(raw)
                lower_to_slug[slug.lower()] = slug

    slug_set = set(slugs)

    def resolve(target_raw: str, from_slug: str):
        cleaned = target_raw.strip().rstrip("\\").strip()
        if not cleaned or cleaned.startswith(("http://", "https://")):
            return None
        path_part = cleaned.split("#")[0].rstrip("/")
        if path_part.lower().endswith(".md"):
            path_part = path_part[:-3]
        if not path_part:
            return None
        from_dir = os.path.dirname(from_slug)
        cands = []
        if not path_part.startswith("."):
            cands.append(path_part.lstrip("/"))
        cands.append(os.path.normpath(os.path.join(from_dir, path_part)).replace(os.sep, "/").lstrip("/"))
        for c in cands:
            if c in slug_set:
                return c
            if c.lower() in lower_to_slug:
                return lower_to_slug[c.lower()]
            nested = f"{c}/{os.path.basename(c)}"
            if nested in slug_set:
                return nested
            if nested.lower() in lower_to_slug:
                return lower_to_slug[nested.lower()]
        return None

    outgoing = defaultdict(set)
    backlinks = defaultdict(set)
    for slug in slugs:
        for m in LINK_RE.finditer(raw_by_slug[slug]):
            inner = m.group(1)
            target_raw = re.split(r"\\?\|", inner, maxsplit=1)[0]
            tgt = resolve(target_raw, slug)
            if tgt and tgt != slug:
                outgoing[slug].add(tgt)
                backlinks[tgt].add(slug)

    thinkers = [s for s in slugs if is_thinker(s)]
    thinker_set = set(thinkers)
    concepts = [s for s in slugs if category_of(s) == "concepts"]
    works = [s for s in slugs if category_of(s) == "oeuvres"]
    disciplines = [s for s in slugs if category_of(s) == "disciplines"]
    periods = [s for s in slugs if family_of(s) == "periodes"]

    thinker_epochs = {}
    for t in thinkers:
        eps = set()
        for s in outgoing[t] | backlinks[t]:
            ep = extract_epoch(s)
            if ep:
                eps.add(ep)
        thinker_epochs[t] = eps

    # 1. Penseurs
    t_stats = {}
    for t in thinkers:
        rx = build_thinker_regex(t, title_by_slug[t])
        mention_slugs = set()
        peer_mention_slugs = set()
        if rx:
            for other in slugs:
                if other == t:
                    continue
                if rx.search(norm_text[other]):
                    mention_slugs.add(other)
                    if other in thinker_set:
                        peer_mention_slugs.add(other)

        peer_back = {s for s in backlinks[t] if s in thinker_set}
        all_peer_citers = peer_back | peer_mention_slugs
        connected = backlinks[t] | outgoing[t]

        reached_ep = set()
        for p in all_peer_citers:
            reached_ep |= thinker_epochs.get(p, set())
        for s in backlinks[t] | mention_slugs:
            ep = extract_epoch(s)
            if ep:
                reached_ep.add(ep)

        hop2 = set()
        for p in all_peer_citers:
            hop2 |= {s for s in backlinks[p] if s in thinker_set and s != t}

        t_stats[t] = {
            "backlinks": len(backlinks[t]),
            "peerBacklinks": len(peer_back),
            "mentions": len(mention_slugs),
            "concepts": sum(1 for s in connected if s.startswith("E_Concepts/")),
            "disciplines": sum(1 for s in connected if s.startswith("B_Disciplines/")),
            "works": sum(1 for s in connected if s.startswith("D_Oeuvres/")),
            "epochs": len(reached_ep),
            "hop2": len(hop2),
        }

    t_max = {
        k: max([1] + [v[k] for v in t_stats.values()])
        for k in ("peerBacklinks", "mentions", "concepts", "disciplines", "epochs", "hop2", "works")
    }
    t_raw = {}
    for t, s in t_stats.items():
        raw = (
            25 * norm_log(s["peerBacklinks"], t_max["peerBacklinks"])
            + 15 * norm_log(s["mentions"], t_max["mentions"])
            + 20 * norm_log(s["concepts"], t_max["concepts"])
            + 15 * norm_lin(s["disciplines"], t_max["disciplines"])
            + 10 * norm_lin(s["epochs"], t_max["epochs"])
            + 10 * norm_log(s["hop2"], t_max["hop2"])
            + 5 * norm_log(s["works"], t_max["works"])
        )
        t_raw[t] = (raw, s)

    max_t_raw = max([1.0] + [r for r, _ in t_raw.values()])
    t_cal = {t: round1(min(98.0, (r / max_t_raw) * 98.0)) for t, (r, _) in t_raw.items()}

    # 2. Concepts
    c_stats = {}
    c_weighted = {}
    for c in concepts:
        connected = backlinks[c] | outgoing[c]
        linked_t = [s for s in connected if s in thinker_set]
        c_weighted[c] = sum((t_cal.get(s, 20.0)) / 100.0 for s in linked_t)
        eps = set()
        for ts in linked_t:
            eps |= thinker_epochs.get(ts, set())
        for s in connected:
            ep = extract_epoch(s)
            if ep:
                eps.add(ep)
        c_stats[c] = {
            "backlinks": len(backlinks[c]),
            "peerBacklinks": len(linked_t),
            "mentions": 0,
            "concepts": sum(1 for s in connected if s.startswith("E_Concepts/") and s != c),
            "disciplines": sum(1 for s in connected if s.startswith("B_Disciplines/")),
            "works": sum(1 for s in connected if s.startswith("D_Oeuvres/")),
            "epochs": len(eps),
            "hop2": 0,
        }

    c_max = {
        "weighted": max([1.0] + list(c_weighted.values())),
        "works": max([1] + [s["works"] for s in c_stats.values()]),
        "epochs": max([1] + [s["epochs"] for s in c_stats.values()]),
        "concepts": max([1] + [s["concepts"] for s in c_stats.values()]),
        "disciplines": max([1] + [s["disciplines"] for s in c_stats.values()]),
    }
    c_raw = {}
    for c, s in c_stats.items():
        raw = (
            40 * norm_log(c_weighted[c], c_max["weighted"])
            + 20 * norm_log(s["works"], c_max["works"])
            + 15 * norm_lin(s["epochs"], c_max["epochs"])
            + 15 * norm_log(s["concepts"], c_max["concepts"])
            + 10 * norm_lin(s["disciplines"], c_max["disciplines"])
        )
        c_raw[c] = (raw, s)

    # 3. Œuvres
    w_stats = {}
    w_citers = {}
    for w in works:
        connected = backlinks[w] | outgoing[w]
        linked_t = [s for s in connected if s in thinker_set]
        rx = build_work_italic_regex(title_by_slug[w])
        it_mentions = set()
        if rx:
            for other in slugs:
                if other != w and rx.search(norm_italics[other]):
                    it_mentions.add(other)
        all_citers = backlinks[w] | it_mentions
        w_citers[w] = len(all_citers)

        eps = set()
        for s in set(linked_t) | all_citers:
            eps |= thinker_epochs.get(s, set())
            ep = extract_epoch(s)
            if ep:
                eps.add(ep)

        folder_low = strip_accents(w.split("/")[1]).lower() if "/" in w else ""
        matched_authors = []
        for ts in linked_t:
            stem = strip_accents(ts.split("/")[-1]).lower()
            parts = [p for p in stem.split("_") if len(p) >= 4]
            if any(p in folder_low for p in parts):
                matched_authors.append(ts)
        if matched_authors:
            author_score = max(t_cal.get(a, 0.0) for a in matched_authors)
        elif linked_t:
            author_score = max(t_cal.get(a, 0.0) for a in linked_t) * 0.7
        else:
            author_score = 0.0

        w_stats[w] = {
            "backlinks": len(backlinks[w]),
            "peerBacklinks": len(linked_t),
            "mentions": len(it_mentions),
            "concepts": sum(1 for s in connected if s.startswith("E_Concepts/")),
            "disciplines": sum(1 for s in connected if s.startswith("B_Disciplines/")),
            "works": sum(1 for s in connected if s.startswith("D_Oeuvres/") and s != w),
            "epochs": len(eps),
            "hop2": 0,
            "authorScore": round1(author_score),
        }

    w_max = {
        "citers": max([1] + list(w_citers.values())),
        "peerBacklinks": max([1] + [s["peerBacklinks"] for s in w_stats.values()]),
        "concepts": max([1] + [s["concepts"] for s in w_stats.values()]),
        "epochs": max([1] + [s["epochs"] for s in w_stats.values()]),
        "authorScore": max([1.0] + [s["authorScore"] for s in w_stats.values()]),
    }
    w_raw = {}
    for w, s in w_stats.items():
        raw = (
            30 * norm_log(w_citers[w], w_max["citers"])
            + 20 * norm_log(s["peerBacklinks"], w_max["peerBacklinks"])
            + 20 * norm_log(s["concepts"], w_max["concepts"])
            + 15 * norm_lin(s["epochs"], w_max["epochs"])
            + 15 * norm_lin(s["authorScore"], w_max["authorScore"])
        )
        w_raw[w] = (raw, s)

    # 4 & 5. Disciplines et Périodes
    def score_hubs(group):
        h_stats = {}
        for g in group:
            connected = backlinks[g] | outgoing[g]
            linked_t = [s for s in connected if s in thinker_set]
            eps = set()
            for ts in linked_t:
                eps |= thinker_epochs.get(ts, set())
            own_ep = extract_epoch(g)
            if own_ep:
                eps.add(own_ep)
            h_stats[g] = {
                "backlinks": len(backlinks[g]),
                "peerBacklinks": len(linked_t),
                "mentions": 0,
                "concepts": sum(1 for s in connected if s.startswith("E_Concepts/")),
                "disciplines": sum(1 for s in connected if s.startswith("B_Disciplines/") and s != g),
                "works": sum(1 for s in connected if s.startswith("D_Oeuvres/")),
                "epochs": len(eps),
                "hop2": 0,
            }
        h_max = {
            k: max([1] + [s[k] for s in h_stats.values()])
            for k in ("peerBacklinks", "concepts", "works", "backlinks", "epochs")
        }
        out = {}
        for g, s in h_stats.items():
            raw = (
                35 * norm_log(s["peerBacklinks"], h_max["peerBacklinks"])
                + 25 * norm_log(s["concepts"], h_max["concepts"])
                + 20 * norm_log(s["works"], h_max["works"])
                + 10 * norm_log(s["backlinks"], h_max["backlinks"])
                + 10 * norm_lin(s["epochs"], h_max["epochs"])
            )
            out[g] = (raw, s)
        return out

    d_raw = score_hubs(disciplines)
    p_raw = score_hubs(periods)

    by_family = {
        "penseurs": t_raw,
        "concepts": c_raw,
        "oeuvres": w_raw,
        "disciplines": d_raw,
        "periodes": p_raw,
    }

    all_entries = []
    summaries = []
    for fam in ("penseurs", "concepts", "oeuvres", "disciplines", "periodes"):
        fmap = by_family[fam]
        max_raw = max([1.0] + [r for r, _ in fmap.values()])
        items = []
        for slug, (raw, breakdown) in fmap.items():
            score = round1(min(98.0, (raw / max_raw) * 98.0)) if raw > 0 else 0.0
            items.append({
                "slug": slug,
                "url": f"/{slug}/",
                "title": title_by_slug[slug],
                "category": category_of(slug),
                "family": fam,
                "familyLabel": FAMILY_LABELS[fam],
                "score": score,
                "rawScore": round1(raw),
                "familyRank": 0,
                "globalRank": 0,
                "breakdown": breakdown,
            })
        items.sort(key=lambda x: (-x["score"], -x["rawScore"], -x["breakdown"]["backlinks"], x["title"]))
        for idx, item in enumerate(items, 1):
            item["familyRank"] = idx
        top = items[0] if items else None
        summaries.append({
            "family": fam,
            "label": FAMILY_LABELS[fam],
            "count": len(items),
            "median": median([i["score"] for i in items]),
            "topEntry": (
                {"title": top["title"], "slug": top["slug"], "score": top["score"]}
                if top
                else None
            ),
        })
        all_entries.extend(items)

    all_entries.sort(key=lambda x: (-x["score"], -x["breakdown"]["backlinks"], x["title"]))
    for idx, item in enumerate(all_entries, 1):
        item["globalRank"] = idx

    return {
        "name": "Empreinte philo.page",
        "version": "1.0",
        "generatedAt": datetime.now(timezone.utc).isoformat(),
        "totalEntries": len(all_entries),
        "summaries": summaries,
        "entries": all_entries,
    }


def main(argv):
    parser = argparse.ArgumentParser(description="Score d'empreinte philosophique sur 100 (Empreinte philo.page)")
    parser.add_argument(
        "--family",
        choices=("penseurs", "concepts", "oeuvres", "disciplines", "periodes", "all"),
        default="penseurs",
        help="Famille à afficher (défaut : penseurs)",
    )
    parser.add_argument("--top", type=int, default=25, help="Nombre de lignes à afficher (défaut : 25)")
    parser.add_argument("--all", action="store_true", help="Afficher toutes les fiches de la famille")
    parser.add_argument("--fiche", type=str, help="Filtrer par nom / slug (insensible aux accents)")
    parser.add_argument("--json", action="store_true", help="Sortie JSON complète")
    args = parser.parse_args(argv)

    report = compute_report()

    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
        return 0

    if args.fiche:
        q = strip_accents(args.fiche).lower()
        matches = [
            e for e in report["entries"]
            if q in strip_accents(e["title"]).lower() or q in strip_accents(e["slug"]).lower()
        ]
        if not matches:
            print(f"Aucune fiche trouvée pour « {args.fiche} ».")
            return 1
        for e in matches:
            b = e["breakdown"]
            print(
                f"[{e['familyLabel']} #{e['familyRank']}] {e['title']} — {e['score']:.1f}/100 "
                f"(brut {e['rawScore']:.1f}) · {e['slug']}"
            )
            print(
                f"   liens={b['backlinks']} pairs={b['peerBacklinks']} mentions={b['mentions']} "
                f"concepts={b['concepts']} disc={b['disciplines']} œuvres={b['works']} "
                f"époques={b['epochs']} hop2={b['hop2']}"
                + (f" auteur={b['authorScore']}" if "authorScore" in b else "")
            )
        return 0

    print("Empreinte philo.page — Synthèse par famille")
    print("-" * 74)
    for s in report["summaries"]:
        top = s["topEntry"]
        top_str = f"{top['title']} ({top['score']:.1f})" if top else "—"
        print(f"  {s['label']:20s} {s['count']:3d} fiches · médiane {s['median']:4.1f} · #1 {top_str}")
    print("-" * 74)

    items = (
        report["entries"]
        if args.family == "all"
        else [e for e in report["entries"] if e["family"] == args.family]
    )
    items.sort(key=lambda x: (-x["score"], -x["breakdown"]["backlinks"], x["title"]))
    shown = items if args.all else items[: args.top]

    print(f"\n{'#':>3} {'Score':>5}  {'Lnk':>3} {'Pair':>4} {'Mnt':>3} {'Cnc':>3} {'Dsc':>3} {'Ep':>2}  Fiche")
    for idx, e in enumerate(shown, 1):
        b = e["breakdown"]
        print(
            f"{idx:3d} {e['score']:5.1f}  {b['backlinks']:3d} {b['peerBacklinks']:4d} "
            f"{b['mentions']:3d} {b['concepts']:3d} {b['disciplines']:3d} {b['epochs']:2d}  "
            f"{e['title']}"
            + (f" [{e['familyLabel']}]" if args.family == "all" else "")
        )
    print(f"\nTotal calculé : {report['totalEntries']} fiches.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
