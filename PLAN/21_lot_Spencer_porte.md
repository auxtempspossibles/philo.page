# 21. SESSION 2026-11-06 (3ᵉ session) — lot Spencer soldé, porte de qualité

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

Le seul travail resté non commité — le brouillon du lot Spencer du 05-11 — a été repris,
collationné et commité ; puis les garde-fous, jusque-là lancés **à la main**, ont été enchaînés
dans un script unique et **branchés sur l'intégration continue**.

| Élément | Contenu |
|---|---|
| `D_Oeuvres/First_Principles_Spencer/` | **89 l.**, **6 citations collationnées** (Gutenberg PG 55046) ; structure reconstruite d'après la table des matières de l'édition 1863 (Partie I : 5 chapitres ; Partie II : 17) |
| Défauts corrigés | **3** : localisations fausses (2 citations en **ch. I § 41** et **ch. I § 40**, pas « ch. II § 43/§ 42 »), majuscule initiale abaissée, section « Structure » restée en `…` |
| Postérité corrigée | la paternité de « survival of the fittest » est celle de **Spencer**, non de Darwin (SEP) ; les 2 « Spencer » de l'*Origine* de 1859 sont **Lord Spencer** (PG 1228) |
| `scripts/quality_gate.py` | **point d'entrée unique** : enchaîne les 7 garde-fous, sort en code ≠ 0 dès qu'un seul échoue ; testé en négatif (lien cassé → 4 portes fermées, code 1 ; casse incorrecte → porte fermée) |
| `.github/workflows/quality.yml` | la porte est rejouée à **chaque push sur `main` et à chaque PR** ; badge dans le README |

**Premier run de la CI — ce qu'elle a trouvé que macOS ne pouvait pas voir** : le runner
Linux a signalé des liens cassés là où la machine de travail (système de fichiers **insensible
à la casse**) voyait « AUCUN lien cassé ». Trois liens pointaient vers `Zenon_de_Kition` avec
un **k minuscule** (`Seneque`, `Epictete`, `Marc_Aurele`) : ils résolvaient sur macOS et
étaient cassés pour quiconque clone sur Linux. Corrigés, et une **7ᵉ porte — « casse des
liens »** — a été ajoutée à `quality_gate.py` pour que l'écart soit visible aussi en local.

**Ce que la porte garantit** : liens cassés, fuites `wiki/`, retours hub → penseur manquants,
fiches sous le seuil de profondeur, citations douteuses, artefacts de texte et `INDEX.md` périmé
font désormais **échouer le build** au lieu d'attendre la prochaine relecture.

**Ce qu'elle ne garantit pas** : la **véracité des faits**. Un garde-fou mécanique voit un lien
cassé, pas une formule inventée ni une localisation fausse : le contrôle humain reste
nécessaire (`VERIFICATION.md`, « Pièges connus »).

**Mesures** : `quality_gate.py` → **PORTE OUVERTE** ; `verify_links` 410 fichiers / 7 293
liens / 0 cassé / 0 fuite ; `--bidirectional` OK ; `depth_metrics` 0 ; `citation_check` 0/0 ;
`artifact_check` 0 ; `build_index --check` à jour ; couverture œuvre ↔ penseur **87/161 (54 %)**.

