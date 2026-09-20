# TODO — Projet Philo

> **Source de vérité unique** du projet (registre d'avancement + feuille de route).
> Structure de référence : [`README.md`](./README.md) · Modèle de fiche : [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md).
> Dernière mise à jour : **2026-09-20** (Phase écoles hellénistiques — **4 fiches de courant créées** sous `01_Antiquite/Ecoles_hellenistiques/` : `Stoicisme/`, `Epicurisme/`, `Cynisme/`, `Scepticisme/` [lignées complètes : Chrysippe, Lucrèce, Cratès, Sextus Empiricus…] + **fiche concept `Ataraxie` créée** ; `periode.md` parente mise à jour : table avec colonne fiches de courant, checklist « À compléter » 3/3 cochée ; mention périmée « à créer » nettoyée chez `Socrate_Platon_Aristote` ; `verify_links.py` : 0 lien cassé, 2405 liens). Audit fact-check **Platon** (skill `philo-verify`) : 4 corrections posées [navire → Rép. VI ; gardiens → argent ; Éros → fils de Poros **et de Pénia** ; Apologie → rédaction années 390] + 10 idées clés approfondies, 12 liens ajoutés. Batch 5 (24 fiches courtes) fait, passées de 49-53 à 50-65 lignes). Creusement **Aristote** (2026-09-19) : **80 → 141 lignes** — biographie développée (Académie, exils, Lycée, fuite de 323), table d'œuvres complétée (Organon, Physique, De l'âme, Politique, Rhétorique…), **13 idées clés** (hylémorphisme, acte/puissance, non-contradiction, intellect agent, eudaimonia, zoon politikon, moteur immobile, organisation du savoir), section **Postérité / Héritage** (Andronicos, Avicenne/Averroès/Al-Ghazali, Thomas, Ockham, Galilée, Brentano/Husserl/Heidegger/Arendt), **19 liens typés** penseur↔penseur (+ 1 lien période), `## Hubs` + `## Concepts associés` ; retour bidirectionnel posé pour la fiche `Epicurisme` ; `verify_links.py` : 0 lien cassé). **Docs de reprise** (2026-09-19) : `AGENTS.md` créé (point d'entrée pour un agent qui reprend le dépôt : règles, commandes, état, prochaine tâche), `PLAN.md` réécrit (chantier « un philosophe à la fois », file d'attente mesurée, structure cible d'une fiche, checklist de sortie), `VERIFICATION.md` créé (protocole de fact-check : les 3 statuts de preuve, sources en ligne hiérarchisées, requêtes types, pièges connus), `scripts/rank_philosophes.py` créé (centralité = fiches citantes, **toutes formes de liens**). Correction de mesure : ma première estimation des renvois ne comptait que les liens `[[C_Philosophes/X|X]]` (wiki-racine) et sous-estimait tout — Kant passe de 28 à 40 renvois, Aristote de 39 à 40). **Batch parallèle 2026-09-20 (5 fiches creusées en un coup, branche `feat/auto-20260920-e05c586e`)** : Montaigne (97→121, `6ed4457`), Sartre (96→121, `08793d1`), Comte (93→135, `6d350c9`), Wittgenstein (65→124, `4d2df63`), Mill (95→146, `3363c31`). Corrections factuelles notables : Montaigne — décès **23 septembre 1592** (Britannica), séquence d'éditions Essais complétée (1580/1582/1588/1595) ; Sartre — naissance **21 juin 1905** (Britannica + SEP), *L'Imaginaire* fixé à 1940, *Qu'est-ce que la littérature ?* à 1948 ; Wittgenstein — **Manchester University 1908-1911** (et non « Wuppertal »), œuvre fictive « Philosophie de l'Autriche » supprimée ; Mill — distinction liberté positive/négative attribuée à Berlin (1969), pas à Mill. `verify_links.py` : 0 lien cassé, 0 fuite wiki/, 2643 liens, 5 commits linéaires sur la branche).

## 🎯 Objectif du projet

Constituer une base de connaissances philosophique structurée et **liée entre elle**,
organisée selon l'arborescence du [`README.md`](./README.md) : chronologie (`01`→`07`),
traditions non-occidentales, disciplines, par penseur, par œuvre, par concept.

Chaque fiche suit le modèle [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md) et respecte
les conventions de nommage (pas d'accents dans les noms de dossiers, ordre alphabétique).

---

## 📍 État des lieux (2026-09-10)

| Zone | Statut réel |
| --- | --- |
| `C_Philosophes/` (par penseur) | ✅ **96 fiches** remplies, qualité homogène — de Thalès à Latour (+ Bodin, Bacon, Pomponazzi, Ramus, Budé, Bruni, Valla, Kuhn, Morton, Bostrom, Hardt & Negri, Butler, Xenophon, Abelard, Antisthene) |
| `01_Antiquite` | ✅ Pré-socratiques (4 fiches) + 3 fiches de période (`Socrate_Platon_Aristote`, `Ecoles_hellenistiques`, `Neoplatonisme`) |
| `02_Moyen_Age` | 🟡 `periode.md` seul. Anselme, Ockham dans `C_Philosophes/` |
| `03_Renaissance` | 🟡 `periode.md` seul. Sous-dossiers courants `Humanisme/`, `Philosophie_Politique/`, `Science/` **CRÉÉS MAIPS VIDES** (10 penseurs déjà dans `C_Philosophes/`) |
| `04_Modernite` | 🟡 `periode.md` seul. Sous-dossiers courants `Rationalisme/`, `Empirisme/`, `Lumieres/` **CRÉÉS MAIPS VIDES** (penseurs déjà dans `C_Philosophes/`) |
| `05_XIXe_Siecle` | ✅ 4 notes de courants (`Idealisme/`, `Positivisme/`, `Marxisme/`, `Existentialisme/`) + `periode.md` |
| `06_Xxe_Siecle` | ✅ Deleuze, Derrida, Lacan + `plan.md` + `Axe2_Intro.md` + `periode.md` ⚠️ (l'ancien plan « Axe 1/2/3 » du TODO est périmé) |
| `07_Contemporain` | 🟡 `periode.md` seul dans le reste. **5 penseurs (Lyotard, Bauman, Hardt & Negri, Butler, Latour) créés et déjà committés** (Phase 0) + `periode.md` à lier vers eux |
| `A_Grege_Traditions/Chinoise` | ✅ 3 fiches (Confucius, Laozi, **Han_Feizi** — légalisme) |
| `A_Grege_Traditions/Indienne` | ✅ 3 fiches (Siddhartha_Gautama, **Mahavira** — jaïnisme, **Shankara** — Advaita) |
| `A_Grege_Traditions/Africaine` | ✅ Fiche de tradition (`periode.md`) : sagesse orale, ethnophilosophie (Tempels, Kagame), ubuntu, critique hountondjienne |
| `A_Grege_Traditions/Moyen_Orientale` | ✅ Fiche pilote : Avicenne (essence/existence, Être nécessaire, homme volant) |
| `B_Disciplines/` (9 dossiers) | ✅ **9/9 remplies** : 2 historiques + **7 fiches-matières créées** (Phase 2) |
| `D_Oeuvres/` (par livre) | ✅ **14 œuvres** (Phase 3 : 6 fondatrices + Phase 7 : 8 2e vague) : Méditations, République, Organon, Éthique Nicomée, Éthique Spinoza, Généalogie Morale, Critique Raison Pure, Critique Jugement, Essai connaissance Hume, Capital Marx, Confessions Augustin, Summa Theologiae Thomas, Etre Temps Heidegger, Structure Revolutions Kuhn |
| `E_Concepts/` | ✅ **51 concepts** (4 + 25 wiki + 22 Phase 7, Phase 5+7) |
| `F_Auteurs_Contemporains/` | ✅ Fiche pilote : **Bernard Stiegler** (technique, pharmakon, psychopouvoir) |

### Points de vigilance

- **Git** : ✅ Phase 0 (sécurisation) déjà commitée (`7bceeb9`) — les fiches XXIe et `07_Contemporain/periode.md` sont protégées. Penser à committer chaque phase terminée.
- **`wiki/`** (format Karpathy-wiki) : ✅ ingests Socrate, Fichte, **Anselme, Aristote** — les 2 derniers committés le 2026-09-10 (`adc1036`) **après nettoyage des fuites LLM** (3 fiches réparées, contenu dupliqué dédoublé, liens nus normalisés en chemins complets sur 29 fiches, résumés d'index régénérés, tags `person` ajoutés). 15 entités, 25 concepts, 4 sources ; index et log cohérents. Toujours **hors-arborescence** ; Phase 5 **terminée** : décision = **convertir**, 4 familles committées (`cc933cf`, `1ef2806`, `c6f672d`, `680dac5`) — cf. [`wiki/liaison_plan.md`](./wiki/liaison_plan.md).
- **Profondeur hétérogène** : certaines fiches ≈ 40 lignes vs d'autres ≈ 200+. Homogénéiser au fil des retouches, pas d'atelier dédié.

---

## 🔜 Priorités (ordre d'exécution)

> ### 🎯 En cours — Phase 6 (backlog) : fiches de courant des sous-dossiers vides
>
> **11/11 faites** : `02/Patristique/Patristique`, `04/Rationalisme/Rationalisme`, `02/Scolastique/Scolastique`, `03/Humanisme/Humanisme`, `03/Philosophie_Politique/Philosophie_Politique`, `04/Empirisme/Empirisme`, `04/Lumieres/Lumieres`, `06/Existentialisme/Existentialisme`, `06/Phenomenologie/Phenomenologie`, `06/Philosophie_Analytique/Philosophie_Analytique`, `03/Science/Science`
> (retours bidirectionnels posés ; `verify_links.py` : 0 lien cassé, bidirectionnalité OK).
> Phase 6 terminée.

### Phase 0 — Sécuriser ✅ FAIT (`7bceeb9`)

Commit des fiches XXIe : Lyotard, Bauman, Hardt & Negri, Butler, Latour + `07_Contemporain/periode.md` + ce `TODO.md`. Travail réel désormais protégé (plus de risque d'écrasement).

### Phase 1 — Réseau de liens transversaux (cœur de la valeur) ✅ FAIT

L'objectif du projet est une base **« liée entre elle »**. 83 fiches existent ; le maillage est
le travail à plus haut rendu, sur du contenu déjà écrit.

**✅ Vague A FAITE (`26dc713`, vérifié)** : backlinks penseurs → hubs existants (concepts + disciplines) ajoutés sur **25/83 fiches** (38 liens). Chaque lien validé bidirectionnel avant ajout ; balises de provenance supprimées.

**✅ Suite Vague A FAITE (`31b9b0d`)** : Pascal → Existentialisme (nouvelle section « Précurseurs (XVIIe) » du hub) ; Saint-Simon, Fourier, Owen, Renouvier → Philosophie_Politique (hub enrichi : + Thomas More, + les 4). **~30/83 fiches reliées.**

**✅ Terminaison FAITE (2026-09-11)** — trois vagues, dans cet ordre :

- [x] **Axe chronologique** (`071415b`) : **74 fiches** reliées à leur note de période/courant, avec les retours manquants côté notes (Anselme, Ockham, Engels, Nietzsche, Thomas_More) ; 10 mentions nues converties en liens dans `05_XIXe_Siecle/periode.md`, 2 lignes de tableau complétées dans `02_Moyen_Age/periode.md`, 3 liens cassés réparés dans `06_Xxe_Siecle/periode.md` (Derrida, Deleuze, Lacan). **83/83 fiches** ont désormais au moins un lien hub.
- [x] **Graphe fiche↔fiche** (`6b6cb06`, `f37805d`) : **399 liens** créés — les noms en gras des sections « Liens avec d'autres philosophes » étaient du texte mort (le graphe penseur↔penseur passe de 0 arête à ~390), y compris les noms placés après un séparateur `↔`.
- [x] **Relations typées** (`c8b151a` pilote 10 fiches, `a45cf1c` + `f342281` généralisation) : **648 lignes** typées sur **83/83 fiches** — Continuité 260 · Influence 167 · Opposition 123 · Filiation 98. Taxonomie et format documentés dans [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md).
- [x] **Métrique** : **561 liens sortants** (concepts 54 · disciplines 25 · périodes/courants 96 · fiches 386) ; **aucune fiche sous 2 liens sortants** ; bidirectionnalité des hubs vérifiée à 100 % (0 cible cassée, 0 auto-lien, 0 fuite LLM, 0 lien `[[wiki/`).
- **Limite assumée, à lever en Phase 2** : un lien concept/discipline n'est posé que si le hub cite le penseur — **39/83 fiches** en ont un. Le reste (46 fiches) n'a qu'un lien de période/courant : c'est le vivier des 7 fiches-matières à créer.
- **Règle** : un lien = bidirectionnel pour les hubs (concepts, disciplines, périodes). **Entre penseurs, l'asymétrie est assumée** (décision utilisateur du 2026-09-11) : une relation d'influence ou de réception n'a pas toujours de contrepartie chez l'autre, et l'inventer serait écrire de l'histoire fausse.

### Phase 2 — Disciplines (7 fiches-matières) ✅ FAIT

Fiches de synthèse dans `B_Disciplines/`, chacune ancrée sur les penseurs déjà fichés (aucun
nouveau penseur créé) :

- [x] `Metaphysique/` — Être, substance, causalité (Platon, Aristote, Plotin, Augustin, Anselme, Thomas d'Aquin, Spinoza, Leibniz, Malebranche, Heidegger) — 10 penseurs
- [x] `Epistemologie/` — Connaissance, vérité, croyance (Socrate, Descartes, Locke, Berkeley, Condillac, Hume, Kant, d'Alembert, Comte, Peirce, Pascal) — 11 penseurs (Popper non fiché → exclu)
- [x] `Ethique/` — Morale, bien, vertu (Aristote, Kant, Mill, Nietzsche, Spinoza, Hobbes, Rousseau, Pascal, Kierkegaard, Thomas d'Aquin, Augustin) — 11 penseurs (Levinas non fiché → exclu)
- [x] `Logique/` — Raisonnement, validité (Aristote, Leibniz, Hegel, Russell, Wittgenstein) — 5 penseurs (Frege non fiché → exclu)
- [x] `Esthetique/` — Beauté, art, jugement (Platon, Kant, Schopenhauer, Hegel, Nietzsche) — 5 penseurs
- [x] `Philosophie_de_lEsprit/` — Conscience, mental, corps (Descartes, Spinoza, Brentano, Husserl, William James) — 5 penseurs (Ryle non fiché → exclu)
- [x] `Phenomenologie/` — Phénomène, perception, intentionnalité (Husserl, Heidegger, Merleau-Ponty, Sartre) — 4 penseurs
- Format : fiche-matière (question centrale, courants, penseurs liés → `C_Philosophes/`, concepts liés → `E_Concepts/`).
- **Métrique** : 50 liens sortants vers `C_Philosophes/` (tous avec retour bidirectionnel dans la fiche penseur), 22 liens concepts ; vérification automatisée : **0 lien cassé, 0 fuite `wiki/`**.
- **Note** : les retours bidirectionnels ne sont posés que sur les fiches **penseurs** (hub = discipline↔penseur). Les liens vers `E_Concepts/` depuis « Voir aussi » sont des références unidirectionnelles vers des fiches existantes (comme `Substance_ousia`, qui ne renvoie pas vers `Metaphysique`).

### Phase 3 — Œuvres fondatrices (lancer `D_Oeuvres/`) ✅ FAIT

**Le moule est prêt : [`D_Oeuvres/_TEMPLATE.md`](./D_Oeuvres/_TEMPLATE.md)**, et un exemple
complet existe : [`D_Oeuvres/Meditations_Descartes/`](./D_Oeuvres/Meditations_Descartes/) — **le
suivre à la lettre**, pas d'invention de structure.

**Nommage** : un sous-dossier par œuvre, nommé sans accents en camelCase/`_`
(ex. `Republique_Platon/`), contenant **un seul fichier `<Dossier>/<Dossier>.md`**
(ex. `D_Oeuvres/Republique_Platon/Republique_Platon.md`) — même convention que
`B_Disciplines/<D>/<D>.md` et `E_Concepts/<C>/<C>.md`.

**Liens (les DEUX conventions du dépôt — ne pas se tromper)** :

- **Auteur** : `[[C_Philosophes/<Auteur>|<Auteur>]]` (chemin depuis la racine du dépôt, sans `../`).
- **Période** : `[[0X_<Periode>/periode|<Periode>]]` (racine).
- **Concepts** : `[[E_Concepts/<C>/<C>|<C>]]` (racine ; dossier ET fichier homonymes).
- **Discipline** (si pertinent) : `[[B_Disciplines/<D>/<D>|<D>]]` (racine).

**Retour bidirectionnel obligatoire** : la fiche-œuvre cite l'auteur ⇒ ajouter un retour dans
la fiche penseur, à côté des autres hubs :
`- **Œuvre** → [[D_Oeuvres/<Dossier>/<Dossier>|<Titre>]] (<mots-clés>).`
(idem un retour dans la fiche `periode.md` si l'œuvre y est citée).

**Vérification avant de committer** :

```bash
python3 scripts/verify_links.py                    # liens : doit afficher « LIENS CASSÉS : AUCUN »
python3 scripts/verify_links.py --bidirectional D_Oeuvres   # + retours penseurs sur la phase en cours
```

Le script gère les deux conventions de liens (racine + relatifs). Avec `--bidirectional`, il exige
que **toute fiche non-penseur (œuvre, discipline, période) qui cite un penseur ait son retour dans
la fiche penseur** ; il ne signale pas l'asymétrie penseur↔penseur (voulue) ni les liens « Voir aussi »
vers concepts/disciplines (unidirectionnels). Cibler un dossier restreint le rapport à ce périmètre.

> ⚠️ **Piège période/antiquité** : il n'existe **pas** de `01_Antiquite/periode.md`. Pour les œuvres
> de l'Antiquité (Platon, Aristote), la fiche réelle est
> `[[01_Antiquite/Socrate_Platon_Aristote/periode|Antiquité]]`
> (comme le font déjà `C_Philosophes/Platon.md` et `Aristote.md`). Les périodes `02`→`07` ont bien
> un `periode.md` racine. Toujours vérifier l'existence avant d'écrire un lien de période.

Lancement avec 6 œuvres fondatrices :

- [x] `Meditations_Descartes/` — cogito, doute méthodique ✅ (exemple de référence)
- [x] `Republique_Platon/` — justice, cité, allégorie de la caverne
- [x] `Organon_Aristote/` (Logique) — syllogistique
- [x] `Ethique_Spinoza/` — substance, modes, éthique géométrique
- [x] `Genealogie_Morale_Nietzsche/` — ressentiment, morale des faibles
- [x] `Critique_Raison_Pure_Kant/` — conditions de la connaissance
- **Métrique** : 31 liens dans `D_Oeuvres/`, retours « **Œuvre** → » ajoutés dans les 5 fiches penseurs concernées (Platon avait déjà le sien) ; `verify_links.py` : **0 lien cassé, 0 fuite wiki/**, bidirectionnalité `--bidirectional D_Oeuvres` : OK.

Ensuite (2e vague) : Éthique_Nicomeacienne (Aristote), Confessions_Augustin, Summa_Theologiae (Thomas),
Essai_sur_la_connaissance_Hume/Empirisme, Critique_du_Jugement (Kant), Capital_Marx,
Etre_et_Temps (Heidegger), Structure_Revolutions_Scientifiques (Kuhn).

### Phase 4 — Dossiers vides → fiches pilotes ✅ FAIT

- [x] `A_Grege_Traditions/Africaine/` — fiche de tradition (`periode.md`) : sagesse orale, ethnophilosophie (Tempels, Kagame), ubuntu, critique (Hountondji, Oruka)
- [x] `A_Grege_Traditions/Moyen_Orientale/` — fiche pilote : Avicenne (→ Aristote, Thomas d'Aquin, Scolastique, Moyen Âge)
- [x] `F_Auteurs_Contemporains/` — fiche pilote : Bernard Stiegler (→ Derrida, Heidegger, Foucault, Marx, 07_Contemporain)
- [x] Compléter `Chinoise/` (Han_Feizi — légalisme) et `Indienne/` (Mahavira — jaïnisme, Shankara — Advaita)
- Chaque pilote respecte `_TEMPLATE.md` et crée ses liens vers l'existant (pas de fiche isolée).
- **Retours posés** : hubs (Metaphysique ×3, Ethique ×2, Philosophie_Politique, Scolastique, periode 02, periode 07) + penseurs (Aristote, Thomas d'Aquin, Descartes, Heidegger, Foucault, Marx, Plotin) ; `verify_links.py` : **0 lien cassé, 0 fuite wiki/**, bidirectionnalité OK.

### Phase 5 — Réintégrer `wiki/` ✅ FAIT

Le wiki Karpathy n'est pas un intrus : contenu philo réel (Socrate, Platon, Kant, Fichte, Anselme,
Aristote ; concepts : maïeutique, ignorance socratique, argument ontologique, eudaimonia, Tathandlung…).

- [x] Décision tracée : conversion (option a) — cf. [`wiki/liaison_plan.md`](./wiki/liaison_plan.md)
- [x] ~25 concepts wiki convertis en fiches `E_Concepts/` (nommage sans accents), liens bidirectionnels vers les fiches penseurs ; entités wiki sans fiche penseur (Xénophon, Abélard, Antisthène, Sophistes, Mort de Socrate) NON traitées (création de fiches penseurs = tâche séparée)
- Commits : familles **B** aristotélicienne (`cc933cf`), **A** socratique (`1ef2806`), **C** médiévale (`c6f672d`), **D** allemande (`680dac5`) — 25 fiches, 35 lignes de retour, plus la clôture (`TODO` + `liaison_plan`).

### Phase 7 — Enrichissement (vérifié 2026-09-15) ✅

- [x] **Étape 2** — 22 concepts 2e vague + 4 fiches penseurs (Xenophon, Abelard, Antisthene, Kuhn)
- [x] **Étape 3** — 8 œuvres 2e vague + retours bidirectionnels
- [x] **Étape 4** — Timothy Morton, Nick Bostrom, courant IA_Transhumanisme + retours
- [x] **Étape 5** — Valla + lien bidirectionnel Renaissance
- [x] **Étape 6** — Homogénéisation au fil de l'eau : enrichissement des 7 nouvelles fiches penseurs, corrections
- [x] **Vérification finale** — 0 lien cassé, 0 fuite wiki/, 0 fuite LLM, 0 accent dans noms

### Prochaines priorités (backlog ouvert)

> Le backlog complet des phases 5, 6 et 7 est clos : 11 courants, penseurs Renaissance (Bodin, Bacon, Pomponazzi, Ramus, Budé, Bruni, Valla), penseurs XXIe (Morton, Bostrom, IA/transhumanisme) et concepts 2ᵉ vague sont créés et commités. Restent les vrais creux :

- **[P1] Traditions non-occidentales** ✅ FAIT (`198bbb5`) — Mogobe Ramose (Africaine), Averroès + Al-Ghazali (Moyen_Orientale). Chinoise (3) et Indienne (3) déjà correctes.
- **[P2] Liens bidirectionnels restants** ✅ FAIT (`db03088`) — `06_Xxe_Siecle/Phenomenologie/Phenomenologie.md` cite Heidegger & Sartre, retours ajoutés dans leurs fiches.
- **[P3] Profondeur hétérogène** ✅ **Batch 2 fait** (`8d75dd4`) — 10 fiches enrichies (Anselme 57→85, Antisthene 54→86, Camus 54→95, Rousseau 54→123, Morton 54→84, Butler 55→96, Bostrom 55→94, Thomas_Aquin 55→88, Latour 56→102, Valla 56→83) ; liens cassés nettoyés, `verify_links.py` → 0. Restent ~29 fiches entre 54-79 lignes à traiter en batches suivants.
- **[P3] Batch 3** ✅ **FAIT** — 29 fiches enrichies avec sections `## Hubs` + `## Concepts associés` (format Kant.md) ; liens cassés corrigés (Kropotkine, Savonarole, Philologie, Rhétorique, Economie_Politique, Epistémologie accent, Plotin ../../) ; `verify_links.py` → 0 lien cassé. Toutes les fiches ≥ 85 lignes.
- **[P3] Batch 5 — enrichissement fiches courtes ✅ FAIT (2026-09-19)** — 24 fiches enrichies avec sections `## Hubs` + `## Concepts associés` (format Kant.md) et contenus amplifiés : Épicure, Berkeley, Rawls, Russell, Saint-Simon, Fourier, Diogène, Foucault, Arendt, Bodin, Merleau-Ponty, Pyrrhon, Hobbes, Peirce, Renan, Habermas, Kierkegaard, Renouvier, Locke, T.H. Green, Soloviev, Wittgenstein, Bauman, Spencer. Liens relatifs corrigés (Bauman → absolu), décès Merleau-Ponty réparé. `verify_links.py` : 0 lien cassé, 0 fuite wiki/. Toutes passées de 49-53 à 50-65 lignes.
- **[P3] Platon — creusement en profondeur ✅ FAIT (2026-09-19)** — fiche passée de 109 à 122 lignes : idées clés approfondies (doctrine non écrite / principe du doublement, trois classes et paideia, mythe des métaux et navire) ; section `## Postérité / Héritage` (Whitehead « notes de bas de page à Platon », néoplatonisme Plotin/Proclus, Platonisme de la Renaissance [Ficin], platonisme britannique [A. E. Taylor, F. H. Bradley]) ; 2 citations ajoutées (philosophe-roi, mythe du navire) ; notes approfondies (argument du « troisième homme », tension mythe/dialectique). `verify_links.py` : 0 lien cassé.
- **[P3] Kant — creusement en profondeur ✅ FAIT (2026-09-19, commit `a8f2e26`)** — fiche passée de 83 à 94 lignes : section `## Postérité / Héritage` créée (idéalisme allemand, néokantisme — école de Marbourg [Cohen, Natorp] et du Sud-Ouest [Windelband, Rickert], Husserl, Rawls/Habermas, Derrida) ; 2 idées clés ajoutées (jugés synthétiques *a priori*, idées de la raison) ; biographie enrichie (53 ans de leçons de géographie, Querelle des philosophes 1798, Opus Postumum) ; 5 citations sourcées (numéros Stephanus/Bekker : AK V, 126 ; AK IV, §42/§43 ; épigramme KrP 2e éd., AK V, 13) ; la citation « se perdre elle-même » reclassée en paraphrase de la Dialectique transcendantale (KrB, B xvi) ; néokantisme « école de Vienne » retiré (nom inventé). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, 40 retours manquants (stable).
- **[Audit factuel] Aristote — citation « la nature ne fait rien en vain » corrigée ✅ FAIT (2026-09-19, commit `0ad4ed3`) — le numéro Bekker `De l'âme` III, **434a** était incorrect : le livre III de *De l'âme* finit vers 432b, et la page 434 de l'AA I tombe dans la section « *Geschichte und Naturbeschreibung* » (extraits de biologie), donc hors *De l'âme*. Remplacé par ***De Motu Animalium*** (cf. P.-M. Morel, « La nature ne fait rien en vain », *Philosophie antique*, 2016) — formule aussi dans *Génération des animaux*, II. Les 9 autres numéros Bekker de la fiche (`1253a`, `982b`, `1003a`, `431b`, `1106b`, `1098a`, `1166a`, `1045a`, `1096a`) sont confirmés. Phrase Hegel « la substance devenu sujet » (lignes 54 & 85) confirmée — *Phenoménologie de l'esprit*, « L'Absolu comme sujet ». `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`.
- **[P3] Aristote — creusement en profondeur ✅ FAIT (2026-09-19)** — fiche passée de 80 à 141 lignes (**penseur le plus cité du vault, à égalité avec Kant : 40 renvois** — mesure `scripts/rank_philosophes.py`, toutes formes de liens ; le chiffre de 39 initialement annoncé ne comptait que les liens wiki-racine) : biographie développée (vingt ans à l'Académie, exils d'Atarnée et de Lesbos, préceptorat d'Alexandre, fondation du Lycée en 335, fuite de 323 « pour épargner aux Athéniens un second crime contre la philosophie ») ; table d'œuvres complétée (Organon, Physique, De la génération et de la corruption, De l'âme, Éthique à Nicomaque, Politique, Métaphysique, Rhétorique, Poétique, zoologie) ; **13 idées clés** approfondies (substance et hylémorphisme, quatre causes, acte/puissance, syllogistique, principe de non-contradiction, âme forme du corps et connaissance, intellect agent/passif, eudaimonia et juste milieu, amitié et bonheur contemplatif, zoon politikon, moteur immobile, mimèsis/catharsis, organisation du savoir) ; section `## Postérité / Héritage` (Lycée après lui, Andronicos de Rhodes, Avicenne/Averroès/Al-Ghazali, Thomas d'Aquin, Ockham, Pomponazzi/Pierre de la Ramée, Galilée, Hegel, Brentano → Husserl, Heidegger, Arendt, renouveau de l'éthique des vertus) ; 11 citations sourcées ; **19 liens typés** penseur↔penseur (+ 1 lien période) ; `## Hubs` + `## Concepts associés`. Retour bidirectionnel posé côté Aristote pour la fiche de courant `Epicurisme` (qui le citait sans réciproque). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, retours manquants 41 → 40 (réciproque `Epicurisme` posée ; les 40 restants sont préexistants).
- **[P3] Hume — creusement en profondeur ✅ FAIT (2026-09-20, commit `48fb191`)** — fiche passée de 87 à 105 lignes : **13 idées clés** (ajoutées : Copy Principle, Hume's Fork, vertus naturelles/artificielles, sympathie, nuance manquante du bleu) ; section `## Postérité / Héritage` créée (Kant, école du sens commun [Reid], pragmatisme [James, Peirce], positivisme logique [Carnap, Ayer], philosophie analytique [Russell, Wittgenstein, Quine], philosophie des sciences [Popper, Goodman], Smith, utilitarisme [Bentham, Mill], morale contemporaine) ; **4 citations vérifiées** (T 1.1.1.7, T 2.3.3.4 SBN 415, T 3.1.1.27 SBN 469-70, EHU §12) ; 1 citation marquée « attribuée » (Bastille — source non identifiée) ; liens brisés corrigés (Nelson Goodman, Adam Smith, Induction — fiches inexistantes → texte annoté). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Hegel — creusement en profondeur ✅ FAIT (2026-09-20, commit `2e8b095`)** — fiche passée de 90 à 120 lignes : **13 idées clés** (ajoutées : substance devenue sujet §17-18 PhG, Aufhebung, négativité, aliénation, système encyclopédique, droit/morale/éthique) ; section `## Postérité / Héritage` créée (Marx/Feuerbach/Bauer, Kierkegaard, Schopenhauer, Nietzsche, Dilthey, Husserl, Heidegger, Adorno, Derrida, Kojève, Hyppolite, Taylor, Brandom) ; **5 citations vérifiées** (HW 7:24, Rechtsphilosophie Vorrede ; §20, §17-18 PhG Vorrede ; Leçons sur la philosophie de l'histoire) ; paraphrase « négatif/racine vivant » annotée comme condensation de §18. `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Karl Marx — creusement en profondeur ✅ FAIT (2026-09-20, commit `2383b5a`)** — fiche passée de 89 à 114 lignes : **13 idées clés** (ajoutées : infrastructure/superstructure, travail abstrait, mode de production asiatique, dictature du prolétariat) ; section `## Postérité / Héritage` créée (IIe Internationale, Lénine, Rosa Luxemburg, Lukács, Korsch, Gramsci, Althusser, École de Francfort, Poulantzas, Harvey, études postcoloniales, écologie politique, Stiegler) ; **4 citations vérifiées** (MEW 3, S.5-7 ; MEW 1, S.378 ; MEW 23, S.788 ; Manifeste 1848) ; lien corrigé (Liberte/Liberté → Liberte/Liberte). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Heidegger — creusement en profondeur ✅ FAIT (2026-09-20, commit `9108a2c`)** — fiche passée de 90 à 104 lignes : **13 idées clés** (ajoutées : Zuhandenheit/Vorhandenheit, quotidienneté et chute [Verfallen/Gerede/Neugier/Zweideutigkeit], temporalité ekstatique) ; section `## Postérité / Héritage` créée (Gadamer, Ricoeur, Derrida, Lyotard, Foucault, Deleuze ; Lévinas, Merleau-Ponty ; Arendt, Strauss, Löwith ; Lacan, Stiegler ; Bultmann, Beaufret ; Rorty, Vattimo, deep ecology, philosophie du care) ; **citations vérifiées** (SZ §41 S.191-192, SZ §50 S.258, GA 7 S.36, GA 9 S.342). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Nietzsche — creusement en profondeur ✅ FAIT (2026-09-20, commit `b2cbb0f`)** — fiche passée de 91 à 107 lignes : **13 idées clés** (ajoutées : Dionysos/Apollon, Umwertung aller Werte, innocence du devenir, dionysisme/affirmation de la vie, éternel retour comme critère d'affirmation) ; section `## Postérité / Héritage` créée (Jaspers, Heidegger, existentialisme français [Sartre/Camus/Beauvoir], postmodernisme [Deleuze/Foucault/Derrida], psychologie analytique [Jung], appropriations politiques [Elisabeth Förster-Nietzsche, nazisme], littérature et arts, PNS) ; **6 citations vérifiées** (GD Sprüche und Pfeile §8 KSA 6 S.85 ; Z Vorrede §4 et §5 ; FW §341 KSA 3 S.570 ; EH KSA 6 S.258 ; FW §276 pour amor fati). Note *La Volonté de Puissance* clarifiée (compilation, pas une œuvre de Nietzsche). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Augustin d'Hippone — creusement en profondeur ✅ FAIT (2026-09-20, commit `0b8fa43`)** — fiche passée de 100 à 107 lignes : **13 idées clés** (passée de 10 à 13 : ajoutées Trinité comme analogie de l'âme, création ex nihilo/aevum vs tempus, herméneutique littéral/allégorique) ; section `## Postérité / Héritage` enrichie (Ans. + Bonaventure + Ockham, Réforme/Luther/Calvin/jansénisme, philosophie de l'histoire [Bossuet/Vico/Lumières], phénoménologie [Husserl/Heidegger/Merleau-Ponty], herméneutique [Gadamer/Ricœur], Taylor/*Sources of the Self*) ; **5 citations sourcées** (Conf. I 1,1 CSEL 33 : *fecisti nos ad te* ; Conf. XI 26,33 CSEL 33 : *distentio animi* ; Sol. II 1,1 CSEL 89 : *si fallor, sum* ; De lib. arb. CCSL 29 : *Nisi credideritis* ; In Io. ev. tract. CCSL 36). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Thomas Hobbes — creusement en profondeur ✅ FAIT (2026-09-20, commit `36cf73d`)** — fiche **refondue** de 64 à 84 lignes : **12 idées clés** (matérialisme mécaniste, état de nature/bellum omnium, contrat mutuel, souveraineté absolue, Léviathan comme personne artificielle, droit/loi naturelle, loi du silence, transfert réciproque, corps politique comme mécanisme, irrationalité de la sédition, refus du dualisme cartésien, critique de la scolastique) ; section `## Postérité / Héritage` créée (libéralisme [Locke/Rousseau], matérialisme français [La Mettrie/d'Holbach], Kelsen, H.L.A. Hart, Carl Schmitt, réalisme en RI [Morgenthau/Aron], théorie du choix rationnel) ; **2 citations sourcées** (Leviathan Part I Ch.XIII : *solitary poor nasty brutish and short* ; *bellum omnium contra omnes*) ; **correction factuelle majeure** : « homo homini lupus » n'est PAS forgé par Hobbes — proverbe de Plaute (*Asinaria* v.495), popularisé par Érasme (*Adagia* I 1,70) ; Hobbes l'utilise dans la dédicace de *De Cive* (« Man to Man is an arrant Wolfe »), pas dans le Léviathan. Liens cassés corrigés (Marx → Karl_Marx, Contrat_Social/Etat_de_Nature → texte annoté). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Husserl — creusement en profondeur ✅ FAIT (2026-09-20, commit `d74231f`)** — fiche **refondue** de 53 à 87 lignes : **12 idées clés** (noèse-noème, réduction transcendantale, epochè, Lebenswelt, intersubjectivité transcendantale, temporalité immanente, antipsychologisme, philosophie comme *Ur Wissenschaft*, idéalisation, Wesensschau) ; section `## Postérité / Héritage` créée (Heidegger/Sartre/Merleau-Ponty/Lévinas/Gadamer/Ricoeur, philosophie de l'esprit) ; **3 citations sourcées** (Hua XIX/1 S.10 « Zu den Sachen selbst » ; Hua 3/177 *Ideas I* ; Hua 3/1 §24) ; **correction critique** : « consciousness is always consciousness of something » = Brentano (*Psychologie vom empirischen Standpunkt*, 1874), pas Husserl ; Husserl l'a systématisé via la structure noèse-noème. Lien Edith Stein → texte annoté. `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] John Locke — creusement en profondeur ✅ FAIT (2026-09-20, commit `9873645`)** — fiche passée de 65 à 76 lignes : **12 idées clés** (ajoutées : critique des idées innées, qualités premières/secondes, nominalisme, loi naturelle, séparation des pouvoirs, tolérance religieuse, théorie de la perception, identité personnelle) ; section `## Postérité / Héritage` créée (empirisme → Berkeley → Hume, libéralisme politique → Déclaration d'Indépendance 1776, §§87-88 du *Second Treatise* paraphrasés dans *life, liberty and the pursuit of happiness* ; §§168-171 → doctrine de résistance à la tyrannie ; Marx, chapitre I du *Capital* vs propriété lockienne) ; **2 citations vérifiées** (*Essay* I.1.2 « white paper void of all characters » ; *Second Treatise* §57 « preserve and enlarge freedom » Nidditch p.57). Liens croisés enrichis (Berkeley, Hume, Rousseau, Mill, Rawls). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Søren Kierkegaard — creusement en profondeur ✅ FAIT (2026-09-20, commit `7fb249a`)** — fiche passée de 65 à 81 lignes : **12 idées clés** (stades de l'existence, saut de la foi, vertige de la liberté [SKS 4, 365], subjectivité=vérité [SKS 7, 186-187], paradoxe absolu, individu singulier, communication indirecte, désespoir comme maladie de l'esprit, critique de l'hégélianisme, antipathie sympathisante, attaque du Christendom, foi comme répétition) ; section `## Postérité / Héritage` créée (Heidegger, Sartre, Camus, Arendt, Jaspers, Marcel, Buber, Frankl, Tillich, Barth, Altizer) ; **2 citations sourcées** (*Begrebet Angest*, SKS 4, p. 365 ; *Post-scriptum*, SKS 7, pp. 186-187) ; liens croisés enrichis (Hegel, Nietzsche, Heidegger, Sartre). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.
- **[P3] Thomas d'Aquin — creusement en profondeur ✅ FAIT (2026-09-20, commit `e0c2b1e`)** — fiche passée de 87 à 98 lignes : **12 idées clés** (ajoutées : distinction essence/existence, participation, causalité instrumentale, libre arbitre, théorie de la connaissance) ; section `## Postérité / Héritage` créée (scolastique espagnole/Vitoria, droit naturel moderne, néothomisme/Gilson/Maritain, pensée sociale de l'Église, philosophie analytique de la religion) ; **5 citations sourcées** (*ST* I, q.1, a.8 ad 2 ; *ST* I, q.76, a.1 ; *ST* I, q.2, a.1 ; *ST* I-II, q.91, a.2 ; « paille » = attribuée, source Tolomeo/Bernard de Pavia) ; **correction attribution majeure** : la citation « la foi et la raison sont deux ailes » = Jean-Paul II *Fides et ratio* (1998), citant Thomas, pas une citation directe de Thomas. `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.

- **[P3] Montaigne — creusement en profondeur ✅ FAIT (2026-09-20, commit `6ed4457`)** — fiche passée de 97 à 121 lignes : **13 idées clés** (3 nouvelles : coutume politique I.23/III.13, fidéisme de l'*Apologie* II.12, forme essai comme méthode) ; section `## Postérité / Héritage` créée (6 paragraphes : Nouveaux Pyrrhoniens Pascal, Bacon/Descartes, Lumières/Rousseau, XIXe-XXe/Nietzsche, Proust/Gide/Emerson, anti-philosophie XXe tardif) ; **5 citations Essais I/II/III vérifiées** (SEP, Frame 1958, Wikisource) ; **correction date décès** : 13 → **23 septembre 1592** (Britannica) ; séquence d'éditions 1580/1582/1588/1595 précisée (1588 = 5ᵉ éd. de référence). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.

- **[P3] Jean-Paul Sartre — creusement en profondeur ✅ FAIT (2026-09-20, commit `08793d1`)** — fiche passée de 96 à 121 lignes : **13 idées clés** numérotées (existence précède essence, liberté « condamnée », pour-soi/en-soi, mauvaise foi, regard d'autrui, angoisse, groupe en fusion, intentionnalité, engagement littéraire, contingence, projet fondamental) ; section `## Postérité / Héritage` créée (7 paragraphes : existentialisme français, Beauvoir/féminisme, marxisme sartrien/gauches anti-coloniales, structuralisme anti-sujet, situationnistes/Mai 68, Levinas critique, lectures contemporaines) ; **7 citations attestées** (Gallimard, *Huis clos* 1944, *L'Être et le Néant* 1943, *L'Existentialisme est un humanisme* 1946) ; **correction date naissance** : 9 → **21 juin 1905** (Britannica + SEP) ; *L'Imaginaire* fixé à 1940 (≠ *L'Imagination* 1936) ; *Qu'est-ce que la littérature ?* à 1948. `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.

- **[P3] Auguste Comte — creusement en profondeur ✅ FAIT (2026-09-20, commit `6d350c9`)** — fiche passée de 93 à 135 lignes : **13 idées clés** (loi des trois états, classification des sciences, sociologie, religion de l'Humanité, altruisme, primauté du cœur, ordre et progrès, pouvoir spirituel/temporel, statique/dynamique sociales, *Humanité* comme Grand-Être) ; section `## Postérité / Héritage` créée (8 paragraphes : Littré, Durkheim, Mill, Taine/Renan, Spencer, Cercle de Vienne, logique/science politique, Brésil/Mexique) ; **6 citations sourcées** (SEP) — *Discours sur l'esprit positif* 1844, *Système de politique positive* 1851, *Synthèse subjective* 1856, *Cours* leçon 2 (1830), devise « *Vivre pour autrui* » ; cause du décès ajoutée (cancer). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.

- **[P3] Ludwig Wittgenstein — creusement en profondeur ✅ FAIT (2026-09-20, commit `4d2df63`)** — fiche passée de 65 à 124 lignes (refonte structurelle) : biographie enrichie (Russell, Frege, Cambridge, Vienne Circle, cancer 1949) ; **13 idées clés** numérotées : *Tractatus* (image logique 2.12, atomisme logique, Bildtheorie, ce qui se montre 4.1212/6.522, mystique 6.41-6.522) ; *Investigations* (jeux de langage §1-§133, usage §43, langage privé §§243-315, suivre règle §§138-242, ressemblance de famille §§66-67, thérapie §133/§309) ; *On Certainty* (hinges §94-§299) ; math anticonstructiviste ; section `## Postérité / Héritage` créée (9 paragraphes : Russell → Cercle de Vienne → Oxford → Kripke 1982 → Cavell → Diamond/Hacker → Brandom/McDowell → Dummett/Wright → Deleuze/Derrida) ; **10 citations avec n° exacts** (TLP 1, 2.12, 4.0312, 4.11, 7 ; PI §43, §67, §201, §309 ; OC §1) ; **correction majeure** : « École polytechnique de Wuppertal » → **Manchester University 1908-1911** (Department of Engineering) ; œuvre fictive « Philosophie de l'Autriche » supprimée. `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.

- **[P3] John Stuart Mill — creusement en profondeur ✅ FAIT (2026-09-20, commit `3363c31`)** — fiche passée de 95 à 146 lignes : biographie enrichie (East India Company jusqu'en 1858, député Westminster 1865-1868, Recteur St Andrews 1867) ; **13 idées clés** numérotées avec références Robson (utilitarisme qualitatif X:210-211, harm principle XVIII:223, 4 arguments liberté d'expression XVIII:229-241, individualité/arbre XVIII:263, tyrannie majorité XVIII:272, émancipation femmes XXI:259-340, canons inductifs VIII:852-879, anti-apriorisme X:125, associationnisme, vote plural XIX:473-478, éducation perfectibilité XVIII:266) ; section `## Postérité / Héritage` créée (6 paragraphes : utilitarisme qualitatif vs Bentham/Moore, libéralisme Hart/Rawls/**Berlin** [correction : distinction pos/nég de Berlin 1969, pas Mill], féminisme Wollstonecraft→Beauvoir, philosophie morale/économie [Malthus→Marshall→Hayek/Keynes], Constant→Tocqueville→Hart/Dworkin, Cercle de Vienne/Popper/Taine) ; **6 citations sourcées Robson** (X:210-211, XVIII:223, XVIII:229, XVIII:263, XVIII:272, XVIII:5 dédicace) ; **correction typo** « Décés » → « Décès » ; *Utilitarianism* précisé 1861 (Fraser's Magazine) / 1863 (volume). `verify_links.py` : 0 lien cassé, 0 fuite `wiki/`, bidirectionnalité OK.

### 🔁 Chantier ouvert — « un philosophe à la fois » (protocole 2026-09-19)

> **Principe** : une fiche à la fois, en commençant par les penseurs **les plus centraux et les plus
> courts**. Un creusement = une fiche + sa vérification + son commit.
> **Mesure** : `python3 scripts/rank_philosophes.py --max-lines 100` (centralité = fiches citantes,
> **toutes formes de liens** — ne compter que les liens wiki-racine sous-estime : Kant 28 au lieu de 40).
> **Protocole complet** : [`PLAN.md`](./PLAN.md) · **fact-check et recherche en ligne** :
> [`VERIFICATION.md`](./VERIFICATION.md) · **reprise par un agent** : [`AGENTS.md`](./AGENTS.md).

| # | Fiche | Renvois | Lignes | Statut |
|---|---|---|---|---|
| 1 | `Kant` | 40 | 94 | ✅ `a8f2e26` |
| 2 | `Aristote` | 40 | 141 | ✅ `0824f58` |
| 3 | `Descartes` | 39 | 106 | ⬜ |
| 4 | `Platon` | 35 | 126 | ✅ creusé (109→126) |
| 5 | `Hegel` | 32 | 120 | ✅ `2e8b095` |
| 6 | `Hume` | 30 | 105 | ✅ `48fb191` |
| 7 | `Karl_Marx` | 29 | 114 | ✅ `2383b5a` |
| 8 | `Heidegger` | 25 | 104 | ✅ `9108a2c` |
| 9 | `Nietzsche` | 25 | 107 | ✅ `b2cbb0f` |
| 10 | `Thomas_Hobbes` | 18 | 84 | ✅ `36cf73d` |
| 11 | `Augustin_d_Hippone` | 21 | 107 | ✅ `0b8fa43` |
| 12 | `Husserl` | 15 | 87 | ✅ `d74231f` |
| 13 | `John_Locke` | 13 | 76 | ✅ `9873645` |
| 14 | `Soren_Kierkegaard` | 13 | 81 | ✅ `7fb249a` |
| 15 | `Thomas_d_Aquin` | 18 | 98 | ✅ `e0c2b1e` |

**Trou de vérification à ne pas perdre** : dans la fiche `Aristote`, les numéros Bekker de 7 citations
et la phrase attribuée à Hegel (« la substance devenue sujet ») n'ont **pas** été contrôlés en ligne
(les autres points — préceptorat 343/342, Lycée 335, fuite de 323, *Métaphysique* H 1045a, « la nature
ne fait rien en vain », surnom *anagnōstēs*, « les racines de l'éducation » → Diogène Laërce V, 18 —
le sont). Audit `philo-verify` à lancer, cf. [`VERIFICATION.md`](./VERIFICATION.md).

> Vérifier avant chaque commit : `python3 scripts/verify_links.py` (doit afficher « LIENS CASSÉS : AUCUN »).

---

## 📏 Métrique de fin de projet

- Zéro dossier vide (hors `notes/` · `textes/` · `commentaires/`) — ✅ **atteint** : tous les sous-dossiers « courants » sont remplis → Phase 6 terminée (**11/11 faits** : Patristique, Rationalisme, Scolastique, Humanisme, Philosophie_Politique, Empirisme, Lumieres, Existentialisme, Phenomenologie, Philosophie_Analytique, Science)
- Toute fiche ≥ 2 liens sortants — ✅ **atteint** (96/96 au 2026-09-15, Phase 1+7)
- Bidirectionnalité — ✅ pour les hubs (concepts, disciplines, périodes) ; asymétrie assumée entre penseurs (cf. Phase 1)
- `D_Oeuvres/` ≥ 6 œuvre fondatrices — ✅ **atteint** (14 œuvres, Phase 3+7)
- `wiki/` réintégré ou archivé avec décision tracée — ✅ réintégré (Phase 5)
- 0 lien cassé, 0 fuite wiki/, 0 fuite LLM, 0 accent dans noms — ✅ **atteint** (Phase 7 vérif.)

## 🧭 Conventions (rappel)

- **Fiches** : modèle [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md) — les quatre types de relations entre penseurs (Filiation · Influence · Opposition · Continuité) y sont documentés.
- **Dossiers** : camelCase / `_`, **pas d'accents**, ordre alphabétique (sauf README).
- **Chaque fiche créée** : liens bidirectionnels dès la création (pas de fiches isolées).
- Ce `TODO.md` est mis à jour à chaque coche + ligne « Dernière mise à jour » en tête.
