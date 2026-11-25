# 28. SESSION 2026-11-15 — création de la fiche d'œuvre *L'Essence du christianisme* (Feuerbach)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

Feuerbach (1804-1872) était le penseur le plus cité de la file S1 qui restait sans œuvre : sa fiche
renvoie à *Essence* paragraphe par paragraphe, sans qu'aucune fiche d'œuvre n'existe. La session applique la règle de
sortie de la série (une œuvre par session, citations collationnées mot à mot sur le texte primaire).

| Élément | Contenu |
|---|---|
| `D_Oeuvres/Essence_du_christianisme_Feuerbach/Essence_du_christianisme_Feuerbach.md` | **148 l.** ; **22 citations collationnées mot à mot** (fiche **fusionnée** — voir ci-dessous) |
| Source primaire | édition française de **1864** (Paris, Librairie internationale, A. Lacroix, Verboeckhoven & Cie), traduite de l'allemand **par Joseph Roy, avec autorisation de l'auteur** ; numérisée par Wikisource (`Feuerbach - Essence du Christianisme, 1864.pdf`, 407 pages de scan), transcription **proofread de niveau 4** dans l'espace `Page:` |
| Pagination | relevée sur les **en-têtes de page** du même exemplaire : Préface p. I-XIX, Introduction p. 21-58, 1ʳᵉ partie p. 59-224, 2ᵉ partie p. 225-320, Notes p. 321-396 ; décalage constant `folio = scan − 11` |
| Structure | les 28 chapitres avec leurs cotes de page, relevés sur le sommaire et les ouvertures de chapitre |
| Maillage | 4 liens penseurs (Feuerbach, Marx, Engels, Hegel) **avec retours posés dans les 4 fiches** ; 6 concepts (`Aliénation`, `Conscience`, `Matière`, `Idée`, `Mystère`, `Histoire`) **avec retours posés** ; 4 disciplines ; 1 période ; 1 courant |
| Postérité | sourcée SEP : « Ludwig Feuerbach » (Todd Gooch, première publication 2013-12-09, révision substantive 2023-09-20) |

**Méthode à retenir — le scan paginé proofread.** Pour un ouvrage ancien, la source la plus fiable
n'est pas le texte brut mais les **pages `Page:`** d'une transcription proofread : chaque page y porte
son folio dans l'en-tête `{{nr|…}}`, et l'OCR y est relu par un humain. La reconstruction du livre
(407 pages) et l'extraction des folios se font par l'API MediaWiki (un lot de 25 pages par requête) ;
la double vérification des folios (recto `{{nr|N|tête}}` / verso `{{nr||tête|N}}`) est indispensable,
sinon la pagination est décalée d'une page sur les folios pairs.

**Trouvaille de session** : la Préface de la seconde édition, collatée p. XIV, porte « La religion est
le rêve de l'esprit humain » — l'exact pendant français de la citation allemande « Die Religion ist
der Traum des menschlichen Geistes » que la fiche de l'auteur donnait comme **attestée** dans la même
préface (1843). Les deux versions se vérifient donc l'une l'autre ; c'est un gain de collation, pas
une coïncidence.

**Divergence signalée** : l'édition française collationnée ajoute au texte allemand de 1841 la
**Préface de la seconde édition** (1843) et un appareil de **Notes** (p. 321-396) ; les cotes de page
sont donc celles de l'exemplaire français, non de l'original. Le **titre du ch. XIII est tronqué
dans l'imprimé** (« LE MYSTÈRE DE LA PREMIÈRE ») : il est cité tel quel, sans reconstitution.

**Fusion de deux sessions concurrentes.** Une autre session avait créé, en parallèle, sa propre
fiche du **même ouvrage**, collatée sur **la même source** (édition de 1864, offset
`folio = scan − 11`). Les deux versions ont été **fusionnées en une seule fiche à 22 citations**
(15 + 7 uniques) : la structure complète — y compris le ch. XIX, que seule la version du 15-11
listait — et la postérité sourcée SEP sont conservées, et la citation tronquée de la version du
14-11 a été rétablie dans sa forme exacte (« … ce qu'il y a de plus grand **et de plus sublime** »,
p. 86). Les **22 citations** ont été **revérifiées mot à mot** contre le corpus paginé après
fusion : **22/22 présentes une seule fois**. Deux d'entre elles chevauchent une charnière de page
(p. 29→30 et p. 59→60) — la seconde localisation est déjà signalée dans la fiche, la première a
été corrigée. Trois écarts typographiques résiduels ont été réparés (`l'on` → `l’on`,
`"objectivé"` → `“objectivé”`).

**Effet de bord traité** : le lien vers `E_Concepts/Idee/Idee` a porté le concept à **8 citations**,
donc sa cible de profondeur de 30 à 45 lignes ; la fiche n'en comptait que 35. Elle a été complétée
dans le même lot (35 → 57 l.) par un **cinquième sens de l'Idée** — l'« idée mystique de l'espèce »
de Feuerbach (p. 288) — et par une section « pièges de lecture ». C'est la troisième occurrence du
piège de profondeur (après `Isaac_Newton` et `Determinisme`).

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 423 fichiers / 7 688 liens /
0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour (700 l.) ; couverture œuvre ↔ penseur
**91/168 (54 %)**, 77 penseurs sans œuvre.

**Suite** : série S1, **4 œuvres restantes** — `Giordano_Bruno` (it), `Jean_Bodin` (fr),
`Schelling` (allemand), `Parmenide` (fragments grecs).

---

