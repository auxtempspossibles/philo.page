# 19. SESSION 2026-11-06 — revue de véracité du lot du 05-11

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

Contrôle des deux fiches d'œuvres créées le 05-11 : les **12 citations** ont été recollationnées
mot à mot sur les textes primaires (Wikisource FR), et les affirmations de structure, de
pagination et d'édition ont été remesurées sur les pages de titre de l'édition.

| Contrôle | Résultat |
|---|---|
| Citations `Nouveau Christianisme` | **6/6** verbales — 5 déjà exactes ; citation 6 corrigée (« il *était* » → « il *a été* ») |
| Citations `Les Origines` (t. 1) | **6/6** verbales — le désaccord initial venait du marqueur de note `[25]` |
| Formule « L'âge d'or » | **0 occurrence** dans le *Nouveau Christianisme* → statut « attribué » confirmé |
| Pagination des *Origines* | p. 3 / 20 / 43 / 93 / 133 / 265 ✓ ; thèse de centralisation = ch. IV, § V « Le roi », **p. 121** |
| Structure en volumes | La Révolution = **vol. 3-8** (et non 5-8) ; cartographie relevée sur les pages de titre |
| Nombre de volumes | **onze** (catalogue Hachette, « index général des onze volumes », 1914) — « Six volumes » de `C_Philosophes/Taine.md` corrigé |
| Édition du *Nouveau Christianisme* | le texte collationné est celui des *Œuvres* (Dentu, 1869, p. 99-192) : le pied de fiche était inversé, corrigé |

**Pièges ajoutés** (à reporter dans `VERIFICATION.md`) :

- **Un écart d'un mot passe pour un écart de fond.** « parce que jusqu'à cette époque il *était*
  supérieur » (fiche) contre « … il *a été* supérieur » (source) : la collation « mot à mot »
  échoue sur un seul verbe. Comparer caractère à caractère, pas à l'œil.
- **Les marqueurs de note faussent la collation.** Le `[25]` posé après « administrative » dans
  le texte Wikisource fait échouer une recherche par sous-chaîne : le neutraliser avant de
  conclure à un écart de citation.
- **La typographie de la transcription n'est pas le texte.** Espaces insécables et apostrophes
  courbes produisent des désaccords apparents : normaliser **avant** de conclure.
- **Une fiche d'œuvre et sa fiche d'auteur doivent concorder sur les faits.** La fiche d'œuvre
  annonçait « onze volumes » pendant que la fiche d'auteur annonçait « Six volumes » : créer une
  fiche ne dispense pas de relire la fiche liée.
- **Un artefact de texte peut passer tous les garde-fous.** `artifact_check.py` n'a pas vu
  « cartes deonado le Comité ecclésiastique » : le contrôle de veracité reste humain.
- **Collationner un extrait ne suffit pas à attester une édition.** Le texte Wikisource du
  *Nouveau Christianisme* est la réimpression des *Œuvres complètes* (Dentu, 1869) qui porte la
  page de titre de 1825 : écrire « source primaire : 1825 » était faux même si les citations
  étaient exactes.
- **Coller un extrait de recherche n'est pas une preuve** : la formule « L'âge d'or » n'a été
  retenue qu'après ouverture de la source, et la formulation attestée retenue (épigraphe du
  *Producteur*) reste au statut « rapporté » — le journal n'a pas été ouvert.

