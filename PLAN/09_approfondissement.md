# 9. APPROFONDISSEMENT — sélectif plutôt que massif (2026-10-16)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

### 9.0 Règle directrice

L'objectif n'est plus de couvrir, c'est de **monter en qualité** sur un cœur de corpus. Donc : pas d'inflation uniforme. Une fiche de 20 lignes qui fait le travail n'a pas besoin de 80 lignes ; une œuvre fondatrice de 50 lignes aurait besoin d'un vrai développement. Le test n'est plus « atteint 85 lignes », c'est :

> Est-ce que ce niveau d'explication rend la position philosophique intelligible à un lecteur non-spécialiste, avec ses arguments, ses limites, ses dépassements et au moins une citation vérifiable ?

**Priorité d'ordre par rendement :**
1. **Œuvres majeures** : leur fiche est le point d'entrée le plus utilisé et le plus incomplet.
2. **Concepts à forte présence** : ceux déjà liés ≥ 8 fois — ils faient nœud dans le graphe.
3. **Concepts minces mais structurants** : les outils de la méthode (maïeutique, question socratique, examen de vie…).
4. **Penseurs récemment fichés qui sont déjà bien cités** (Arendt, Mill, Kierkegaard, Baudelaire…).
5. **Tout le reste** : reste tel quel sauf signal fort.

> **Ordre de lots :** un lot par PR/committer — jamais de gros lot transversal. Pas de batch de subagents sans accord explicite (§6).

### 9.1 Dette quantitative à traiter ( baseline du 2026-10-16 )

| Zone | Items | Profondeur cible | Exemples |
|---|---:|---|---|
| `D_Oeuvres/` (14 < 60 l.) | 14 | 70–90 l. pour l'essentiel ; 55–65 l. pour l'annexe | `Republique_Platon` (52), `Critique_Raison_Pure_Kant` (50), `Ethique_Spinoza` (49). |
| `C_Philosophes/` (19 < 85 l.) | 19 | ≥ 80 l. **seulement** pour Arendt, Mill, Kierkegaard, Baudelaire, Mallarmé, Rimbaud ; le reste vise ≥ 50 l. sérieux. | Lacan (44), Poe (44), Dogen (53), Newton (43)… |
| `E_Concepts/` (36 < 25 l.) | 36 | 40–55 l. pour les 12 concepts les plus cités et structurants ; 30–40 l. pour les 10 suivants ; le reste court mais honnête. | `Substance_ousia` (24), `Post-verite` (23), `Symbole` (18), `Mystere` (13), `Correspondance` (13), `Musique` (13). |
| Penseurs < 50 l. qui sont **peu cités** | 17 | Toucher au plus quand le travail contextuel de leur période passe — sinon laisser tel quel. | Dogen (53), Buber (69), Watsuji (56). |

### 9.2 Lots proposés — un lot = un commit

**A0 — Métrique de profondeur** (`scripts/depth_metrics.py`) ✅ ÉCRIT — tableau par zone, tri par citations
- Sortie un tableau `Zone | items sous seuil | lien moyen | cité par ≥ 8`. Permet de piloter sans compter à la main.
- Gate de sortie : verify_links vert + le script tourne.

**A1 — Les quatre œuvres piliers** (bi / 1)
- `Republique_Platon` (52 → 85+) : reconstituer le plan argumentatif des Livres I–X, citations (473c-d, 515a, 338c) vérifiées, lecteurs récents (Popper, Castoriadis).
- `Critique_Raison_Pure_Kant` (50 → 85+) : Esthétique + Analytique + dialectique ; citations édition (tr. Barni / Delbos).
- `Ethique_Spinoza` (49 → 75+) : l'ordre géométrique, `Deus sive Natura`, parallélisme l'esprit et le corps, les affects.
- `Etre_Temps_Heidegger` (55 → 80+) : De la question de l'être → l'analytique existentiale ; care, être-pour-la-mort, temporalité, chap. 29 §37.
- **Retours :** thinker + période + concepts liés ; citations à confirmer par une passe web si on en ajoute.
- Gate de sortie : verify_links vert + bidirectionnel sur `D_Oeuvres` pour ces 4.

