# GOAL — Qualité des points d'entrée du corpus (lots L1→L8)

> **Date :** 2026-10-18
> **State :** En cours
> **Source de vérité :** [PLAN.md](./PLAN.md) §10 · [TODO.md](./TODO.md)

---

## 🎯 Objectif

**Rendre fiable et profond ce qui est le plus lu** : les hubs penseurs les plus cités, les œuvres
canoniques et les concepts noyaux — plutôt que d'ajouter de la couverture.

À l'issue : **Mill et Arendt ≥ 85 lignes** (erreurs factuelles corrigées), les **œuvres A2** à
≥ 70 lignes, les **12 concepts noyaux** à ≥ 45 lignes, les coquilles d'A1 nettoyées ; `verify_links.py`
vert et bidirectionnalité à z dette (hors `Shankara→Plotin`, voulue) à chaque commit.

---

## 📋 Lots (un lot = un commit)

| Lot | Contenu | Cible |
|---|---|---|
| **L1** | `John_Stuart_Mill` (45) + `Hannah_Arendt` (49) — réparation factuelle + profondeur | ≥ 85 l. |
| **L2** | `Meditations_Descartes` (58) + `Essai_connaissance_Hume` (50) | 70-78 l. |
| **L3** | `Organon_Aristote` (51) + `Genealogie_Morale_Nietzsche` (49) | 65-72 l. |
| **L4** | `Modernite_liquide_Bauman` (50) + `Simulacres_Simulation_Baudrillard` (51) + `Le_Differend_Lyotard` (64) | 65-72 l. |
| **L5** | Concepts `Liberte`, `Verite`, `Connaissance`, `Etre`, `Justice`, `Raison` | ≥ 45 l. |
| **L6** | Concepts `Dialectique`, `Bien`, `Methode`, `Progres`, `Histoire`, `Eudaimonia` | ≥ 45 l. |
| **L7** | `Charles_Baudelaire` (56) + `Buber` (69) + `Kierkegaard` (45) | 70-85 l. |
| **L8** | Finition A1 (coquilles) + `PLAN.md` §0/§9 + `TODO.md` + `GOAL.md` + checklist `README.md` | — |

---

## 🛠 Règles transversales (rappel dur)

1. **Aucune citation inventée** — vérifier contre Wikisource / Perseus / SEP / IEP ; étiqueter les paraphrases.
2. **Ficher d'abord, lier ensuite** — ne jamais lier un nom non listé par `ls`.
3. **Retours dans le même commit** pour les hubs (concepts, disciplines, périodes, courants).
4. **Un lot = un commit**, `verify_links.py` vert avant.
5. **Profondeur honnête**, pas de remplissage : arguments, limites, postérité.
6. **Pas de batch de subagents** sans accord explicite.

---

## 📊 État de départ (2026-10-18)

- **332 fichiers** · **4056 liens** · **0 cassé** · **0 fuite `wiki/`**
- **Bidirectionnalité :** z dette (hors `Shankara→Plotin`, voulue)
- `depth_metrics.py` : **14 penseurs** sous seuil · **12 œuvres** · **87 concepts**
- A0 ✅ (métrique) · A1 ✅ commité (`3e8ff7f`) mais **partiel** (72-78 l. contre 80-85) → finition L8

---

## 🔜 Ordre d'exécution

**L1 d'abord** (les deux hubs les plus cités et les plus fautifs), puis A2 (L2-L4), puis les
concepts (L5-L6), puis les penseurs restants (L7), puis la finition documentaire (L8).

**Chaque lot = un commit.** Vérification `verify_links.py` avant chaque commit.
