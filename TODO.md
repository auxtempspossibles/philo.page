# TODO — Projet Philo

> **Source de vérité unique** du projet (registre d'avancement + feuille de route).
> Structure de référence : [`README.md`](./README.md) · Modèle de fiche : [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md).
> Dernière mise à jour : **2026-09-10**

## 🎯 Objectif du projet

Constituer une base de connaissances philosophique structurée et **liée entre elle**,
organisée selon l'arborescence du [`README.md`](./README.md) : chronologie (`01`→`07`),
traditions non-occidentales, disciplines, par penseur, par œuvre, par concept.

Chaque fiche suit le modèle [`C_Philosophes/_TEMPLATE.md`](./C_Philosophes/_TEMPLATE.md) et respecte
les conventions de nommage (pas d'accents dans les noms de dossiers, ordre alphabétique).

---

## 📍 État des lieux (2026-09-10)

| Zone | Statut réel |
|---|---|
| `C_Philosophes/` (par penseur) | ✅ **83 fiches** remplies, qualité homogène — de Thalès à Latour |
| `01_Antiquite` | ✅ Pré-socratiques (4 fiches) + 3 fiches de période (`Socrate_Platon_Aristote`, `Ecoles_hellenistiques`, `Neoplatonisme`) |
| `02_Moyen_Age` | 🟡 `periode.md` seul. Anselme, Ockham dans `C_Philosophes/` |
| `03_Renaissance` | 🟡 `periode.md` seul. Sous-dossiers courants `Humanisme/`, `Philosophie_Politique/`, `Science/` **CRÉÉS MAIPS VIDES** (10 penseurs déjà dans `C_Philosophes/`) |
| `04_Modernite` | 🟡 `periode.md` seul. Sous-dossiers courants `Rationalisme/`, `Empirisme/`, `Lumieres/` **CRÉÉS MAIPS VIDES** (penseurs déjà dans `C_Philosophes/`) |
| `05_XIXe_Siecle` | ✅ 4 notes de courants (`Idealisme/`, `Positivisme/`, `Marxisme/`, `Existentialisme/`) + `periode.md` |
| `06_Xxe_Siecle` | ✅ Deleuze, Derrida, Lacan + `plan.md` + `Axe2_Intro.md` + `periode.md` ⚠️ (l'ancien plan « Axe 1/2/3 » du TODO est périmé) |
| `07_Contemporain` | 🟡 `periode.md` seul dans le reste. **5 penseurs (Lyotard, Bauman, Hardt & Negri, Butler, Latour) créés et déjà committés** (Phase 0) + `periode.md` à lier vers eux |
| `A_Grege_Traditions/Chinoise` | ✅ 2 fiches (Confucius, Laozi) |
| `A_Grege_Traditions/Indienne` | 🟡 1 fiche (Siddhartha_Gautama) |
| `A_Grege_Traditions/Africaine` | ⬔ **Vide** |
| `A_Grege_Traditions/Moyen_Orientale` | ⬔ **Vide** |
| `B_Disciplines/` (9 dossiers) | 🟡 2/9 remplies (`Philosophie_Politique`, `Existentialisme`) ; 7 vides |
| `D_Oeuvres/` (par livre) | ⬔ **Vide** |
| `E_Concepts/` | ✅ **19 concepts** : 4 d'origine (`Histoire`, `Dialectique`, `Alienation`, `Progres`) + 15 issus du wiki (Phase 5 : famille B ✅ `cc933cf`, famille A ✅ `1ef2806` ; C et D en attente) |
| `F_Auteurs_Contemporains/` | ⬔ **Vide** |

### Points de vigilance
- **Git** : ✅ Phase 0 (sécurisation) déjà commitée (`7bceeb9`) — les fiches XXIe et `07_Contemporain/periode.md` sont protégées. Penser à committer chaque phase terminée.
- **`wiki/`** (format Karpathy-wiki) : ✅ ingests Socrate, Fichte, **Anselme, Aristote** — les 2 derniers committés le 2026-09-10 (`adc1036`) **après nettoyage des fuites LLM** (3 fiches réparées, contenu dupliqué dédoublé, liens nus normalisés en chemins complets sur 29 fiches, résumés d'index régénérés, tags `person` ajoutés). 15 entités, 25 concepts, 4 sources ; index et log cohérents. Toujours **hors-arborescence** ; Phase 5 en cours : décision = **convertir**, familles B et A committées (`cc933cf`, `1ef2806`), C et D restantes — cf. [`PLAN_Phase5_Conversion_Wiki.md`](./PLAN_Phase5_Conversion_Wiki.md).
- **Profondeur hétérogène** : certaines fiches ≈ 40 lignes vs d'autres ≈ 200+. Homogénéiser au fil des retouches, pas d'atelier dédié.

---

## 🔜 Priorités (ordre d'exécution)

> ### 🎯 À COMMENCER MAINTENANT — unique tâche suivante
> **Terminer la Phase 5** (plan [`PLAN_Phase5_Conversion_Wiki.md`](./PLAN_Phase5_Conversion_Wiki.md), ÉTAPE 5). Décision déjà prise : **convertir** (option a).
> ✅ Déjà committées : famille **B** aristotélicienne — 8 fiches + 12 retours (`cc933cf`) ; famille **A** socratique — 7 fiches + 8 retours (`1ef2806`). Compte : 19/29 concepts, 20/35 retours.
> **Reste à faire : famille C médiévale** — 7 fiches + 9 retours (Anselme 5, Ockham 2, Thomas_d_Aquin 1, Augustin 1) — **puis famille D allemande** — 3 fiches + 6 retours (Fichte 3, Kant 3) — 1 commit par famille, messages EXACTS dans l'ÉTAPE 5 du plan.
> Puis **ÉTAPE 7 (clôture)** : `TODO.md` + `wiki/liaison_plan.md` + commit final + rapport.
> Méthode éprouvée (familles B/A) : noms de dossiers extraits du tableau du plan, jamais retapés à la main ; auto-test avant chaque commit (liens `C_Philosophes/` valides, bidirectionnalité, confrères = famille − 1).
> ⚠️ `Obedissance_a_la_conscience` porte le `d` du tableau du plan (typo assumée, règle 2) : ne pas renommer sans décision de l'utilisateur.

### Phase 0 — Sécuriser ✅ FAIT (`7bceeb9`)
Commit des fiches XXIe : Lyotard, Bauman, Hardt & Negri, Butler, Latour + `07_Contemporain/periode.md` + ce `TODO.md`. Travail réel désormais protégé (plus de risque d'écrasement).

### Phase 1 — Réseau de liens transversaux (cœur de la valeur) ⏳ EN COURSE
L'objectif du projet est une base **« liée entre elle »**. 83 fiches existent ; le maillage est
le travail à plus haut rendu, sur du contenu déjà écrit.

**✅ Vague A FAITE (`26dc713`, vérifié)** : backlinks penseurs → hubs existants (concepts + disciplines) ajoutés sur **25/83 fiches** (38 liens). Chaque lien validé bidirectionnel avant ajout ; balises de provenance supprimées.

**✅ Suite Vague A FAITE (`31b9b0d`)** : Pascal → Existentialisme (nouvelle section « Précurseurs (XVIIe) » du hub) ; Saint-Simon, Fourier, Owen, Renouvier → Philosophie_Politique (hub enrichi : + Thomas More, + les 4). **~30/83 fiches reliées.**

**⏳ À CONTINUER :**
- [ ] Étendre le même procédé aux **~53 fiches restantes** : lier chaque penseur vers les disciplines `B_Disciplines/` et concepts `E_Concepts/` déjà existants (Histoire, Dialectique, Alienation, Progres, Philosophie_Politique, Existentialisme), **après avoir vérifié que le hub cite bien ce penseur**.
- [ ] Compléter la section « Liens avec d'autres philosophes » avec relations typées : influence / opposition / continuité / filiation (pas encore fait).
- [ ] Vérifier les liens réciproques avec les fiches de période `periode.md` ; ajouter le lien retour dans chaque fiche de période.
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

### Phase 5 — Réintégrer `wiki/` ⏳ EN COURS (B et A committées ; C et D restantes)
Le wiki Karpathy n'est pas un intrus : contenu philo réel (Socrate, Platon, Kant, Fichte, Anselme,
Aristote ; concepts : maïeutique, ignorance socratique, argument ontologique, eudaimonia, Tathandlung…).
- [x] Décision tracée : **convertir** (option a) — cf. [`wiki/liaison_plan.md`](./wiki/liaison_plan.md) ; plan d'exécution : [`PLAN_Phase5_Conversion_Wiki.md`](./PLAN_Phase5_Conversion_Wiki.md)
- [x] Famille B aristotélicienne : 8 fiches + 12 retours (`cc933cf`)
- [x] Famille A socratique : 7 fiches + 8 retours (`1ef2806`)
- [ ] Famille C médiévale : 7 fiches + 9 retours (Anselme 5, Ockham 2, Thomas_d_Aquin 1, Augustin 1)
- [ ] Famille D allemande : 3 fiches + 6 retours (Fichte 3, Kant 3)
- [ ] Clôture (ÉTAPE 7 du plan) : TODO + `wiki/liaison_plan.md` + commit final + rapport
- Entités wiki sans fiche penseur (Xénophon, Abélard, Antisthène, Sophistes, Mort de Socrate) NON traitées (tâche séparée)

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
