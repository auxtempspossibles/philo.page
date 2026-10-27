#!/bin/sh
# dsh-research-verify — Ollama web search client
# Usage: sh research.sh "query" [max_results]
#
# Calls Ollama's hosted web search API (free account key) and prints
# title/url/snippet for each result. The key is read from $OLLAMA_API_KEY,
# falling back to the value exported in ~/.zshrc (without printing it).

set -eu

QUERY="${1:-}"
[ -n "$QUERY" ] || { echo "Usage: sh research.sh <query> [max_results]" >&2; exit 1; }
MAX="${2:-5}"

KEY="${OLLAMA_API_KEY:-}"
if [ -z "$KEY" ]; then
  KEY=$(grep -o 'OLLAMA_API_KEY=[^ "]*' "$HOME/.zshrc" 2>/dev/null | head -1 | cut -d= -f2-)
fi
[ -n "$KEY" ] || { echo "Erreur: OLLAMA_API_KEY absente (crée une clé gratuite sur ollama.com)" >&2; exit 2; }

curl -sS https://ollama.com/api/web_search \
  -H "Authorization: Bearer $KEY" \
  -H "Content-Type: application/json" \
  -d "{\"query\":$(printf '%s' "$QUERY" | python3 -c 'import sys,json;print(json.dumps(sys.stdin.read()))'),\"max_results\":$MAX}" \
| python3 -c "
import sys, json
d = json.load(sys.stdin)
results = d.get('results', [])
if not results:
    print('Aucun résultat.')
for r in results:
    title = r.get('title', '?')
    url = r.get('url', '')
    print(f'- [{title}]({url})')
    snippet = (r.get('content') or '').replace(chr(10), ' ').strip()
    if snippet:
        print('  ' + snippet[:300])
    print()
"