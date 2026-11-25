# 12. SESSION N1→N3 — « Angoisse existentielle » (2026-10-19)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Départ :** le concept `E_Concepts/Angoissee/Angoissee.md` (26 l.) portait deux choses distinctes — la
**catégorie** technique (le vertige de la liberté kierkegaardien, la rencontre du néant heideggérienne, la
conscience de sa propre possibilité sartrienne) et une **grille appliquée** (quel trouble existentiel
concret, quel philosophe, quelle réponse). La grille était noyée dans la catégorie, et trois des huit
philosophes de la grille (Épictète, Sénèque, Marc Aurèle) n'avaient **aucune fiche**.

**Décision (Jean-Christophe, 2026-10-19) :** *séparer*. `Angoissee` est conservé tel quel pour la catégorie ;
`Angoisse_existentielle` prend la grille. Ficher d'abord, lier ensuite : les fiches manquantes sont créées
avant d'être liées.

| Lot | Contenu | Cible | Résultat |
|---|---|---|---|
| **N1** | `E_Concepts/Angoisse_existentielle/Angoisse_existentielle.md` + 8 réciproques (Épicure, Camus, Schopenhauer, Kierkegaard, Sartre, Pascal, Montaigne, Arendt) | ≥ 45 l. | **102 l.** · 8 entrées, tableau 8 lignes, « Limites de la grille », « Postérité » |
| **N2** | `C_Philosophes/Epictete` · `Seneque` · `Marc_Aurele` + `D_Oeuvres/{Manuel_d_Epictete, Entretains_Epictete, Lettres_a_Lucilius_Seneque, Pensees_Marc_Aurele}` | ≥ 50 l. (penseurs) · 70 l. (œuvres) | **85 · 93 · 87 l.** (penseurs) · **70 · 70 · 70 · 73 l.** (œuvres) |
| **N3** | `PLAN.md` · `TODO.md` · `GOAL.md` | — | ce commit |

### 12.1 Citations — sources vérifiées, aucune invention

| Auteur | Passage | Source |
|---|---|---|
| Épictète | *Manuel* ch. 1, 3, 5 | éd. **Schenkl** (1916) — Wikisource / epictetus-enchiridion.org |
| Épictète | *Les Entretiens* I.1 | trad. **V. Courdaveaux**, Didier, 1862 — Wikisource |
| Sénèque | *Lettres à Lucilius* I | trad. **J. Baillard**, Hachette, 1914 — Wikisource |
| Sénèque | *De la colère* II.10 · *Lettres* 103 | citées en note de la trad. **Barthélemy-Saint-Hilaire** des *Pensées* (Wikisource) |
| Marc Aurèle | *Pensées* II.1, II.4, II.6, II.13, II.14, II.16, II.17 | trad. **J. Barthélemy-Saint-Hilaire**, Germer-Baillière, 1876 — Wikisource |
| Schopenhauer | *Le Monde comme volonté et comme représentation* I § 16 | trad. **A. Burdeau**, Alcan, 1912 — Wikisource |
| Kierkegaard | « Rotation des récoltes » (*L'Alternative*, 1843) | **paraphrase signalée** — pas de texte français disponible |
| Schopenhauer | *L'Art d'avoir toujours raison* (1830) | **paraphrase signalée** |
| Sartre | solitude, oisivité, ennui | **paraphrase signalée** |

### 12.2 Bilan

- **Métriques** : `verify_links.py` — **339 fichiers, 4330 liens, 0 cassé, 0 fuite `wiki/`** ; bidirectionnalité
  à z dette hors `Shankara→Plotin` (voulue). `depth_metrics.py` — **0 penseur, 0 œuvre sous seuil**, 55 concepts
  (55 avant la session : le nouveau concept est au-dessus du seuil, les 55 restants sont des concepts anciens).
- **Dette soldée** : les trois stoïciens qui manquaient au corpus ont désormais une fiche ; les quatre œuvres
  stoïciennes canoniques aussi.
- **Reste ouvert** : 55 concepts sous seuil (les plus cités : `Moteur_immobile` 20/45, `Maieutique` 21/45,
  `Intellectualisme_moral` 20/45, `Examen_de_vie` 20/45, `Question_socratique` 20/45, `Socratisme` 20/45,
  `Conscience` 39/45, `Temps` 35/45) ; puis A5/A6/A7.

