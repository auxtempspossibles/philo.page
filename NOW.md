# NOW — l'état du coffre en 60 secondes

> **Le point de reprise.** Un agent qui arrive ici lit ce fichier, puis
> [`PLAN.md`](./PLAN.md) pour la file, puis **rien d'autre avant d'écrire**. Les détails se
> demandent nominativement : une archive `PLAN/NN_*.md`, `JOURNAL.md`, `VERIFICATION.md`.
> Règles non négociables et commandes : [`AGENTS.md`](./AGENTS.md).
> Mesuré sur disque : **2026-11-25, 02h42** (`git log -1` = `eda589f`) — ne dater ce fichier qu'ainsi,
> avec un `quality_gate.py` frais (règle 6 : ne jamais reprendre un chiffre d'un doc).

## Porte de qualité

```
quality_gate.py  →  PORTE OUVERTE (7/7)
  426 fichiers · 7 806 liens · 0 cassé · 0 fuite · bidirectionnalité 0 manquant
  profondeur 0 sous seuil · citations 0/0 · artefacts 0 · INDEX.md 703 l. · casse exacte
```

## Chiffres du coffre

| | |
|---|---|
| Penseurs | **152** (143 `C_Philosophes/` + 9 `F_Auteurs_Contemporains/`) |
| Œuvres | **94** fiches d'œuvre |
| Concepts | **104** |
| Couverture œuvre ↔ penseur | **97/168 (57 %)** — dont les **3 mêmes faux positifs** (Cues, Ficin, Parménide, comptés via la fiche Bruno) : réelle **94/168 (56 %)** ; **71** penseurs sans œuvre. Le dernier lot de S1 doit faire passer **Parménide** de faux positif à vraie fiche |

## Où on est rendu

- **16ᵉ session (2026-11-25)** : fiche d'œuvre *Système de l'idéalisme transcendantal* (Schelling,
  **Tübingen, Cotta, 1800**), **342 l.**, **19 citations collationnées sur l'imprimé** — l'édition
  originale, domaine public, sur Internet Archive (`bub_gb_pNcAAAAAcAAJ_2`). →
  [`PLAN/33_oeuvre_Schelling_System.md`](./PLAN/33_oeuvre_Schelling_System.md) · commit `eda589f`
- **Résultat de fond de cette session** : le diagnostic de S1 — « Schelling et Parménide : sources
  secondaires assumées, le primaire n'est pas librement collationnable » — était **faux pour
  Schelling**. Un avis de faisabilité vieux de six semaines dans une file est une hypothèque, pas un
  fait : **le remesurer** (règle 6, appliquée aux diagnostics et pas seulement aux compteurs).
- **Jour précédent (24-11)** : fiche *Les Six Livres de la République* (Bodin, 1576, 12 citations sur
  Gallica) → [`PLAN/30`](./PLAN/30_oeuvre_Six_Livres_Bodin.md) ; docs en **lecture par section**
  (`NOW.md` + `PLAN/`) → [`PLAN/32`](./PLAN/32_docs_AGENTS_injection.md) ; CI sur runner
  self-hosted `zotac-philo-1` → [`PLAN/31`](./PLAN/31_infra_CI_self_hosted.md)

## File immédiate

1. **S1, la dernière œuvre** — `Parmenide` (fragments DK 28 B 1-19, grec). Deux choses à faire avant
   d'écrire : (a) **reposer la question de l'accès au primaire** — le motif « secondaire assumé »
   vient de tomber pour Schelling, il est peut-être faux ici aussi (éditations en ligne, DK
   numérisé, Wikisource gr.) ; (b) Parménide compte aujourd'hui comme **faux positif de couverture**
   (mention dans la fiche Bruno) — la vraie fiche doit **remplacer** ce comptage, pas s'y ajouter.
2. **Creusements** — `Malebranche` 86 l. (git 09-13), `Xenophon` 85 l. (git 09-15) ; *pas*
   `Robert_Owen`/`Nicolas_de_Cues` : faux positifs du filtre, touchés en novembre.
3. **Choix de nomenclature à trancher** — S1 écrivait `D_Oeuvres/Schelling/`, la fiche porte le
   titre (`System_des_transzendentalen_Idealismus_Schelling`) ; Bodin, créé la veille, porte le nom
   de l'auteur. Décider **une** règle pour `Parmenide` et la consigner.
4. **Option** — même cure pour `TODO.md` (92 798 o de blocs empilés ; non injecté, donc non bloquant).

## Les trois rituels qui protègent le coffre

- **Un lot = un commit** (chiffres avant/après dans le message, hash dans `TODO.md`), porte lancée
  **avant** de committer, push après chaque lot.
- **Une session = `PLAN/NN_<sujet>.md` + cette page à jour** — plus jamais une § ajoutée à `PLAN.md`.
- **Tout chiffre se remesure** (`wc -l`, `git log -1`, `quality_gate.py`) : après une journée à
  deux sessions parallèles, tout « État actuel » écrit sur l'une des branches est périmé par
  construction.
