# 22. SESSION 2026-11-06 (4ᵉ session) — création de la fiche Osho

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

Osho (Bhagwan Shree Rajneesh, 11 déc. 1931 – 19 janv. 1990) était **absent du coffre** : le `grep`
sur tout le dépôt ne renvoie **aucune mention** de son nom. Fiche créée, avec le maillage complet
(règle 2) et les citations statuées une à une.

| Élément | Contenu |
|---|---|
| `C_Philosophes/Osho.md` | **120 l.** ; **3 citations collationnées** + **6 citations reproduites par une source secondaire** |
| Source primaire | la **bibliothèque officielle** OSHO International Foundation (`shop.osho.com`) : extraits **intégraux** de *Freedom* et de *The Book of Secrets* (dont le **chap. 33**, localisé par l'éditeur) |
| Maillage (hub → penseur) | 10 hubs : `06_Xxe_Siecle/periode`, `07_Contemporain/periode`, `A_Grege_Traditions/Indienne/periode`, `B_Disciplines/Philosophie_de_lEsprit`, `B_Disciplines/Ethique`, `E_Concepts/Liberte`, `E_Concepts/Conscience`, `E_Concepts/Examen_de_vie`, `E_Concepts/Authenticite`, `E_Concepts/Methode` |
| Réciprocités de penseurs | `William_James` (le mot « océanique ») · `Peter_Sloterdijk` (disciple à Pune 1978-1980, « Wittgenstein des religions ») |
| Défaut écarté | la citation « Vous êtes coincés dans la tête… » de la notice FR est en **Référence nécessaire** — reprise **interdite** |
| Divergences signalées | 751 (EN) / 750 (FR) malades à The Dalles · 600 (FR) / 650 (EN) titres · date d'origine de *Freedom* non recoupée |
| Couverture œuvre ↔ penseur | **87/162 (53 %)** — Osho n'a pas encore d'œuvre liée |

**Méthode à retenir** — quand un texte primaire est inaccessible (osho.com sous Cloudflare,
éditions imprimées non libres), la **bibliothèque de l'éditeur** est une voie de collation
légitime : elle publie des extraits intégraux du texte, avec parfois le **repère de chapitre**
(ici « Chapter 33 »). Le reste est déclaré « reproduit par une source secondaire », avec la
référence précise — jamais de citation nue.

**Suite** : `D_Oeuvres/Livre_des_secrets/` (Albin Michel) et `D_Oeuvres/Freedom/` — les deux
œuvres sont sourcées et collonnables, et ouvriraient la couverture d'Osho.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 411 fichiers / 7 323 liens /
0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour ; couverture œuvre ↔ penseur **87/162 (53 %)**.

