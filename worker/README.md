# Relais Cloudflare Worker (`philo-page-contrib`)

Relais minimal permettant au formulaire de [`https://philo.page/contribuer/`](https://philo.page/contribuer/) d'ouvrir une Issue sur `auxtempspossibles/philo.page` **sans compte GitHub** pour le lecteur.

## Architecture

- **Point d'entrée** : `https://contrib.philo.page/proposer` (`POST JSON`) et `https://contrib.philo.page/health` (`GET`)
- **Sécurité** :
  - CORS restreint à `https://philo.page` et `https://www.philo.page`
  - Champ *honeypot* caché (`website`)
  - Vérification **Cloudflare Turnstile** (`siteverify`, action `contribuer`, vérification du hostname)
  - Validation stricte des tailles et champs

## Secrets requis sur Cloudflare (jamais dans le dépôt)

1. **`TURNSTILE_SECRET_KEY`** : clé secrète du widget Cloudflare Turnstile.
2. **`GITHUB_TOKEN`** : *Fine-Grained Personal Access Token* GitHub limité au seul dépôt `auxtempspossibles/philo.page` avec uniquement la permission **Issues : Read and write**.

Ajout via le tableau de bord Cloudflare (*Workers & Pages → philo-page-contrib → Settings → Variables and Secrets*) ou en CLI :

```bash
cd worker
npx wrangler secret put GITHUB_TOKEN
npx wrangler secret put TURNSTILE_SECRET_KEY
npx wrangler deploy
```

## Vérification rapide

```bash
curl https://contrib.philo.page/health
# Attendu une fois GITHUB_TOKEN renseigné :
# {"ok":true,"service":"philo-page-contrib","ready":true,"turnstile":true}
```
