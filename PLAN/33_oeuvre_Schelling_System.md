# 33. SESSION 2026-11-25 — création de la fiche d'œuvre *Système de l'idéalisme transcendantal* (Schelling, 1800)

> Section de session. L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans
> [`PLAN.md`](../PLAN.md). Commit de contenu : **`eda589f`**.

**Ce qui a été fait.** Série **S1, 11ᵉ œuvre sur 12** : `D_Oeuvres/System_des_transzendentalen_
Idealismus_Schelling/` (**367 l.**), *System des transcendentalen Idealismus*, **Tübingen, J. G.
Cotta, 1800**. Schelling était le premier des deux derniers candidats de S1 (rang 26-60, 6 liens
entrants mesurés le 05-11, `PLAN/18_dette_de_fusion.md` §18.5.2).

## 33.1 Le diagnostic de S1 était faux — et c'est le résultat principal

`PLAN.md` et `NOW.md` écrivaient : « Schelling (de) et Parmenide (grec), **sources secondaires
assumées** (le primaire n'est pas librement collationnable) ». **Pour Schelling, c'est faux.**
L'édition de 1800 est numérisée **page à page, domaine public** (Internet Archive
`bub_gb_pNcAAAAAcAAJ_2`, licence CC-PD-M 1.0, 516 pages, exemplaire Bayer. Staatsbibliothek ;
`jp2.zip` accessible en requêtes **Range**, donc extraction d'une seule page sans télécharger
326 Mo). La fiche est donc faite **sur le primaire**, avec **19 citations collationnées mot à mot** —
le précédent « Feuerbach 0/6 » (`PLAN/18` §18.5.1) ne s'applique **pas** ici.

**À en tirer une règle** : avant d'écrire « le primaire n'est pas atteignable », chercher
l'**originale numérisée** sur Internet Archive (`advancedsearch.php` + `metadata`) plutôt que
l'édition moderne sous embargo. Un avis de faisabilité **daté de six semaines** dans un doc de file
est une hypothèque, pas un fait (règle 6 : tout chiffre se remesure — ici, tout *diagnostic*).

## 33.2 Méthode — mapping des folios établi, puis vérifié

Le volume a une garde (2 f.), des liminaires en romains (**I-XV**, dont la *Vorrede*), puis un corps
en arabes **1-485**, plus un feuillet de *Druckfehler*. **Page imprimée = fichier − 21** :

- loi **contrôlée sur 29 feuillets lus sur l'image**, dont les six titres de section
  (f. 1, 24, 63, 80, 322, 445, 452), la note finale (f. 479) et la dernière page du corps (f. 485) ;
- la table automatique `page_numbers.json` (483 folios arabes) était **cohérente avec ce décalage**,
  ce qui n'a servi que de présomption pour viser juste — jamais de source de citation.

**Deux pièges rencontrés — dont un que la vérification du lot a démenti :**

1. ~~**Le f. 462 manque à la numérisation**~~ — **FAUX, corrigé le 2026-11-25** (voir §33.9). Le
   f. 462 **existe** (`…_0483.jp2`) : j'avais comparé l'**index 0-based** de `page_numbers.json`
   avec des **noms de fichiers 1-based**, ce qui fabrique une page manquante. La fiche et les docs
   portaient le « trou » ; il est retiré.
2. **L'OCR de Fraktur n'est pas un texte** : l'objet lit systématiquement `Willen` pour `Wissen`
   et rend méconnaissable la distinction ⟨ß⟩ / ⟨ſs⟩. Il a servi à **localiser**. Les points de
   graphie qui portent le sens (*transscendentale* au f. 475 ; *intellectuell* et non
   *intellektuell* au f. 51) ont été tranchés sur des **rogages en résolution native** (2 500 px),
   l'échelle de 1 800 px étant insuffisante pour lire. ⚠️ C'est **précisément** là que la
   vérification du lot a trouvé la faute suivante (§33.9) : j'avais écrit que les f. 444 et 484
   portaient *mus* pour *muss*, « faute du compositeur » — les deux pages portent « muſs ».