**A2 — Les canoniques en rattrapage** (1 nbre / 2)
- 6 autres œuvres majeures : `Meditations_Descartes` (58) · `Essai_connaissance_Hume` (50) · `Organon_Aristote` (51) · `Critique_Jugement_Kant` (58 — déjà largement travaillé, complémentaire à A1) · `Genealogie_Morale_Nietzsche` (49) · `Modernite_liquide_Bauman` (50).
- Objectif : toutes à ≥ 70 l. avec d'abord structure + cit. + postérité ; pas de paraphrase sans gain.
- Gate de sortie : idem ; plus un tour du script depth_metrics pour confirmer ≤ 8 œuvres < 60 l.

**A3 — Concepts noyaux courts** (1 semaine ou 2)
- 12 concepts les plus cités et sous 25 l. : `Substance_ousia` (14), `Post-verite` (12), `Symbole` (8), `Mystere` (3 — à traiter avec Symbole + Musique comme groupe symbolisme), `Différend` (7), `Determinisme` (7), `Anthropocene` (7), `Maieutique` (7), `Intellectualisme_moral` (7), `Ignorance_socratique` (6), `Examen_de_vie` (6), `Simulacre` (5).
- Profondeur : articuler la délimitation (ce que le concept n'est pas), la dérivation de l'usage canonique, figures stacked par traditions, points de discorde.
- **Règle d'ordre :** `Mystere/Musique/Symbole/Correspondance` se traitent au même moment — ils viennent du même cluster.
- Gate de sortie : verify_links + bidirectionnel sur `E_Concepts` pour ces dossiers.

**A4 — Penseurs récents et traditions (seulement 6 fiche-sommet)**
- Arendt (49), Mill (45), Kierkegaard (45), Mallarmé (50), Rimbaud (51), Baudelaire (56) — viser 80+.
- Les avoir à ≤ 50 dans ce corpus est un problème réel car ils sont des hubs (Arendt 13×), Mill 13×.
- Pas de deepening sur les tradition peu citées à ce stade.
- Gate de sortie : verify_links ; cibles indicatives : 8 fiches < 50 l. restant (les autres sont de seconde rang).

**A5 — Retour concept → enseignement (only two directions)**
- Deux enrichissements croisés : (a) épochè, à expliquer au-delà d'husserl ; (b) discrimination de toutes les ivraies à l'ordre éthique ? − mieux : lorsque les concepts sont monolithiques, donne-t-elle un encadré de premier usage. Les deux se font en un lot et visent surtout à connecter.
- Gate de sortie : bidirectionnel complet mesuré (hors `Shankara → Plotin`, qui reste asymétrie voulue).
- **Arrêt possible ici** si l'objectif est d'arrêter à un corpus lisible.

**A6 — Démocratisation / publication**
- Pas avant A5. Décision ouverte : GitHub Pages / Obsidian Publish / export HTML.
- Critère : une personne extérieure navigue sans casses dans 3 parcours (Antiquité, esthétique, éthique).
- Ce lot ne touche pas au contenu.

**A7 — Métrique de validation**
- checklist publique dans `README.md` : 100 % des penseurs fondamentaux ≥ 85 l., ≥ 90 % des concepts centraux ≥ 40 l., ≥ 90 % des œuvres fondamentales ≥ 70 l., verify_links vert.
- Objectif : remonter tous les items en vert avant de déclarer « à jour » le 2026-10-20 environ.

### 9.3 Risques et ce que l'on ne fait pas

- On ne relit pas tout : la section 6 reste la règle — pas de batch massif.
- On corrige d'abord l'accessibilité plutôt que la couverture des nouveaux courants.
- On n'ajoute pas de nouvelles fiches thinkers ou oeuvres sauf pour fermer un lien cassé.
- On ne re-monte pas monétisation avant le lancement publié ; sinon la suite devient désordonnée.
- On garde un **critique de pilotage** : tout item sous seuil est un choix explicite tolérable s'il n'est cité que ≤ 4 fois et non fondamental.

### 9.4 Prochain pas immédiat

1. ✅ **A0** : `scripts/depth_metrics.py` écrit et testé.
2. ✅ **A1 commited** (`3e8ff7f`, 2026-10-16) : République 78 l., Critique raison pure 72 l., Éthique Spinoza 74 l., Être et Temps 75 l. — **cibles 80-85 non atteintes** et coquilles repérées ; finition renvoyée en **L8**.
3. ✅ **§10 exécuté** (L1→L8, 2026-10-18). Les suites envisagées sont A5 (concepts → enseignement), A6 (publication) et A7 (checklist `README`) ; aucune n'est engagée.


---

