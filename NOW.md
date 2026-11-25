# NOW — l'état du coffre en 60 secondes

> **Le point de reprise.** Un agent qui arrive ici lit ce fichier, puis
> [`PLAN.md`](./PLAN.md) pour la file, puis **rien d'autre avant d'écrire**. Les détails se
> demandent nominativement : une archive `PLAN/NN_*.md`, `JOURNAL.md`, `VERIFICATION.md`.
> Règles non négociables et commandes : [`AGENTS.md`](./AGENTS.md).
> Mesuré sur disque : **2026-11-24, 22h40** (`git log -1` = `da163b8`) — ne dater ce fichier qu'ainsi,
> avec un `quality_gate.py` frais (règle 6 : ne jamais reprendre un chiffre d'un doc).

## Porte de qualité

```
quality_gate.py  →  PORTE OUVERTE (7/7)
  425 fichiers · 7 762 liens · 0 cassé · 0 fuite · bidirectionnalité 0 manquant
  profondeur 0 sous seuil · citations 0/0 · artefacts 0 · INDEX.md 702 l. · casse exacte
```

## Chiffres du coffre

| | |
|---|---|
| Penseurs | **152** (143 `C_Philosophes/` + 9 `F_Auteurs_Contemporains/`) |
| Œuvres | **93** fiches d'œuvre |
| Concepts | **104** |
| Couverture œuvre ↔ penseur | **96/168 (57 %)** — dont **3 faux positifs** (Cues, Ficin, Parménide, comptés via la fiche Bruno) : réelle **93/168 (55 %)** ; **72** penseurs sans œuvre |

## Où on est rendu

- **14ᵉ session (2026-11-24)** : fiche d'œuvre *Les Six Livres de la République* (Bodin, 1576),
  161 l., **12 citations collationnées sur l'imprimé Gallica** ; définition de la souveraineté
  corrigée : livre I, **ch. IX**, f. 125 (non « I, 1 »). → [`PLAN/30_oeuvre_Six_Livres_Bodin.md`](./PLAN/30_oeuvre_Six_Livres_Bodin.md)
- **Même jour, docs** : `AGENTS.md` sortait du budget d'injection (73 605 o tronqués à 65 536) →
  journal versé dans [`JOURNAL.md`](./JOURNAL.md) ; et le plan passe à la **lecture par section**
  (ce fichier + `PLAN/`). → [`PLAN/32_docs_AGENTS_injection.md`](./PLAN/32_docs_AGENTS_injection.md)
- **Même jour, infra** : CI sur runner self-hosted `zotac-philo-1`. → [`PLAN/31_infra_CI_self_hosted.md`](./PLAN/31_infra_CI_self_hosted.md)

## File immédiate

1. **S1, 2 œuvres restantes** — `Schelling` (de) et `Parmenide` (grec), **sources secondaires
   assumées** (le primaire n'est pas librement collationnable) → le détail dans [`PLAN.md`](./PLAN.md).
2. **Creusements** — `Malebranche` 86 l. (git 09-13), `Xenophon` 85 l. (git 09-15) ; *pas*
   `Robert_Owen`/`Nicolas_de_Cues` : faux positifs du filtre, touchés en novembre.
3. **Option** — même cure pour `TODO.md` (87 Ko de blocs empilés ; non injecté, donc non bloquant).

## Les trois rituels qui protègent le coffre

- **Un lot = un commit** (chiffres avant/après dans le message, hash dans `TODO.md`), porte lancée
  **avant** de committer, push après chaque lot.
- **Une session = `PLAN/NN_<sujet>.md` + cette page à jour** — plus jamais une § ajoutée à `PLAN.md`.
- **Tout chiffre se remesure** (`wc -l`, `git log -1`, `quality_gate.py`) : après une journée à
  deux sessions parallèles, tout « État actuel » écrit sur l'une des branches est périmé par
  construction.
