# PLAN — Philo

> Ce fichier dit **où en est le chantier en cours et dans quel ordre continuer**.
> L'avancement détaillé et l'historique vivent dans [`TODO.md`](./TODO.md) (source de vérité).
> La façon de vérifier les faits et de chercher en ligne : [`VERIFICATION.md`](./VERIFICATION.md).
> Point d'entrée pour un agent qui reprend le vault : [`AGENTS.md`](./AGENTS.md).

## État (2026-09-19)

- **Phases 1 → 7 : faites** — liens transversaux, 7 fiches-matières, œuvre fondatrices,
  traditions non-occidentales, réintégration de `wiki/`, 11 fiches de courant, enrichissement.
- **Homogénéisation par batches (1 → 5) : faite** — les fiches courtes ont reçu `## Hubs` +
  `## Concepts associés`, format `C_Philosophes/Kant.md`.
- **Creusements en profondeur (nouveau chantier, 2026-09-19)** :
  - **Platon** : 109 → 126 lignes (idées clés, `## Postérité / Héritage`, citations sourcées).
  - **Aristote** : 80 → 141 lignes, commit `0824f58` (13 idées clés, postérité, 11 citations
    sourcées, 19 liens typés penseur↔penseur + lien de période, réciproque posée pour `Epicurisme`).
  - **Kant** : 83 → 94 lignes, commit `a8f2e26` (section `## Postérité / Héritage`, 2 idées clés [jugés synthétiques *a priori*, idées de la raison], biographie enrichie, 5 citations sourcées [AK V, 126 ; AK IV, §42/§43 ; épigramme KrP 2e édition, AK V, 13]).
  - **Hume** : 87 → 105 lignes, commit `48fb191` (13 idées clés, section `## Postérité / Héritage`, 4 citations sourcées [T 1.1.1.7 ; T 2.3.3.4 SBN 415 ; T 3.1.1.27 SBN 469-70 ; EHU §12]).
  - **Hegel** : 90 → 120 lignes, commit `2e8b095` (13 idées clés, section `## Postérité / Héritage`, 5 citations sourcées [HW 7:24 ; PhG §17-18, §20 ; Leçons phil. histoire]).
  - **Karl Marx** : 89 → 114 lignes, commit `2383b5a` (13 idées clés, section `## Postérité / Héritage`, 4 citations sourcées [MEW 3, S.5-7 ; MEW 1, S.378 ; MEW 23, S.788 ; Manifeste 1848]).

## Chantier en cours — « un philosophe à la fois »

**Principe** : on creuse **une seule fiche à la fois**, en allant des penseurs **les plus centraux et
les plus courts** vers les autres. Un creusement = une fiche + sa vérification + son commit.

**Mesure de la centralité** — `scripts/rank_philosophes.py` : nombre de fiches distinctes qui citent
le penseur, **toutes formes de liens** (wiki-racine *et* relatifs), dans les dossiers analysés par
`verify_links.py`.

```bash
python3 scripts/rank_philosophes.py --max-lines 100   # candidats prioritaires
python3 scripts/rank_philosophes.py --top 25          # vue générale
```

> ⚠️ **Piège de mesure** : ne compter que les liens `[[C_Philosophes/Platon|Platon]]` (wiki-racine)
> **sous-estime fortement** — Kant passe de 40 à 28 selon la méthode, et l'ordre de la file change.
> Utiliser le script, pas une improvisation.

### File d'attente (mesurée le 2026-09-20, post-batch 5 fiches)

