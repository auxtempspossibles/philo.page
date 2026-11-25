# 23. SESSION 2026-11-12 — création de la fiche Jack Kerouac

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

Kerouac (12 mars 1922 – 21 octobre 1969) était **absent du coffre** : le `grep` sur tout le dépôt
ne renvoyait qu'**une mention** de son nom, dans la fiche d'œuvre *Une saison en enfer* (Rimbaud,
« a nourri la prose de Faulkner, de Kerouac et de Beckett »). Fiche créée, maillage complet.

| Élément | Contenu |
|---|---|
| `C_Philosophes/Jack_Kerouac.md` | **112 l.** ; **4 citations collationnées** + **3 reproduites par des sources secondaires** |
| Sources primaires accessibles | texte intégral de la partie I d'*On the Road* (liternet.bg) ; *Essentials of Spontaneous Prose* (UPenn, litkicks) ; *Belief and Technique for Modern Prose* (liste des 30 points) ; entretien *Paris Review* n° 43 (1968) |
| Maillage (hub → penseur) | 8 hubs : `06_Xxe_Siecle/periode`, `A_Grege_Traditions/Indienne/periode`, `B_Disciplines/Litterature`, `E_Concepts/Musique`, `Liberte`, `Authenticite`, `Methode`, `Nature` |
| Liens penseurs | Proust (« Like Proust be an old teahead of time », 1959 ; Ginsberg sur la méthode d'association) · Rimbaud (les « Visions of… » comme tournant rimbaldien, Lane 2017) · Nietzsche (trace textuelle dans *On the Road* I,1) · Siddhartha Gautama (bouddhisme 1953-1958) |
| Effet de bord | le lien vers `Arthur_Rimbaud` faisait passer cette fiche de 7 à 8 citations, donc la cible de profondeur de 50 à 80 l. : **fiche complétée de 52 à 81 l.** (sections « Idées clés — développement », « Réception », « Débats », « Notes personnelles » ; biographie reprise sur Britannica et la notice FR) |
| Divergences signalées | benzedrine du rouleau (site officiel) vs café (Cunnell 2007) · *Some of the Dharma* 1997 ou 1999 · *The Dharma Bums* daté 1959 par la nécrologie du *Times* (1958) · annulation du mariage Parker 1945 ou 1948 |
| Citation écartée | « I'm not a beatnik. I'm a Catholic » n'a **pas** de référence primaire : donnée comme formule rapportée, avec le site officiel pour seule attestation |

**Méthode à retenir** — les textes de Kerouac sont sous droits : la collation porte sur des
**reproductions intégrales** accessibles (partie I d'*On the Road*, essais de poétique, entretien
de la *Paris Review*), et tout le reste est déclaré « reproduit par une source secondaire » avec sa
référence. Le mythe du rouleau (trois semaines, Benzedrine, 120 pieds) est confronté à l'édition
savante de 2007 (Cunnell) : la fiche distingue le récit légendaire et l'état du texte.

**Suite** : `D_Oeuvres/On_the_Road/` (rouleau de 1951 et édition Viking de 1957) — aucune œuvre de
Kerouac n'est aujourd'hui liée ; couverture œuvre ↔ penseur **87/165 (52 %)**.

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 416 fichiers / 7 470 liens /
0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour (690 l.).

---

