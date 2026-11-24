#!/bin/bash
# setup-ci-runner.sh — installe le runner GitHub Actions du coffre Philo.
#
# Pourquoi un runner self-hosted : le coffre est un dépôt **privé** et la CI
# (`ubuntu-latest`) consomme des minutes GitHub-hosted. Tant que la facturation
# du compte n'est pas réglée, le job ne démarre même pas (« the job was not
# started because recent account payments have failed »). Un runner self-hosted
# ne consomme **aucune** minute : c'est la voie de secours.
#
# ⚠️ Un runner self-hosted est rattaché à **un seul dépôt**. Les runners de RIF
# (Mac Studio ×6, Zotac ×2) servent `soloofboom/rif` : ils ne peuvent pas
# exécuter le job du coffre. Il faut donc une instance **dédiée** à
# `soloofboom/Philo`, installée à côté, sans toucher aux autres.
#
# Usage :
#   # depuis le poste de travail, avec `gh` connecté et le SSH configuré :
#   ./scripts/setup-ci-runner.sh --remote zotac
#
#   # ou, directement sur la machine cible :
#   export REG_TOKEN=...            # jeton d'enregistrement (repo > Settings > Actions > Runners)
#   ./scripts/setup-ci-runner.sh
#
# variables d'environnement reconnues :
#   PHILO_REPO      dépôt cible            (défaut : soloofboom/Philo)
#   RUNNER_DIR      dossier d'installation (défaut : $HOME/actions-runner-philo)
#   RUNNER_NAME     nom du runner         (défaut : zotac-philo-1)
#   RUNNER_LABELS   labels personnalisés  (défaut : philo-ci)
#   RUNNER_VERSION  version du runner     (défaut : dernière, via l'API GitHub)

set -euo pipefail

REPO="${PHILO_REPO:-soloofboom/Philo}"
RUNNER_DIR="${RUNNER_DIR:-$HOME/actions-runner-philo}"
RUNNER_NAME="${RUNNER_NAME:-zotac-philo-1}"
RUNNER_LABELS="${RUNNER_LABELS:-philo-ci}"
REMOTE_HOST=""

# ---------------------------------------------------------------------------
# Arguments
# ---------------------------------------------------------------------------
while [ $# -gt 0 ]; do
  case "$1" in
    --remote) REMOTE_HOST="$2"; shift 2 ;;
    --help|-h) sed -n '2,30p' "$0"; exit 0 ;;
    *) echo "Option inconnue : $1" >&2; exit 1 ;;
  esac
done

# Chemin du script — résolu seulement dans le mode distant (exécuté par
# `bash -s` sur la cible, où BASH_SOURCE n'existe pas).
SCRIPT_PATH="$(cd "$(dirname "${BASH_SOURCE[0]:-$0}")" && pwd)/$(basename "${BASH_SOURCE[0]:-$0}")"

# ---------------------------------------------------------------------------
# Mode distant : on ré-exécute ce script sur la machine cible.
# Le jeton d'enregistrement est généré ici (avec `gh`) et transmis par
# l'environnement — c'est un jeton à usage unique, valable une heure.
# ---------------------------------------------------------------------------
if [ -n "$REMOTE_HOST" ]; then
  command -v gh >/dev/null || { echo "gh est requis pour --remote" >&2; exit 1; }
  REG_TOKEN="$(gh api -X POST "repos/$REPO/actions/runners/registration-token" --jq .token)"
  echo "→ Enregistrement sur $REMOTE_HOST ($REPO)…"
  # RUNNER_DIR n'est pas transmis : la cible garde son propre $HOME (le chemin
  # serait sinon expandu ici, sur le poste de travail).
  ssh -o BatchMode=yes "$REMOTE_HOST" \
    "PHILO_REPO='$REPO' RUNNER_NAME='$RUNNER_NAME' RUNNER_LABELS='$RUNNER_LABELS' REG_TOKEN='$REG_TOKEN' bash -s" \
    < "$SCRIPT_PATH"
  echo
  echo "→ Vérification de l'état du runner :"
  # Le nom d'unité est dérivé par GitHub (owner-repo.runner-name, casse
  # conservée) : on liste les services plutôt que de deviner le nom exact.
  ssh -o BatchMode=yes "$REMOTE_HOST" \
    "systemctl list-units --type=service --all | grep -i 'actions.runner.*${RUNNER_NAME}' || true"
  exit 0
fi

# ---------------------------------------------------------------------------
# Mode local : installation sur cette machine
# ---------------------------------------------------------------------------
if [ -z "${REG_TOKEN:-}" ]; then
  command -v gh >/dev/null || { echo "REG_TOKEN ou gh est requis" >&2; exit 1; }
  REG_TOKEN="$(gh api -X POST "repos/$REPO/actions/runners/registration-token" --jq .token)"
fi

if [ -x "$RUNNER_DIR/config.sh" ]; then
  echo "Runner déjà installé dans $RUNNER_DIR — pour le réenregistrer, le retirer d'abord :"
  echo "  sudo $RUNNER_DIR/svc.sh stop && sudo $RUNNER_DIR/svc.sh uninstall && rm -rf $RUNNER_DIR"
  exit 1
fi

# Version du runner : dernière connue, sauf RUNNER_VERSION
if [ -z "${RUNNER_VERSION:-}" ]; then
  RUNNER_VERSION="$(curl -fsSL https://api.github.com/repos/actions/runner/releases/latest \
    | python3 -c 'import sys,json; print(json.load(sys.stdin)["tag_name"])')"
fi

case "$(uname -s)" in
  Linux)  PKG="actions-runner-linux-x64-${RUNNER_VERSION#v}.tar.gz" ;;
  Darwin) PKG="actions-runner-osx-arm64-${RUNNER_VERSION#v}.tar.gz" ;;
  *) echo "Plateforme non gérée : $(uname -s)" >&2; exit 1 ;;
esac
URL="https://github.com/actions/runner/releases/download/${RUNNER_VERSION}/${PKG}"

echo "→ Téléchargement du runner ${RUNNER_VERSION}…"
mkdir -p "$RUNNER_DIR"
cd "$RUNNER_DIR"
curl -fsSL -o "$PKG" "$URL"
tar xzf "$PKG"
rm -f "$PKG"

echo "→ Enregistrement sur $REPO (nom : $RUNNER_NAME, labels : $RUNNER_LABELS)…"
./config.sh --url "https://github.com/$REPO" \
            --token "$REG_TOKEN" \
            --name "$RUNNER_NAME" \
            --labels "$RUNNER_LABELS" \
            --unattended \
            --replace

echo "→ Installation du service…"
if [ "$(uname -s)" = "Linux" ]; then
  sudo ./svc.sh install
  sudo ./svc.sh start
else
  ./run.sh --unattended &
  echo "  (sur macOS, lancer manuellement : $RUNNER_DIR/run.sh)"
fi

echo
echo "✅ Runner '$RUNNER_NAME' enregistré sur $REPO."
echo "   Étiquette de job à utiliser dans le workflow : runs-on: [self-hosted, $RUNNER_LABELS]"
