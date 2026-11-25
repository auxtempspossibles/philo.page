# 31. INFRA — CI sur runner self-hosted (2026-11-24)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Le symptôme.** Depuis le push du 2026-11-24, le job *Qualité du coffre* échoue en 1-7 s
avec l'annotation GitHub : « *The job was not started because recent account payments have
failed or your spending limit needs to be increased* ». Ce n'est **pas** un échec de contenu :
la porte passe au vert en local sur l'arbre exact poussé, et une relance du run échoue
identiquement. Le job ne démarre jamais.

**Le diagnostic.** Le coffre est un dépôt **privé** et la CI tournait sur `ubuntu-latest`, donc
sur des minutes GitHub-hosted — or le compte `soloofboom` est en difficulté de facturation. Deux
voies : corriger la facturation (hors de portée de l'agent), ou **sortir des minutes**.

**La contrainte à ne pas oublier.** Un runner self-hosted est rattaché à **un seul dépôt**. Les
runners déjà en service (Mac Studio ×6, Zotac ×2) sont enregistrés sur `soloofboom/rif` : ils
**ne peuvent pas** exécuter le job du coffre, quel que soit le `runs-on` écrit dans le workflow.
Il faut une instance dédiée au coffre — c'est la troisième occurrence du piège du « sens de
lecture » du graphe (cf. §18.5 et la session Bruno).

**La solution retenue.** Un runner dédié sur le **Zotac** (Ubuntu 24.04 x64, 4 cœurs, 302 Go
libres), choisi pour trois raisons : environnement **Linux**, identique à l'`ubuntu-latest` que le
workflow remplaçait (donc pas de dérive de comportement des garde-fous) ; machine **dédiée** et
toujours allumée, alors que les 6 runners du Mac Studio sont pris par les jobs RIF ; et charge
négligeable — la porte de qualité ne prend que **3 s** de Python pur.

- Runner : `zotac-philo-1`, étiquette `philo-ci`, service systemd
  `actions.runner.soloofboom-Philo.zotac-philo-1.service`, installé dans `~/actions-runner-philo`
  sur le Zotac. Les runners RIF (`actions.runner.soloofboom-rif.zotac-1/2`) sont **intacts**.
- Installation **reproductible** : `scripts/setup-ci-runner.sh` (nouveau), utilisable en une
  commande depuis le poste de travail (`./scripts/setup-ci-runner.sh --remote zotac`) ou
  directement sur la machine cible avec un `REG_TOKEN`.
- Workflow : `.github/workflows/quality.yml` passe de `runs-on: ubuntu-latest` à
  `runs-on: [self-hosted, philo-ci]`, avec `timeout-minutes: 15` — si le Zotac est éteint, le
  job est coupé au lieu de pendre en file d'attente.

**Ce que cela change pour levault.** La CI n'est plus dépendante des minutes GitHub : elle ne
tourne **que** si le Zotac est allumé et connecté. Le filet de sécurité immédiat reste la porte
**locale** (`scripts/quality_gate.py`, à lancer avant chaque push). La vérification **facture
périmée** reste à faire de côté : une fois le compte réglé, on peut revenir à `ubuntu-latest` ou
garder le self-hosted (plus robuste, gratuit).

**Résultat (vérifié le 2026-11-24)** : le push `d04d8cc` a déclenché le job, qui a **démarré**
(pour la première fois depuis le blocage) et s'est terminé **vert en 55 s**, avec
`Runner name: 'zotac-philo-1'` et `Current runner version: '2.338.2'`. La flotte RIF est intacte :
les 8 runners de `soloofboom/rif` sont toujours en ligne, et les deux runners Zotac de RIF sont
libres. **La voie self-hosted contourne donc bien le blocage de facturation** — la suspension du
compte ne gèle pas les dépôts privés pour les runners self-hosted.

**À faire une fois le compte réglé** : décider s'on garde le self-hosted (gratuit, mais dépendant
de l'allumage du Zotac) ou si on revient à `ubuntu-latest` (minutes, mais plus standard).
