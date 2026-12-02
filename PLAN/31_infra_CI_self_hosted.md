# 31. INFRA — Historique CI : bascule temporaire sur runner auto-hébergé (2026-11-24, clos le 2026-12-01)

> Section **archivée** (archive historique). Depuis le 2026-12-01 ([`PLAN/39`](./39_philo_page_licence_ci.md)),
> la CI tourne de nouveau intégralement sur **`ubuntu-latest`** (indispensable pour un dépôt public).

Le 2026-11-24, le workflow `.github/workflows/quality.yml` avait été basculé temporairement sur un
runner auto-hébergé Linux pendant que le dépôt était privé.

Le 2026-12-01, avant l'ouverture publique du dépôt, le workflow a été ramené sur **`ubuntu-latest`**
pour ne jamais exposer de machine privée aux pull requests externes ; le script d'installation
local a été retiré du dépôt.