| # | Fiche | Renvois | Lignes | Statut |
|---|---|---|---|---|
| 1 | `Kant` | 42 | 94 | ✅ `a8f2e26` |
| 2 | `Aristote` | 40 | 141 | ✅ `0824f58` |
| 3 | `Descartes` | 39 | 106 | ⬜ (creusé en branche parente, **pas dans cette branche**) |
| 4 | `Platon` | 36 | 126 | ✅ creusé (109→126) |
| 5 | `Karl_Marx` | 32 | 114 | ✅ `2383b5a` |
| 6 | `Hegel` | 32 | 120 | ✅ `2e8b095` |
| 7 | `Hume` | 30 | 105 | ✅ `48fb191` |
| 8 | `Heidegger` | 26 | 104 | ✅ `9108a2c` |
| 9 | `Nietzsche` | 26 | 107 | ✅ `b2cbb0f` |
| 10 | `Jean_Jacques_Rousseau` | 22 | 103 | ✅ `e0c1d45` |
| 11 | `Augustin_d_Hippone` | 21 | 107 | ✅ `0b8fa43` |
| 12 | `Spinoza` | 20 | 83 | ✅ `e0c1d45` |
| 13 | `Thomas_Hobbes` | 18 | 83 | ✅ `36cf73d` |
| 14 | `Thomas_d_Aquin` | 18 | 98 | ✅ `e0c2b1e` |
| 15 | `Socrate` | 18 | 100 | ⬜ (creusé en branche parente `d21aae5`, **pas dans cette branche**) |
| 16 | `Sartre` | 17 | 121 | ✅ `08793d1` |
| 17 | `John_Locke` | 15 | 76 | ✅ `9873645` |
| 18 | `Husserl` | 15 | 87 | ✅ `d74231f` |
| 19 | `Montaigne` | 15 | 121 | ✅ `6ed4457` |
| 20 | `Comte` | 15 | 135 | ✅ `6d350c9` |
| 21 | `Soren_Kierkegaard` | 13 | 81 | ✅ `7fb249a` |
| 22 | `John_Stuart_Mill` | 13 | 146 | ✅ `3363c31` |
| 23 | `Leibniz` | 12 | 100 | ⬜ (creusé en branche parente `d21aae5`, **pas dans cette branche**) |
| 24 | `Anselme_de_Cantorbery` | 11 | 84 | ⬜ le plus court des centraux restants |
| 25 | `Wittgenstein` | 11 | 124 | ✅ `4d2df63` |

**Bilan du batch 2026-09-20 (5 fiches creusées en parallèle sur cette branche)** : Sartre 96→121, Montaigne 97→121, Comte 93→135, Mill 95→146, Wittgenstein 65→124. +31 lignes en moyenne ; 5 corrections factuelles majeures (date décès Montaigne, date naissance Sartre, Manchester vs Wuppertal pour Wittgenstein, œuvre fictive supprimée, attribution Berlin/Mill).

**Restant à creuser sur cette branche** (par ordre de centralité) : Socrate (18 renvois), Leibniz (12, déjà creusé en branche parente), Anselme (11). Pour Socrate et Leibniz, l'option est soit de cherry-pick les commits de la branche parente, soit de re-creuser (gain marginal vu le travail déjà fait).

Les fiches à **moins de 70 lignes** (Anselme seul désormais) sont les gains les plus rapides ; les fiches
à forte centralité et 100+ lignes (Sartre, Mill, Comte, Wittgenstein désormais) ont pris leur forme
creusée définitive. Réinterroger `scripts/rank_philosophes.py` avant chaque nouveau chantier.

## Structure cible d'une fiche creusée

Modèle de référence : `C_Philosophes/Platon.md` et `C_Philosophes/Aristote.md`.
Le gabarit officiel reste `C_Philosophes/_TEMPLATE.md` (et la taxonomie des quatre relations y est
documentée : **Filiation · Influence · Opposition · Continuité**).

1. `# Nom`
2. `## Biographie` — naissance, mort, contexte historique, formation/parcours (4 à 8 puces)
3. `## Œuvres majeures` — tableau `Titre | Année (estimée) | Notes` ; **lien `[[D_Oeuvres/Republique_Platon/Republique_Platon|La République]]` uniquement
   si la fiche-œuvre existe** (`ls D_Oeuvres`), sinon titre en texte
4. `## Idées clés` — 10 à 13 entrées numérotées, chacune avec sa référence et ses liens
   vers `E_Concepts/` et `B_Disciplines/`
