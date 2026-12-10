# Relais Cloudflare Worker (`philo-page-contrib`)

Relais minimal permettant au formulaire de [`https://philo.page/contribuer/`](https://philo.page/contribuer/) d'ouvrir une Issue sur `auxtempspossibles/philo.page` **sans compte GitHub** pour le lecteur, en tant que **`philo-page-contrib[bot]`**.

## Architecture

- **Point d'entrée** : `https://contrib.philo.page/proposer` (`POST JSON`) et `https://contrib.philo.page/health` (`GET`)
- **Sécurité** :
  - CORS restreint à `https://philo.page` et `https://www.philo.page`
  - Champ *honeypot* caché (`website`)
  - Vérification **Cloudflare Turnstile** (`siteverify`, action `contribuer`, vérification du hostname)
  - Validation stricte des tailles et champs

## Configuration GitHub App & secrets (jamais dans le dépôt)

Le Worker utilise une **GitHub App** (`philo-page-contrib`, permission unique **Issues : Read & Write** sur `auxtempspossibles/philo.page`) afin que les issues soient publiées par `philo-page-contrib[bot]` sans expiration annuelle de jeton :

- **Variables texte (`vars`)** :
  - `GITHUB_APP_ID` : identifiant public de l'App (`6143004`)
  - `GITHUB_INSTALLATION_ID` : identifiant de l'installation sur `auxtempspossibles/philo.page`
- **Secrets chiffrés (`secret_text`)** :
  - `GITHUB_APP_PRIVATE_KEY` : clé privée `.pem` générée par la GitHub App (format PKCS#1 ou PKCS#8 accepté nativement)
  - `TURNSTILE_SECRET_KEY` : clé secrète du widget Cloudflare Turnstile
  - *(Secours optionnel : `GITHUB_TOKEN`, utilisé uniquement si les 3 variables GitHub App ne sont pas toutes définies.)*

## Vérification rapide

```bash
curl https://contrib.philo.page/health
# Attendu :
# {"ok":true,"service":"philo-page-contrib","ready":true,"authMode":"github-app","turnstile":true}
```
