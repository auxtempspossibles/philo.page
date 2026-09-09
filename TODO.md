# TODO — Projet Philo

> **Source de vérité unique** du projet (registre d'avancement + feuille de route).
> Structure de référence : [`README.md`](./README.md) · Modèle de fiche : [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md).
> Dernière mise à jour : **2026-09-09**

## 🎯 Objectif du projet

Constituer une base de connaissances philosophique structurée et **liée entre elle**,
organisée selon l'arborescence du [`README.md`](./README.md) : chronologie (`01`→`07`),
traditions non-occidentales, disciplines, par penseur, par œuvre, par concept.

Chaque fiche suit le modèle [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md) et respecte
les conventions de nommage (pas d'accents dans les noms de dossiers, ordre alphabétique).

---

## 📍 État des lieux (2026-09-09)

| Zone | Statut réel |
|---|---|
| `C_Philosophes/` (par penseur) | ✅ **83 fiches** remplies, qualité homogène — de Thalès à Latour |
| `01_Antiquite` | ✅ Pré-socratiques (4 fiches) + 3 fiches de période (`Socrate_Platon_Aristote`, `Ecoles_hellenistiques`, `Neoplatonisme`) |
| `02_Moyen_Age` | 🟡 `periode.md` seul. Anselme, Ockham dans `C_Philosophes/` |
| `03_Renaissance` | 🟡 `periode.md` seul. Sous-dossiers courants `Humanisme/`, `Philosophie_Politique/`, `Science/` **CRÉÉS MAIPS VIDES** (10 penseurs déjà dans `C_Philosophes/`) |
| `04_Modernite` | 🟡 `periode.md` seul. Sous-dossiers courants `Rationalisme/`, `Empirisme/`, `Lumieres/` **CRÉÉS MAIPS VIDES** (penseurs déjà dans `C_Philosophes/`) |
| `05_XIXe_Siecle` | ✅ 4 notes de courants (`Idealisme/`, `Positivisme/`, `Marxisme/`, `Existentialisme/`) + `periode.md` |
| `06_Xxe_Siecle` | ✅ Deleuze, Derrida, Lacan + `plan.md` + `Axe2_Intro.md` + `periode.md` ⚠️ (l'ancien plan « Axe 1/2/3 » du TODO est périmé) |
| `07_Contemporain` | 🟡 `periode.md` seul. **5 penseurs créés mais non committés** : Lyotard, Bauman, Hardt & Negri, Butler, Latour |
| `A_Grege_Traditions/Chinoise` | ✅ 2 fiches (Confucius, Laozi) |
| `A_Grege_Traditions/Indienne` | 🟡 1 fiche (Siddhartha_Gautama) |
| `A_Grege_Traditions/Africaine` | ⬔ **Vide** |
| `A_Grege_Traditions/Moyen_Orientale` | ⬔ **Vide** |
| `B_Disciplines/` (9 dossiers) | 🟡 2/9 remplies (`Philosophie_Politique`, `Existentialisme`) ; 7 vides |
| `D_Oeuvres/` (par livre) | ⬔ **Vide** |
| `E_Concepts/` | ✅ 4 concepts (`Histoire`, `Dialectique`, `Alienation`, `Progres` — angle XIXe) |
| `F_Auteurs_Contemporains/` | ⬔ **Vide** |

### Points de vigilance
- **Git** : travail réel non protégé — 5 fiches XXIe + `07_Contemporain/periode.md` + ce `TODO.md` sont **non committés**. Risque d'écrasement.
- **`wiki/`** (format Karpathy-wiki) : contient du contenu philo réel (Socrate, Platon, Kant, Fichte + ~10 concepts) mais est **hors-arborescence et non lié**. À réintégrer ou archiver.
- **Profondeur hétérogène** : certaines fiches ≈ 40 lignes vs d'autres ≈ 200+. Homogénéiser au fil des retouches, pas d'atelier dédié.

---

## 🔜 Priorités (ordre d'exécution)

### Phase 0 — Sécuriser (immédiat)
- [ ] Commit des fiches XXIe non committées : Lyotard, Bauman, Hardt & Negri, Butler, Latour
      + `07_Contemporain/periode.md` + ce `TODO.md`
- Pourquoi en premier : travail réel non protégé.

### Phase 1 — Réseau de liens transversaux (cœur de la valeur)
L'objectif du projet est une base **« liée entre elle »**. 83 fiches existent ; le maillage est
le travail à plus haut rendu, sur du contenu déjà écrit.
- [ ] Parcourir les 83 fiches `C_Philosophes/` ; compléter la section « Liens avec d'autres philosophes »
      avec relations typées : influence / opposition / continuité / filiation
- [ ] Liens vers disciplines `B_Disciplines/` et concepts `E_Concepts/` existants (Histoire, Dialectique, Alienation, Progres, Philosophie_Politique, Existentialisme)
- [ ] Vérifier les liens réciproques avec les fiches de période `periode.md`
- [ ] Fiches période : lien retour vers chaque fiche penseur de la période
- **Règle** : un lien = bidirectionnel. Ajouté dans A → ajouter le retour B → A.
- **Vérification** : aucune fiche sans au moins 2 liens sortants (sauf isolé réel).

### Phase 2 — Disciplines (7 fiches-matières)
Fiches de synthèse dans `B_Disciplines/`, chacune ancrée sur les penseurs déjà fichés (pas de
création de nouveaux penseurs) :
- [ ] `Metaphysique/` — Être, réalité, causalité (Platon → Leibniz → Heidegger)
- [ ] `Epistemologie/` — Connaissance, vérité, croyance (Descartes, Locke, Kant, Popper)
- [ ] `Ethique/` — Morale, bien, vertu (Aristote, Kant, Mill, Nietzsche, Levinas)
- [ ] `Logique/` — Raisonnement, validité (Aristote, Leibniz, Frege/Russell/Wittgenstein)
- [ ] `Esthetique/` — Beauté, art, jugement (Platon, Kant, Hegel, Nietzsche)
- [ ] `Philosophie_de_lEsprit/` — Conscience, mental, corps (Descartes, Brentano, Husserl, Ryle)
- [ ] `Phenomenologie/` — Conscience, perception, intentionnalité (Husserl, Heidegger, Merleau-Ponty, Sartre)
- Format : fiche-matière (définition, questions centrales, courants, penseurs liés → `C_Philosophes/`, concepts liés → `E_Concepts/`).
- Ces fiches sont le **hub** du maillage penseurs↔matières.

### Phase 3 — Œuvres fondatrices (lancer `D_Oeuvres/`)
Un sous-dossier par œuvre ; la fiche œuvre relie auteur (→ `C_Philosophes/`), période (→ `0X_`),
concepts (→ `E_Concepts/`). Nommer sans accents.

Lancement avec 6 œuvres fondatrices :
- [ ] `Republique_Platon/` — justice, cité, allégorie de la caverne
- [ ] `Organon_Aristote/` (Logique) — syllogistique
- [ ] `Meditations_Descartes/` — cogito, doute méthodique
- [ ] `Ethique_Spinoza/` — substance, modes, éthique géométrique
- [ ] `Genealogie_Morale_Nietzsche/` — ressentiment, morale des faibles
- [ ] `Critique_Raison_Pure_Kant/` — conditions de la connaissance

Ensuite (2e vague) : Éthique_Nicoleomachie (Aristote), Confessions_Augustin, Summa_Theologiae (Thomas),
Essai_sur_la_connaissance_Hume/Empirisme, Critique_du_Jugement (Kant), Capital_Marx, Etre_et_Temps (Heidegger), Structure_Révolutions_Scientifiques (Kuhn).

### Phase 4 — Dossiers vides → fiches pilotes
- [ ] `A_Grege_Traditions/Africaine/` — fiche pilote : sagesse orale / ethnophilosophie (Kagame, Tempels) ou fiche de période d'abord
- [ ] `A_Grege_Traditions/Moyen_Orientale/` — fiche pilote : Avicenne ou Al-Farabi (→ liens avec Aristote, Maimonide)
- [ ] `F_Auteurs_Contemporains/` — fiche pilote : Bernard Stiegler ou Barbara Cassin (critères : vivant/mort <30 ans, œuvre active)
- [ ] Compléter `Chinoise/` (Legalisme) et `Indienne/` (Hinduisme, Jainisme)
- Chaque pilote respecte `_TEMPLATE.md` et crée ses liens vers l'existant (pas de fiche isolée).

### Phase 5 — Réintégrer `wiki/`
Le wiki Karpathy n'est pas un intrus : contenu philo réel (Socrate, Platon, Kant, Fichte ;
concepts : maïeutique, ignorance socratique, socratisme, examen de vie, Tathandlung…).
- [ ] Décider du sort : convertir en fiches `E_Concepts/` + enrichissements `C_Philosophes/`, **ou** archiver tel quel
- [ ] Les concepts wiki repris deviennent des sous-dossiers `E_Concepts/`

### Phase 6 — Restes optionnels (backlog, non bloquant)
- Renaissance : Bodin, Bacon, Pomponazzi, Ramus, Budé, Bruni, Valla (cf. `03_Renaissance/periode.md`)
- XXIe : Timothy Morton, Nick Bostrom, fiches IA/transhumanisme
- Concepts 2e vague : `Liberte/`, `Connaissance/`, `Justice/`, `Être/`, `Vérité/`, `Bien/`, `Raison/`
- Homogénéisation de la profondeur des fiches (40 lignes vs 200+) — au fil des retouches.

---

## 📏 Métrique de fin de projet
- Zéro dossier vide (hors `notes/` · `textes/` · `commentaires/`)
- Toute fiche ≥ 2 liens bidirectionnels
- `D_Oeuvres/` ≥ 6 œuvre fondatrices
- `wiki/` réintégré ou archivé avec décision tracée

## 🧭 Conventions (rappel)
- **Fiches** : modèle [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md).
- **Dossiers** : camelCase / `_`, **pas d'accents**, ordre alphabétique (sauf README).
- **Chaque fiche créée** : liens bidirectionnels dès la création (pas de fiches isolées).
- Ce `TODO.md` est mis à jour à chaque coche + ligne « Dernière mise à jour » en tête.
