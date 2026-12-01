# 39. SESSION 2026-12-01 — `philo.page` : licence, CI sûre, et la cure du registre

> Section de session. L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans
> [`PLAN.md`](../PLAN.md). Commits : **`fd4869e`** (cure de `TODO.md`) et **`bc22fc4`** (licence + CI).

## 39.1 — La cure de `TODO.md` : un registre redevenu registre

**Le constat, mesuré.** `TODO.md` pesait **112 582 o** et empilait **36 blocs** « Dernière mise à
jour » depuis le 2026-10-18, soit **75 418 o** d'historique **en tête du fichier**. Le corps utile
— objectif, état des lieux, priorités, métrique de fin, conventions, fusion de septembre — ne
commençait qu'à la **ligne 647**. Toute recherche y coûtait donc 646 lignes avant la première
information utile.

C'est le **même défaut** que `AGENTS.md` le 2026-11-24 (73 605 o, 13 blocs de reprise, corrigé en
[`PLAN/32`](./32_docs_AGENTS_injection.md)) et que `PLAN.md` le même jour (136 100 o, 33 sections,
corrigé en lecture par section). Trois fichiers, trois fois, le même mécanisme : **un fichier de
référence transformé en journal**.

**La cure.** Les 36 blocs sont extraits **intacts** vers
[`notes/TODO_historique_2026-12-01.md`](../notes/TODO_historique_2026-12-01.md) (630 lignes,
79 110 o). `TODO.md` tombe à **33 770 o** — il garde l'objectif, l'état des lieux, la série S1
close, les phases 0→7, la métrique, les conventions, la fusion de septembre, et **le seul bloc de
mise à jour courant**, plus un renvoi vers l'archive.

**La vérification qui compte.** Le corps (`## 🎯 Objectif` → fin) est **identique à l'octet** à
l'original : 341 lignes comparées par script. Les 630 lignes archivées sont **identiques ligne à
ligne** aux lignes 17→646 d'origine (`difflib` : zéro différence de contenu, la seule différence
était le `>` de tête et un saut de ligne final, tous deux replacés). `notes/` est dans `SKIP_DIRS`
d'`artifact_check.py` et n'est pas une racine de `verify_links.py` : la porte reste verte.

**La règle, désormais explicite pour les trois fichiers** : une session écrit dans `JOURNAL.md`
(le récit) et `PLAN/NN_*.md` (le détail) ; `TODO.md` ne garde que le **dernier** bloc.

## 39.2 — `philo.page` : la CI passe sur `ubuntu-latest`, le dépôt a une licence

La feuille de route [`PLAN/roadmap/01`](./roadmap/01_mise_en_ligne_github_pages.md) (commit
`91c0576`, écrite hors de ma main) établissait un diagnostic que j'ai revérifié point par point
avant de lancer quoi que ce soit :

| Constat de la roadmap | Vérifié le 2026-12-01 |
|---|---|
| `deploy-site.yml` tourne sur `ubuntu-latest` et **réussit** | oui — run `46750992581`, job `Build Astro (philo.page)` vert, artefact produit |
| seul `Publier sur philo.page` échoue | oui — `GET /repos/soloofboom/Philo/pages` → **404**, Pages non activé |
| `quality.yml` tourne encore sur runner auto-hébergé | oui — `runs-on: [self-hosted, philo-ci]` |
| `LICENSE` absent | oui |
| aucun secret suivi par git | oui — `git ls-files` n'en trouve aucun |

**Le risque, nommé.** Sur un dépôt **public**, un workflow déclenché sur `pull_request` et tournant
sur un runner **auto-hébergé** laisse n'importe qui exécuter du code arbitraire sur la machine
personnelle. C'est l'étape 1 de la roadmap, et elle doit précéder le passage en public.

**Ce qui a été fait (commit `bc22fc4`).**
- `quality.yml` : `runs-on: [self-hosted, philo-ci]` → **`ubuntu-latest`**. Le commentaire qui
  justifiait le runner (« `ubuntu-latest` n'a pas pu démarrer, paiements GitHub en échec ») était
  **devenu faux** : `deploy-site.yml` tourne sur `ubuntu-latest` avec succès. Remplacé par trois
  lignes qui disent la vraie raison. `timeout-minutes: 15` conservé, son commentaire recadré ;
  `concurrency` déjà présent, non dupliqué.
- `LICENSE` (**475 l., 22,5 ko**) : **CC BY-SA 4.0** pour les fiches et le contenu du coffre,
  **MIT** pour `scripts/` et `site/`. Textes canoniques complets, aucun texte juridique inventé.

**Vérifié après le push** : le job `Porte de qualité` tourne sur **`ubuntu-latest` (image
ubuntu-26.04, Azure)** et **réussit** en 8 secondes sur `bc22fc4`. Le job `Publier sur philo.page`
échoue toujours, et c'est attendu : Pages n'est pas activé.

## 39.3 — Ce qui reste, et qui n'est pas de mon ressort

1. **Visibilité du dépôt** en public — action de l'owner.
2. **Activation de GitHub Pages** (source : GitHub Actions) — action de l'owner.
3. **DNS OVH de `philo.page`** : remplacer le `A 213.186.33.5` de parking par les quatre IPs
   `185.199.108-111.153`, `www` → `soloofboom.github.io.` — action de l'owner.
4. **`notes/` et `strategie/roadmap-monetisation.html` sont suivis par git** (8 fichiers, 136 ko)
   et deviendraient **publics**. `notes/` contient des archives de plan et une note de recherche ;
   `strategie/` contient une feuille de route de monétisation. Décision de l'owner : les garder,
   les sortir de l'historique, ou les archiver hors dépôt.

## 39.4 — Mesures (après `bc22fc4`, sur `main`)

```
quality_gate.py             → PORTE OUVERTE (8/8)
verify_links.py             → 429 fichiers · 7 875 liens · 0 cassé · 0 fuite
collation check-all         → 15 citations conformes
INDEX.md                    → 708 l.
TODO.md                     → 33 770 o  (contre 112 582 o)
CI « Qualité du coffre »    → success sur ubuntu-latest, 8 s
```
