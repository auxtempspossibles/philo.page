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
| `.github/workflows/quality.yml` | **FAIT** (`bc22fc4`) : basculé sur `runs-on: ubuntu-latest` | Vérifié au vert sur `ubuntu-latest` |
| Licence (`LICENSE`) | **FAIT** (`bc22fc4`) : CC BY-SA 4.0 + MIT | Ajoutée à la racine |
| Visibilité du dépôt `soloofboom/Philo` | À passer en **public** | Nécessaire pour GitHub Pages gratuit et `ubuntu-latest` illimité |
| GitHub Pages (`soloofboom/Philo`) | Non activé (`GET /repos/soloofboom/Philo/pages` → HTTP `404`) | Activer GitHub Pages avec source **GitHub Actions** |
| DNS de `philo.page` | À pointer vers GitHub Pages | Enregistrements `A` GitHub Pages + `CNAME` `www` → `soloofboom.github.io` |
| `site/public/CNAME` & `site/astro.config.mjs` | Déjà configurés (`philo.page` et `site: 'https://philo.page'`) | Aucune |

---

## 2. Plan d'exécution étape par étape (dans l'ordre strict)

### Étape 1 — Sécuriser la CI avant d'ouvrir le dépôt (OBLIGATOIRE)
> **Pourquoi en premier** : sur un dépôt **public**, un workflow déclenché sur `pull_request` qui tourne sur un runner **self-hosted** permettrait à n'importe qui d'exécuter du code arbitraire sur une machine privée en ouvrant une PR.

- [x] Modifier [`.github/workflows/quality.yml`](../../.github/workflows/quality.yml) : passer à `runs-on: ubuntu-latest`.
- [x] Vérifier qu'aucun secret, token ou fichier privé indésirable n'est suivi dans git (`git ls-files`).
- [ ] Désenregistrer tout ancien runner self-hosted éventuel sur le dépôt.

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

### Étape 4 — Configurer le DNS `philo.page` chez le registrar
Dans la zone DNS de `philo.page`, configurer les enregistrements GitHub Pages standards (voir la [documentation GitHub Pages](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/managing-a-custom-domain-for-your-github-pages-site)) :

- 4 enregistrements `A` (apex `@`) vers les IPs GitHub Pages officielles (`185.199.108.153` à `.111.153`)
- 1 enregistrement `CNAME` `www` → `soloofboom.github.io.`

- [ ] Vérifier la propagation DNS (`dig +short A philo.page`).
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
- Aucun runner self-hosted n'est exposé aux PRs publiques.

---

## 4. Porte de sortie future (quand transiger hors de GitHub Pages)

Ne **rien** changer tant que le site est purement statique + contributions par PR GitHub directe.
Le basculement vers **Cloudflare Pages + Workers** (déjà anticipé dans [`PLAN/34`](../34_site_philo_page.md) et [`03_graphe_mcp_harnais_dialectique.md`](./03_graphe_mcp_harnais_dialectique.md)) ne devient nécessaire que lorsqu'on active l'un de ces trois besoins :
1. Formulaire de contribution **sans compte GitHub** (Worker + Turnstile → PR bot),
2. Serveur **Remote MCP** (`mcp.philo.page`) avec OAuth / clés API,
3. Produit payant SaaS (Stripe, comptes utilisateurs, streaming multi-agents).
