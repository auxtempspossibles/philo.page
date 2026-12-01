# 01 — Plan immédiat : mettre `philo.page` en ligne sur GitHub Pages

> **Date** : 2026-12-01
> **Statut** : **PRIORITÉ IMMÉDIATE** (à exécuter maintenant, avant les plans futurs [`02_harnais_curateur_contributions.md`](./02_harnais_curateur_contributions.md) et [`03_graphe_mcp_harnais_dialectique.md`](./03_graphe_mcp_harnais_dialectique.md))
> **Principe** : Faire simple et rapide sur **GitHub Pages** pour mettre `https://philo.page` en ligne dès maintenant. Si des besoins dynamiques apparaissent plus tard (formulaire sans compte GitHub, Remote MCP, Stripe), on migrera l'hébergement vers Cloudflare Pages + Workers sans toucher au dépôt GitHub ni au nom de domaine.

---

## 1. Diagnostic mesuré (2026-12-01)

Bonne nouvelle : **le site build déjà à 100 % sur GitHub Actions.**

| Élément | État mesuré | Action requise |
|---|---|---|
| Build Astro (`site/`) + `quality_gate.py` | **AU VERT** (run `46750992581` sur `ff02435` : job `Build Astro (philo.page)` passé sur `ubuntu-latest`, artefact `github-pages` généré) | Aucune — prêt à déployer |
| `.github/workflows/quality.yml` | **BLOQUEUR SÉCURITÉ** : déclenché sur `pull_request` avec `runs-on: [self-hosted, philo-ci]` (`zotac-philo-1`) | **Basculer sur `ubuntu-latest` AVANT de passer le dépôt en public** |
| Licence (`LICENSE`) | Absente à la racine | Ajouter `LICENSE` avant l'ouverture publique |
| Visibilité du dépôt `soloofboom/Philo` | `isPrivate: true` | Passer en **public** (nécessaire pour GitHub Pages gratuit et `ubuntu-latest` illimité) |
| GitHub Pages (`soloofboom/Philo`) | Non activé (`GET /repos/soloofboom/Philo/pages` → HTTP `404`, seule cause d'échec du job `Publier sur philo.page`) | Activer GitHub Pages avec source **GitHub Actions** |
| DNS de `philo.page` (registrar OVH Canada, `ns10.ovh.ca` / `dns10.ovh.ca`) | `A philo.page` → `213.186.33.5` (parking OVH), pas de `CNAME` pour `www.philo.page` | Pointer vers les IPs GitHub Pages + `www` → `soloofboom.github.io` |
| `site/public/CNAME` & `site/astro.config.mjs` | Déjà configurés (`philo.page` et `site: 'https://philo.page'`) | Aucune |

---

## 2. Plan d'exécution étape par étape (dans l'ordre strict)

### Étape 1 — Sécuriser la CI avant d'ouvrir le dépôt (OBLIGATOIRE)
> **Pourquoi en premier** : sur un dépôt **public**, un workflow déclenché sur `pull_request` qui tourne sur un runner **self-hosted** (`zotac-philo-1`) permettrait à n'importe qui d'exécuter du code arbitraire sur la machine personnelle en ouvrant une PR.

- [ ] Modifier [`.github/workflows/quality.yml`](../../.github/workflows/quality.yml) : passer `runs-on: [self-hosted, philo-ci]` à `runs-on: ubuntu-latest`.
- [ ] Vérifier qu'aucun secret, token ou fichier privé indésirable n'est suivi dans git (`git ls-files`, contrôle rapide de `notes/`, `strategie/`, `copilot/`).
- [ ] Optionnel : désenregistrer ou stopper le service runner `zotac-philo-1` une fois `ubuntu-latest` validé sur `main`.

### Étape 2 — Préparer le minimum open-source propre
- [ ] Ajouter un fichier `LICENSE` à la racine (recommandé : **`CC-BY-SA 4.0`** pour les fiches philosophiques + **`MIT`** pour `scripts/` et `site/`).
- [ ] Vérifier rapidement [`.github/workflows/deploy-site.yml`](../../.github/workflows/deploy-site.yml) (noter l'avertissement Node.js 20 déprécié sur `actions/deploy-pages@v4` — non bloquant aujourd'hui, à garder en tête).
- [ ] Committer et pousser ces ajustements sur `main` ; vérifier que `Qualité du coffre` passe au vert sur `ubuntu-latest`.

### Étape 3 — Passer le dépôt en public & activer GitHub Pages
- [ ] Passer `soloofboom/Philo` en **Public** (`Settings → General → Danger Zone → Change visibility` ou `gh repo edit soloofboom/Philo --visibility public`).
- [ ] Renseigner la homepage du dépôt : `https://philo.page` (`gh repo edit soloofboom/Philo --homepage https://philo.page`).
- [ ] Activer **GitHub Pages** : `Settings → Pages → Build and deployment → Source : GitHub Actions`.
- [ ] Relancer le workflow `Déployer philo.page (GitHub Pages)` (`gh workflow run deploy-site.yml`).
- [ ] Vérifier que le job `Publier sur philo.page` passe au vert.

### Étape 4 — Configurer le DNS `philo.page` chez OVH Canada
Dans l'espace client OVH (zone DNS de `philo.page`), supprimer l'enregistrement `A` de parking `213.186.33.5` et ajouter :

| Type | Sous-domaine | Cible |
|---|---|---|
| `A` | *(vide / `@`)* | `185.199.108.153` |
| `A` | *(vide / `@`)* | `185.199.109.153` |
| `A` | *(vide / `@`)* | `185.199.110.153` |
| `A` | *(vide / `@`)* | `185.199.111.153` |
| `AAAA` *(optionnel IPv6)* | *(vide / `@`)* | `2606:50c0:8000::153`, `::153` (8001, 8002, 8003) |
| `CNAME` | `www` | `soloofboom.github.io.` |

- [ ] Vérifier la propagation DNS : `dig +short A philo.page` (doit retourner les 4 IPs `185.199.108–111.153`).
- [ ] Dans `Settings → Pages`, confirmer `Custom domain : philo.page` puis cocher **Enforce HTTPS** dès que le certificat Let's Encrypt est émis (généralement 5 à 30 min après la propagation DNS).

### Étape 5 — Smoke-test de mise en ligne
- [ ] Ouvrir `https://philo.page` : HTTP `200`, cadenas HTTPS valide, zéro erreur console.
- [ ] Vérifier `https://www.philo.page` (redirection propre vers `https://philo.page`).
- [ ] Tester 3 parcours clés :
  1. Recherche `Ctrl/⌘ + K` (ex. `Schelling`, `Dostoïevski`, `Parménide`),
  2. Ouverture d'une fiche penseur + rétroliens (backlinks) + lien « Voir sur GitHub »,
  3. Affichage du graphe interactif WebGL (Sigma.js).
- [ ] Vérifier que tout nouveau push sur `main` redéploie automatiquement `philo.page` en < 2 min.

---

## 3. Critères de sortie (Done)

- `https://philo.page` est accessible publiquement en HTTPS.
- Les deux workflows GitHub Actions (`Qualité du coffre` et `Déployer philo.page`) tournent 100 % sur `ubuntu-latest` et sont au vert sur `main`.
- Le runner self-hosted `zotac-philo-1` n'est plus exposé aux PRs publiques.

---

## 4. Porte de sortie future (quand transiger hors de GitHub Pages)

Ne **rien** changer tant que le site est purement statique + contributions par PR GitHub directe.
Le basculement vers **Cloudflare Pages + Workers** (déjà anticipé dans [`PLAN/34`](../34_site_philo_page.md) et [`03_graphe_mcp_harnais_dialectique.md`](./03_graphe_mcp_harnais_dialectique.md)) ne devient nécessaire que lorsqu'on active l'un de ces trois besoins :
1. Formulaire de contribution **sans compte GitHub** (Worker + Turnstile → PR bot),
2. Serveur **Remote MCP** (`mcp.philo.page`) avec OAuth / clés API,
3. Produit payant SaaS (Stripe, comptes utilisateurs, streaming multi-agents).
