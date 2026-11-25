# PLAN — file de travail

> **Comment lire le plan du coffre (depuis 2026-11-24, lecture par section).**
> - [`NOW.md`](./NOW.md) — l'**état mesuré du jour** : chiffres de la porte, file immédiate. **C'est ici qu'on reprend.**
> - `PLAN.md` (ce fichier) — la **file vivante** uniquement. Il ne contient plus de journal de session.
> - [`PLAN/`](./PLAN/README.md) — les **32 sections** de l'ancien plan, une par fichier, **inchangées**.
>   À lire **uniquement sur demande nominative** (« relis PLAN/18 »), jamais au démarrage.
> - [`JOURNAL.md`](./JOURNAL.md) — le récit des sessions, en tête = la plus récente.
> - [`TODO.md`](./TODO.md) — le registre d'avancement et son historique.
> - [`VERIFICATION.md`](./VERIFICATION.md) — sourcer, chercher, pièges connus.
>
> **Règle de rédaction (depuis 2026-11-24)** : une session ne crée **plus** une `## N.` dans ce
> fichier. Elle écrit `PLAN/NN_<sujet>.md`, met à jour **la file ci-dessous** et l'état mesuré
> dans `NOW.md`. Ce fichier ne doit **jamais** dépasser ~8 Ko : s'il grossit, c'est qu'un journal
> y est retombé.

## File courante — 2026-11-24 (mesuré : [NOW.md](./NOW.md))

### Série S1 — œuvres ↔ penseurs ([`PLAN/18_dette_de_fusion.md`](./PLAN/18_dette_de_fusion.md) §18.5.2 — 10/12 faits)

Reste **2 fiches d'œuvre**, à traiter **par sources secondaires assumées** (le primaire n'est pas
librement collationnable — l'expliciter au pied de fiche, précédent : Feuerbach 0/6, §18.5.1 de `PLAN/18_dette_de_fusion.md`) :

| # | Œuvre cible | Langue | Approche |
|---|---|---|---|
| 1 | `D_Oeuvres/Schelling/` — *System des transcendentalen Idealismus* (1800) ou *Weltalter* | allemand | sources secondaires (SEP, Britannica), statut écrit |
| 2 | `D_Oeuvres/Parmenide/` — fragments DK 28 B 1-19 | grec | édition DK citée via secondaire ; **attention** : la fiche compte déjà un faux positif de couverture (mention chez Bruno) — la vraie œuvre doit la remplacer, pas s'y ajouter |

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
- Cure `TODO.md` (87 Ko, blocs « Dernière mise à jour » empilés) : **non bloquant** (non injecté),
  même traitement possible que `PLAN.md` si on le veut.

## Sortie de lot (checklist, inchangée)

```bash
python3 scripts/quality_gate.py        # doit sortir OUVERTE avant le commit
python3 scripts/build_index.py         # si une fiche est créée
# un lot = un commit ; hash reporté dans TODO.md ; file ci-dessus mise à jour ;
# récit en tête de JOURNAL.md ; état mesuré dans NOW.md.
```

## Archives

- Section `0. Où on est — en 6 lignes` (l'état d'octobre, périmé) → [`PLAN/00_etat_octobre.md`](./PLAN/00_etat_octobre.md).
- Les §1→32 (blockers clos, sessions L→R, dettes soldées, sessions 05-11→24-11, infra CI) → [`PLAN/`](./PLAN/README.md).
- Les blocs « ▶ Reprise » → [`JOURNAL.md`](./JOURNAL.md).
