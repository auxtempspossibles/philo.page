#!/usr/bin/env python3
"""
Contrôle d'hygiène globale du dépôt Philo (dépôt public).

Contrôles bloquants :
  1. Liens Markdown [libellé](cible) valides dans la documentation racine
     (README.md, AGENTS.md, CONTRIBUTING.md, VERIFICATION.md)
  2. Nommage ASCII sans espaces ni accents dans les 13 racines du coffre
  3. Zéro fuite de données personnelles, chemins locaux absolus (/Users/<nom>,
     /home/<nom>), secrets/tokens ou marqueurs d'infrastructure privée

Usage :
  python3 scripts/hygiene_check.py [--verbose]

Code de sortie : 0 si OK, 1 si au moins une erreur.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

RACINES = (
    "01_Antiquite", "02_Moyen_Age", "03_Renaissance", "04_Modernite",
    "05_XIXe_Siecle", "06_Xxe_Siecle", "07_Contemporain",
    "A_Grege_Traditions", "B_Disciplines", "C_Philosophes",
    "D_Oeuvres", "E_Concepts", "F_Auteurs_Contemporains",
)

ROOT_DOCS = (
    "README.md", "AGENTS.md", "CONTRIBUTING.md", "VERIFICATION.md",
)

TRACKED_DOT_DIRS = {".github", ".collation"}

SKIP_DIRS = {
    "__pycache__", "copilot", "node_modules", "dist", "wiki",
}

SKIP_FILES = {
    "site/package-lock.json",
    "scripts/hygiene_check.py",
    # La déclaration des termes privés les contient par nature : la scanner ferait échouer
    # la porte sur le fichier censé la protéger. Il est ignoré par git, donc jamais publié.
    "private_terms.txt",
}

BINARY_EXTS = {
    ".png", ".jpg", ".jpeg", ".gif", ".webp", ".ico", ".svg",
    ".mp4", ".webm", ".mov", ".pdf", ".zip", ".gz", ".pyc", ".woff2", ".woff",
}

MD_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)]+)\)")
INLINE_CODE_RE = re.compile(r"``.*?``|`[^`]*`")
ASCII_NAME_RE = re.compile(r"^[A-Za-z0-9_.-]+$")

LEAK_PATTERNS = [
    ("chemin local macOS", re.compile(r"/Users/[A-Za-z0-9._-]+/")),
    ("chemin local Linux", re.compile(r"/home/[A-Za-z0-9._-]+/")),
    ("clé AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("token GitHub", re.compile(r"\b(?:ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("clé API OpenAI/Stripe", re.compile(r"\bsk-(?:live|test|proj|ant-)?[A-Za-z0-9_-]{20,}\b")),
    ("clé Google API", re.compile(r"\bAIza[0-9A-Za-z_-]{35}\b")),
    ("token Slack", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b")),
    ("clé privée", re.compile(r"BEGIN (?:RSA |OPENSSH |EC |DSA )?PRIVATE KEY")),
]

# Termes privés de ce dépôt (nom de machine, pseudo, dépôt privé…) : ils ne sont PAS écrits
# dans ce fichier, sinon le détecteur devient lui-même la fuite qu'il traque — c'est ce qui
# est arrivé jusqu'au 2026-12-02, et cela a obligé à réécrire l'historique pour les retirer.
# Ils se déclarent hors du dépôt :
#   - variable d'environnement PHILO_PRIVATE_TERMS="terme1,terme2"
#   - ou fichier `private_terms.txt` à la racine, listé dans .gitignore (un terme par ligne)
PRIVATE_TERMS_FILE = os.path.join(ROOT, "private_terms.txt")


def private_terms() -> list[str]:
    """Les termes privés déclarés hors du dépôt versionné (env, puis fichier ignoré)."""
    termes: list[str] = []
    for t in os.environ.get("PHILO_PRIVATE_TERMS", "").split(","):
        if t.strip():
            termes.append(t.strip())
    if os.path.isfile(PRIVATE_TERMS_FILE):
        with open(PRIVATE_TERMS_FILE, encoding="utf-8", errors="replace") as f:
            for ligne in f:
                ligne = ligne.strip()
                if ligne and not ligne.startswith("#"):
                    termes.append(ligne)
    return termes


def _motif_termes(termes: list[str]):
    if not termes:
        return None
    alternance = "|".join(re.escape(t) for t in termes)
    return re.compile(rf"\b(?:{alternance})\b", re.IGNORECASE)


if _motif_termes(private_terms()) is not None:
    LEAK_PATTERNS.append(("référence infra privée", _motif_termes(private_terms())))


def check_root_doc_links():
    erreurs = []
    for doc in ROOT_DOCS:
        path = os.path.join(ROOT, doc)
        if not os.path.isfile(path):
            continue
        in_fence = False
        with open(path, encoding="utf-8", errors="replace") as f:
            for lineno, raw_line in enumerate(f, 1):
                stripped = raw_line.strip()
                if stripped.startswith("```"):
                    in_fence = not in_fence
                    continue
                if in_fence:
                    continue
                line = INLINE_CODE_RE.sub("", raw_line)
                for m in MD_LINK_RE.finditer(line):
                    tgt = m.group(2).strip().split()[0].split("#")[0]
                    if not tgt or tgt.startswith(("http://", "https://", "mailto:", "#")):
                        continue
                    resolved = os.path.normpath(os.path.join(ROOT, tgt))
                    if not os.path.exists(resolved):
                        erreurs.append((doc, lineno, f"lien Markdown cassé : ({tgt})"))
                    elif os.path.isdir(resolved) and not tgt.endswith("/"):
                        erreurs.append((doc, lineno, f"lien vers un dossier sans '/' (probable .md manquant) : ({tgt})"))
    return erreurs


def check_naming():
    erreurs = []
    for racine in RACINES:
        base = os.path.join(ROOT, racine)
        if not os.path.isdir(base):
            continue
        for dp, dirs, files in os.walk(base):
            dirs[:] = [d for d in dirs if not d.startswith(".")]
            for name in dirs + files:
                if name.startswith("."):
                    continue
                if not ASCII_NAME_RE.match(name):
                    rel = os.path.relpath(os.path.join(dp, name), ROOT).replace(os.sep, "/")
                    erreurs.append((rel, 0, "nom non-ASCII ou contenant des espaces"))
    return erreurs


def check_leaks():
    erreurs = []
    for dp, dirs, files in os.walk(ROOT):
        dirs[:] = [
            d for d in dirs
            if d not in SKIP_DIRS and (not d.startswith(".") or d in TRACKED_DOT_DIRS)
        ]
        for name in files:
            if name == ".DS_Store":
                continue
            ext = os.path.splitext(name)[1].lower()
            if ext in BINARY_EXTS:
                continue
            full = os.path.join(dp, name)
            rel = os.path.relpath(full, ROOT).replace(os.sep, "/")
            if rel in SKIP_FILES:
                continue
            try:
                with open(full, encoding="utf-8") as f:
                    lines = f.readlines()
            except (UnicodeDecodeError, OSError):
                continue
            for lineno, line in enumerate(lines, 1):
                for label, pattern in LEAK_PATTERNS:
                    for m in pattern.finditer(line):
                        val = m.group(0)
                        # Autoriser les exemples génériques explicites (/Users/... ou /home/...)
                        if val in ("/Users/.../", "/home/.../"):
                            continue
                        erreurs.append((rel, lineno, f"{label} détecté : {val[:40]}"))
    return erreurs


def main(argv):
    verbose = "--verbose" in argv
    err_links = check_root_doc_links()
    err_names = check_naming()
    err_leaks = check_leaks()
    erreurs = err_links + err_names + err_leaks

    print("═" * 66)
    print("CONTRÔLE D'HYGIÈNE DU DÉPÔT")
    print("═" * 66)
    print(f"Liens docs racine : {len(err_links)} erreur(s)  ·  "
          f"Nommage : {len(err_names)} erreur(s)  ·  "
          f"Fuites/secrets : {len(err_leaks)} erreur(s)")
    print(f"Erreurs : {len(erreurs)}")
    if erreurs:
        print("\nERREURS :")
        limit = len(erreurs) if verbose else 30
        for rel, lineno, msg in erreurs[:limit]:
            loc = f"{rel}:{lineno}" if lineno else rel
            print(f"  {loc}  {msg}")
        if len(erreurs) > limit:
            print(f"  … et {len(erreurs) - limit} autre(s)")
        return 1
    print("\nOK ✓ — dépôt propre (0 lien doc cassé, nommage conforme, 0 fuite)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
