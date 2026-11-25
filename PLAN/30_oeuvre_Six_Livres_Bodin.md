# 30. SESSION 2026-11-24 — création de la fiche d'œuvre *Les Six Livres de la République* (Jean Bodin)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Ce qui a été fait.** La série S1 s'est poursuivie par une œuvre : `D_Oeuvres/Jean_Bodin/`
(**161 l.**), *Les Six Livres de la République*, **1re édition française, Paris, Jacques du Puys,
1576**. Bodin est l'un des penseurs les plus cités de la file encore sans œuvre ; sa fiche ne
pointait que vers l'ouvrage, sans qu'aucune fiche d'œuvre n'existe.

**Source primaire.** Exemplaire numérisé par la **BnF (Gallica, ark `btv1b86268103`)**, réhôté par
Internet Archive (`LesSixLivresDeLaRpublique`) et Wikimedia Commons
(`Bodin - Les Six Livres de la République, 1576.djvu`, 131 Mo). **12 citations collationnées mot à
mot**, chacune relue **sur l'image de la page**, chaque folio lu sur l'image.

**Méthode — deux instruments, aucun fiable pour la collation.**
1. La transcription Wikisource (500 pages `Page:`) est de **niveau 1** (467 sur 500 non proofread) et
   **mêle une orthographe modernisée** : la Préface et le *Sommaire des chapitres* sont en français
   moderne, le corps du texte en orthographe de 1576. Elle a servi à **localiser** les passages,
   jamais à les collationner.
2. La **Table des matières** finale (f. 761-780, ~2 700 entrées paginées) est un excellent
   instrument de navigation — c'est par elle qu'ont été repérés les passages sur les p. 134, 198, 199,
   229, 253, 337 et 543.
3. La collation a donc été faite **sur l'image** (rendu `thumb.php` de Commons, 1 500 px), comme
   pour Bruno.

**Piège majeur — la pagination imprimée de l'exemplaire est discontinue.** La loi **page imprimée =
scan − 20** a été vérifiée sur 14 pages, mais **six pages portent un folio qui ne suit pas la suite** ;
deux cas ont été vérifiés sur l'image :
- le **scan 134** porte le folio « **115** » pour un texte que la *Table des matières* renvoie à la
  p. **134** (« parole du Prince doit estre comme vn oracle », « Loix pactiõnees ») ;
- les **scans 290-291** portent les folios « **258-259** », insérés entre les p. 268 (scan 288) et
  273 (scan 293) — les p. 269-272 ne figurent pas dans la séquence numérisée.
Le folio fautif est **imprimé tel quel** : ce n'est pas un artefact de transcription. **Règle** : lire
le folio sur l'image, ne jamais le déduire ; croiser avec l'index final, sans lui faire confiance
pour la pagination. Aucune des 12 citations retenues ne tombe sur une page atypique.

**Correction.** La fiche de l'auteur citait la définition de la souveraineté en **« livre I, ch. 1 »** :
elle est au **livre I, ch. IX, f. 125** dans l'édition de 1576 (le titre du chapitre est porté au
pied de la p. 124 : « DE LA SOUVERAINETE. CHAP. IX. »). Les éditions tardives la citent en « I, 8 »
(SEP, d'après McRae 1962) — le **numérotage des chapitres du livre I diffère d'une édition à l'autre**
(11 chapitres en 1576, 10 ensuite : le chapitre « Du Prince tributaire ou feudataire » n'y figure
plus). Référence corrigée dans les deux fiches.

**Structure.** 6 livres et 39 chapitres relevés sur le **Sommaire imprimé** ; les divisions de livres
sont données par les **titres courants** (au verso « DE LA REPVBLIQVE », au recto « LIVRE PREMIER. »,
« LIVRE SECOND. », « LIVRE TROISIESME. », « LIVRE QVATRIESME. », « LIVRE CINQVIESME. »,
« LIVRE SIXIESME. »). L'ouverture du livre II a été lue sur l'image (f. 221) ; les ouvertures des
livres III à VI sont déduites des titres courants et signalées comme telles.

**Maillage.** Retour dans la fiche de l'auteur ; **5 concepts** (`Souverainete`, `Justice`,
`Raison_dEtat`, `Liberte`, `Nature` — retours posés) ; **2 courants** (`Philosophie_Politique`,
`Humanisme`) ; **2 disciplines** (`Philosophie_Politique`, `Epistemologie`) ; la période
(03_Renaissance, table « Philosophie politique ») ; **4 réciprocités de penseurs** imposées par le
garde-fou de bidirectionnalité (Machiavel, Hobbes, Montesquieu, Rousseau — posées dans leurs
fiches). **Aucun faux positif de couverture** ajouté : ces quatre penseurs ont déjà une œuvre.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` **425 fichiers / 7 756 liens / 0 cassé / 0 fuite** ;
`--bidirectional` **OK** ; profondeur 0 ; citations 0/0 ; artefacts 0 ; `build_index --check` à jour (**702 l.**) ;
couverture œuvre ↔ penseur **96/168 (57 %)** — dont les **3 faux positifs** déjà connus (couverture réelle
**93/168 (55 %)**) ; **93** œuvres ; **104** concepts.

**Suite** : série S1, **2 œuvres restantes** — `Schelling` (allemand), `Parmenide` (fragments grecs),
à traiter par sources secondaires assumées. **Mises** reste absent du coffre.