## 33.3 Correspondance d'éditions (la précaution utile)

La littérature schellingienne cite les ***Sämmtliche Werke*** (SW), pas l'originale (OA) — le
point est confirmé par l'article de langue allemande, qui ajoute que la pagination des éditions
modernes est « parfaitement inusitée ». Contrôlé ici **sur un seul point** : la table de folios de
la réimpression du Bd. 3 (Cotta **1858**, IA `11916770`, 689 p.) donne **627** à la page du double
*organon*/*document*, ce qui reproduit **exactement** la citation de la SEP (« SW I/3, p. 627 ») et
correspond à notre **f. 475** → décalage **OA + 152 = SW**, **non vérifié comme constant**, et
écrit comme tel dans la fiche. Les SW = 1ʳᵉ Abteilung 10 vol. + 2ᵉ Abteilung 4 vol.,
Stuttgart/Augsburg 1856-1861, édités par **K. F. A. Schelling** (le fils) ; remaniement
**M. Schröter**, 6 + 6 vol., Munich, 1927 ss.

## 33.4 Fact-check d'une citation virale — la formule qu'on lit partout

**« L'art est l'organon de la philosophie »**, sans référence, est la formule que la fiche de
l'auteur donnait comme citation du *Système*. **Elle est réductrice, et la fiche de l'auteur ne
disait pas où.** Collationnée : « la Kunst das einzige wahre und ewige **Organon zugleich und
Document** der Philosophie » (f. 475). Le second terme est décisif : l'art ne fournit pas seulement
la faculté de saisir le savoir, il en **laisse une trace** que la philosophie ne peut pas produire
extérieurement. **Conséquence appliquée** : la formule collationnée remplace l'abrégée dans
`C_Philosophes/Schelling.md`, qui mentionne désormais la perte de sens du résumé usuel.

**Négatif de fact-check** : la formule « **La nature est l'esprit visible, l'esprit la nature
invisible** » — attribuée par la fiche de l'auteur à *Mon système en propositions* — n'a **aucune
occurrence** dans les 485 feuillets du livre de 1800 (recherche sur l'OCR + lecture des pages
concernées) : elle n'est donc **pas** chargée sur cette fiche, et l'attribution existante passe au
statut *attribuée*. Idem pour « Le monde est le miroir de l'absolu » et « Le mal est la condition
de la liberté », désormais marquées **non collationnées**.

## 33.5 Maillage posé

- Retour dans la fiche de l'auteur : tableau des œuvres, ligne « **Fiche détaillée** », Hubs
  (œuvre centrale + 2 disciplines).
- **7 concepts** reliés **avec leur loci** : Intuition (f. 51), Das_absolute_Ich (f. 46, 49),
  Tathandlung (f. 49, 310), Inconscient (f. 463, 475), Teleologie (f. 444), Nature (f. 19),
  Liberte (f. 484).
- **2 disciplines** : Esthetique (une entrée Schelling ajoutée à « Le XIXe : l'art et la vérité »,
  qui n'en avait aucune) et Epistemologie.
- **Courant** : `05_XIXe_Siecle/Idealisme/Idealisme.md` — la ligne **1800** de son tableau pointe
  maintenant sur l'œuvre.
- **4 réciprocités de penseurs** imposées par le garde-fou : Fichte, Hegel, Kant, Bergson — chaque
  retour dit **pourquoi** (départ de la *Wissenschaftslehre* ; le modèle des époques repris par la
  *Phénoménologie* ; le problème laissé par la 3ᵉ *Critique* ; la nature comme vie).
- ⚠️ **Écart de nommage assumé** : S1 listait `D_Oeuvres/Schelling/` ; la fiche porte le **titre**
  (`System_des_transzendentalen_Idealismus_Schelling`), comme la plupart des fiches d'œuvre. La
  fiche Bodin, créée la veille, porte le **nom de l'auteur** — les deux conventions coexistent ;
  celui qui reprendra `Parmenide` choisira **une** règle et la consignera ici.

## 33.6 Mesures

| | avant | après |
|---|---|---|
| fichiers (verify_links) | 425 | **426** |
| liens `[[ ]]` | 7 762 | **7 806** (+44) |
| œuvres (fiches) | 93 | **94** |
| concepts | 104 | 104 |
| couverture œuvre ↔ penseur | 96/168 (57 %) | **97/168 (57 %)** |
| penseurs sans œuvre | 72 | **71** |

`quality_gate.py` → **PORTE OUVERTE (7/7)** (lancée **avant** le commit) : 0 lien cassé, 0 fuite,
0 retour manquant, 0 fiche sous seuil, 0 erreur/0 avertissement de citation, 0 artefact, INDEX.md à
jour, casse exacte. **Commit `eda589f`, poussé** ; CI self-hosted `zotac-philo-1`.

## 33.7 Reprise de la documentation (même session, commit docs)

La fiche posée, la documentation a été **remesurée** plutôt que complétée — et deux erreurs de doc
sont tombées :

1. **La couverture avait un faux sens.** `NOW.md`, `PLAN.md` et `README.md` écrivaient « **3 faux
   positifs** (Cues, Ficin, Parménide via la fiche Bruno) : réelle **93/168 (55 %)** ». Ce chiffre
   n'était **que le solde de la fiche Bruno**, pas une mesure. `coverage_report.py` compte un
   penseur dès qu'une fiche d'œuvre le **lie** — et une fiche lie ce qu'elle **mentionne** (la
   réciproque est exigée par `--bidirectional`). Le nouveau **`scripts/coverage_authors.py`**
   sépare les deux sens, sur le même critère que les gardes-fous : un penseur n'est couvert **au
   sens strict** que si une fiche d'œuvre le **déclare dans son champ `Auteur :`** (défaut : la
   ligne d'en-tête « la fiche de l'auteur vit dans… », qui couvre les deux fiches sans champ).
   **Mesure : 97/168 liés · 85/168 (50 %) auteurs déclarés · 12 comptés sur mention** — dont, outre
   les trois connus, **Fourier, Proudhon, Owen, Renouvier, Peirce, Rorty, Arendt, Newton, Thalès**.
   Anselme et **Engels** en sont **exclus** : ils sont **déclarés co-auteurs** par les fiches qui
   les lient — la déclaration fait foi, pas le titre de la fiche.
   ⚠️ **Effet sur la file** : la fiche de Parménide **ne fera pas monter** le compteur de la porte
   (elle est déjà comptée) ; elle **corrige le sens**. C'est écrit dans `NOW.md` et `PLAN.md`.
2. **« 92 œuvres » était le chiffre du bandeau README**, resté en arrière de deux lots, et la
   table d'état datait du 06-11. `README.md` est ramené aux mesures d'aujourd'hui (426 fichiers,
   7 806 liens, INDEX 703 l., 94 œuvres, 152 penseurs, les trois pourcentages de la checklist A7
   recalculés : penseurs < 85 l. = 14 sur 152, concepts ≥ 40 l. = 97 sur 104, œuvres ≥ 70 l. =
   93 sur 94), et son ordre de lecture aligné sur la reprise réelle (`NOW` en tête, `PLAN/` en
   archives, `VERIFICATION` nommé) ; le lien qui pointait sur « `PLAN.md` §3 » pointe désormais
   `PLAN/03_conventions_liens.md`.

**Deux instruments ajoutés** (aucun n'est un garde-fou de la porte, pour l'instant — arbitrage
ouvert dans `PLAN.md`) : `scripts/coverage_authors.py` (ci-dessus) et `scripts/ia_page.py`, qui
extrait **une page** d'un imprimé d'Internet Archive par requêtes `Range` — la voie qui a rendu
Schelling collationnable. Le script est **éprouvé sur cette machine** : testé sur `bub_gb_pNcAAAAAcAAJ_2`
page 0040 → f. 19 rendu. Deux pièges d'implémentation y sont consignés dans l'aide : HEAD sur
`/download/<id>/<f>.zip` répond **404** sur les miroirs (passer par `/metadata`, sonder la taille
par `Range: bytes=0-0`), et ffmpeg ne décode pas JP2 — d'où `sips`.

## 33.8 Ce qui reste ouvert

1. **S1, dernière œuvre** : `Parmenide` (fragments DK 28 B 1-19, grec). Attention déjà notée :
   la couverture compte un **faux positif** pour Parménide (mention dans la fiche Bruno) — la vraie
   fiche doit **remplacer** ce comptage, pas s'y ajouter. **Même question à reposer** : les fragments
   de Diels-Kranz sont-ils atteignables librement (la version numérisée de DK, ou une édition
   source en ligne) ? Le « sources secondaires assumées » de S1 est **tombé** pour Schelling.
2. **Le dossier d'édition reste ouvert** : rien dans les sources consultées n'affirme que Schelling
   ait retiré ou fait réimprimer le *System* ; la fiche dit « à contrôler » au lieu de répéter une
   affirmation non sourcée.
3. **Creusements** (§18.5.3) : `Malebranche` (86 l., git 09-13) et `Xenophon` (85 l., git 09-15).
4. **Cure `TODO.md`** : ~100 Ko, blocs « Dernière mise à jour » empilés — non bloquant (non
   injecté). Mesurer avant d'écrire le chiffre : il a grossi deux fois dans la même journée.

## 33.9 Vérification du lot (même session, après coup)

Relu et re-mesuré après le commit, à la demande. **Quatre défauts trouvés — dont trois que j'avais
introduits en croyant collationner**, et un qui touchait deux instruments :

1. **« Le f. 462 manque à la numérisation » : FAUX.** Le f. 462 est là (`…_0483.jp2`). J'avais
   comparé l'**index 0-based** (`page_numbers.json`) avec des **noms de fichiers 1-based**.
   Vérifié depuis par neuf lectures de folios imprimés répartis dans le volume (jp2 25 → f. 4,
   41 → 20, 100 → 79, 200 → 179, 300 → 279, 400 → 379, 484 → 463, 496 → 475, 506 → 485) : décalage
   **constant, jp2 − 21**, aucun trou. Corrigé dans la fiche (piège + pied), ici, dans `JOURNAL`,
   `TODO` et `VERIFICATION.md`.
2. **« L'imprimé porte *mus* pour *muss* (faute du compositeur) » : FAUX.** Les f. 444 et 484
   portent **« muſs »**, vérifié mot à mot en natif. J'avais inventé une faute d'impression en
   lisant un mot de trois lettres à 1 800 px. Les deux transcriptions et la note sont corrigées.
3. **Numéros de § confondus** : « §2, f. 1 » n'existe pas — les « 1. » et « 2. » du f. 1 sont des
   paragraphes **à l'intérieur du §1**. Corrigé en « §1, n° 1 » et « §1, n° 2 » ; et le passage du
   f. 19, que j'avais appelé « section A », est le **dernier paragraphe de la section dont le titre
   est au f. 18** (« Vereinigungs-Punkt… »), le §4 commençant sur la même page.
4. **Un folio lu de travers** — le **ʒ frakturiste** du f. 36 (A = A) se lit « 56 », et l'OCR
   l'écrit ainsi : un folio qui contredit une loi de décalage constante est un **chiffre mal lu**
   avant d'être une anomalie de pagination. Consigné dans la fiche.
5. **Deux compteurs faux dans la documentation** : `coverage_authors.py` arrondissait (58 %) là où
   `coverage_report.py` tronque (57 %) — deux instruments qui divergent d'un point sur la même
   mesure ; alignés sur la troncature, ce qui fait passer le chiffre strict de 51 % à **50 %**
   (85/168), corrigé dans les **huit** docs qui le portaient. Et `PLAN/` compte **34** fichiers de
   section (la §0 + §1→§33), non 33.

**Ce que ça laisse** : la fiche est vérifiée sur ses citations (19/19, folio lu sur l'image), et ses
notes de méthode sont désormais **datées quand elles corrigent une erreur** — c'est le seul moyen
qu'un repreneur sache qu'un « piège » a été faux.
