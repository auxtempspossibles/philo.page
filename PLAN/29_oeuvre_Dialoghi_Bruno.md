# 29. SESSION 2026-11-16 — création de la fiche d'œuvre *Dialoghi metafisici* (Giordano Bruno)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Ce qui a été fait.** La série S1 s'est poursuivi par une œuvre : `D_Oeuvres/Giordano_Bruno/`
(**141 l.**), qui couvre les trois dialogues métaphysiques de Bruno — *La cena de le ceneri*,
*De la causa, principio e uno*, *De l'infinito, universo e mondi*, tous publiés **à Londres en
1584** (SEP ; IEP) et réunis dans le volume des *Dialoghi metafisici*.

**Source primaire.** Édition **Giovanni Gentile**, *Dialoghi metafisici*, *Opere italiane* I,
Bari, Gius. Laterza & Figli, **1925**, **2ᵉ édition revue et augmentée** (« nuovamente ristampati
con note ») — exemplaire Internet Archive `bruno-dialoghi-metafisici` (448 feuilles), retranscrit
sur Wikisource italien. **16 citations collationnées mot à mot**, chacune relue **sur l'image de
la page**, chacune vérifiée **présente une seule fois** dans l'ouvrage ; **une seule** chevauche
une charnière de page (p. 269→270).

**Méthode — la pagination quand le gabarit `{{nr}}` est absent.** Contrairement au cas
Feuerbach, les pages `Pagina:` de Bruno ne portent **aucun** gabarit de folio. La pagination
imprimée a été établie par **trois sources concordantes**, puis confirmée à l'image :
1. le `pagelist` de l'`Indice:` (`23=1`) ⇒ **page imprimée = scan − 22** ;
2. le `scandata.xml` d'Internet Archive ⇒ **420 pages numérotées sur 420 conformes** à cette loi
   (hors les trois premières feuilles de couverture) ;
3. le folio transcrit **en ligne isolée** en tête de page (233 pages sur 448 ; **toutes conformes**).
⚠️ **Les pages d'ouverture de dialogue ne portent pas de folio imprimé** (p. 247, p. 338) :
leur pagination repose donc sur (1) et (2), non sur une lecture directe.

**Piège majeur — la transcription n'est pas proofread.** Les pages `Pagina:` de Bruno sont de
**niveau 1** (non relues) et la collation a donc été faite **sur l'imprimé**, non sur la
transcription. Trois défauts ont été relevés et corrigés : « si » → « **sii** possibile » (p. 100) ;
virgule parasite après « conoscere nella » (p. 204) ; « **il** spacio immenso » → « **lo** spacio
immenso » (p. 338) — **ce dernier était déjà repris dans la fiche de l'auteur**, qui a été corrigée
le même jour. La transcription accentue en outre **systématiquement** « piú », « puó » là où
l'imprimé porte « più », « può » (grave, conforme à l'italien moderne).

**Divergence signalée.** L'édition collationnée est une **réédition de 1925** : elle ajoute les
notes de Gentile, la Préface de l'éditeur (p. V-XXIII) et l'Appendice (p. 419-426), absents des
éditions de 1584. Les cotes sont celles de l'exemplaire de 1925.

**Maillage.** Retour dans la fiche de l'auteur ; **6 concepts** enrichis (`Apeiron`,
`Moteur_immobile`, `Causalite`, `Les_quatre_causes`, `Matiere`, `Espace` — retours posés) ;
**2 disciplines** (Métaphysique, Ontologie) ; **2 courants** (Humanisme, Science) ; la période
(03_Renaissance).

**Effet de bord — trois faux positifs de couverture.** La fiche d'œuvre mentionne
**Nicolas de Cues, Marsile Ficin et Parménide** ; le garde-fou de bidirectionnalité a donc imposé
trois réciproques dans leurs fiches, ce qui les fait compter comme « ayant une œuvre liée ».
Or **aucun n'a d'œuvre propre dans le coffre** : le compteur passe à **95/168 (56 %)** alors que la
couverture réelle est **92/168 (55 %)**. C'est la **deuxième occurrence** du faux positif du sens
de lecture (après Hayek, compté par la fiche d'œuvre *First Principles*) — il est ici documenté
dans le README, le TODO et la fiche d'œuvre.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` **424 fichiers / 7 721
liens / 0 cassé / 0 fuite** ; `--bidirectional` **OK** ; `depth_metrics` **0** ; `citation_check`
**0/0** ; `artifact_check` **0** ; `build_index --check` à jour (**701 l.**) ; couverture œuvre ↔
penseur **95/168 (56 %)** dont 3 faux positifs ; **92** œuvres, **104** concepts.

**Suite** : série S1, **3 œuvres restantes** — `Jean_Bodin` (fr), `Schelling` (allemand),
`Parmenide` (fragments grecs).

