# 37. SESSION 2026-12-01 — fiche Maslow, déléguée à l'agent local puis écrite par un worker

> Section de session. L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans
> [`PLAN.md`](../PLAN.md). Commit : **`31f3262`**.

**Ce qui a été fait.** `C_Philosophes/Maslow.md` — **99 l.**, premier psychologue humaniste du
coffre, 145ᵉ fiche de `C_Philosophes/`. Six œuvres, sept idées clés (hiérarchie des besoins,
prépotence relative, besoin satisfait, actualisation de soi, expérience paroxystique, troisième
force, convergence jamesienne), réception, débats, liens.

**Maillage** : une ligne dans `06_Xxe_Siecle/periode.md` §V ; une ligne dans
`E_Concepts/Authenticite` et `E_Concepts/Eudaimonia`. **Volontairement écartés** — `Inconscient`
et le courant `Lacan` : Maslow est anti-freudien, et rattacher sa fiche à l'inconscient refoulé
serait un contresens. L'asymétrie penseur ↔ penseur laisse les liens Freud, Jung, Sartre,
Brentano sans réciproque, conformément à la règle du 2026-09-11.

## 37.1 — La source : « A Theory of Human Motivation » (1943), collationnée page par page

`D_Oeuvres/` n'a pas de fiche pour l'article de 1943, et ce n'est pas nécessaire : la **source de
collation** vit dans `.collation/maslow_1943.txt` (**868 l.**, **27 pages** repérées `@@PAGE n@@`),
sous la déclaration de `.collation/SOURCES.json`. Elle vient de la transcription intégrale de
*Classics in the History of Psychology* (psychclassics.yorku.ca), qui reproduit la pagination de
*Psychological Review* 50.4 (1943), p. 370-396.

Trois citations, toutes retrouvées mot pour mot à la page annoncée :

| Citation | Page |
|---|---|
| « A musician must make music, an artist must paint, a poet must write, if he is to be ultimately happy. What a man can be, he must be. » | 382 |
| « Man is a perpetually wanting animal. » | 370 |
| « a satisfied need is not a motivator » | 393 |

**Ce qui n'a pas été écrit** : « If the only tool you have is a hammer, everything looks like a
nail ». La formule est attribuée à Maslow (*The Psychology of Science*, 1966 ; *Toward a Psychology
of Being*, 1962), mais elle est **absente du texte de 1943** — `grep` : 0 occurrence. Elle n'est
donc pas citée, pas même avec la mention « attribuée ».

## 37.2 — La méthode : trois étages, trois critères de sortie

Le lot a servi de banc pour la délégation à l'**agent local** (Inkling 2 Mini en MLX 8-bit,
`mlx-serve` sur `127.0.0.1:11234`, 196 k de contexte).

1. **Reconnaissance — agent local, lecture seule.** Spec de 8,4 k caractères : le gabarit, le
   précédent `Jung.md`, l'inventaire complet du coffre (145 penseurs, 94 œuvres, 104 concepts,
   11 disciplines, 8 périodes) pour qu'il ne puisse pas inventer un lien. Sortie : placement,
   liste des hubs et **des hubs à ne pas toucher**, concepts absents, statut supposé des citations.
   Critère de sortie : aucune écriture, et ses affirmations vérifiables une par une.
2. **Contre-vérification — moi.** L'agent local affirmait « p. 382, vérifié contre le texte
   primaire ». C'était vrai, mais rien ne le prouvait : téléchargement du texte, extraction des
   27 pages, `grep` des trois formules. C'est cette vérification qui a produit le fichier de
   collation, pas la parole de l'agent.
3. **Rédaction — worker Orca** (`omp`, worktree isolé), spec de 8,5 k caractères : gabarit, source
   déposée à la racine du worktree, citations autorisées **avec leurs pages**, fichiers exacts à
   modifier, ordre de vérification. Critère de sortie : porte 8/8.

## 37.3 — Ce que ça a coûté en sur-structure

Le commit a d'abord été poussé sur une **branche et une PR** (#1), alors que `AGENTS.md` impose
`git push origin main`, un lot = un commit, historique linéaire. La PR était inutile ; `main` a été
avancé par fast-forward (`35e4e3d → 31f3262`), **aucun merge commit**, et la PR s'est refermée
comme fusionnée. À ne pas refaire : le coffre n'a pas de gate de fusion.

## 37.4 — Effet sur le compteur de couverture

La fiche **ne monte pas** le compteur : Maslow n'a pas de fiche d'œuvre, il entre donc au
**dénominateur**. Mesure après fusion (`coverage_authors.py`) : **97/170 (57 %)** au compteur de
maillage, **85/170 (50 %)** au sens strict (auteur déclaré), **12** penseurs comptés sur simple
mention. C'est le premier penseur du coffre ajouté sans œuvre : le ratio baisse d'un point
d'arrondi, et c'est le comportement attendu.

## 37.5 — Mesures (après fusion, sur `main`)

```
quality_gate.py            → PORTE OUVERTE (8/8)
verify_links.py            → 428 fichiers · 7 854 liens · 0 cassé · 0 fuite
verify_links --bidirectional → 0 retour manquant
depth_metrics.py           → 0 fiche sous seuil
citation_check.py          → 0 erreur / 0 avertissement
artifact_check.py          → 0 artefact
build_index --check        → INDEX.md 707 l. à jour
collation check-all        → 10 citations conformes (7 Dostoïevski + 3 Maslow)
coverage_authors.py        → 97/170 (57 %) · strict 85/170 (50 %)
```

## 37.6 — Suite

- **S1, la dernière œuvre** : `Parmenide` (DK 28 B 1-19), avec la question de l'accès au primaire à
  reposer — Schelling a montré qu'un avis de faisabilité périmé est une hypothèque, pas un fait.
- **Nomenclature des œuvres** : titre (`System_des_transzendentalen_Idealismus_Schelling`) ou auteur
  (`Bodin`) ? Une règle, dans `AGENTS.md`, avant la prochaine fiche d'œuvre.
