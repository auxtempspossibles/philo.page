# 10. PLAN DE SESSION — lots L1→L8 (2026-10-18)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

### 10.0 Constat de départ (vérifié sur disque)

- Dépôt **propre**, `HEAD = 3e8ff7f` (*A1 : quatre piliers*). `verify_links.py` : **332 fichiers, 4056 liens, 0 cassé, 0 fuite** ; bidirectionnalité à **z dette** (hors `Shankara→Plotin`, voulue).
- `depth_metrics.py` : **14 penseurs** sous seuil, **12 œuvres**, **87 concepts**.
- A1 est **partiel** : 72-78 lignes au lieu des 80-85 visés, et plusieurs coquilles de rédaction dans les quatre fiches (dont `Republique_Platon`).
- **Défauts de fond repérés** (priorité absolue car ce sont les fiches les plus citées) : `Hannah_Arendt` (œuvre « Pensée sans rideau » inexistante) et `John_Stuart_Mill` (attributions fausses, coquilles) ; `Charles_Baudelaire` (citation mal référencée) ; `Buber` (« Tout la vie réelle… »).

### 10.1 Lots — un lot = un commit, dans cet ordre

| Lot | Contenu | Cible | Critère de sortie |
|---|---|---|---|
| **L1 — hubs critiques** | `C_Philosophes/John_Stuart_Mill.md` (45 l., cité 19×) et `Hannah_Arendt.md` (49 l., cité 14×) : corriger les erreurs factuelles, compléter bio/œuvres/idées/relations, citations sourcées | ≥ 85 l. chacun | verify vert ; les deux fiches n'ont plus d'œuvre ni d'attribution fantôme |
| **L2 — A2.a** | `D_Oeuvres/Meditations_Descartes` (58), `Essai_connaissance_Hume` (50) | 70-78 l. | template respecté, 3 citations vérifiées, retour `**Œuvre**` présent chez les auteurs |
| **L3 — A2.b** | `Organon_Aristote` (51), `Genealogie_Morale_Nietzsche` (49) | 65-72 l. | idem |
| **L4 — A2.c** | `Modernite_liquide_Bauman` (50), `Simulacres_Simulation_Baudrillard` (51), `Le_Differend_Lyotard` (64) | 65-72 l. | idem |
| **L5 — A3.a concepts** | `Liberte` (27), `Verite` (29), `Connaissance` (27), `Etre` (26), `Justice` (27), `Raison` (28) | ≥ 45 l. chacun | sections « problème / distinctions / figures / débats / voir aussi », citations vérifiées |
| **L6 — A3.b concepts** | `Dialectique` (28), `Bien` (27), `Methode` (26), `Progres` (25), `Histoire` (32), `Eudaimonia` (26) | ≥ 45 l. chacun | idem |
| **L7 — A4.b penseurs** | `Charles_Baudelaire` (56), `Buber` (69), `Kierkegaard` (45) | 70-85 l. | erreurs corrigées, citations exactes |
| **L8 — finition A1 + docs** | coquilles des 4 fiches A1 ; `PLAN.md` §0/§9 ; `TODO.md` ; `GOAL.md` ; checklist publique `README.md` (A7) | — | `depth_metrics --zone work` ≤ 5 items sous 70 ; doc à jour |

### 10.2 Règles de vérification (non négociables)

1. **Aucune citation inventée.** Toute citation ajoutée est vérifiée contre Wikisource / Perseus / SEP / IEP (≥ 2 sources quand c'est un fait contesté) ; une paraphrase est étiquetée « paraphrase ».
2. **Ficher d'abord, lier ensuite** : vérifier chaque cible par `ls` avant d'écrire un lien.
3. **Retours dans le même commit** : `verify_links.py --bidirectional <dossier>` vert sur les zones touchées avant `git add`.
4. **Un lot = un commit**, message `L<n> — <résumé> (<n> fiches, <lignes>)`.
5. **Profondeur honnête** : la cible est le niveau d'explication (arguments, limites, postérité), pas le remplissage.
6. **Pas de batch de subagents** sans accord explicite (§6).

### 10.3 Définition de « session réussie »

- L1→L8 commités (ou arrêt explicite documenté), `verify_links.py` vert, 0 cassé, bidirectionnalité à z dette hors `Shankara→Plotin`.
- Plus aucune erreur factuelle connue sur les fiches touchées ; les 2 hubs majeurs (Mill, Arendt) ≥ 85 l.
- `PLAN.md` §0, `TODO.md` et `GOAL.md` reflètent l'état réel du disque.

### 10.4 Bilan de la session (2026-10-18)

**Tous les lots sont commités.** Commits : `6723a04` (plan), `15a1773` (L1), `b8b3159` (L2), `9dc151f` (L3), `f6bcd8a` (L4), `64bf700` (L5), `8fe4eef` (L6), `c945871` (L7), L8 (ce commit).

| Lot | Résultat | Avant → après |
|---|---|---|
| **L1** | Mill 87 l. · Arendt 86 l. — erreurs factuelles corrigées (œuvre fantôme d'Arendt, attributions de Mill), citations vérifiées, retours Said/Mbembe/Nussbaum + Travail/Justice/Logique | 45 → 87 · 49 → 86 |
| **L2** | Méditations 70 l. (structure et citations corrigées) · Enquête Hume 76 l. (confusion Locke/Hume levée) | 58 → 70 · 50 → 76 |
| **L3** | Organon 67 l. (dix catégories, six traités) · Généalogie 65 l. (citation étrangère retirée, IIIe dissertation corrigée) | 51 → 67 · 49 → 65 |
| **L4** | Modernité liquide 65 l. (citations inventées retirées, *Liquid Surveillance* 2013) · Simulacres 70 l. (Borges corrigé, épigraphe exacte) · Différend 71 l. (réception) | 50 → 65 · 51 → 70 · 64 → 71 |
| **L5** | Liberté 48 · Vérité 49 · Connaissance 46 · Être 45 · Justice 49 · Raison 48 | 25-32 → 45-49 |
| **L6** | Dialectique 45 · Bien 45 · Méthode 47 · Progrès 46 · Histoire 45 · Eudaimonia 46 — sections « à compléter » soldées | 25-32 → 45-47 |
| **L7** | Baudelaire 81 l. (dates, citations, réception) · Buber 80 l. · doublon Kierkegaard fusionné (90 l.) | 56 → 81 · 69 → 80 |
| **L8** | Quatre piliers A1 réécrits : République 85 · Kant 85 · Spinoza 82 · Heidegger 82 | 72-78 → 82-85 |

**Métriques finales** (`depth_metrics.py`) : **89 items sous seuil** (contre 113) — penseurs **9** (contre 14), œuvres **5** (contre 12), concepts **75** (contre 87). `verify_links.py` : **331 fichiers, 4112 liens, 0 cassé, 0 fuite** ; bidirectionnalité à **z dette** hors `Shankara→Plotin`.

**Reste ouvert, par rendement** : les 5 œuvres < 70 l. (`Matiere_et_memoire_Bergson` 65, `Cybernetics_Wiener` 65, `La_Condition_postmoderne_Lyotard` 53, `Empire_Hardt_et_Negri` 61, `Structure_Revolutions_Kuhn` 50) ; les 9 penseurs < 50 l. (Moreas, Poe, Jung, Lacan, Proust, Lefebvre, Newton, Stiegler, Laplace) ; les ~75 concepts sous seuil (les plus cités d'abord : Anthropocene, Differend, Causalite, Determinisme, Ethique, Libre_arbitre, Neant).

---

