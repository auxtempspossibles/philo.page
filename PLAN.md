# PLAN — Philo

> Ce fichier dit **où en est le chantier en cours et dans quel ordre continuer**.
> L'avancement détaillé et l'historique vivent dans [`TODO.md`](./TODO.md) (source de vérité).
> La façon de vérifier les faits et de chercher en ligne : [`VERIFICATION.md`](./VERIFICATION.md).
> Point d'entrée pour un agent qui reprend le vault : [`AGENTS.md`](./AGENTS.md).

## État (2026-09-22 — ⚠️ **compteurs et file remesurés sur disque le 2026-09-28**)

> ✅ **Anomalie git levée (2026-09-22)** : les 10 creusements qui vivaient sur les branches
> `feat/auto-20260920-aeb21e90` (Leibniz, Anselme, Voltaire, Épicure, Érasme) et
> `feat/auto-20260920-e05c586e` (Sartre, Montaigne, Comte, Mill, Wittgenstein) ont été **mergés sur
> `main`** (conflits docs TODO/PLAN résolus en faveur de `main`) ; worktree retiré. La 3e branche
> `feat/auto-20260919-135239c6` (supersédée) **n'a pas été mergée** : cherry-picks sélectifs uniquement
> (Descartes `07ddedf`, correction Kierkegaard `06aa360`). Détail : `TODO.md` § Points de vigilance.

- **Phases 1 → 7 : faites** — liens transversaux, 7 fiches-matières, œuvre fondatrices,
  traditions non-occidentales, réintégration de `wiki/`, 11 fiches de courant, enrichissement.
- **Homogénéisation par batches (1 → 5) : faite** — les fiches courtes ont reçu `## Hubs` +
  `## Concepts associés`, format `C_Philosophes/Kant.md`.
