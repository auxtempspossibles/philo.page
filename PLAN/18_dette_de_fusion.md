# 18. SESSION 2026-10-29 — la dette de fusion, les docs réalignés, le plan de suite

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

### 18.1 Ce que le disque disait (et que les docs ne disaient plus)

| Mesure | Disque (29-10) | Doc d'avant | Verdict |
|---|---|---|---|
| `verify_links.py` | 402 fichiers · 7 111 liens · 0 cassé · 0 fuite | AGENTS : « 402 / ~7 100 » | ✅ |
| `--bidirectional` | **0 manquante (OK ✓)** | AGENTS : « jamais plus de 39 » | **périmé** — dette soldée par `6932b84` |
| `depth_metrics.py` | 0 penseur / 0 œuvre / 0 concept | PLAN : 0 | ✅ |
| `citation_check.py` | 0 erreur · 0 avertissement | R7 : 0 | ✅ |
| `artifact_check.py` | 0 | — | ✅ |
| Couverture œuvre ↔ penseur | 73/160 (45 %) | AGENTS : 45 % | ✅ |
| Fiches penseurs | **137** | TODO : 143 · PLAN : 138 | **périmé** |
| `INDEX.md` | `--check` → PÉRIMÉ | R6 : généré | **régénéré ce jour** |
| PLAN §0 | annonçait 349 fichiers · 4 933 liens | — | **remesuré** |

Deux périmètres de comptage coexistent : `verify_links.py` (407 fichiers) et
`coverage_report.py` (411). Ne jamais mélanger les deux dans un même énoncé.

### 18.2 La « dette de revue » n'était pas celle des docs

Les 5 fiches annoncées (`Fichte`, `Galilee`, `Feuerbach`, `Taine`, `Machiavel`) portaient
toutes un pied `Fact-check : 2026-09-23`, avec le détail de ce qui avait été vérifié. Ce que
la fusion `5ce4129` avait fait, en revanche : **88 sections réinjectées dans 37 fiches**
(552 lignes), dont 4 `## Notes personnelles` de septembre **contredisant les sections relues**,
et **11 pieds dupliqués**.

