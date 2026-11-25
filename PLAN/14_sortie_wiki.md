# 14. SORTIE DU COFFRE — `wiki/` (export Karpathy) retiré du suivi git (2026-10-20)

> Section **extraite de `PLAN.md`** le 2026-11-24 (lecture par section).
> L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans [`PLAN.md`](../PLAN.md).
> Texte inchangé ; l'original complet est dans l'historique git.

**Constat.** `wiki/` (49 pages, 264 Ko) est l'artefact d'un outil LLM externe (« Karpathy LLM
Wiki ») : il ingère une fiche `C_Philosophes/` et produit une relecture « wiki » (entités / concepts /
sources, front-matter `type:` `sources:` `aliases:`). Historique lu dans `wiki/liaison_plan.md`
(deplacé vers `notes/liaison_plan_karpathy_wiki.md`) et `wiki/log.md` :

- **07→09 sept. 2026** — quatre ingérations (Fichte, Socrate, Anselme, Aristote) → 49 pages générées.
- **11 sept. 2026** (`3501cfc`) — option (a) « Convertir » retenue : les ~27 concepts du wiki deviennent
  des fiches `E_Concepts/` (25 créées) avec 35 retours dans les fiches penseurs. **Les quatre familles
  (A-D) sont traitées** : le rôle de donneur de graphe est épuisé.
- **Depuis, plus aucun commit ne touche `wiki/`** : l'export est figé au 09-09, six semaines de retard
  sur le coffre, et son pipeline LLM n'est plus configuré (`llm_config_status: failed`).

**Décision.** Retirer `wiki/` du suivi git, le conserver en local.

- `git mv wiki/liaison_plan.md notes/liaison_plan_karpathy_wiki.md` — c'est un **document de projet**, pas
  un artefact d'outil : il reste versionné, à côté des autres `notes/`.
- `git rm -r --cached wiki/` + `wiki/` au `.gitignore` — les 49 pages quittent l'index, **le dossier reste
  sur le disque**, et l'outil peut le régénérer.
- Rien n'est perdu : l'historique git conserve tout (`3501cfc` et suivants).

**Pourquoi.** Tout l'outillage du dépôt exclut déjà `wiki/` du périmètre (`verify_links.py` : « fuites
`wiki/` » ; `unify_links_root.py` : « wiki/ = format propre ») : les 49 pages ne sont jamais vérifiées
et ne comptent pas dans les 4530 liens. Un duplicata généré et périmé, avec une convention de noms
différente (accents, slugs) et un front-matter propriétaire, n'a pas sa place dans le coffre Obsidian,
dont l'unicité de source de vérité est la règle.

**Portée.** Aucun fichier du coffre n'est modifié ; `verify_links.py` et `depth_metrics.py` sont
inchangés (339 fichiers, 4530 liens, 0 cassé, 0 fuite).

