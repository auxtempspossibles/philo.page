# 38. SESSION 2026-12-01 — fiche d'œuvre Parménide, et la fin de la série S1

> Section de session. L'état courant est dans [`NOW.md`](../NOW.md) ; la file vivante dans
> [`PLAN.md`](../PLAN.md). Commit : **`3414ca4`**.

**Ce qui a été fait.** `D_Oeuvres/Parmenide/Parmenide.md` — **80 l.**, la dernière œuvre de la
série S1. Les fragments **DK 28 B 1-19** en trois blocs, tels que l'éditeur du XIXe siècle les
annonce lui-même : *Préambule* (p. 243), *Sur la vérité* (p. 244-245), *Sur l'Opinion* (p. 245-246).

**Maillage** : `01_Antiquite/periode.md` (lien d'œuvre sur la ligne de Parménide), et les liens
de retour exigés par la porte 2 dans **Héraclite, Platon, Aristote, Empédocle**. Fiche penseur
corrigée en trois points (voir 38.2).

## 38.1 — Le motif « sources secondaires assumées » est tombé, une deuxième fois

La file portait depuis octobre, pour Parménide : « fragments grecs, à traiter par sources
secondaires assumées ». **C'était faux.** Wikisource fr donne la traduction de **Paul Tannery**,
*Pour l'histoire de la science hellène*, Paris, Félix Alcan, 1887, **p. 243-246**, avec ses ancres
`pagenum` — donc la page imprimée de chaque passage.

`python3 scripts/collation.py dump --page "Fragments (Parménide)"` en tire 10 465 o et **4 repères
de page**. Le primaire est librement collationnable, exactement comme l'imprimé de Schelling en
1800 (`PLAN/33`). Deux fois de suite, un avis de faisabilité vieux de six semaines s'est révélé
être une hypothèque : **un diagnostic se remesure comme un compteur** (règle 6).

**Tannery n'est pas Diels-Kranz**, et la fiche le dit deux fois plutôt qu'une : Tannery ne donne
ni texte critique ni numérotation, et les repères « fr. » sont éditoriaux. La numérotation DK
28 B 1-19 est citée comme référence savante, pas comme l'objet collationné.

## 38.2 — Trois corrections dans la fiche penseur

Le worker a corrigé `C_Philosophes/Parmenide.md`, qui portait trois erreurs de fait :

| Ce que la fiche disait | Ce qui est vrai |
|---|---|
| « `E_Concepts/Etre` (à créer, ou homologue existant à rattacher) » | **`E_Concepts/Etre` existe**, tout comme `E_Concepts/Neant` — la ligne est corrigée et les concepts sont liés |
| Aucun lien vers une fiche d'œuvre | la ligne `**Œuvre** → [[D_Oeuvres/Parmenide/Parmenide\|Fragments — *Sur la nature*]]` est posée |
| Citations d'après Diels-Kranz, Simplicius, Sextus, sans le dire | une ligne en italique précise que ces traductions **ne sont pas** celles du texte Tannery collationné |

Le troisième point est le plus utile : la fiche penseur et la fiche d'œuvre citent le même poème
dans deux traductions différentes. Sans la note, un lecteur croirait à une incohérence de citation.

## 38.3 — Les cinq citations, toutes à leur page

| Citation (trad. Tannery) | Page |
|---|---|
| « Les cavales qui m'emportent au gré de mes désirs » | 243 |
| « quelles sont les seules voies de recherche ouvertes à l'intelligence » | 244 |
| « car le pensé et l'être sont une même chose » | 244 |
| « il ressemble à la masse d'une sphère arrondie de tous côtés » | 245 |
| « c'est une de trop, et c'est en cela que consiste l'erreur » | 245 |

**Un piège écarté** : « Il n'a pas été et ne sera pas ; il est maintenant tout entier, un,
continu » chevauche la charnière des pages 244 et 245. Une citation qui change de page en cours de
route ne se collationne pas proprement — elle a été laissée hors de la fiche.

## 38.4 — Ce que le worker a refusé de faire, et il a eu raison

Le spec lui donnait « Dioclès » parmi les témoins qui transmettent le poème. Il ne l'a pas retenu :
Dioclès de Magnésie est un biographe stoïcien, pas un témoin recensé de Parménide. Il a nommé les
témoins réels — Simplicius, Sextus Empiricus, Proclus, Clément d'Alexandrie, Plutarque, Diogène
Laërce. C'est la bonne façon de traiter un spec : l'exécuter, pas le réciter.

## 38.5 — Mesures (après fusion sur `main`)

```
quality_gate.py             → PORTE OUVERTE (8/8)
verify_links.py             → 429 fichiers · 7 875 liens · 0 cassé · 0 fuite
verify_links --bidirectional → 0 retour manquant
collation check-all         → 15 citations conformes (7 Dostoïevski + 3 Maslow + 5 Parménide)
INDEX.md                    → 708 l.
coverage_authors.py         → 99/170 (58 %) · strict 86/170 (50 %)
D_Oeuvres/                  → 95 fiches d'œuvre
```

La couverture monte de **97/170 à 99/170** : Parménide était compté sur simple mention dans la
fiche Bruno, il est désormais **auteur déclaré** — c'est le compteur strict qui gagne une unité
(85 → 86), exactement ce que la file annonçait : la fiche ne monte pas le chiffre par magie, elle
**corrige son sens**.

## 38.6 — S1 est close

**12/12.** La série ouverte en octobre — « les œuvres des penseurs qui n'en ont pas » — est
terminée : Berkeley, Galilée, Diogène, Saint-Simon, Taine, Spencer, James, Feuerbach, Bruno,
Bodin, Schelling, Parménide. Onze fiches d'œuvre en six semaines, chacune avec son texte primaire
collationné.

## 38.7 — Ce qui reste ouvert

- **Nomenclature des œuvres** : ce dossier s'appelle `Parmenide` (nom de l'auteur seul) parce que
  l'œuvre et l'auteur portent le même nom — seule forme sensée. La règle dominante reste
  `Titre_Auteur` (85 dossiers sur 95). À inscrire dans `AGENTS.md` comme convention, avec cette
  exception nommée.
- **Creusements** : `Malebranche` (86 l.), `Xenophon` (85 l.).
- **Le compteur de couverture à deux sens** : que la porte affiche aussi le strict.
- ~~Cure de `TODO.md`~~ **faite dans la même journée** : 112 582 → 35 546 o, les 35 blocs
- ~~Cure de `TODO.md`~~ **faite dans la même journée** : 112 582 → 33 770 o, les 36 blocs
  historiques archivés dans `notes/TODO_historique_2026-12-01.md` (texte inchangé).
