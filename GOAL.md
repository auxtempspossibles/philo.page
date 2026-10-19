# GOAL — Qualité des points d'entrée du corpus (lots L1→L8)

> **Date :** 2026-10-18
> **State :** ✅ **Atteint le 2026-10-18** (hors reste explicitement listé ci-dessous)
> **Source de vérité :** [PLAN.md](./PLAN.md) §10 · [TODO.md](./TODO.md)

---

## 🎯 Objectif

**Rendre fiable et profond ce qui est le plus lu** : les hubs penseurs les plus cités, les œuvres
canoniques et les concepts noyaux — plutôt que d'ajouter de la couverture.

À l'issue : **Mill et Arendt ≥ 85 lignes** (erreurs factuelles corrigées), les **œuvres A2** à
≥ 70 lignes, les **12 concepts noyaux** à ≥ 45 lignes, les coquilles d'A1 nettoyées ; `verify_links.py`
vert et bidirectionnalité à z dette (hors `Shankara→Plotin`, voulue) à chaque commit.

---

## 📋 Lots (un lot = un commit) — ✅ tous exécutés

| Lot | Contenu | Cible | Résultat |
|---|---|---|---|
| **L1** ✅ | `John_Stuart_Mill` + `Hannah_Arendt` — réparation factuelle + profondeur | ≥ 85 l. | 87 l. · 86 l. |
| **L2** ✅ | `Meditations_Descartes` + `Essai_connaissance_Hume` | 70-78 l. | 70 l. · 76 l. |
| **L3** ✅ | `Organon_Aristote` + `Genealogie_Morale_Nietzsche` | 65-72 l. | 67 l. · 65 l. |
| **L4** ✅ | `Modernite_liquide_Bauman` + `Simulacres_Simulation_Baudrillard` + `Le_Differend_Lyotard` | 65-72 l. | 65 · 70 · 71 l. |
| **L5** ✅ | Concepts `Liberte`, `Verite`, `Connaissance`, `Etre`, `Justice`, `Raison` | ≥ 45 l. | 48 · 49 · 46 · 45 · 49 · 48 |
| **L6** ✅ | Concepts `Dialectique`, `Bien`, `Methode`, `Progres`, `Histoire`, `Eudaimonia` | ≥ 45 l. | 45 · 45 · 47 · 46 · 45 · 46 |
| **L7** ✅ | `Charles_Baudelaire` + `Buber` + doublon `Kierkegaard` fusionné | 70-85 l. | 81 · 80 · 90 l. |
| **L8** ✅ | Finition A1 (4 piliers réécrits) + `PLAN.md` + `TODO.md` + `GOAL.md` + checklist `README.md` | — | 85 · 85 · 82 · 82 l. |

---

## 🛠 Règles transversales (rappel dur)

1. **Aucune citation inventée** — vérifier contre Wikisource / Perseus / SEP / IEP ; étiqueter les paraphrases.
2. **Ficher d'abord, lier ensuite** — ne jamais lier un nom non listé par `ls`.
3. **Retours dans le même commit** pour les hubs (concepts, disciplines, périodes, courants).
4. **Un lot = un commit**, `verify_links.py` vert avant.
5. **Profondeur honnête**, pas de remplissage : arguments, limites, postérité.
6. **Pas de batch de subagents** sans accord explicite.

---

## 📊 État final (2026-10-18)

- **331 fichiers** · **4112 liens** · **0 cassé** · **0 fuite `wiki/`**
- **Bidirectionnalité :** z dette (hors `Shankara→Plotin`, voulue)
- `depth_metrics.py` : **89 items sous seuil** (contre 113 au départ) — penseurs **9** (contre 14),
  œuvres **5** (contre 12), concepts **75** (contre 87)
- **A1 ✅** : les quatre piliers sont réécrits (République 85, Kant 85, Spinoza 82, Heidegger 82)

---

## 🔜 Reste ouvert (aucun lot engagé)

1. **5 œuvres < 70 l.** : `Matiere_et_memoire_Bergson` (65), `Cybernetics_Wiener` (65),
   `La_Condition_postmoderne_Lyotard` (53), `Empire_Hardt_et_Negri` (61), `Structure_Revolutions_Kuhn` (50).
2. **9 penseurs < 50 l.** : Moréas, Poe, Jung, Lacan, Proust, Lefebvre, Newton, Stiegler, Laplace.
3. **~75 concepts sous seuil** — commencer par les plus cités : Anthropocene, Differend, Causalite,
   Determinisme, Ethique, Libre_arbitre, Neant.
4. **A5/A6/A7** : liens concept→enseignement, décision de publication, checklist de validation publique.

**Chaque lot = un commit.** Vérification `verify_links.py` avant chaque commit.