5. `## Courant / École philosophique`
6. `## Postérité / Héritage` — qui reprend, qui critique, comment l'œuvre a circulé
7. `## Influences` — « A l'influence de » / « Il a influencé »
8. `## Citations marquantes` — chaque citation **avec sa référence** (voir [`VERIFICATION.md`](./VERIFICATION.md))
9. `## Liens avec d'autres philosophes` — lignes typées + ligne `Période`
10. `## Hubs` — période, œuvre(s) centrale(s), disciplines
11. `## Concepts associés`
12. `## Notes personnelles` — dont les points critiques assumés (ex. l'« esclavage naturel » chez Aristote)
13. Pied : `*Créée le : …*` · `*Enrichie le : …*` · `*Source de première ébauche : …*`

> **Convention de liens** (les deux formes coexistent dans le dépôt), exemples réels :
> `[[C_Philosophes/Platon|Platon]]`, `[[04_Modernite/periode|Modernité]]`,
> `[[E_Concepts/Justice/Justice|Justice]]`, `[[B_Disciplines/Ethique/Ethique|Éthique]]`,
> `[[D_Oeuvres/Republique_Platon/Republique_Platon|La République]]`.
> **Piège** : il n'existe **pas** de `01_Antiquite/periode.md` — pour l'Antiquité, la fiche réelle est
> `[[01_Antiquite/Socrate_Platon_Aristote/periode|…]]`. Vérifier l'existence avant d'écrire un lien.

## Checklist de sortie (à faire avant chaque commit)

1. `python3 scripts/verify_links.py` → doit afficher **LIENS CASSÉS : AUCUN** et **FUITES wiki/ : AUCUNE**.
2. `python3 scripts/verify_links.py --bidirectional` → le compte des retours manquants **ne doit pas
   augmenter**. S'il diminue (réciproque posée), **le noter** dans `TODO.md` : c'est arrivé pour
   `Aristote` (41 → 40).
3. `python3 scripts/rank_philosophes.py` → mettre à jour la file d'attente ci-dessus.
4. Vérification factuelle des ajouts → [`VERIFICATION.md`](./VERIFICATION.md) ; marquer en pied de
   fiche ce qui reste à vérifier.
5. `TODO.md` : ligne « Dernière mise à jour » + entrée détaillée du creusement.
6. Commit (message en français, avec les chiffres : lignes, liens, état `verify_links`) puis **hash
   reporté dans `TODO.md`**.

## Règles permanentes

- **Ne jamais lier une fiche inexistante** : vérifier par `ls` (ou `verify_links.py`) avant d'écrire
  un lien ; ne pas créer une fiche « pour aller avec » un lien.
- **Bidirectionnalité** : pour les hubs (concepts, disciplines, périodes, œuvres), tout lien
  `hub → penseur` exige le retour dans la fiche penseur. **L'asymétrie entre penseurs est voulue**
  (décision du 2026-09-11) : ne pas inventer de contrepartie.
- **Nommage** : pas d'accents dans les noms de dossiers, `camelCase` ou `_`, ordre alphabétique.
- **Le disque est la seule preuve** : vérifier chaque livrable (grep, `wc -l`, `[ -e ]`), ne pas
  annoncer un résultat non mesuré.
- **Honnêteté de vérification** : ce qui n'a pas été vérifié est signalé comme tel, jamais présenté
  comme un fait (voir [`VERIFICATION.md`](./VERIFICATION.md)).
- **Pas de batch de subagents sans accord explicite de Jean-Christophe.**

## Historique court

| Date | Étape |
|---|---|
| 2026-09-15 | Batches 1-3, phases 1-7 closes, métriques de fin atteintes |
| 2026-09-16 | Top-up 5 fiches (Bruni, Owen, Pomponazzi, Zénon, Schopenhauer) |
| 2026-09-19 | Batch 5 (24 fiches courtes) ; écoles hellénistiques (4 courants + `Ataraxie`) |
| 2026-09-19 | Creusement **Platon** (109 → 126) puis **Aristote** (80 → 141, `0824f58`) |
| 2026-09-19 | Protocole « un philosophe à la fois » + docs de reprise (`PLAN`, `VERIFICATION`, `AGENTS`) |
| 2026-09-20 | Creusement **Hume** (87 → 105, `48fb191`) : 13 idées clés, postérité, 4 citations sourcées |
| 2026-09-20 | Creusement **Hegel** (90 → 120, `2e8b095`) : 13 idées clés, postérité, 5 citations sourcées |
| 2026-09-20 | Creusement **Karl Marx** (89 → 114, `2383b5a`) : 13 idées clés, postérité, 4 citations sourcées |
| 2026-09-20 | Creusement **Heidegger** (90 → 104, `9108a2c`) : 13 idées clés (Zuhandenheit, Verfallen, temporalité ekstatique), section `## Postérité / Héritage`, citations SZ §41/§50, GA 7, GA 9 vérifiées |
| 2026-09-20 | Creusement **Nietzsche** (91 → 107, `b2cbb0f`) : 13 idées clés (Dionysos/Apollon, Umwertung, innocence du devenir, éternel retour comme critère), section `## Postérité / Héritage`, 6 citations KSA vérifiées (GD §8, Z Vorrede §4/§5, FW §341, EH KSA 6 S.258) |
| 2026-09-20 | Creusement **Augustin** (100 → 107, `0b8fa43`) : 13 idées clés (ajoutées : Trinité comme analogie de l'âme, création ex nihilo/aevum vs tempus, herméneutique littéral/allégorique), postérité enrichie, 5 citations CSEL/CCSL sourcées (Conf. I 1,1 ; Conf. XI 26,33 ; Sol. II 1,1 ; De lib. arb. CCSL 29 ; In Io. ev. CCSL 36) |
| 2026-09-20 | Creusement **Thomas Hobbes** (64 → 84, `36cf73d`) : refonte complète — 12 idées clés (matérialisme mécaniste, contrat mutuel, souveraineté absolue, loi du silence, corps artificiel), section `## Postérité / Héritage` (libéralisme, matérialisme, Kelsen, Hart, Schmitt, RI), 2 citations sourcées (Leviathan Part I Ch.XIII) ; correction critique : « homo homini lupus » ≠ Hobbes (proverbe Plaute/Érasme, Hobbes l'utilise dans dédicace *De Cive*) |
| 2026-09-20 | Creusement **Husserl** (53 → 87, `d74231f`) : refonte complète — 12 idées clés (noèse-noème, réduction transcendantale, epochè, Lebenswelt, intersubjectivité transcendantale, temporalité immanente, antipsychologisme), section `## Postérité / Héritage` (Heidegger/Sartre/Merleau-Ponty/Lévinas, Gadamer/Ricoeur, philosophie de l'esprit), 3 citations sourcées (Hua XIX/1 S.10, Hua 3/177, Hua 3/1 §24) ; correction critique : « consciousness is always consciousness of something » = Brentano 1874, pas Husserl |
| 2026-09-20 | Creusement **John Locke** (65 → 76, `9873645`) : 12 idées clés (tabula rasa, critique idées innées, qualités premières/secondes, nominalisme, état de nature, droits naturels, loi naturelle, droit de résistance, tolérance, théorie perception, séparation pouvoirs), section `## Postérité / Héritage` (empirisme → Berkeley/Hume, libéralisme → Déclaration Indépendance 1776, Marx vs propriété), 2 citations sourcées (*Essay* I.1.2, *Second Treatise* §57 Nidditch) |
| 2026-09-20 | Creusement **Kierkegaard** (65 → 81, `7fb249a`) : 12 idées clés (stades existence, saut foi, vertige liberté [SKS 4, 365], subjectivité=vérité [SKS 7, 186-187], paradoxe, individu singulier, communication indirecte, désespoir, critique hégélianisme), section `## Postérité / Héritage` (Heidegger/Sartre/Camus/Arendt/Jaspers/Marcel/Buber/Frankl/Tillich), 2 citations sourcées (SKS 4/365, SKS 7/186-187) |
| 2026-09-20 | Creusement **Thomas d'Aquin** (87 → 98, `e0c2b1e`) : 12 idées clés (essence/existence, participation, causalité instrumentale, libre arbitre, connaissance), section `## Postérité / Héritage` (Vitoria/Suárez, droit naturel, Gilson/Maritain, Église), 5 citations ST I-II (q.1 a.8 ; q.76 a.1 ; q.2 a.1 ; q.91 a.2) ; correction attribution « foi/raison » → Jean-Paul II *Fides et ratio* 1998, pas Thomas |
