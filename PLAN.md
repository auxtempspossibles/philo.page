# PLAN — file de travail

> **Comment lire le plan du coffre (depuis 2026-11-24, lecture par section).**
> - [`NOW.md`](./NOW.md) — l'**état mesuré du jour** : chiffres de la porte, file immédiate. **C'est ici qu'on reprend.**
> - `PLAN.md` (ce fichier) — la **file vivante** uniquement. Il ne contient plus de journal de session.
> - [`PLAN/`](./PLAN/README.md) — les **33 sections** de l'ancien plan, une par fichier, **inchangées**.
>   À lire **uniquement sur demande nominative** (« relis PLAN/18 »), jamais au démarrage.
> - [`JOURNAL.md`](./JOURNAL.md) — le récit des sessions, en tête = la plus récente.
> - [`TODO.md`](./TODO.md) — le registre d'avancement et son historique.
> - [`VERIFICATION.md`](./VERIFICATION.md) — sourcer, chercher, pièges connus.
>
> **Règle de rédaction (depuis 2026-11-24)** : une session ne crée **plus** une `## N.` dans ce
> fichier. Elle écrit `PLAN/NN_<sujet>.md`, met à jour **la file ci-dessous** et l'état mesuré
> dans `NOW.md`. Ce fichier ne doit **jamais** dépasser ~8 Ko : s'il grossit, c'est qu'un journal
> y est retombé.

## File courante — 2026-11-25 (mesuré : [NOW.md](./NOW.md))

### Série S1 — œuvres ↔ penseurs ([`PLAN/18_dette_de_fusion.md`](./PLAN/18_dette_de_fusion.md) §18.5.2 — 11/12 faits)

**Fait le 25-11 (11/12)** : `D_Oeuvres/System_des_transzendentalen_Idealismus_Schelling/`
(**342 l.**, **19 citations collationnées sur l'imprimé de 1800**, commit `eda589f`) — voir
[`PLAN/33_oeuvre_Schelling_System.md`](./PLAN/33_oeuvre_Schelling_System.md).
⚠️ **Le motif prévu (« sources secondaires assumées ») est tombé** : l'originale allemande est
librement collationnable (Internet Archive `bub_gb_pNcAAAAAcAAJ_2`, CC-PD-M, 516 p.). Couverture
**96/168 → 97/168 (57 %)**, toujours **3 faux positifs** (réelle **94/168, 56 %**) ; **94** fiches
d'œuvre ; **71** penseurs sans œuvre.

Reste **1 fiche d'œuvre**, et **une question à reposer avant d'écrire** :

| # | Œuvre cible | Langue | Approche |
|---|---|---|---|
| 1 | `D_Oeuvres/Parmenide/` — fragments DK 28 B 1-19 | grec | **(a) vérifier d'abord l'atteignabilité du primaire** (éditions en ligne, DK numérisé, Wikisource gr.) — le motif « secondaire assumé » ne se retient qu'après cette recherche, consignée ; sinon édition DK citée via secondaire, statut écrit au pied de fiche. **(b)** Parmenide compte déjà comme **faux positif** de couverture (mention chez Bruno) : la vraie fiche doit **remplacer** ce comptage, pas s'y ajouter |

**À trancher au passage** : S1 écrivait `D_Oeuvres/Schelling/` ; la fiche créée porte le **titre**.
Bodin (24-11) porte le **nom de l'auteur**. Choisir **une** règle de nommage pour `Parmenide`.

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
- Cure `TODO.md` (92 798 o, blocs « Dernière mise à jour » empilés) : **non bloquant** (non
  injecté), même traitement possible que `PLAN.md` si on le veut.
- **Dossier ouvert** (consigné dans la fiche d'œuvre) : aucune source consultée n'affirme que
  Schelling ait retiré ou fait réimprimer le *System* de 1800 — ne pas répéter cette affirmation.

## Sortie de lot (checklist, inchangée)

```bash
python3 scripts/quality_gate.py        # doit sortir OUVERTE avant le commit
python3 scripts/build_index.py         # si une fiche est créée
# un lot = un commit ; hash reporté dans TODO.md ; file ci-dessus mise à jour ;
# récit en tête de JOURNAL.md ; état mesuré dans NOW.md.
```

## Archives

- Section `0. Où on est — en 6 lignes` (l'état d'octobre, périmé) → [`PLAN/00_etat_octobre.md`](./PLAN/00_etat_octobre.md).
- Les §1→33 (blockers clos, sessions L→R, dettes soldées, sessions 05-11→25-11, infra CI) → [`PLAN/`](./PLAN/README.md).
- Les blocs « ▶ Reprise » → [`JOURNAL.md`](./JOURNAL.md).
