# PLAN — file de travail

> **Comment lire le plan du coffre (depuis 2026-11-24, lecture par section).**
> - [`NOW.md`](./NOW.md) — l'**état mesuré du jour** : chiffres de la porte, file immédiate. **C'est ici qu'on reprend.**
> - `PLAN.md` (ce fichier) — la **file vivante** uniquement. Il ne contient plus de journal de session.
> - [`PLAN/`](./PLAN/README.md) — les **38 fichiers de section** (la §0 — état d'octobre, périmé — et les §1→§37), une par fichier, **inchangées**.
>   À lire **uniquement sur demande nominative** (« relis PLAN/18 »), jamais au démarrage.
> - [`JOURNAL.md`](./JOURNAL.md) — le récit des sessions, en tête = la plus récente.
> - [`TODO.md`](./TODO.md) — le registre d'avancement et son historique.
> - [`VERIFICATION.md`](./VERIFICATION.md) — sourcer, chercher, pièges connus.
>
> **Règle de rédaction (depuis 2026-11-24)** : une session ne crée **plus** une `## N.` dans ce
> fichier. Elle écrit `PLAN/NN_<sujet>.md`, met à jour **la file ci-dessous** et l'état mesuré
> dans `NOW.md`. Ce fichier ne doit **jamais** dépasser ~8 Ko : s'il grossit, c'est qu'un journal
> y est retombé.

## File courante — 2026-12-01 (mesuré : [NOW.md](./NOW.md))

### Fait le 2026-12-01 — fiche Maslow ([`PLAN/37_fiche_Maslow.md`](./PLAN/37_fiche_Maslow.md))

`C_Philosophes/Maslow.md` (**99 l.**, commit `31f3262`) — premier psychologue humaniste du coffre,
maillage période XXe + `Authenticite` + `Eudaimonia`, `Inconscient` et le courant `Lacan`
**volontairement écartés** (contresens). Source de collation versionnée : le texte intégral de
« A Theory of Human Motivation » (1943), 27 pages, 3 citations verbatim aux p. 382, 370, 393.
La formule du marteau, absente du texte de 1943, **n'est pas citée**.
Maslow n'a pas d'œuvre : il entre au dénominateur du compteur, qui **baisse** à 97/170 (57 %).

### Série S1 — œuvres ↔ penseurs ([`PLAN/18_dette_de_fusion.md`](./PLAN/18_dette_de_fusion.md) §18.5.2 — 11/12 faits)

**Fait le 25-11 (11/12)** : `D_Oeuvres/System_des_transzendentalen_Idealismus_Schelling/`
(**378 l.**, **19 citations collationnées sur l'imprimé de 1800**, commit `eda589f`) — voir
[`PLAN/33_oeuvre_Schelling_System.md`](./PLAN/33_oeuvre_Schelling_System.md).
⚠️ **Le motif prévu (« sources secondaires assumées ») est tombé** : l'originale allemande est
librement collationnable (Internet Archive `bub_gb_pNcAAAAAcAAJ_2`, CC-PD-M, 516 p.). Couverture
**96/168 → 97/168 (57 %)** au compteur de la porte — qui compte aussi les **mentions** :
au sens strict (**auteur déclaré**), la couverture est **85/168 (50 %)**, soit **12** penseurs
comptés à tort, dont Parménide. Mesure : `python3 scripts/coverage_authors.py`. **94** fiches
d'œuvre ; **71** penseurs sans œuvre.

Reste **1 fiche d'œuvre**, et **une question à reposer avant d'écrire** :

| # | Œuvre cible | Langue | Approche |
|---|---|---|---|
| 1 | `D_Oeuvres/Parmenide/` — fragments DK 28 B 1-19 | grec | **(a) vérifier d'abord l'atteignabilité du primaire** (éditions en ligne, DK numérisé, Wikisource gr.) — le motif « secondaire assumé » ne se retient qu'après cette recherche, **consignée dans la section de session**, positive ou négative (précédent : Schelling, `PLAN/33` §33.1). Protocole et scripts : `VERIFICATION.md` § « Collationner un imprimé numérisé ». **(b)** Parménide est **déjà compté** comme couvert (simple mention dans la fiche Bruno) : la fiche **ne montera pas** le compteur de la porte, elle **corrige le sens** du chiffre — le dire dans la fiche et dans `coverage_report` |

**À trancher au passage** : S1 écrivait `D_Oeuvres/Schelling/` ; la fiche créée porte le **titre**.
Bodin (24-11) porte le **nom de l'auteur**. Choisir **une** règle de nommage pour `Parmenide` et
l'inscrire dans `AGENTS.md` (une convention, jamais un état).

### Creusements (§18.5.3, recoupé `git log -1` le 24-11)

- **Candidates réelles** : [`C_Philosophes/Malebranche.md`](./C_Philosophes/Malebranche.md)
  (86 l., git **09-13**) · [`C_Philosophes/Xenophon.md`](./C_Philosophes/Xenophon.md)
  (85 l., git **09-15**).
- **Faux positifs du filtre** : `Robert_Owen` (88 l., touché le **11-05**) et `Nicolas_de_Cues`
  (91 l., touché le **11-16**) — ne reprendre qu'avec une raison de fond.

### Trous et arbitrages ouverts

- `Mises` : toujours absent — trou structurel assumé de l'école autrichienne.
- *Manufacturing Consent* : texte non libre + débat Srebrenica/Rwanda que le coffre ne tranche pas.
- CI : le runner `zotac-philo-1` suppose le Zotac **allumé** ; la décision « self-hosted vs retour
  à `ubuntu-latest` quand le compte sera réglé » est notée dans [`PLAN/31_infra_CI_self_hosted.md`](./PLAN/31_infra_CI_self_hosted.md).
- Cure `TODO.md` (100 387 o, blocs « Dernière mise à jour » empilés) : **non bloquant** (non
  injecté), même traitement possible que `PLAN.md` si on le veut.
- **Dossier ouvert** (consigné dans la fiche d'œuvre) : aucune source consultée n'affirme que
  Schelling ait retiré ou fait réimprimer le *System* de 1800 — ne pas répéter cette affirmation.
- **Le compteur de couverture a deux sens** (mesuré 01-12, `scripts/coverage_authors.py`) :
  **97/170** liés par une fiche d'œuvre, **85/170** dont l'œuvre est **déclarée auteur** ; 12
  penseurs sont comptés sur simple **mention**. La porte n'affiche que le premier. **Arbitrage
  ouvert** : ajouter la ligne stricte à `quality_gate.py` (sortie `[INFO]`), ou la garder hors
  porte comme instrument de lecture ?
- **Deux fiches d'œuvre n'ont pas de ligne `Auteur :` normative** (`Principes_connaissance_humaine_
  Berkeley`, `Discorsi_Galilee`) — leur auteur n'est nommé que dans l'en-tête « la fiche de
  l'auteur vit dans ». Mineur, mais c'est ce qui rend le comptage strict dépendant d'un
  correctif dans `coverage_authors.py`.

## Sortie de lot (checklist, inchangée)

```bash
python3 scripts/quality_gate.py        # doit sortir OUVERTE avant le commit
python3 scripts/build_index.py         # si une fiche est créée
python3 scripts/coverage_authors.py    # si une œuvre est créée : le compteur strict bouge-t-il ?
# un lot = un commit ; hash reporté dans TODO.md ; file ci-dessus mise à jour ;
# récit en tête de JOURNAL.md ; état mesuré dans NOW.md.
```

## Archives & feuilles de route

- Section `0. Où on est — en 6 lignes` (l'état d'octobre, périmé) → [`PLAN/00_etat_octobre.md`](./PLAN/00_etat_octobre.md).
- Les §1→36 (blockers clos, sessions, infra CI, site `philo.page`, vision long terme) → [`PLAN/`](./PLAN/README.md).
- **Feuilles de route produit / écosystème** : site public [`PLAN/34_site_philo_page.md`](./PLAN/34_site_philo_page.md) · vision Open-Source, Proof-of-Collation & Harnais Dialectique [`PLAN/36_vision_dialectique_open_core.md`](./PLAN/36_vision_dialectique_open_core.md).
- Les blocs « ▶ Reprise » → [`JOURNAL.md`](./JOURNAL.md).
