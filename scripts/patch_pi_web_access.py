#!/usr/bin/env python3
"""patch_pi_web_access.py — faire passer le provider `ollama` de l'extension
`pi-web-access` de l'**API hébergée** (facturée) à l'**instance locale**.

Pourquoi. `web_search` avec `provider: ollama` appelait `https://ollama.com/api/web_search`,
qui répond depuis le 2026-12-01 :

    402 {"error":"Add usage credits to use web search, or subscribe and save up to 66%…"}

Ce n'est pas un bug de l'extension : la recherche web **hébergée** d'Ollama est un service
payant, distinct des requêtes de modèle (l'endpoint `/api/usage` compte 24 000 requêtes de
modèle sur 7 jours sans rapporter un seul crédit de recherche). En revanche, une instance
Ollama **locale** expose le même service, gratuitement et sans clé :

    POST http://localhost:11434/api/experimental/web_search   (200, résultats réels)
    POST http://localhost:11434/api/experimental/web_fetch    (200)

Le patch rend la base **configurable** (`ollamaBaseUrl` dans `~/.pi/agent/web-search.json`) ;
sans configuration, le comportement d'origine est conservé à l'identique.

**Ce patch est un secours, pas la solution principale.** La recherche qui marche sans rien
patcher est **Exa MCP** (`provider: exa`, zéro clé, chemin amont de l'extension) ; c'est elle qui
doit être primaire dans `searchRouting`, le local ne venant qu'en second. L'endpoint local
`/api/experimental/web_search` n'est **pas documenté** par Ollama (la doc officielle ne connaît que
`https://ollama.com/api/web_search`, avec clé) : il peut disparaître d'une version à l'autre.

Idempotent : relancer le script ne réapplique rien (il vérifie avant). À relancer **après
chaque mise à jour** de `pi-web-access` (l'extension vit dans `~/.pi/agent/npm/node_modules/`).

Usage :
    python3 scripts/patch_pi_web_access.py [--dry-run] [--revert]

Après application : **redémarrer pi** (l'extension est chargée en mémoire au démarrage).
"""
import argparse
import json
import os
import shutil
import sys

EXT_DIR = os.path.expanduser("~/.pi/agent/npm/node_modules/pi-web-access")
DIST = os.path.join(EXT_DIR, "dist", "index.js")
SRC = os.path.join(EXT_DIR, "ollama.ts")
CONFIG = os.path.expanduser("~/.pi/agent/web-search.json")

HELPER = '''function resolveOllamaSearchUrl() {
  const cfg = loadConfig19() || {};
  const base = typeof cfg.ollamaBaseUrl === "string" && cfg.ollamaBaseUrl.trim()
    ? cfg.ollamaBaseUrl.trim().replace(/\\/+$/, "")
    : "https://ollama.com";
  const isLocal = /^https?:\\/\\/(localhost|127\\.0\\.0\\.1|\\[::1\\])(:\\d+)?$/i.test(base);
  const path = typeof cfg.ollamaSearchPath === "string" && cfg.ollamaSearchPath.trim()
    ? cfg.ollamaSearchPath.trim()
    : (isLocal ? "/api/experimental/web_search" : "/api/web_search");
  return base + path;
}
function ollamaIsLocalEndpoint(url) {
  return /^https?:\\/\\/(localhost|127\\.0\\.0\\.1|\\[::1\\])(:\\d+)?\\//i.test(url);
}
var OLLAMA_SEARCH_URL, OLLAMA_FETCH_URL, CONFIG_PATH21, SEARCH_TIMEOUT_MS14, cachedConfig20;'''

VAR_LINE = "var OLLAMA_SEARCH_URL, OLLAMA_FETCH_URL, CONFIG_PATH21, SEARCH_TIMEOUT_MS14, cachedConfig20;"

OLD_INIT = '''    OLLAMA_SEARCH_URL = "https://ollama.com/api/web_search";
    OLLAMA_FETCH_URL = "https://ollama.com/api/web_fetch";
    CONFIG_PATH21 = getWebSearchConfigPath();'''
NEW_INIT = '''    OLLAMA_FETCH_URL = "https://ollama.com/api/web_fetch";
    CONFIG_PATH21 = getWebSearchConfigPath();
    // après CONFIG_PATH21 : le résolveur lit le fichier de config
    OLLAMA_SEARCH_URL = resolveOllamaSearchUrl();'''

OLD_KEY = '''async function requireApiKey6(signal) {
  const apiKey = await getApiKey16(signal);'''
NEW_KEY = '''async function requireApiKey6(signal) {
  // Instance locale d'Ollama : pas de clé, pas de quota (endpoint /api/experimental/…).
  if (ollamaIsLocalEndpoint(OLLAMA_SEARCH_URL)) return "";
  const apiKey = await getApiKey16(signal);'''


