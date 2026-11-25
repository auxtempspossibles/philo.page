# 20. SESSION 2026-11-06 (2ᵉ session) — création de la fiche John Dewey

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

John Dewey (1859-1952) était **absent du coffre** : 12 mentions de son nom traînaient dans le
vault, dont 2 désignant l'**homonyme** Melvil Dewey (classification décimale, 1876). Création
d'une fiche penseur **et** de sa fiche d'œuvre, avec le maillage complet (règle 2).

| Élément | Contenu |
|---|---|
| `C_Philosophes/John_Dewey.md` | **114 l.**, **6 citations collationnées** (PG 852, 25172, 37423, 71000) ; biographie sur la « Short Chronology » de la SEP (Hildebrand, rév. 2024-03-31) |
| `D_Oeuvres/Democracy_and_Education/` | **97 l.**, **7 citations collationnées** sur le texte intégral (Gutenberg PG 852, 842 487 o) |
| Mentions → liens | **11 wikilinks** posés dans `Peirce`, `William_James`, `Rorty`, `Habermas`, `Russell`, `Verite`, `Ecologie_Politique` — **2 mentions exclues** (`D_Alembert.md` = Melvil Dewey) |
| Retours de hubs | `Verite`, `Progres`, `Methode`, `Epistemologie`, `Ethique` (nouvelle section « Le XXe siècle : la démocratie comme mode de vie »), `Philosophie_Politique`, `Ecologie_Politique`, `05_XIXe_Siecle/periode`, `06_Xxe_Siecle/periode` |
| Réciprocités d'œuvre | `Peirce`, `James`, `Rorty`, `Marx` pointent désormais vers *Democracy and Education* — la règle « hub → penseur ⇒ retour exigé » l'impose |
| Couverture œuvre ↔ penseur | **83/160 (51 %) → 87/161 (54 %)** |

**Un défaut trouvé sur la fiche neuve elle-même** : la formule « l'avance de l'éthique et de
l'esthétique », attribuée à *The Public and Its Problems* (1927), est **absente de l'ouvrage**
(0 occurrence de « aesthetic », PG 71000). Elle est remplacée par une citation collationnée du
même livre — « Progress is not steady and continuous. Retrogression is as periodic as advance. »
(ch. I « Search for the Public », occurrence unique). Rappel du piège « une formule de mémoire
peut n'exister dans aucun texte » : **compter l'occurrence avant de propager**.

**Ce qui a été vérifié à l'ouverture** : les 6 citations de la fiche penseur et les 7 de la fiche
œuvre sont verbatim et présentes **une seule fois** chacune dans leur source ; la formule sur
Hegel (« an immense release, a liberation », FAE LW5:153) et la citation de James (« a new
direction and quality », FAE LW5:157) sont attestées par la SEP ; le décompte « quarante livres
et quelque sept cents articles » est celui de la SEP ; la thèse de 1884 sur Kant est signalée
comme **perdue**, et Melvil Dewey comme homonyme.

**Ce qui n'est pas collationné** (et le reste) : *Human Nature and Conduct* (PG 41386),
*Experience and Education*, *Logic: The Theory of Inquiry* — aucune citation n'en est tirée ;
le lieu, l'éditeur et l'année de la première édition de *Democracy and Education* restent au
statut « rapporté » (la transcription Gutenberg n'a ni page de titre ni pagination).

**Mesures** : `verify_links` 409 fichiers / 7 270 liens / 0 cassé / 0 fuite ; `--bidirectional` OK ;
`depth_metrics` 0 ; `citation_check` 0/0 ; `artifact_check` 0 ; `build_index --check` à jour ;
`coverage_report` 413 fichiers / 6 864 liens, couverture **87/161 (54 %)**.

⚠️ **Session concurrente** : le worktree principal portait des modifications **non commitées** du
lot Spencer (`05_XIXe_Siecle/periode.md`, `C_Philosophes/Herbert_Spencer.md`, `INDEX.md` +
`D_Oeuvres/First_Principles_Spencer/` non suivi). Elles ont été **mises de côté par `git stash`
avant la fusion, puis restaurées** : le diff Spencer est intact et `INDEX.md` a été régénéré.