- **Creusements en profondeur (2026-09-19 → 2026-09-22, 38 fiches — tous sur `main`)** :
  - Séquentiels (16) : **Platon** 109→126 · **Aristote** 80→141 `0824f58` · **Kant** 83→94 `a8f2e26`
    · **Hume** 87→105 `48fb191` · **Hegel** 90→120 `2e8b095` · **Karl Marx** 89→114 `2383b5a`
    · **Heidegger** 90→104 `9108a2c` · **Nietzsche** 91→107 `b2cbb0f` · **Augustin** 100→107 `0b8fa43`
    · **Hobbes** 64→84 `36cf73d` · **Husserl** 53→87 `d74231f` · **Locke** 65→76 `9873645`
    · **Kierkegaard** 65→81 `7fb249a` · **Thomas d'Aquin** 87→98 `e0c2b1e` · **Rousseau** 118→103
    · **Spinoza** 99→83 `e0c1d45`.
  - Batch 3 workers (2026-09-22) : **Socrate** 100→142 `b06a51c` · **Foucault** 59→107 `9b437dd`
    · **Saint_Simon** 60→106 `b68d34c`.
  - Merges (2026-09-22) : **Leibniz** 100→130 `6028694` · **Anselme** 84→122 `227a1e7`
    · **Voltaire** 90→120 `bdf4b75` · **Épicure** 63→102 `eae354a` · **Érasme** 99→90 `5659092`
    · **Sartre** 96→121 `08793d1` · **Montaigne** 97→121 `6ed4457` · **Comte** 93→135 `6d350c9`
    · **Mill** 95→146 `3363c31` · **Wittgenstein** 65→124 `4d2df63`.
  - Cherry-picks (2026-09-22) : **Descartes** 106→99 `07ddedf` (Postérité + 12 idées + citations AT)
    · **Kierkegaard** +2 lignes `06aa360` (concept d'ironie 1841, retour Socrate).
  - Batch 4 workers (2026-09-22) : **Montesquieu** 91→126 `6c82123` · **Pascal** 94→122 `a547e68`
    · **Diderot** 83→158 `fa3d468`.
  - Batch 5 workers (2026-09-22) : **Schopenhauer** 91→131 `682c78a` · **Engels** 98→118 `9e0acfa`
    · **Petrarque** 86→122 `f63840e` · **Camus** 91→132 `11ad7b2` · **Thomas More** 94→130 `7084993`.
- **Audit `philo-verify` Aristote clos (2026-09-22, `e1f9cdb`)** : 8 Bekker + Hegel §20 — 9/9 confirmés, 0 correction.

## Chantier en cours — « un philosophe à la fois »

> 🔍 **Chantier ouvert au 2026-09-28 (prioritaire) — A : relecture / fact-check de la dette de
> revue.** Les 7 fiches creusées le 2026-09-23 et committées à froid le 27-09 (`eb67414`) sont
> revues **une par une**, avec contrôle sur source primaire et commit séparé. Faits : `Plotin` ✅
> `b1e8ee0`, `Giordano_Bruno` ✅ `a028c78`. Restent, dans l'ordre : `Fichte` 124 · `Galilee` 120 ·
> `Feuerbach` 118 · `Taine` 117 · `Machiavel` 110. **Un creusement neuf ne reprend qu'une fois
> la dette de revue close** (arbitrage du 28-09 : le risque de qualité sur 7 fiches non relues
> passe avant l'ajout de fiches).
> 📚 **Corpora déjà localisés et chiffrés** (mesures du 28-09, voir
> [`VERIFICATION.md`](./VERIFICATION.md) § « Corpora localisés pour la dette de revue ») : `Machiavel`
> = édition **nommée par la fiche** atteinte (Périès / Louandre 1855, 15 pages, 205 Ko) + italien
> (27 + 148 sous-pages) ; `Feuerbach` = 33 sous-pages fr + *Thesen über Feuerbach* en allemand ;
> `Fichte` = *Destination de l'homme* en français **mais en Barchou de Penhoën 1832** (361 Ko), donc
> avertir que la division « III » ne correspond pas à l'édition de 1800, et **les *Discours à la
> nation germanique* comme la *Grundlage* sont absents des quatre Wikisource** (pages inexistantes,
> non pas inaccessibles).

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

### File d'attente (mesurée le 2026-09-20, batch 5 agents)

| # | Fiche | Renvois | Lignes | Statut |
|---|---|---|---|---|
| 1 | `Kant` | 40 | 94 | ✅ `a8f2e26` |
| 2 | `Aristote` | 40 | 141 | ✅ `0824f58` |
| 3 | `Descartes` | 39 | 99 | ✅ `07ddedf` (2026-09-22) |
| 4 | `Platon` | 35 | 126 | ✅ `creusé` |
| 5 | `Hegel` | 32 | 120 | ✅ `2e8b095` |
| 6 | `Hume` | 30 | 105 | ✅ `48fb191` |
| 7 | `Karl_Marx` | 29 | 114 | ✅ `2383b5a` |
| 8 | `Heidegger` | 25 | 104 | ✅ `9108a2c` |
| 9 | `Nietzsche` | 25 | 107 | ✅ `b2cbb0f` |
| 10 | `Augustin_d_Hippone` | 21 | 107 | ✅ `0b8fa43` |
| 11 | `Jean_Jacques_Rousseau` | 21 | 103 | ✅ (2026-09-20) |
| 12 | `Spinoza` | 20 | 83 | ✅ (2026-09-20) |
| 13 | `Socrate` | 19 | 142 | ✅ `b06a51c` (2026-09-22) |
| 14 | `Thomas_Hobbes` | 18 | 83 | ✅ `36cf73d` |
| 15 | `Thomas_d_Aquin` | 18 | 98 | ✅ `e0c2b1e` |
| 16 | `Sartre` | 18 | 121 | ✅ `08793d1` (mergé 2026-09-22) |
| 17 | `Husserl` | 15 | 87 | ✅ `d74231f` |
| 18 | `Comte` | 15 | 135 | ✅ `6d350c9` (mergé 2026-09-22) |
| 19 | `Montaigne` | 15 | 121 | ✅ `6ed4457` (mergé 2026-09-22) |
| 20 | `John_Locke` | 13 | 76 | ✅ `9873645` |
| 21 | `Soren_Kierkegaard` | 13 | 83 | ✅ `7fb249a` + `06aa360` |
| 22 | `Leibniz` | 12 | 130 | ✅ `6028694` (mergé 2026-09-22) |
| 23 | `John_Stuart_Mill` | 12 | 146 | ✅ `3363c31` (mergé 2026-09-22) |
| 24 | `Anselme_de_Cantorbery` | 11 | 122 | ✅ `227a1e7` (mergé 2026-09-22) |
| 25 | `Wittgenstein` | 11 | 124 | ✅ `4d2df63` (mergé 2026-09-22) |
| 26 | `Voltaire` | 10 | 120 | ✅ `bdf4b75` (mergé 2026-09-22) |
| 27 | `Montesquieu` | 10 | 126 | ✅ `6c82123` (2026-09-22) |
| 28 | `Pascal` | 10 | 122 | ✅ `a547e68` (2026-09-22) |
| 29 | `Diderot` | 9 | 158 | ✅ `fa3d468` (2026-09-22) |
| 30 | `Erasme` | 10 | 90 | ✅ `5659092` (mergé 2026-09-22) |
| 31 | `Foucault` | 9 | 107 | ✅ `9b437dd` (2026-09-22) |
| 32 | `Saint_Simon` | 9 | 106 | ✅ `b68d34c` (2026-09-22) |
| 33 | `Epicure` | 8 | 102 | ✅ `eae354a` (mergé 2026-09-22) |
| 34 | `Schopenhauer` | 9 | 131 | ✅ `682c78a` (2026-09-22) |
| 35 | `Friedrich_Engels` | 9 | 118 | ✅ `9e0acfa` (2026-09-22) |
| 36 | `Petrarque` | 8 | 122 | ✅ `f63840e` (2026-09-22) |
| 37 | `Camus` | 8 | 132 | ✅ `11ad7b2` (2026-09-22) |
| 38 | `Thomas_More` | 8 | 130 | ✅ `7084993` (2026-09-22) |
| 39 | `Marsile_Ficin` | 8 | 124 | ✅ `4007263` (2026-09-27) |
| 40 | `Habermas` | 7 | 124 | ✅ `e043580` (2026-09-27) |
| 41 | `Merleau-Ponty` | 7 | 134 | ✅ `0b05457` (2026-09-27) |
| 42 | `George_Berkeley` | 7 | 125 | ✅ `8169d4c` (2026-09-27) |
| 43 | `Plotin` | 7 | 132→141 | ✅ **revu le 2026-09-28** (`b1e8ee0`) — 7/7 citations retrouvées mot à mot sous Bouillet, I.6.8 collationnée avec MacKenna, attribution « *Odyssée* XX.269 » retirée (non attestée), postérité Augustin X.17 / Proclus / Syrianus ajoutée |
| 44 | `Giordano_Bruno` | 7 | 124→131 | ✅ **revu le 2026-09-28** (`a028c78`) — 4 citations collationnées sur le texte italien (éd. Gentile 1925 : p. 249, 264, 304, 338, 340, 405), 4 reproduites par la SEP ; formule « un, infini et immobile » restituée à ses trois passages ; biographie et postérité précisées |
| 45 | `Fichte` | 7 | 124 | ⚠️ creusé le 2026-09-23, `eb67414` — **non relu** (revue n°3, **6** citations). ⚠️ *Destination de l'homme* III : unique texte français atteint = trad. **Barchou de Penhoën, Paulin 1832** → nommer l'édition ouverte ; *Grundlage*, *Naturrecht*, *Discours à la nation germanique* **absents** des 4 Wikisource |
| 46 | `Feuerbach` | 7 | 118 | ⚠️ creusé le 2026-09-23, `eb67414` — **non relu** (revue n°5) |
| 47 | `Galilee` | 7 | 120 | ⚠️ creusé le 2026-09-23, `eb67414` — **non relu** (revue n°4, 4 citations) |
| 48 | `Taine` | 7 | 117 | ⚠️ creusé le 2026-09-23, `eb67414` — **non relu** (revue n°6) |
| 49 | `Machiavel` | 7 | 110 | ⚠️ creusé le 2026-09-23, `eb67414` — **non relu** (revue n°7 ; 12 citations). ⚠️ **rectifié le 28-09** : ce n'est **pas** un faux négatif du filtre — `## Postérité / Héritage` est présente (l. 48) avec 13 idées numérotées |

**Prochain batch candidates** (restants ⬜, **remesuré le 2026-09-27** après le batch de 11 fiches,
filtre « déjà creusé ? » appliqué — voir l'encadré ci-dessous) :
`Simone_de_Beauvoir` (7 renvois, 89 l. — chef de file), `Francis_Bacon` (7, 80),
`Jean_Bodin` (7, 61), `Charles_Fourier` (6, 61), `Hannah_Arendt` (6, 60), `Pyrrhon` (6, 59),
`Condillac` (7, 98), `Guillaume_d_Ockham` (7, 99).
Les 9 autres fiches courtes remontées par le script — Kant (94), Descartes (99), Spinoza (83),
Locke (76), Hobbes (83), Thomas d'Aquin (98), Husserl (87), Kierkegaard (83), Érasme (90) —
sont **déjà creusées puis compactées**, et ne sont pas des cibles.

> ⚠️ **Filtre « déjà creusé ? » — utile, mais faux dans un seul sens** (recoupé le 2026-09-28) :
> le critère « section `## Postérité / Héritage` **et** ≥ 12 idées clés » triait correctement les 17
> fiches courtes le 27-09 et **ne trompe que dans un sens**. **Faux négatif : aucun.** `Machiavel`,
> que les docs disaient dépourvue de la section, a bien `## Postérité / Héritage` (l. 48)
> **et** 13 idées numérotées (remesuré le 28-09) : l'exception annoncée était l'erreur. **Faussaires
> avérés** : `Descartes` (99 l., 12 idées), `Leibniz` (130 l., 13), `Spinoza` (83 l., 12) et `Kant`
> (94 l., 12) — section présente sur des fiches creusées puis **compactées**, donc ✅ et non ciblables.
> **Croiser quatre signaux** : lignes, idées numérotées, section `## Postérité`, citations avec
> référence — et, en cas de doute, `git log -1 --format=%s -- C_Philosophes/<fiche>.md`. En une passe :
> ```bash
> for f in <liste>; do printf "%-22s l.%4s  Postérité:%s\n" "$f" "$(wc -l < C_Philosophes/$f.md)" "$(grep -c '^## Postérité' C_Philosophes/$f.md)"; done
> ```
>
> ⚠️ **La file est incomplète** : `rank_philosophes.py --max-lines 100` sort **16** fiches courtes
> sans `## Postérité`, pas 8. Les 8 **absentes du tableau ci-dessus** (mesurées le 2026-09-28) :
> `Diogene_de_Sinope` (61), `Rawls` (62), `Herbert_Spencer` (63), `Tocqueville` (87),
> `Brentano` (96), `Proudhon` (96), `Pic_de_la_Mirandole` (97), `Zenon_de_Kition` (100).
> **Remesurer la file avec la commande plutôt qu'avec le tableau avant chaque batch.**
>
> ⚠️ **Piège de mesure (à relire avant chaque batch)** : `rank_philosophes.py --max-lines 100` classe
> par taille **sans savoir ce qui a déjà été creusé**. Les fiches creusées puis **compactées**
> remontent donc en tête du classement alors qu'elles sont ✅.
> Réinterroger `python3 scripts/rank_philosophes.py --max-lines 100` avant chaque nouveau batch.
> ⚠️ Avant tout nouveau batch orchestre : penser à **commiter la branche de batch sur `main`**
> (règle tirée de l'anomalie du 2026-09-22 : `git merge` de la branche `feat/auto-*` à la fin du batch).
> ⚠️ **Vérifier `git status` dans `/Users/jeanchri/Philo` avant de commencer un batch** : le merge
> du 2026-09-27 a été bloqué par 11 fichiers modifiés mais non commités depuis le 2026-09-23.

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
| 2026-09-20 | **Batch 5 agents** — Leibniz ✅ (100→130, `6028694`) · Anselme ✅ (84→122, `227a1e7`) · Voltaire ✅ (90→120, `bdf4b75`) · Epicure ✅ (63→102, `eae354a`) · Erasme ✅ (14→90, `5659092`) |
| 2026-09-20 | Creusement **Leibniz** (100 → 130, `6028694`) : 13 idées clés (monades, harmonie préétablie, meilleur des mondes, calcul infinitésimal, identité indiscernables, vérités raison/fait, compossibilité, liberté/grâce), section `## Postérité / Héritage` (Wolff, Kant, Hume, Frege, Russell, Gödel), 6 citations sourcées (Discours §5/§8, Monadologie §1/§65/§78, Principes §7) |
| 2026-09-20 | Creusement **Anselme** (84 → 122, `227a1e7`) : 13 idées clés (argument ontologique, fides quaerens intellectum, Gaunilon, Trinité, péché originel, satisfaction vicaire), section `## Postérité / Héritage` (Thomas, Descartes, Hegel, Kant, Gödel, Plantinga), 6 citations sourcées (Proslogion ch.2/4, De lib. arb. ch.1, De veritate ch.2, Cur Deus homo I ch.4, Monologion ch.1) ; correction : « Tu nous as créés pour toi » → Augustin, pas Anselme |
| 2026-09-20 | Creusement **Voltaire** (90 → 120, `bdf4b75`) : 13 idées clés (candide, optimisme, tolérance, déisme, prose comme arme, progrès), section `## Postérité / Héritage` (Lumières, Comte, laïcité, Hegel/Taine, Nietzsche, Berlin), 9 citations (Candide I/XXX, Dict. « Fanatisme ») ; correction liens Hume/Locke/Bayle inexistants |
| 2026-09-20 | Creusement **Épicure** (63 → 102, `eae354a`) : 12 idées clés (tétrapharmakos, clinamen, ataraxie, aponie, plaisirs stabiques, amitié, canonique), section `## Postérité / Héritage` (Lucrèce, Gassendi, Bentham/Mill, Marx, Nietzsche), 4 citations sourcées (DK 135 ×2, Sent. Vat. 25/78) |
| 2026-09-20 | Creusement **Érasme** (14 → 90, `5659092`) : refonte complète — 13 idées clés (philosophia Christi, ironie, édition critique, tolérance, pacifisme), section `## Postérité / Héritage` (érasmisme, Luther, Lumières, Montaigne, Gide, Zweig), 4 citations (2 sourcées Adagia/Enchiridion, 2 non vérifiées), correction : « homo homini lupus » → proverbe Érasme, pas Hobbes *(commit d'origine sur branche `aeb21e90` ; mesure « 14→90 » erronée — base réelle 99)* |
| 2026-09-22 | **Audit `philo-verify` Aristote clos** : 8 citations Bekker (1253a, 982b, 1003a, 431b, 1106b, 1098a, 1166a, 1096a) + Hegel « substance devenue sujet » (PhG §20) — **9/9 confirmés, 0 correction** ; trou de vérification de `TODO.md` levé (`e1f9cdb`) |
| 2026-09-22 | **Batch 3 workers** (accord JC) — **Socrate** ✅ 100→142 `b06a51c` · **Foucault** ✅ 59→107 `9b437dd` · **Saint_Simon** ✅ 60→106 `b68d34c` ; retours manquants 44→41 ; corrections Saint_Simon (triptyque → Comte, suicide 9 mars 1823) ; verify_links 0 cassé ; consolidation docs `fb0eb6e` |
| 2026-09-22 | **Anomalie git découverte puis levée** : 10 creusements ✅ vivaient sur `aeb21e90` ×5 et `e05c586e` ×5 — **mergés sur `main`** (conflits TODO/PLAN résolus en faveur de `main`), worktree retiré ; `135239c6` **non mergée** (supersédée) : cherry-picks Descartes `07ddedf` + Kierkegaard `06aa360` ; `verify_links` 0 cassé, retours 41→40 |
| 2026-09-22 | **Batch 4 workers** (accord JC) — **Montesquieu** ✅ 91→126 `6c82123` (13 idées, 9 citations attestées, 3 fausses retirées, vente de charge 1718→1726) · **Pascal** ✅ 94→122 `a547e68` (13 idées, clé Laf./Br./Sel., 12 citations, cote Br. 146) · **Diderot** ✅ 83→158 `fa3d468` (13 idées, 15 citations) ; workers ne committent pas → orchestrecommitte séquentiellement ; `verify_links` 0 cassé |
| 2026-09-22 | **Batch 5 workers** (accord JC, 5 en parallèle) — **Schopenhauer** ✅ 91→131 `682c78a` · **Engels** ✅ 98→118 `9e0acfa` · **Petrarque** ✅ 86→122 `f63840e` · **Camus** ✅ 91→132 `11ad7b2` · **Thomas More** ✅ 94→130 `7084993` — tous 13 idées + Postérité ; corrections : Francfort 1833-1860, attributions Marx/Engels, Grand Schisme posthume, Villeblevin, béatification 1886/canonisation 1935 ; retours manquants 40→**39** ; `verify_links` 0 cassé |