| Fiche | Contradiction (section relue ↔ section réinjectée) | Commit |
|---|---|---|
| `Galilee` | `Influences` : « Ficin (l'âme du monde) » ↔ « L'ancienne influence de Ficin est donc retirée » (l.107) ; « inventeur de la science moderne au sens strict » ↔ « cette formule construit un mythe de rupture » | `943bb61` |
| `Machiavel` | « invention… surtout des anti-italiens » ↔ « généralisation inexacte » (l.52) ; pseudo-citation du chap. 18 entre guillemets | `21a2009` |
| `Feuerbach` | contrefactuel « sans Feuerbach, Marx… » ; « retour à Feuerbach » comme devise des *Manuscrits de 1844* (formule non retrouvée) | `2af8e51` |
| `Plotin` | « le philosophe antique le plus influent » ; liens Markdown relatifs, hors du périmètre de `verify_links.py` | `0fbcfe5` |
| 7 fiches | pieds `*Créée le*` en double : Aristote, Diderot, Épicure, Fichte, Berkeley, Bruno, Saint-Simon | `db4d37a` |

Puis l'**audit des 37 fiches** de `5ce4129`, par tranches : `ab220e8` (A, 16 fiches),
`c091d5c` (B, 7 fiches), `2996136` (C, 11 fiches) — voir §18.4.

**Décision prise** : réécrire les notes plutôt que les supprimer. Elles restent des notes de
lecture, mais ne portent plus d'assertion factuelle non sourcée ; chaque point renvoie aux
sections qui font la preuve, et la liste de ce qu'il ne faut pas réintroduire est explicite.

### 18.3 Le piège ajouté à la liste des pièges connus

**Une fusion peut défaire un fact-check.** Réinjecter les sections d'une lignée non relue
réintroduit des affirmations que l'autre lignée avait explicitement retirées — et le pied
`Fact-check` de la fiche reste, lui, en place. Conséquence : après toute fusion,
**comparer chaque section réinjectée aux `## Notes critiques`** de la fiche, et lire un pied
`Fact-check` comme une **date**, pas comme une garantie.

### 18.4 Fait — audit des 33 fiches restantes de `5ce4129` (2026-10-29)

Les sections réinjectées sont homogènes ; l'audit a été fait par tranches, pas fiche par fiche.
**37/37 fiches auditées ; 24 corrigées ; 13 conformes.**

| Tranche | Sections | Fiches (33) | Statut |
|---|---|---|---|
| **A** — trio mécanique | `Citations marquantes` + `Courant` + `Influences` | Fourier, Renouvier, Peirce, Diogène, Renan, Spencer, Husserl, Bodin, Locke, Pyrrhon, Rawls, Russell, Kierkegaard, Hill Green, Hobbes, Soloviev | **fait** (`ab220e8`) — 12 corrigées, 4 conformes |
| **B** — prose doctrinale | `Portée et limites` + `Positions et débats` | Épicure, Foucault, Berkeley, Habermas, Merleau-Ponty, Saint-Simon, Wittgenstein | **fait** (`c091d5c`) — 4 corrigées, 3 conformes |
| **C** — assertions | `Repères` (8), `Postérité` (8), `Hubs` | Aristote, Diderot, Fichte, Bruno, Saint-Simon, Erasme, Rousseau, Platon, Spinoza, Augustin, Mill (+ Machiavel, fait) | **fait** (`2996136`) — 4 corrigées, 7 conformes |
| **D** — pieds | doublons | — | **fait** (`db4d37a`) |

Les recoupements entre tranches expliquent 34 lignes pour 33 fiches distinctes (Épicure et
Berkeley sont en B et C ; Husserl, Locke, Kierkegaard et Hobbes en A et C).

**Corrections notables** : Diogène (trois citations non attestées), Locke (citation de l'*Essai*
au mauvais livre), Russell (formule de Wittgenstein), Kierkegaard (« fondateur »), Hobbes
(« sale »), Pyrrhon (Arcésilas, Pascal), Bodin, Spencer, Husserl, Peirce, Soloviev, Fourier ;
Foucault et Habermas (superlatifs), Wittgenstein (« langage privé »), Épicure (matérialisme) ;
Rousseau (« le seul »), Spinoza (formules de Hegel), Érasme (« crible de Satan »), Bruno (dates
du procès romain).

**Méthode appliquée** : pour chaque section, un statut explicite — *sourcé* (le texte le porte),
*paraphrase signalée*, ou *retiré* (avec la raison). Les fiches corrigées portent un pied
`*Audit fusion : 2026-10-29 — …*` ; les fiches conformes sont consignées ici.

### 18.5 Après l'audit — lots suivants

1. **Spot-check des pieds `2026-09-23` — FAIT (2026-10-31, `b0bd5c5` + `b9c9bd8`)** :
   **18 citations collationnées** sur 5 fiches. Galilee 1/4 (Discorsi, Crew–De Salvio, p. 198) ;
   Machiavel **12/12** (Périès, éd. Louandre 1855, Wikisource) ; Taine 2/7 (Origines, préface et
   I.4 — « administrative » rétabli) ; Fichte 3/5 (Smith 1848 ; Kroeger 1889) ; Feuerbach 0/6
   (textes allemands absents de de.wikisource, *Thesen* inatteignables). Les citations non
   atteintes restent au statut « adossées à une source secondaire », désormais écrit au pied
   de chaque fiche. Détail des loci dans les messages de commit.
2. **S1→S3 — œuvres** (2-3 sessions) : rangs 26-60 sans œuvre, 12 par lot, ordre des liens
   entrants mesuré sur `C_Philosophes` — comptage **remesuré le 05-11** (fichiers sources
   uniques, forme enracinée `[[C_Philosophes/…]]`) : `Saint_Simon` 8, `Taine` 7,
   `Herbert_Spencer` 7, `William_James` 6, `Schelling` 6, `Feuerbach` 6, `Giordano_Bruno` 5
   (+2 hors `C_Philosophes`), `Jean_Bodin` 4 (+2), `Parmenide` 3 (+3).
   Cible : couverture **45 % → ~57 %**.
   **Fait le 31-10 (2/12)** : `Principes_connaissance_humaine_Berkeley` (1710, 74 l.,
   `88a78fe`, **5 citations** collationnées : §§3, 6, 23, 27, 51) et `Discorsi_Galilee` (1638,
   72 l., `7379542`, **4 citations** : définition, théorème II, effet d'échelle, ouverture) —
   soit **9 citations** sur les textes (Gutenberg PG 4723 ; Wikisource Crew–De Salvio).
   Couverture **45 % → 47 %**.
   **Fait le 02-11 (3/12)** : `Apophthegmes_Diogene` (80 l., `bfecd9c`, 5 citations rapportées).
   **Fait le 05-11 (5/12)** : `Nouveau_Christianisme` (1825, 93 l., `b5f7fff`, **6 citations
   collationnées** sur le texte de 1825 — Wikisource FR) et `Les_Origines_de_la_France_contemporaine`
   (1875-1894, 93 l., `2c30155`, **6 citations collationnées** sur le t. 1 — Wikisource FR,
   éd. Hachette 1909). Couverture **47 % → 51 %** (83/160), **77** penseurs sans œuvre.
   Chaque œuvre a reçu 3 liens entrants et ses retours.
   *Reste : 7 œuvres pour boucler S1. Le* Dialogo *italien de Galilee se lit mal sur
   it.wikisource (pages transcluses, corps vide) — passer par Favaro ou une traduction
   ouverte. Candidats suivants, par accessibilité du texte primaire : `Herbert_Spencer`
   (Gutenberg), `William_James` (Gutenberg), `Feuerbach` (fr `Essence du Christianisme`,
   33 sous-pages), `Giordano_Bruno` (it, éd. Gentile déjà localisée), `Jean_Bodin` (fr,
   *Six Livres de la République*, sous-pages numérotées) ; `Schelling` (allemand) et
   `Parmenide` (fragments grecs) à traiter par sources secondaires assumées.*
   **Fait le 13-11 (7/12)** : `Pragmatism_James` (*Pragmatism*, 1907, **119 l.**, **13 citations
   collationnées**) — voir §24. `Herbert_Spencer` était déjà couvert par
   `First_Principles_Spencer` (`b064418`, 05-11), que le décompte de cette liste n'intégrait pas :
   **le « 5/12 » des docs était donc déjà faux avant cette session**. Couverture **51 % → 53 %**
   (88/165), **77** penseurs sans œuvre.
   **Fait le 15-11 (8/12)** : `Essence_du_christianisme_Feuerbach` (1841, **117 l.**, **15 citations
   collationnées**) — voir §25. Couverture **53 % → 53 %** (89/165), **76** penseurs sans œuvre.
   **Fait le 16-11 (9/12)** : `Giordano_Bruno` (*Dialoghi metafisici*, **141 l.**, **16 citations
   collationnées** sur l'édition Gentile, Laterza, 1925) — voir §26. Couverture **54 % → 56 %**
   (95/168) dont **3 faux positifs** (Cues, Ficin et Parménide ne sont comptés que parce que la
   fiche d'œuvre les mentionne) : la couverture réelle est **92/168 (55 %)**.
   **Fait le 24-11 (10/12)** : `D_Oeuvres/Jean_Bodin/Jean_Bodin.md` (*Les Six Livres de la
   République*, **1re édition française, Paris, Jacques du Puys, 1576**, **161 l.**, **12 citations
   collationnées mot à mot sur l'image** de l'exemplaire BnF Gallica `btv1b86268103`) — voir §30.
   Au passage : la définition de la souveraineté est **livre I, ch. IX, f. 125** et non « I, 1 »
   (corrigée dans la fiche de l'auteur). Couverture **95/168 → 96/168 (57 %)**, dont les 3 mêmes
   faux positifs : réelle **93/168 (55 %)** ; **93** fiches d'œuvre ; **72** penseurs sans œuvre.
   *Reste : **2 œuvres** pour boucler S1 — `Schelling` (allemand) et `Parmenide` (fragments
   grecs), à traiter par sources secondaires assumées (le texte primaire n'est pas librement
   atteignable en collation mot à mot).*
3. **Creusements restants** : le filtre dur (≤ 92 l., sans `Postérité`, inchangée depuis
   septembre) ne laisse que `Malebranche` (87), `Nicolas_de_Cues` (92), `Robert_Owen` (88),
   `Xenophon` (86) — à confirmer par `git log -1` avant d'écrire.
   **Recoupé le 24-11** (remesure `wc -l` + `git log -1`) : `Malebranche` **86 l.**, dernière
   modif **2026-09-13** ; `Xenophon` **85 l.**, **2026-09-15** — les deux seules vraiment
   inchangées depuis septembre, donc **les vraies candidates**. `Robert_Owen` 88 l. (**11-05**) et
   `Nicolas_de_Cues` 91 l. (**11-16**) ont bougé en novembre : **faux positifs du filtre**, à ne
   reprendre qu'avec une raison de fond, pas au seul compteur de lignes.
4. **Hétérogénéité de gabarit** : 86 fiches sans `## Postérité` (les deux lignées n'avaient
   pas le même gabarit). Ce n'est **pas** une dette de profondeur ; décision à prendre —
   normaliser (coût élevé, gain faible) ou documenter comme assumé.
   **→ DÉCISION PRISE le 2026-11-13 : documenté comme assumé.** Le chiffre est remesuré :
   **98 fiches sans `## Postérité`** — 90 dans `C_Philosophes/` (sur 141) et 8 dans
   `F_Auteurs_Contemporains/` (sur 8) — et non 86. `depth_metrics.py` → **0 sous seuil** : la
   section `## Postérité` est un **plus éditorial**, pas un critère de profondeur. La normalisation
   n'est donc pas une dette : elle reste possible au fil de l'eau, au rythme où une fiche est
   enrichie pour un autre motif, mais elle n'a pas lieu d'être un chantier.

### 18.6 Garde-fous de session

```bash
python3 scripts/verify_links.py                 # 407 / 7 216 / 0 cassé / 0 fuite
python3 scripts/verify_links.py --bidirectional # « OK ✓ » (0 manquante)
python3 scripts/depth_metrics.py                # TOTAL sous seuil : 0
python3 scripts/citation_check.py               # 0 erreur, 0 avertissement
python3 scripts/artifact_check.py               # 0
python3 scripts/build_index.py --check          # INDEX.md à jour
```

**Rappel** : aucun chiffre de ce fichier ne se reprend sans le remesurer ; une consigne de doc
se remesure comme un fait (cf. §18.2, et le piège `Machiavel`/`## Postérité` de septembre).

