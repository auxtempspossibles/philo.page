# TODO — Projet Philo

> **Source de vérité** du projet (registre d'avancement). **Pour reprendre le travail : [NOW.md](./NOW.md)**
> — l'état mesuré du jour, puis [PLAN.md](./PLAN.md) pour la file. Les anciennes sections du plan
> sont archivées **une par fichier** dans [`PLAN/`](./PLAN/README.md) (à lire sur demande nominative).
> Structure de référence : [README](./README) · Modèle de fiche : [C_Philosophes/_TEMPLATE](./C_Philosophes/_TEMPLATE).
>
>
> **Dernière mise à jour : 2026-12-01 (6ᵉ temps)** — **Cure de ce fichier : 112 582 → 35 546 o.**
> Il empilait **35 blocs** « Dernière mise à jour » depuis le 2026-10-18 : **75 418 o** d'historique en tête d'un registre. Les blocs sont **archivés intacts** dans [`notes/TODO_historique_2026-12-01.md`](./notes/TODO_historique_2026-12-01.md) (630 lignes, vérifiées identiques à l'original ligne à ligne). `TODO.md` n'est pas injecté dans le contexte, donc ce n'était **pas bloquant** — mais toute recherche y coûtait la lecture de 646 lignes avant d'atteindre l'objectif du projet. Même cure que `AGENTS.md` le 2026-11-24 et `PLAN.md` le même jour.
>
> **Dernière mise à jour : 2026-12-01 (5ᵉ temps)** — **Série S1 close : 12/12. Fiche d'œuvre Parménide.**
> `D_Oeuvres/Parmenide/Parmenide.md` (**80 l.**, commit **`3414ca4`**) — fragments **DK 28 B 1-19**, **5 citations collationnées** sur la traduction **Paul Tannery** (*Pour l'histoire de la science hellène*, Paris, Félix Alcan, 1887, p. 243-246), versionnée dans `.collation/parmenide_tannery_1887.txt`.
> **Le motif « sources secondaires assumées » est tombé, une deuxième fois.** La file le portait depuis octobre pour Parménide ; le primaire est librement collationnable sur Wikisource fr, avec ses ancres `pagenum`. Comme pour Schelling en 1800 : **un avis de faisabilité est une hypothèque, pas un fait**.
> **Tannery n'est pas Diels-Kranz** : la fiche le dit deux fois. Tannery ne donne ni texte critique ni numérotation ; les « fr. » sont éditoriaux. Un passage chevauchant les pages 244-245 a été écarté plutôt que cité de travers.
> **Trois corrections dans `C_Philosophes/Parmenide.md`** : `E_Concepts/Etre` n'est plus « à créer » (il existe, comme `Neant`) ; le lien vers l'œuvre est posé ; une ligne distingue les traductions citées (Simplicius, Sextus, Clément, Plotin) de celles du texte Tannery.
> **Liens de retour** dans Héraclite, Platon, Aristote, Empédocle (exigés par la porte 2) ; `01_Antiquite/periode.md` porte le lien d'œuvre ; `INDEX.md` régénéré.
> **Mesures** : `quality_gate.py` → **PORTE OUVERTE (8/8)** ; `verify_links` **429 fichiers / 7 875 liens / 0 cassé / 0 fuite / bidirectionnalité OK** ; profondeur 0 ; citations 0/0 ; artefacts 0 ; `INDEX.md` **708 l.** ; collation **15/15** ; couverture **99/170 (58 %)**, strict **86/170 (50 %)** — Parménide passe de « mention » à « auteur déclaré ».
> **Le worker a refusé d'écrire une erreur du spec** : « Dioclès » comme témoin du poème (c'est un biographe stoïcien, pas un témoin de Parménide). Bonne façon de traiter un spec.

> **Historique complet** : les 35 blocs « Dernière mise à jour » du 2026-10-18 au
> 2026-11-25 sont archivés dans [`notes/TODO_historique_2026-12-01.md`](./notes/TODO_historique_2026-12-01.md)
> (texte inchangé, extrait le 2026-12-01). Le récit des sessions est dans
> [`JOURNAL.md`](./JOURNAL.md), en tête.

---
## 🎯 Objectif du projet

Constituer une base de connaissances philosophique structurée et **liée entre elle**,
organisée selon l'arborescence du [README](./README) : chronologie (`01`→`07`),
traditions non-occidentales, disciplines, par penseur, par œuvre, par concept.

Chaque fiche suit le modèle [C_Philosophes/_TEMPLATE](./C_Philosophes/_TEMPLATE) et respecte
les conventions de nommage (pas d'accents dans les noms de dossiers, ordre alphabétique).

---

## 📍 État des lieux (2026-11-05, remesuré sur disque)

> Compteurs **remesurés** le 05-11 (`ls`, `coverage_report.py`). La version précédente datait
> du 10-09 : elle était périmée sur six lignes.

| Zone | Statut réel |
| --- | --- |
| `C_Philosophes/` (par penseur) | ✅ **137 fiches** remplies, qualité homogène — de Thalès à Latour (+ Bodin, Bacon, Pomponazzi, Ramus, Budé, Bruni, Valla, Kuhn, Morton, Bostrom, Hardt & Negri, Butler, Xenophon, Abelard, Antisthene) ; **160 penseurs** au total avec les traditions et les auteurs contemporains — couverture œuvre ↔ penseur **83/160 (51 %)** |
| `01_Antiquite` | ✅ `periode.md` top-level (synthèse 4 sous-périodes) + **3 sous-dossiers** (`Socrate_Platon_Aristote/`, `Ecoles_hellenistiques/`, `Neoplatonisme/`) — `Pre_socratiques/` n'existe plus : les 4 pré-socratiques ont été rapatriés dans `C_Philosophes/` (`1430e50`) |
| `02_Moyen_Age` | ✅ `periode.md` + 2 courant fiches (`Patristique/`, `Scolastique/`) |
| `03_Renaissance` | ✅ `periode.md` + 3 courant fiches (`Humanisme/`, `Philosophie_Politique/`, `Science/`) |
| `04_Modernite` | ✅ `periode.md` + 3 courant fiches (`Rationalisme/`, `Empirisme/`, `Lumieres/`) |
| `05_XIXe_Siecle` | ✅ `periode.md` + **5 courant fiches** (`Idealisme/`, `Positivisme/`, `Marxisme/`, `Existentialisme/`, `Spiritualisme/`) |
| `06_Xxe_Siecle` | ✅ `periode.md` + **9 sous-dossiers** : courants (`Existentialisme/`, `Phenomenologie/`, `Philosophie_Analytique/`, `Philosophie_du_Langage/`, `Cybernetique/`, `Symbolisme/`) + penseurs (`Deleuze/`, `Derrida/`, `Lacan/`) ; `plan.md` et `Axe2_Intro.md` archivés dans `notes/` |
| `07_Contemporain` | ✅ `periode.md` + **4 courant fiches** (`IA_Transhumanisme/`, `Postmodernisme/`, `Ecologie_Politique/`, `Genre_et_Critique/`) + 6 penseurs (Lyotard, Bauman, Hardt & Negri, Butler, Latour, Morton, Bostrom) dans `C_Philosophes/` |
| `A_Grege_Traditions/` | ✅ **8 traditions, 24 fiches** (16 fiches de penseur) : Chinoise (4), Indienne (4), Moyen_Orientale (4), Hébraïque (3), japonaise (3), Africaine (2), Islamique (2), Précolombienne (2) |
| `B_Disciplines/` (11 dossiers) | ✅ **11/11 remplies** : 2 historiques + 9 fiches-matières ; **section Bioéthique ajoutée à `Ethique/`** (Stiegler, Bostrom, Butler, Latour, Morton) — 2026-09-30 |
| `D_Oeuvres/` (par livre) | ✅ **85 œuvres** — 14 fondatrices (Phase 3+7), 5 de la série S1 d'octobre (Montesquieu, Camus, Plotin, Bacon, Ockham), puis *Apophthegmes de Diogène* (02-11) ; **série S1 : 5/12** au 05-11 (*Nouveau Christianisme*, *Les Origines de la France contemporaine*) |
| `E_Concepts/` | ✅ **102 concepts** (51 à l'état du 10-09) ; couverture concept ↔ œuvre **100 %** |
| `F_Auteurs_Contemporains/` | ✅ **7 fiches** : Stiegler (fiche pilote, 113 l.), Haraway, Césaire, Mbembe, Said, Nussbaum, Sloterdijk |

### Points de vigilance

- **Git** : ✅ Phase 0 (sécurisation) déjà commitée (`7bceeb9`) — les fiches XXIe et `07_Contemporain/periode.md` sont protégées. Penser à committer chaque phase terminée.
- **`wiki/`** (format Karpathy-wiki) : ✅ ingests Socrate, Fichte, **Anselme, Aristote** — les 2 derniers committés le 2026-09-10 (`adc1036`) **après nettoyage des fuites LLM** (3 fiches réparées, contenu dupliqué dédoublé, liens nus normalisés en chemins complets sur 29 fiches, résumés d'index régénérés, tags `person` ajoutés). 15 entités, 25 concepts, 4 sources ; index et log cohérents. Toujours **hors-arborescence** ; Phase 5 **terminée** : décision = **convertir**, 4 familles committées (`cc933cf`, `1ef2806`, `c6f672d`, `680dac5`) — cf. [wiki/liaison_plan](./wiki/liaison_plan).
- **Profondeur hétérogène** : ✅ **soldée** — `depth_metrics.py` → **0 fiche sous seuil** (cibles : 80 lignes pour un penseur cité ≥ 8 fois, 70 pour une œuvre citée ≥ 3 fois, 45 pour un concept cité ≥ 8 fois). ⚠️ chaque nouveau lien entrant peut faire basculer une fiche sous la cible : la compléter dans le même lot (cf. `Isaac_Newton` le 31-10, `Determinisme` le 05-11).

---

## 🔜 Priorités (ordre d'exécution)

### ✅ Série S1 — CLOSE : les œuvres des penseurs qui n'en ont pas (12/12)

- **12 fiches d'œuvre en six semaines** : `Principes_connaissance_humaine_Berkeley` (31-10),
  `Discorsi_Galilee` (31-10), `Apophthegmes_Diogene` (02-11), `Nouveau_Christianisme` (05-11),
  `Les_Origines_de_la_France_contemporaine` (05-11), `First_Principles_Spencer` (05-11),
  `Pragmatism_James` (13-11), `Essence_du_christianisme_Feuerbach` (15-11),
  `Giordano_Bruno` (16-11), `Jean_Bodin` (24-11),
  `System_des_transzendentalen_Idealismus_Schelling` (25-11), `Parmenide` (01-12).
- **Deux fois, le motif « secondaires assumées » est tombé** (Schelling en 1800, Parménide en 1887) :
  le primaire était collationnable. La leçon est consignée dans `VERIFICATION.md` et dans la file.
- **Couverture** : de 48 % à **99/170 (58 %)** au maillage, **86/170 (50 %)** au sens strict.
- **Suite** : creusements (`Malebranche`, `Xenophon`), arbitrage de nomenclature des œuvres,
  affichage du compteur strict dans la porte. Voir `NOW.md` § « File immédiate ».

> ### ✅ K1 (clos) (backlog §5) : Philo de la technique / IA
>
> **Lot 1 de K1 — les 5 fiches nouvelles/déplacées à ≥ 85 lignes — est FAIT
> (2026-10-05)** : [[C_Philosophes/Simondon|Simondon]] 96 l. (`7aaa15b`, `f7df920`),
> [[C_Philosophes/Thales|Thalès]] 93 l. (`f7df920`), [[C_Philosophes/Heraclite|Héraclite]] 85 l. (`b6e34c0`),
> [[C_Philosophes/Parmenide|Parménide]] 85 l. (`180c078`), [[C_Philosophes/Empedocle|Empédocle]] 85 l. (`20852d6`).
> Les 4 pré-socratiques avaient été rapatriés dans `C_Philosophes/` en `1430e50`.
> `verify_links.py` : 0 lien cassé, 0 fuite ; contrôle bidirectionnel : 1 seule
> manquance, l'asymétrie intentionnelle Shankara → Plotin.
>
> **✅ K2 FAIT (2026-10-08, `dbbe3e0`)** — les 9 concepts des 3 courants neufs de `07` sont fichés
> (`Différend`, `Modernite_liquide`, `Communs`, `Post-verite`, `Hyperobjet`, `Anthropocene`,
> `Performativite`, `Intersectionnalite`, `Heteronormativite`), chacun avec ses retours hubs.
> **Complément (2026-10-08)** : les 6 retours **concept→penseur** manquants ont été posés
> (Morton · Hardt & Negri · Lyotard ×2 · Bauman · Baudrillard) — le tour complet de
> bidirectionnalité ne remonte plus que l'asymétrie voulue `Shankara→Plotin`.
> **✅ K4 FAIT (2026-10-08)** — profondeur du XXe siècle :
> - **courant neuf** `06_Xxe_Siecle/Philosophie_du_Langage/` : le tournant linguistique, ses deux versants
>   (analytique et structuraliste), les figures fichées (Russell, Wittgenstein, Lacan, Derrida, Deleuze),
>   l'héritage ; retour de courant posé dans Russell, Wittgenstein, Deleuze, Derrida et Lacan.
> - `06_Xxe_Siecle/periode.md` : §III complété (« Le tournant linguistique et son versant français »),
>   checklist « À compléter » soldée (4 liens posés ; `E_Concepts/Pouvoir` = **dette**, non fiché).
> - **notes de dossier approfondies** : Lacan 23→57 l., Derrida 22→51 l., Deleuze 20→45 l.
>   (œuvres, concepts, débats et postérité ajoutés ; `## Hubs` + concepts associés posés).
> - `07_Contemporain/Postmodernisme` : lien vers le nouveau courant (réciprocité inter-courants).
> **✅ PROFONDEUR TERMINÉE (2026-10-08) — 42/42 fiches ≥ 85 lignes, plus aucune fiche courte** :
> batch 1 — Jameson 45→85, Vattimo 46→85, Rorty 46→85, Baudrillard 52→88 ;
> batch 2 — Épicure 49→88, Diogène 50→86, Pyrrhon 50→85, Saint-Simon 49→85, Fourier 50→86, Bodin 50→87 ;
> batch 3 — Hobbes 50→90, Locke 52→89, Berkeley 49→90, Rawls 49→87, Renouvier 52→91, Green 52→89, Soloviev 52→85 ;
> batch 4 — Peirce 51→85, Renan 51→86, Kierkegaard 51→88, Merleau-Ponty 52→89 ;
> batch 5 — Russell 52→93, Habermas 53→97, Spencer 53→86, Husserl 53→90, Kuhn 53→86 ;
> batch 6 — Bakounine 53→86, William James 53→87, Arendt 55→89, Wittgenstein 55→90, Foucault 56→98 ;
> batch 7 — Antisthène 78→85, Ramée 78→85, Bacon 80→87, Helvétius 80→87, Machiavel 80→87, Bruni 81→88 ;
> batch 8 — Aristote 82→90, Fichte 83→90, Diderot 83→90, Anselme 84→90, Bruno 84→91.
> **Rectifications factuelles au passage** : dates et lieux de Habermas, Russell, Bakounine ;
> œuvres inventées (Rawls, Arendt, Wittgenstein, Kuhn, Bruni, Machiavel) ; doublons et coquilles
> (Husserl, Ramée) ; citations fautives (Kuhn, Machiavel, Fichte).
> **✅ K3 FAIT (2026-10-08, 2 commits)** — `F_Auteurs_Contemporains/` : **Haraway** 85 l., **Césaire** 87 l.,
> **Mbembe** 85 l., **Said** 86 l., **Nussbaum** 88 l., **Sloterdijk** 85 l. créés ; **Stiegler** 77→113 l.
> **Retours posés dans le même lot** : Morton, Latour, Butler (×2), Foucault (×3), Sartre, Marx, Hegel (×2),
> Beauvoir (×2), Arendt (×2), Vico, Aristote, Rawls, Mill, Green, Nietzsche, Heidegger, Diogène, Habermas.
> **Dette signalée** : `A_Grege_Traditions/Moyen_Orientale/` n'a pas de `periode.md` (contrairement à `Africaine/`).
> **Prochain lot : dettes Bergson/Wiener** — ✅ **FAIT (2026-10-08, 1 commit)** :
> fiche de courant [[05_XIXe_Siecle/Spiritualisme/Spiritualisme|Spiritualisme français]] (78 l.),
> fiche de courant [[06_Xxe_Siecle/Cybernetique/Cybernetique|Cybernetique]] (74 l.),
> concepts [[E_Concepts/Duree/Duree|Durée]] (42 l.), [[E_Concepts/Elan_vital/Elan_vital|Élan vital]] (49 l.),
> [[E_Concepts/Intuition/Intuition|Intuition]] (43 l.), œuvres
> [[D_Oeuvres/Matiere_et_memoire_Bergson/Matiere_et_memoire_Bergson|Matière et mémoire]] et
> [[D_Oeuvres/Cybernetics_Wiener/Cybernetics_Wiener|Cybernetics]]. Retours posés dans Bergson, Wiener,
> Renouvier, Simondon, Merleau-Ponty, Heidegger, Spinoza, Kant, Bostrom, Platon.
> ~~**Reste en backlog (non demandé par la campagne)** : concepts `Pouvoir` et `Nature`, **Huelseley** (orthographe à confirmer),
> fiche de tradition `A_Grege_Traditions/Moyen_Orientale/periode.md`, fiches penseurs du spiritualisme (Maine de Biran, Ravaisson, Boutroux).~~
> ✅ **TOUT FAIT (2026-10-12, 4 commits)** : `Pouvoir` + `Nature` (`2589a92`) · `Moyen_Orientale/periode.md` + dette Said (`3b0b16f`) · **Julian + Aldous Huxley** (Huelseley confirmé, `a0679eb`) · **Maine de Biran, Ravaisson, Lachelier, Boutroux** (`5cd1d55`). **Backlog restant : K6 (`D_Oeuvres`) et K5 (traditions).**
> **Pas de batch de subagents sans accord explicite.**
> **Ensuite : K3** (`F_Auteurs_Contemporains/` : Haraway, Césaire, Mbembe, Said, Nussbaum, Sloterdijk)
> et les **dettes Bergson/Wiener**. **Pas de batch de subagents sans accord explicite.**
>
> ### ✅ Phase 6 (backlog clos) : fiches de courant des sous-dossiers vides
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
- [x] **Relations typées** (`c8b151a` pilote 10 fiches, `a45cf1c` + `f342281` généralisation) : **648 lignes** typées sur **83/83 fiches** — Continuité 260 · Influence 167 · Opposition 123 · Filiation 98. Taxonomie et format documentés dans [C_Philosophes/_TEMPLATE](./C_Philosophes/_TEMPLATE).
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

**Le moule est prêt : [D_Oeuvres/_TEMPLATE](./D_Oeuvres/_TEMPLATE)**, et un exemple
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

- [x] Décision tracée : conversion (option a) — cf. [wiki/liaison_plan](./wiki/liaison_plan)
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
- **[P3] Profondeur hétérogène** ✅ **FAIT** (`8d75dd4` + batch 3) — 10 fiches enrichies (Anselme 57→85, Antisthene 54→86, Camus 54→95, Rousseau 54→123, Morton 54→84, Butler 55→96, Bostrom 55→94, Thomas_Aquin 55→88, Latour 56→102, Valla 56→83) ; liens cassés nettoyés, `verify_links.py` → 0. Les ~29 fiches restantes (54-79 l.) ont été traitées au batch 3 ; `depth_metrics.py` → **0 sous seuil** au 05-11.
- **[P3] Batch 3** ✅ **FAIT** — 29 fiches enrichies avec sections `## Hubs` + `## Concepts associés` (format Kant.md) ; liens cassés corrigés (Kropotkine, Savonarole, Philologie, Rhétorique, Economie_Politique, Epistémologie accent, Plotin ../../) ; `verify_links.py` → 0 lien cassé. Toutes les fiches ≥ 85 lignes.

#### Priorités ouvertes (détaillées et chiffrées dans [PLAN](./PLAN) §2 et §5)

- **[N]** Session « Angoisse existentielle » ✅ FAIT (2026-10-19) — concept `Angoisse_existentielle` créé et séparé de `Angoissee` ; les trois fiches stoïciennes et leurs quatre œuvres comblent une dette ancienne. Voir [PLAN](./PLAN) §12.

- ~~**[P0] Commiter les 7 fichiers du 30/09**~~ ✅ FAIT (`6242b6a` + `.gitignore` `295c1ee`) — `PLAN.md` §1.
- ~~**[P1] Refermer le maillage des 3 courants neufs**~~ ✅ FAIT (`31791cb` B1.a + `f3fa1db` B1.b) — Lyotard/Bauman ≥ 85 lignes avec `## Hubs` ; 6 retours discipline→penseur posés.
- ~~**[P2] Décider l'unification du style de liens**~~ ✅ FAIT (`69ccadd`) — **option (a) : tout en style racine**. 340 wikilinks `[[../..]]` + 153 liens markdown `.md` convertis dans 89 fichiers via `scripts/unify_links_root.py` (conversion sémantique, alias préservés). `PLAN.md` §3 clos.
- **[P3] Arbitrage stratégie** ✅ TRANCHÉ (`2026-10-05`) — **corpus d'abord**. La roadmap est fusionnée dans `main` (`strategie/`, `737aaf5`), consultable mais non adoptée ; worktree supprimé.
- **K5 TERMINÉ** (`2026-10-13`) : 8 traditions non-occidentales complètes + 4 fiches penseurs.
- **K6 TERMINÉ** (`2026-10-13`) : 26 œuvres dont 3 enrichies (Beauvoir, Sartre, Marx).
- **E_Concepts/ enrichi** (+7 concepts : Travail, Temps, Conscience, Inconscient, Mémoire, Mort, Refoulement, Idée, Matière, Libre arbitre, Espace, Savoir, Vérité) + 5 fiches penseurs support (Jung, Lacan, Proust, Kierkegaard, Stiegler, Laplace, Arendt).
- ~~**Prochain lot : Lot 4** — Concepts : Beauté/Esthétique, Néant, Substance.~~ ✅ **FAIT** — les trois concepts existent (`Beaute_Esthetique`, `Neant`, `Substance_ousia`) ; le lot ouvert est désormais la **série S1** (voir « ▶ En cours » plus haut).
- ~~**[P4] 12 manquances préexistantes**~~ ✅ FAIT (`8a75c73`) — retours posés (Kant ×7 dont Critique_Jugement en `**Œuvre**` + Figures fichtéennes en Liens/concepts ; Schopenhauer ×2 ; Beauvoir → courant 06 ; Thomas → E_Concepts/Scolastique) ; `06_Xxe_Siecle/{plan,Axe2_Intro}.md` archivés dans `notes/`. `Shankara→Plotin` = asymétrie **voulue**, laissée telle quelle.

> Vérifier avant chaque commit : `python3 scripts/verify_links.py` (doit afficher « LIENS CASSÉS : AUCUN »).
> Vérifier après chaque création de fiche : `python3 scripts/verify_links.py --bidirectional <dossier>`.

---

## 📏 Métrique de fin de projet

- Zéro dossier vide (hors `notes/` · `textes/` · `commentaires/`) — ✅ **atteint** : tous les sous-dossiers « courants » sont remplis → Phase 6 terminée (**11/11 faits** : Patristique, Rationalisme, Scolastique, Humanisme, Philosophie_Politique, Empirisme, Lumieres, Existentialisme, Phenomenologie, Philosophie_Analytique, Science)
- Toute fiche ≥ 2 liens sortants — ✅ **atteint** (137 fiches `C_Philosophes/` ; contrôle refait au 05-11)
- Bidirectionnalité — ✅ pour les hubs (concepts, disciplines, périodes, œuvres) : **0 manquante** mesurée le 05-11 (`verify_links.py --bidirectional`) ; asymétrie assumée entre penseurs (cf. Phase 1) et entre fiches de tradition (`Shankara → Plotin`, documentée dans la fiche)
- `D_Oeuvres/` ≥ 6 œuvre fondatrices — ✅ **atteint et dépassé** : **85 œuvres** au 05-11 (Phase 3+7, puis séries S1)
- `wiki/` réintégré ou archivé avec décision tracée — ✅ réintégré (Phase 5)
- 0 lien cassé, 0 fuite wiki/, 0 fuite LLM, 0 accent dans noms — ✅ **atteint** (mesure du 05-11 : 407 fichiers, 7 216 liens, 0 cassé, 0 fuite `wiki/`)

## 🧭 Conventions (rappel)

- **Fiches** : modèle [C_Philosophes/_TEMPLATE](./C_Philosophes/_TEMPLATE) — les quatre types de relations entre penseurs (Filiation · Influence · Opposition · Continuité) y sont documentés.
- **Dossiers** : camelCase / `_`, **pas d'accents**, ordre alphabétique (sauf README).
- **Chaque fiche créée** : liens bidirectionnels dès la création (pas de fiches isolées).
- Ce `TODO.md` est mis à jour à chaque coche + ligne « Dernière mise à jour » en tête.

## 🔀 Fusion de la lignée de septembre (2026-10-27)

Ce dépôt local n'avait **jamais** été relié au distant `soloofboom/Philo` (aucun remote). Les deux
lignées, issues du même fork du **2026-09-16** (`a228682`), avaient divergé :
**82 commits locaux** (creusements et fact-checks du 19 au 28 septembre) contre **142 commits
distants** (séries Profondeur, R1–R7, œuvres, concepts, index, outillage). Fusion effectuée le
2026-10-27 sur `main` :

- **60 fiches en conflit** résolues par une règle unique : version **locale** conservée si elle
  portait un `Fact-check` ou si elle était la plus développée (**34 fiches**) ; version **distante**
  sinon (**22 fiches**). Les versions écartées restent dans l'historique git ; l'état local du
  28 septembre est conservé sur la branche `sauvegarde/main-local-20260928`.
- **Docs, hubs, œuvres, concepts, index** : version distante conservée (état octobre).
- Trois liens cassés par le mélange des nommages ont été corrigés (`Pierre_de_la_Ramee`,
  `Guillaume_Bude`).
- **Mesures après fusion** : 397 fichiers, **6 887 liens**, **0 cassé**, **0 fuite `wiki/`**.

### Nettoyage consécutif (2026-10-27, même session)

Les dettes constatées après la fusion ont été **soldées** :

| Dette | Avant | Après | Commit |
|---|---|---|---|
| Retours bidirectionnels manquants | 148 | **0** | `6932b84` (36 fiches, +148 liens) |
| Artefacts non latins / jointures | 33 | **0** | `cc51377` (28 fragments réparés) |
| Concepts sous le seuil de profondeur | 3 | **0** | `c4ae50d` (Épochè 53 l., Idéalisme subjectif 53 l., Tathandlung 51 l.) |
| Avertissements de citation | 50 | **0** | `ba78bd8` (attribution avant citation reconnue + 3 corrections) |

### Rattrapage de la fusion (2026-10-28)

La fusion du 27-10 conservait **une version par fiche** sans réinjecter les apports de l'autre
lignée : **38 fiches sur 61** avaient perdu au moins une section (les deux lignées n'utilisaient pas
le même gabarit — local : *Citations marquantes*, *Influences*, *Courant*, *Postérité*, *Hubs*,
*Concepts associés* ; distant : *Portée et limites*, *Positions et débats*, *Idées clés —
développement*, *Repères de lecture*).

- **88 sections réinjectées dans 37 fiches** (`5ce4129`), puis replacées dans l'ordre canonique.
- Exclues volontairement : « Idées clés — développement » (doublon) et variantes mal titrées.
- Défauts ramenés par les contenus de septembre, corrigés : 1 lien cassé (`Guillaume_Bude`),
  4 fragments hallucinés (`ты`, `哥哥`, `一对一`), 2 citations non attribuées (Rawls, Russell),
  7 coquilles dans la « Postérité » de Husserl.
- ⚠️ **À relire** : ces sections proviennent des versions de septembre et n'ont pas toutes la
  densité de sourcing des fiches revues — une passe de copy-edit reste utile.

- Les artefacts étaient de vrais défauts de contenu : fragments chinois, russes et anglais
  hallucinés dans les fiches creusées en septembre (« 才会有 », « 稳固 », « философия »,
  « 社会中 », « 科学 », « secretary », « friendship »…), plus « .gen malin » pour « génie malin »
  chez Descartes.
- `citation_check.py` reconnaît désormais l'attribution placée **avant** la citation (style
  dominant du coffre) ; deux autres corrections de fond : citation écartée d'Engels marquée
  « non retrouvée », et URL `hdl.handle.net` passée en HTTPS chez Taine.
- **Reste ouvert** : couverture œuvre ↔ penseur — programme éditorial de long terme, non bloquant.
  **Premier lot livré** (`e16f4ee`, 2026-10-27) : 5 fiches d'œuvres pour les penseurs les plus
  cités qui n'en avaient aucune — *De l'esprit des lois* (Montesquieu), *Le Mythe de Sisyphe*
  (Camus), *Ennéades* (Plotin), *Novum Organum* (Bacon), *Somme de logique* (Ockham) —
  **68/160 → 73/160 (42 % → 45 %)**, 80 fiches d'œuvres. `depth_metrics` et `citation_check`
  sortent **0** ; `verify_links.py` : 402 fichiers, 7 088 liens, 0 cassé, bidirectionnalité OK.