def patch_dist(dry):
    s = open(DIST, encoding="utf-8").read()
    etapes = []

    if "resolveOllamaSearchUrl" not in s:
        if s.count(VAR_LINE) != 1:
            sys.exit(f"ancre introuvable dans {DIST} : la version de l'extension a changé")
        s = s.replace(VAR_LINE, HELPER)
        etapes.append("helper de résolution d'URL")
    if OLD_INIT in s:
        s = s.replace(OLD_INIT, NEW_INIT)
        etapes.append("bascule de l'initialisation après la lecture de la config")
    elif "OLLAMA_SEARCH_URL = resolveOllamaSearchUrl();" not in s:
        sys.exit(f"ancre d'initialisation introuvable dans {DIST}")
    if OLD_KEY in s:
        s = s.replace(OLD_KEY, NEW_KEY)
        etapes.append("clé facultative sur une instance locale")
    if not etapes:
        print(f"  déjà appliqué — {DIST}")
        return False
    if not dry:
        shutil.copy2(DIST, DIST + ".orig-vault")
        open(DIST, "w", encoding="utf-8").write(s)
    print(f"  patché ({', '.join(etapes)}) — {DIST}")
    return True


def patch_source(dry):
    """Le .ts n'est pas exécuté, mais il documente le patch pour la prochaine mise à jour."""
    if not os.path.exists(SRC):
        return False
    s = open(SRC, encoding="utf-8").read()
    if "resolveOllamaSearchUrl" in s:
        print(f"  déjà appliqué — {SRC}")
        return False
    s = s.replace(
        'const OLLAMA_SEARCH_URL = "https://ollama.com/api/web_search";',
        'const OLLAMA_SEARCH_URL = resolveOllamaSearchUrl();')
    s = s.replace(
        'const OLLAMA_FETCH_URL = "https://ollama.com/api/web_fetch";',
        '''const OLLAMA_FETCH_URL = "https://ollama.com/api/web_fetch";

// Patch vault Philo : l'endpoint hébergé /api/web_search est facturé (« Add usage credits »),
// tandis qu'une instance locale expose le même service sur /api/experimental/web_search,
// sans clé ni crédits. `ollamaBaseUrl` dans web-search.json suffit à basculer.
function resolveOllamaSearchUrl(): string {
	const cfg = loadConfig() as Record<string, unknown>;
	const base = typeof cfg.ollamaBaseUrl === "string" && (cfg.ollamaBaseUrl as string).trim()
		? (cfg.ollamaBaseUrl as string).trim().replace(/\\/+$/, "")
		: "https://ollama.com";
	const isLocal = /^https?:\\/\\/(localhost|127\\.0\\.0\\.1|\\[::1\\])(:\\d+)?$/i.test(base);
	const path = typeof cfg.ollamaSearchPath === "string" && (cfg.ollamaSearchPath as string).trim()
		? (cfg.ollamaSearchPath as string).trim()
		: isLocal ? "/api/experimental/web_search" : "/api/web_search";
	return base + path;
}

function ollamaIsLocalEndpoint(url: string): boolean {
	return /^https?:\\/\\/(localhost|127\\.0\\.0\\.1|\\[::1\\])(:\\d+)?\\//i.test(url);
}''')
    s = s.replace('async function requireApiKey(signal?: AbortSignal): Promise<string> {',
                  'async function requireApiKey(signal?: AbortSignal): Promise<string> {\n'
                  '\tif (ollamaIsLocalEndpoint(OLLAMA_SEARCH_URL)) return ""; // instance locale : pas de clé')
    if not dry:
        shutil.copy2(SRC, SRC + ".orig-vault")
        open(SRC, "w", encoding="utf-8").write(s)
    print(f"  patché (source .ts) — {SRC}")
    return True


def patch_config(dry):
    cfg = {}
    if os.path.exists(CONFIG):
        cfg = json.load(open(CONFIG, encoding="utf-8"))
    if cfg.get("ollamaBaseUrl") == "http://localhost:11434":
        print(f"  config déjà réglée — {CONFIG}")
        return False
    cfg["ollamaBaseUrl"] = "http://localhost:11434"
    cfg.setdefault("searchProvider", "ollama")
    if not dry:
        if os.path.exists(CONFIG):
            shutil.copy2(CONFIG, CONFIG + ".orig-vault")
        json.dump(cfg, open(CONFIG, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print(f"  config réglée (ollamaBaseUrl = http://localhost:11434) — {CONFIG}")
    return True


def main(argv):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--revert", action="store_true", help="restaurer les .orig-vault")
    a = ap.parse_args(argv)

    if not os.path.isdir(EXT_DIR):
        sys.exit(f"extension absente : {EXT_DIR}")

    if a.revert:
        for f in (DIST, SRC, CONFIG):
            bak = f + ".orig-vault"
            if os.path.exists(bak):
                shutil.copy2(bak, f)
                print(f"  restauré — {f}")
        return 0

    print("patch pi-web-access → instance Ollama locale")
    patch_dist(a.dry_run)
    patch_source(a.dry_run)
    patch_config(a.dry_run)
    if a.dry_run:
        print("(simulation : rien n'a été écrit)")
    else:
        print("\nRedémarrer pi pour que l'extension recharge le module patché.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
